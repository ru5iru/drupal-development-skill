# Twig digest

This is a condensed quick reference of the bundled Drupal Twig standards, not a substitute for them. Open the linked full file when a rule has nuance, when reviewing for standards compliance, or when this digest does not cover the case. The page itself says most general Twig coding standards live on the Twig website (external, not bundled).

## The DocBlock
Source: [coding.md](../standards/docs/twig/coding.md), section "The DocBlock" (subsections on variables).
- A template docblock is identical to a PHPTemplate docblock (see [theme template files](../standards/docs/php/documentation.md#theme-template-files)), wrapped in Twig comment markers `{#` and `#}`.
- Include `@ingroup themeable` only if the template provides the default themeable output; do not include it in theme overrides.
- Reference variables by bare name: no `{{ }}` and no `$`. There should be no separate "Other variables" section.
- Variable definitions should not state types (array, object, string); everything printed ends up as a string.
- Variables referenced inline in paragraphs are wrapped in single quotes (`'node.body'`).
- Theme template files (php/documentation.md, "Theme template files"): document the variables set up in the preprocess function; note any variable containing unsanitized data; always include an `@see` reference to the preprocess function.

## Expressions
Source: [coding.md](../standards/docs/twig/coding.md), section "Expressions" (subsections "checking if variables are available for printing", "looping", "setting variables").
- To print a container only when a value exists, use `{% if foo %} ... {% endif %}`; there is no need for `is defined`. The page notes emptiness checks can be problematic (see the linked core issue 953034).
- Loops: `{% for item in navigation %}`; with keys, `{% for key, value in items %}`.
- Set variables with `{% set list = ['Alice', 'Bob'] %}`.

## HTML attributes
Source: [coding.md](../standards/docs/twig/coding.md), section "HTML attributes".
- Attributes are drillable: print all with `{{ attributes }}` or individually (`attributes.id`, `attributes.class`).
- If printing individual attributes, you should still include the complete `{{ attributes }}` at the end so module-added attributes still print.
- In Drupal core, only `class` is printed specially (`<div class="{{ attributes.class }}"{{ attributes }}>`); all others go through `{{ attributes }}`.
- Advanced theme developers may add classes in preprocess and print `<div{{ attributes }}>` to avoid an empty `class=""`.

## Whitespace Control
Source: [coding.md](../standards/docs/twig/coding.md), section "Whitespace Control" (marked "Outdated" in the source).
- The section is flagged outdated and needs updating; verify the installed Twig version before using any of it.
- As written: whitespace control is used sparingly in core; if whitespace can be removed legibly, do so (e.g. `<div{{ attributes }}>`); never remove spaces or add controllers around classes (`class="no {{ attributes.class }} no"`); otherwise consider `spaceless` (via `{% apply spaceless %}`) around Twig commands or comments. The `-` modifier is rarely needed.
- Newline at end of file: Git requires a trailing newline in Twig files, which can break tests or alter output. Recommended: change the test, or add a Twig tag at the end; outside core and contrib you can remove the newline.

## Filters
Source: [coding.md](../standards/docs/twig/coding.md), section "Filters".
- Common Drupal functions such as `t` are available as filters: `{{ 'Original'|t }}`.
- Do not put spaces on either side of the pipe.

## Comments
Source: [coding.md](../standards/docs/twig/coding.md), section "Comments".
- All comments use `{# ... #}`. A one-line comment keeps the markers on the same line.
- A multi-line comment puts the markers on separate lines; wrap lines to fewer than 80 characters.

## Legacy and version cautions
- The Whitespace Control section says "Outdated"; verify installed Twig syntax before using `spaceless`, `apply`, or filter/function examples (the linked docs are Twig 1.x). Do not strip the final newline automatically.
- Attribute output: preserve attributes and escaping; do not copy a pattern that duplicates or loses attributes. The `id="{{ attributes.id }}" class="{{ attributes.class }}"{{ attributes }}` example prints attributes twice, which the source does not address.
- The page says "HTML attributes in Drupal 8"; docblock conversion advice refers to Drupal 7 docs ("Start from what we had in Drupal 7").
- Linked Twig standards and the preprocess documentation page are external and not bundled.
