# Configuration, Composer and spelling digest

This is a condensed quick reference of the bundled YAML configuration, Composer package name and spelling standards, not a substitute for them. Open the linked full file when a rule has nuance, when reviewing for standards compliance, or when this digest does not cover the case. Page-specific cautions are in the last section.

## YAML Configuration files: Format and Filename

Source: [configuration-files.md](../standards/docs/yaml/configuration-files.md), sections "Format" and "Filename".

- Configuration files use YAML syntax.
- The file name is the unique configuration name plus the `.yml` extension.
- The unique configuration name cannot exceed 250 characters.

## Simple configuration

Source: [configuration-files.md](../standards/docs/yaml/configuration-files.md), section "Simple configuration".

- The unique configuration name **must** start with the extension name (machine name of the module, theme, or install profile that owns it).
- Example: module `my_module` may name its settings config `my_module.settings`.
- An extension can have several config files; the name `settings` is common practice but not required (e.g. `my_module.features`).
- The source sentence also says the name "may not be `my_module.settings`", which contradicts itself; see cautions.

## Configuration entities

Source: [configuration-files.md](../standards/docs/yaml/configuration-files.md), section "Configuration entities".

- Name prefix is `(extension).(config_prefix)`: `(extension)` is the defining module's machine name, or "core" for core entities.
- `(config_prefix)` comes from the entity annotation and defaults to the config entity's machine name (ID) if not overridden by a `config_prefix` annotation.
- Extension names cannot exceed 50 characters; config entity config prefixes cannot exceed 32 characters.
- The remainder (the suffix) is limited to 150 characters. Often it is just the item's machine name (e.g. `image.style.(machine_name_of_style)`, `views.view.(machine_name_of_view)`), so that machine name cannot exceed 150 characters.
- Bundles: `(extension).(entity_id).(bundle_config_prefix).(bundle_machine_name)`; the bundle prefix defaults to the config entity ID. Example: `node.type.book`.
- Entity and bundle IDs and config prefixes are limited to 32 characters.
- View modes: `entity.view_mode.(target_entity_type).(view_mode_machine_name)` (e.g. `entity.view_mode.node.teaser`).
- Field instances: `field.instance.(target_entity_type).(target_bundle).(field_machine_name)` (e.g. `field.instance.node.article.body`).
- For these complex names, sensible maximums are chosen per component so the suffix does not exceed 150 characters.

## Comments

Source: [configuration-files.md](../standards/docs/yaml/configuration-files.md), section "Comments".

- Comments are not typically in config files, but can be made with `#`.

## Whitespace

Source: [configuration-files.md](../standards/docs/yaml/configuration-files.md), section "Whitespace".

- Use two spaces to indent in config files (whitespace is semantic in YAML).

## Composer package name convention

Source: [package-name.md](../standards/docs/composer/package-name.md), section "Composer package name convention".

- Composer only allows `vendor/project`; no more than two levels. The conventions below follow from that.

## Drupal Projects

Source: [package-name.md](../standards/docs/composer/package-name.md), section "Drupal Projects".

- Any project hosted on drupal.org (core, modules, themes, profiles) is a Drupal Project.
- Projects **must** use `drupal/PROJECT`, where `PROJECT` is the part of the URL `https://www.drupal.org/project/PROJECT`.
- Examples: `drupal/drupal`, `drupal/ctools`, `drupal/views`, `drupal/core`, `drupal/datetime`.
- Some project URLs are not accessible or point elsewhere because they are reserved names, mostly sub-modules or sub-themes of existing projects such as core.

## Modules, Themes and Profiles

Source: [package-name.md](../standards/docs/composer/package-name.md), section "Modules, Themes and Profiles".

- Sub-modules, sub-themes and profiles **must** use `drupal/SUBPROJECT` (the machine name). This does not conflict with project names because projects, modules, themes and profiles share one namespace.
- Merged or split projects can be handled with Composer's `replace` property and/or different composer repositories.
- If naming conflicts cannot be resolved, Drupal Projects **shall** take precedence over (sub-)modules, themes and profiles.
- Drupal projects that declare their own composer.json **should** add their submodules and subthemes to the `replace` section, to avoid dependency issues.
- Example: module `devel_generate` from Devel is `drupal/devel_generate`; Drupal 8 core's Views is `drupal/views`, resolved as a replacement by `drupal/core`.

## Components

Source: [package-name.md](../standards/docs/composer/package-name.md), section "Components".

- Components (e.g. PHP libraries) in Drupal projects are not bound to a namespace and may conflict with projects or modules.
- If using the `drupal/` vendor, package names **must** be prefixed with the parent's name and a dash: `drupal/PARENT-COMPONENT`.
- The dash is not used in the existing drupal namespace, so it "shouldn't" conflict.
- Examples: `drupal/core-datetime`, `drupal/core-diff`, `drupal/panels-renderer`, `drupal/ds-builder`.

## Spelling

Source: [spelling.md](../standards/docs/spelling/spelling.md), section "Spelling".

- Drupal Core uses US English spelling for all source code, including comments and names.
- Core code is automatically checked with CSpell.

## Spelling of CSpell

Source: [spelling.md](../standards/docs/spelling/spelling.md), section "Spelling of CSpell".

- In in-line documentation settings, use all lower case for `cspell` (e.g. `// cspell:ignore`).

## Ignore word(s) in a file

Source: [spelling.md](../standards/docs/spelling/spelling.md), section "Ignore word(s) in a file".

- Use the `cspell:ignore` directive: `// cspell:ignore first-word second-word`
- List the words alphabetically with a single space between them; use multiple lines to meet the per-line character limit.

## Disable CSpell by line

Source: [spelling.md](../standards/docs/spelling/spelling.md), section "Disable CSpell by line".

- If text is not English or is a nonsense string (e.g. a random string in a test), disable CSpell for that line with `// cspell:disable-next-line` placed before it.

## Disable CSpell for multiple lines

Source: [spelling.md](../standards/docs/spelling/spelling.md), section "Disable CSpell for multiple lines".

- Put `// cspell:disable` before the lines and `// cspell:enable` after.
- The page points to the cspell development tool page for more details.

## Project dictionary

- `references/standards/.cspell-project-words.txt` is the standards project's own dictionary, not a Drupal-wide word list. Reuse only words relevant to the target project, not every word automatically (see [compatibility.md](../compatibility.md)).

## Legacy and version cautions

- YAML: apply the naming and length rules to configuration object names, not to all Drupal `.yml` files.
- YAML: the simple-config paragraph repeats `my_module.settings` as both allowed and forbidden. Follow the owning-extension prefix rule and flag the typo if it affects the task.
- YAML: inspect installed config-entity metadata rather than assuming the annotation-based `config_prefix` wording is required.
- Composer: verify real package ownership and repository metadata before assigning a `drupal/` name or declaring replacements; do not imply a private library is a drupal.org project.
- Composer: examples reference Drupal 7/8 era projects and version-specific cases; preserve the project, subproject, component, precedence and `replace` conventions.
- Spelling: use US English and narrow CSpell directives; the rules come from Drupal Core's own checking setup.
