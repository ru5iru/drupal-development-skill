# Plugins

Plugins are discoverable classes: blocks, field types, widgets, formatters, queue workers, condition and action types, and more.

## Attributes and annotations

From Drupal 10.2, plugins can be declared with PHP attributes. Per the [attribute-based plugins change record](https://www.drupal.org/node/3403921), annotations are still supported for compatibility, and new plugins should use attributes when the plugin type's manager supports them:

```php
namespace Drupal\my_module\Plugin\Block;

use Drupal\Core\Block\Attribute\Block;
use Drupal\Core\Block\BlockBase;
use Drupal\Core\StringTranslation\TranslatableMarkup;

#[Block(
  id: 'my_module_summary',
  admin_label: new TranslatableMarkup('Summary'),
  category: new TranslatableMarkup('My module'),
)]
class SummaryBlock extends BlockBase {

}
```

- Use the attribute class that belongs to the plugin type. Look in the installed core, for example the `Attribute` namespace next to the plugin type.
- On a project that supports Drupal below 10.2, or a plugin type from a contributed module that has no attribute yet, keep using the annotation.
- Do not mix both on one class.

## Structure

- The class lives in `src/Plugin/<PluginType>/`, in the module's PSR-4 namespace. Discovery depends on that path.
- The plugin ID is unique, prefixed with the module name, and stable. Changing it breaks stored configuration.
- Implement `ContainerFactoryPluginInterface` and inject services in `create()`. Plugin constructors take `$configuration`, `$plugin_id`, `$plugin_definition`, then your services.
- Plugin definitions are cached. After adding or changing a plugin or its metadata, rebuild caches (`drush cr`).

## Plugin types of your own

Create a custom plugin type only when several independent implementations are expected. It needs an attribute class, an interface, a manager service extending `DefaultPluginManager`, a cache tag or key for definitions, and an alter hook. If a simple service with a tagged collector or a config entity fits, use that instead.

## Review checks

- The plugin ID, directory, and namespace agree.
- Plugin dependencies come from injection, not static calls.
- Translatable labels use `TranslatableMarkup`, not `t()` at definition time.
