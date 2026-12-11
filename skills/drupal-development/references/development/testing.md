# Testing

## Choose the test type

| Type | Use for | Cost |
| --- | --- | --- |
| Unit (`UnitTestCase`) | A class in isolation, with mocked dependencies and no Drupal bootstrap | Fastest |
| Kernel (`KernelTestBase`) | Services, entities, queries, and config with a minimal container and database | Medium |
| Functional (`BrowserTestBase`) | Routes, forms, permissions, and rendered pages through a simulated browser | Slow |
| FunctionalJavascript | Behaviors and AJAX that need a real browser | Slowest |

Use the cheapest type that exercises the behavior. Most business logic should be a service with a Unit or Kernel test, so Functional tests only check wiring and access.

## Layout

- `tests/src/Unit`, `tests/src/Kernel`, `tests/src/Functional`, and `tests/src/FunctionalJavascript` in the module, with the namespace `Drupal\Tests\my_module\<Type>`.
- Mark tests with `@group my_module` and, if needed, the PHPUnit attribute or annotation the installed PHPUnit version uses.
- Kernel tests list `protected static $modules = [...]` with every module they need, and install schemas and config explicitly (`installEntitySchema()`, `installConfig()`).
- Functional tests set `$defaultTheme`.

## Running

Run the project's own tests with its pinned PHPUnit and `phpunit.xml(.dist)`, and read the configuration for the required environment variables such as `SIMPLETEST_DB` and `SIMPLETEST_BASE_URL`:

```bash
vendor/bin/phpunit -c web/core --group my_module
```

Paths differ by project. A command that ran against zero tests is not a pass.

## What to test

- The main path, an empty input, a missing or invalid value, and a denied access case.
- Cache behavior when output depends on data: change the data, then check the output changes.
- An update function: run it on a state that needs it and on one that does not.
- A fix starts with a test that fails for the bug.

## Static checks

Run the project's own `phpcs` with the Drupal standards, `phpstan` or `drupal-check` if configured, and the linters for JavaScript and CSS. Their results do not replace tests, and they do not establish a Sonar result.

## Review checks

- The new behavior has a test at the right level.
- Tests do not depend on test order, real time, or network access.
- Mocks match the real interfaces.
