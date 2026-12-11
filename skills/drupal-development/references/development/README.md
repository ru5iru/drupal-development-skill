# Drupal 10 and 11 development guides

These guides cover how to build Drupal code. They are authored for this skill. They are not part of the read-only snapshots, and they are shorter and less exact than the Drupal documentation. They complement the coding standards and Sonar rules, which say how code should be written and checked.

## Use them safely

- **The installed core wins.** Read the project's `composer.lock` and core `composer.json` for the Drupal and PHP versions, and read the installed API before copying a pattern. Drupal 10 reaches end of life on 2026-12-09 according to the [release cycle page](https://www.drupal.org/core/release-cycle), and Drupal 11 needs PHP 8.3 or newer from 11.0 ([announcement](https://www.drupal.org/about/core/blog/drupal-110-will-require-php-83-and-mysql-80)).
- **Mark version-dependent advice.** Where a pattern needs a minimum core version, the guide says so. If the project is older, use the older pattern in [legacy to modern](../legacy-to-modern.md).
- **Check against current documentation** when a detail matters, such as an attribute name or a class namespace. These guides name classes from memory of core, not from a snapshot.
- Code examples show the shape, not a complete module.

## Guides

| Working on | Guide |
| --- | --- |
| Services, dependency injection, autowiring | [services-and-di](services-and-di.md) |
| Hooks as classes, event subscribers, ordering | [hooks-and-events](hooks-and-events.md) |
| Plugins, attributes versus annotations | [plugins](plugins.md) |
| Routes, controllers, forms, access | [routing-controllers-forms](routing-controllers-forms.md) |
| Entities, queries, database, configuration, state | [entities-data-config](entities-data-config.md) |
| Cache metadata, render arrays, Twig and libraries | [caching-and-rendering](caching-and-rendering.md) |
| Output escaping, SQL safety, access, CSRF | [security](security.md) |
| Install, updates, and deployment | [install-update-deploy](install-update-deploy.md) |
| PHPUnit, Kernel, Functional tests | [testing](testing.md) |
