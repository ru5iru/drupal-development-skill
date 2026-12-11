# Routing, controllers, and forms

## Routes

`my_module.routing.yml`:

```yaml
my_module.report:
  path: '/admin/reports/my-module'
  defaults:
    _controller: '\Drupal\my_module\Controller\ReportController::view'
    _title: 'My report'
  requirements:
    _permission: 'access site reports'
```

- Every route needs an access requirement. A route with no requirement is a defect. `_access: 'TRUE'` is for deliberately public pages only and needs a reason.
- Use `_permission` for simple checks, `_entity_access` for operations on an entity, and a custom access checker service for logic that is more than one permission.
- Use a route parameter with an entity type name (`{node}`) so core loads and converts it. Use `options: { parameters: ... }` when the type is not obvious.
- State-changing links that are reached by GET need `_csrf_token: 'TRUE'`. Prefer a form with POST.
- Define permissions in `my_module.permissions.yml` with a clear title, and mark risky ones with `restrict access: true`.

## Controllers

- Extend `ControllerBase` or implement `ContainerInjectionInterface`.
- Return a render array or a `Response` object. Do not print or exit.
- Keep controllers thin: validate input, call a service, return output.
- Declare cache metadata on what you return (see [caching-and-rendering](caching-and-rendering.md)).

## Forms

- Extend `FormBase` (or `ConfigFormBase` for settings, `ContentEntityForm` for entities). Implement `getFormId()`, `buildForm()`, `validateForm()`, and `submitForm()`.
- Validate in `validateForm()` with `$form_state->setErrorByName()`. Do not trust `#required` or `#options` alone.
- Read input from `$form_state->getValue()`, never from `$_POST`.
- A `ConfigFormBase` form stores values through `$this->config()->set(...)->save()` and lists its editable names in `getEditableConfigNames()`.
- AJAX callbacks return the changed render element or an `AjaxResponse`. Use `#ajax` with a stable wrapper ID.
- Multi-step and batch work use `$form_state->setRebuild()` and the Batch API, not long requests.

## Review checks

- Each route has an access requirement that matches the sensitivity of the action.
- Each form validates on the server and escapes output.
- Redirects use `$form_state->setRedirect()` with a route name.
