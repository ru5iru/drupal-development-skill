# Caching and rendering

Drupal caches rendered output aggressively. Correct cache metadata is part of correct output, not an optimization.

## Cache metadata

Every render array and response that depends on something must say so with three kinds of metadata:

| Metadata | Meaning | Example |
| --- | --- | --- |
| Tags | Invalidate when data changes | `node:5`, `config:my_module.settings`, `user:12` |
| Contexts | Vary by request condition | `user.permissions`, `languages:language_interface`, `url.query_args:page` |
| Max-age | Expire after a time | `0` means do not cache; `Cache::PERMANENT` is the default |

```php
$build = [
  '#markup' => $text,
  '#cache' => [
    'tags' => $node->getCacheTags(),
    'contexts' => ['user.permissions'],
    'max-age' => Cache::PERMANENT,
  ],
];
```

- Add tags from every entity and config object whose data you display: `$entity->getCacheTags()`, `$config->getCacheTags()`. Use `CacheableMetadata::createFromObject()` and `applyTo($build)` to merge metadata.
- Choose the narrowest context that is correct. A page that varies by user, such as one showing the account name, needs `user`. One that varies only by permission needs `user.permissions`.
- Do not set `max-age` to `0` to avoid thinking about cache metadata. It disables the page cache for the whole response. Use it only for output that genuinely cannot be cached, and consider lazy builders (`#lazy_builder`) so only the dynamic part stays uncached.
- When your code changes data that cached output depends on, invalidate tags with the `cache_tags.invalidator` service.
- Do not read `\Drupal::currentUser()` or the request while building a cacheable render array without adding the matching context.
- Custom cache bins and keys: use `CacheBackendInterface::get()` and `set()` with tags and an expiry, and prefix IDs with the module name.

## Render arrays

- Return structured render arrays (`#theme`, `#type`, `#markup`, `#plain_text`) instead of strings of HTML. Use `#plain_text` for user text and `#markup` only for markup you control. See [security](security.md).
- Use `#theme` with a Twig template and pass variables through `hook_theme()`. Define the variables the template uses.
- Use `#attached` for libraries and settings, not inline `<script>` or `<style>`.
- Use `#pre_render` and `#post_render` sparingly, and use `TrustedCallbackInterface` for callbacks.

## Libraries and front end

- Declare assets in `my_module.libraries.yml` and attach them: `$build['#attached']['library'][] = 'my_module/my_library';`.
- JavaScript uses behaviors (`Drupal.behaviors`) with `once()`, and `drupalSettings` for data from PHP. Follow the [JavaScript digest](../digests/javascript.md).
- Theme templates follow the [Twig digest](../digests/twig.md). Preprocess functions prepare data. Templates only display it.

## Review checks

- Each render array and response lists the tags and contexts of the data it shows.
- Any `max-age: 0` has a stated reason.
- No raw HTML is built by string concatenation.
