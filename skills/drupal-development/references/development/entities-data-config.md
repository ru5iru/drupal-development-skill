# Entities, queries, configuration, and state

## Where data belongs

| Data | Store |
| --- | --- |
| Site settings that move between environments, deployed with code | Configuration (`config/install`, config forms) |
| Content users create and edit, translated, revisioned, or access-controlled | Content entities |
| Machine-generated runtime values that do not deploy (last run time, tokens) | State API |
| Short-lived or recomputable data | Cache |
| Large custom tables with their own queries | Custom schema (`hook_schema`) through the Database API |
| Per-visitor values | Session, with care for caching |

Do not put content in configuration or secrets in configuration. Keep API keys in `settings.php` or the environment and read them with `Settings::get()`.

## Entities

- Load through the entity type manager: `$this->entityTypeManager->getStorage('node')->load($id)`. Use `loadMultiple()` for several IDs, not a loop of `load()`.
- Query with the entity query: `->getQuery()->accessCheck(TRUE)->condition(...)`. `accessCheck()` is required and must be a deliberate choice. Use `FALSE` only for trusted internal processing and say why.
- Use field-aware methods (`$entity->get('field_x')->value`, `->getValue()`, `->entity`). Do not read field tables directly.
- Check `hasField()` before reading optional fields.
- Save with `$entity->save()`. For many entities, use the Batch API or queue and keep memory in check by resetting caches in long loops.
- Custom content entity types need an annotation or attribute, a handler set, a base field definition, permissions or access handler, and a schema update path when fields change.

## Database API

- Use `$this->database->select()`, `->insert()`, `->update()`, `->delete()` or `->merge()`. Name tables with braces when using `query()`.
- Pass values as placeholders, never by concatenation (see [security](security.md)).
- Use `addExpression()` and `fields()` explicitly. Select the fields you need, not all.
- Wrap multi-step writes in a transaction: `$transaction = $this->database->startTransaction();`. Let it go out of scope to commit, or call `$transaction->rollBack()`.
- Follow the [SQL digest](../digests/sql.md) for identifiers and portability.

## Configuration

- Read with `$this->configFactory->get('my_module.settings')`. Use `getEditable()` only when you will save.
- Ship defaults in `config/install/my_module.settings.yml` and the schema in `config/schema/my_module.schema.yml`. Missing schema causes errors in tests and in config export.
- Optional configuration that depends on other modules goes in `config/optional/`.
- Config entity types hold lists of configurable things (views, image styles). Use one when site builders create many of the same thing.
- Per-environment overrides belong in `settings.php` (`$config['my_module.settings']['key'] = ...`). Overrides are not saved to storage.
- Never edit config in an update function without checking it is not already deployed. See [install-update-deploy](install-update-deploy.md).

## State and key-value

`\Drupal::state()` or the injected `state` service holds values that should not be exported. Use a descriptive key such as `my_module.last_sync`. Do not store anything large or sensitive.

## Review checks

- Every entity query states `accessCheck`.
- No loop of single `load()` calls where `loadMultiple()` fits.
- Config has a schema, and defaults match what the code expects.
- Writes that must succeed together are in a transaction.
