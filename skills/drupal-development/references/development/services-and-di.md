# Services and dependency injection

## Rules

- Inject dependencies through the constructor. Do not call `\Drupal::service()`, `\Drupal::config()`, or other static helpers inside classes that can receive services. Static calls are acceptable in procedural code (`.module`, `.install`, `.theme`, preprocess functions) that has no container.
- Type-hint interfaces, not concrete classes, so a dependency can be replaced in tests.
- Give each service one job. A service with many unrelated dependencies needs splitting.
- Do not inject the whole container. Inject the specific services.
- Do not store request-specific state in a service. Use `RequestStack` or pass the value in.

## Defining a service

`my_module.services.yml`:

```yaml
services:
  my_module.price_calculator:
    class: Drupal\my_module\PriceCalculator
    arguments: ['@config.factory', '@entity_type.manager', '@logger.channel.my_module']
  logger.channel.my_module:
    parent: logger.channel_base
    arguments: ['my_module']
```

Tag a service when core must discover it, for example `event_subscriber`, `access_check`, `cache.bin`, or `twig.extension`. Mark rarely used services `lazy: true` when they are expensive to build and the project's core supports it.

## Autowiring

Core supports autowiring service definitions (`autowire: true`) when each constructor argument has a unique, aliased type. Where several services share a type, the argument must be wired explicitly or with an alias. Verify the aliases the installed core provides before relying on autowiring. Classes in the `Hook` namespace (see [hooks-and-events](hooks-and-events.md)) are autowired automatically from Drupal 11.1.

## Injecting into classes that are not services

Controllers, forms, blocks, and other plugins are created by factories, not by the service container directly. Implement `ContainerInjectionInterface` (controllers, forms) or `ContainerFactoryPluginInterface` (plugins), and write a `create()` factory:

```php
public static function create(ContainerInterface $container): static {
  return new static($container->get('entity_type.manager'));
}
```

`ControllerBase`, `FormBase`, and `PluginBase` already supply helpers, but injecting the services you use keeps the class testable.

## Review checks

- A new `\Drupal::` call inside a class has a reason or a fix.
- Every constructor argument matches a `services.yml` argument, in order.
- A service that only wraps one other service adds nothing and can go.
- Circular dependencies are resolved by splitting the service, not by injecting the container.
