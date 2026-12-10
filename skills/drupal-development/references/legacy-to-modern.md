# Legacy to modern API map

The bundled standards contain examples from Drupal 6, 7, and early 8. This page maps common outdated calls to their modern replacements so an agent can translate an old example instead of copying it.

This page is authored guidance, not part of the bundled snapshots. Core versions differ in what they offer and when a legacy function was removed, so confirm each replacement against the project's installed core before using it. See [compatibility](compatibility.md) for how the bundled sources age.

| Legacy pattern | Modern replacement |
| --- | --- |
| `db_query()`, `db_select()`, `db_insert()`, `db_update()`, `db_delete()` | The `database` service (`Drupal\Core\Database\Connection`), injected: `$this->database->select()` and the matching methods |
| `%d` and `%s` placeholders in SQL | Named placeholders such as `:nid`, with values passed as arguments, never concatenated |
| `variable_get()`, `variable_set()` | Configuration API (`ConfigFactoryInterface`) for exported settings; State API or key-value store for values that must not be exported |
| `drupal_set_message()` | `MessengerInterface::addMessage()` (or `addStatus()`, `addError()`, `addWarning()`) |
| `watchdog()` | A logger channel from `LoggerChannelFactoryInterface` or `$this->getLogger('channel')` |
| `hook_menu()` | `*.routing.yml`, `*.links.menu.yml`, `*.links.task.yml`, `*.links.action.yml` |
| `drupal_add_js()`, `drupal_add_css()` | A `*.libraries.yml` library attached through `#attached` or a theme's libraries |
| `l()`, `url()` | `Link::fromTextAndUrl()`, `Url::fromRoute()`, `Url::fromUri()` |
| `node_load()`, `entity_load()`, `user_load()` | `EntityTypeManagerInterface::getStorage('node')->load($id)` |
| `entity.manager` service | `entity_type.manager`, `entity_field.manager`, `entity_type.bundle.info`, and related services |
| `$entity->urlInfo()` | `$entity->toUrl()` |
| `check_plain()`, `filter_xss()` | `Html::escape()`, `Xss::filter()`, or Twig auto-escaping for output |
| `$form_state['values']` | `$form_state->getValue()` and `$form_state->getValues()` |
| `module_invoke_all()`, `module_implements()` | `ModuleHandlerInterface::invokeAll()` and related methods |
| `drupal_get_path()` | The `extension.path.resolver` service |
| `file_unmanaged_*()` functions | The `file_system` service (`FileSystemInterface`) |
| `file_save_data()` | `FileRepositoryInterface::writeData()` |
| `drupal_render()` | The `renderer` service |
| `format_date()` | The `date.formatter` service |
| `t()` inside a class | `StringTranslationTrait` and `$this->t()` |
| `\Drupal::service()` or `\Drupal::config()` inside a class | Constructor injection, through `create()` on `ContainerInjectionInterface` or `ContainerFactoryPluginInterface` |
| Annotation-based plugin discovery (`@Block(...)`) | PHP attributes (`#[Block(...)]`) where the installed core supports them; annotations still work in many versions |
| Procedural hook implementations in `.module` files | Object-oriented hooks with the `#[Hook]` attribute where the installed core supports them; procedural hooks still work |

## How to use this page

- Replace a legacy call only when the project's core version supports the modern one.
- Keep the surrounding contract: dependency injection, cache metadata, access checks, and escaping do not change when the API call does.
- When an old example conflicts with the installed APIs, follow the installed APIs and say so in the report.
