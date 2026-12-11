# Security

These are implementation checks. They are not part of the bundled standards, and a clean review here does not replace a security review.

## Output

- Treat all user-controlled data as untrusted: request input, entity field values, configuration set by non-admins, and external API responses.
- In Twig, variables are auto-escaped. Do not apply `|raw` to untrusted data. A render array's `#markup` is filtered, and `#plain_text` is escaped.
- Use `Xss::filter()` or `Xss::filterAdmin()` only when markup must be allowed, and prefer text formats and `check_markup()` for rich text.
- Build links and URLs with `Url`, `Link`, and route names, not string concatenation.
- Use placeholders in translated strings: `@name` (escaped), `%name` (escaped and emphasized), and `:url` (a sanitized URL). Never place a variable inside the translatable string by concatenation.
- Do not put user-controlled data into `drupalSettings` keys or inline scripts.

## Database

- Pass values as placeholders: `->condition('uid', $uid)` and `->where('x = :x', [':x' => $x])`.
- Never concatenate user input into SQL. For dynamic fields, tables, or `LIKE` patterns, escape with `$query->escapeField()`, `escapeLike()`, or a fixed allowlist.
- Dynamic ordering and column names come from an allowlist.

## Access

- Every route has an access requirement (see [routing-controllers-forms](routing-controllers-forms.md)).
- Entity operations check access: `$entity->access('update')`, and entity queries use `accessCheck(TRUE)` for user-facing results.
- Check permission, not role name. Roles are site-specific.
- Do not use `\Drupal::currentUser()->id() == 1` or hard-coded user IDs for privilege.
- Admin-only code still validates its input.

## Requests and state changes

- Forms get CSRF protection from the Form API. Routes that change state through GET need `_csrf_token`. Prefer POST.
- Validate and sanitize file uploads: set allowed extensions and a size limit, store outside the web root or in the private file system when access matters, and never trust the client file name.
- Do not use `eval()`, `unserialize()` on untrusted data, `exec()` with user input, or `file_get_contents()` on user-supplied URLs. Use the HTTP client service with an allowlisted host for server-side requests.
- Do not log secrets, passwords, or tokens. Log with `$this->logger` and PSR-3 placeholders.

## Secrets and config

- Keep credentials in `settings.php`, environment variables, or a secrets store, never in exported configuration or the repository.
- Do not echo stack traces or SQL errors to users. Leave error display off in production.

## Sonar hotspots

When a Sonar security hotspot (for example a hard-coded credential, an unsafe regular expression, or a weak hash) appears, assess the described risk and report it using the [report template](../report-template.md). An empty `impacts` list does not mean the code is safe.
