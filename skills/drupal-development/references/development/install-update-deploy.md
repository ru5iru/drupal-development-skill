# Install, update, and deploy

## Install

- `hook_install()` in `my_module.install` runs once. Keep it idempotent and light. Put default settings in `config/install/` instead of code.
- `hook_schema()` defines custom tables. Keep the schema and the update that creates the same table in step.
- `hook_uninstall()` removes data the module owns, such as state keys and custom tables created by `hook_schema` that are not removed automatically.
- `hook_requirements()` reports unmet requirements at install and on the status page.

## Updates

- Changing a database schema, stored config, or content needs an update function so existing sites change too.
- `hook_update_N()` in `.install`: name it `my_module_update_10001()` and increase the number with each update. Use `hook_post_update_NAME()` in `my_module.post_update.php` for work that needs the full API, such as saving entities or re-saving config.
- Make updates safe to run twice and safe on a site where the change is already applied. Check state before changing it.
- Use the Batch API (`$sandbox`) for large data work so an update does not time out.
- Entity or field definition changes use the entity definition update manager, not raw SQL.
- Never edit a config file in `config/install` and expect existing sites to change. Write an update that sets or imports the value.
- Do not rename or remove an update. Never reuse a number.
- Document the update in the function's docblock. The [PHP documentation digest](../digests/php-documentation.md) covers the format.

## Deploy

A typical order after code is deployed:

```bash
composer install --no-dev --optimize-autoloader
drush updatedb --yes
drush config:import --yes
drush cache:rebuild
```

Order and flags depend on the project. Read its deployment scripts and CI first, and do not run a database or config command on a real site unless asked.

- Export configuration after changes (`drush config:export`) and commit it. Review the diff for unintended changes.
- Run `drush updatedb` before `config:import` unless the project says otherwise, so schema changes land first.
- Put dependencies in `composer.json` with version constraints, and commit `composer.lock` for projects (not for modules).

## Review checks

- A schema or stored-data change has an update function.
- Updates are idempotent, numbered correctly, and documented.
- Uninstall cleans up what install created.
