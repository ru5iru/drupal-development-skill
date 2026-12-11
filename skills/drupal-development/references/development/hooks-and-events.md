# Hooks and events

## Choose the mechanism

| Need | Use |
| --- | --- |
| Alter or extend a core or module extension point that defines a hook | A hook implementation |
| React to a framework event such as a request, response, or config change | An event subscriber |
| Provide your own extension point to other modules | Dispatch an event, or invoke your own hook through the module handler |

Prefer an event subscriber when core offers an event for the same moment. Prefer a plugin when a list of discoverable implementations is the real need (see [plugins](plugins.md)).

## Hooks as classes (Drupal 11.1 and later)

From Drupal 11.1, write hook implementations as methods with the `#[Hook]` attribute in a class under `Drupal\my_module\Hook`. Per the [change record](https://www.drupal.org/node/3442349), such classes are registered as autowired services automatically:

```php
namespace Drupal\my_module\Hook;

use Drupal\Core\Hook\Attribute\Hook;

class NodeHooks {

  #[Hook('node_presave')]
  public function nodePresave(NodeInterface $node): void {
    // ...
  }

}
```

- The method has the same signature as the procedural hook.
- One method can carry several `#[Hook]` attributes.
- Conditionally defined implementations and procedural hooks under `src/` are not supported.
- Some hooks stay procedural: `hook_install()`, `hook_update_N()`, `hook_schema()`, and `hook_module_implements_alter()`, and others that run before the container exists.
- To keep a module working on Drupal 10.1 to 11.0, keep a procedural function in `my_module.module` marked `#[LegacyHook]` that calls the class method, and register the class as a service by hand. Without `#[LegacyHook]`, 11.1 and later would run the hook twice.
- Ordering options exist in later releases. Check the installed core before using them.

On older cores, or when a project has not moved, implement the procedural form `my_module_node_presave()` in `my_module.module`. Do not convert existing procedural hooks to classes unless the task asks for it.

Keep hook implementations thin. Move the logic to a service and call it.

## Event subscribers

```yaml
services:
  my_module.config_subscriber:
    class: Drupal\my_module\EventSubscriber\ConfigSubscriber
    arguments: ['@cache_tags.invalidator']
    tags:
      - { name: event_subscriber }
```

```php
final class ConfigSubscriber implements EventSubscriberInterface {

  public static function getSubscribedEvents(): array {
    return [ConfigEvents::SAVE => ['onSave', 0]];
  }

  public function onSave(ConfigCrudEvent $event): void {
    // ...
  }

}
```

- Subscribers run on every matching event, so keep them fast and test the cheap conditions first.
- A subscriber on `KernelEvents::REQUEST` runs on every request. Prefer middleware or a route-specific mechanism when possible.
- Use priority only when order matters, and document why.

## Review checks

- A hook name matches the extension point exactly and the signature matches the installed core.
- No heavy work, I/O, or entity loading inside a hook that fires per entity or per request without a guard.
- Documentation follows the hook rules in the [PHP documentation digest](../digests/php-documentation.md).
