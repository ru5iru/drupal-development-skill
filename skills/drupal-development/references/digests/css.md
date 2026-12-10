# CSS digest

This is a condensed quick reference of the bundled Drupal CSS standards, not a substitute for them. Open the linked full file when a rule has nuance, when reviewing for standards compliance, or when this digest does not cover the case. Keywords follow the source's strength; lowercase "should" is the source's own wording.

## CSS coding standards (coding.md)
Source: [coding.md](../standards/docs/css/coding.md), whole page.
- Overview only: the standards cover formatting, architecture, and file grouping; the stated principle is to write code for maximum clarity.

## Whitespace
Source: [format.md](../standards/docs/css/format.md), section "Whitespace".
- Indent 2 spaces; declarations one level inside the selector; rulesets inside a media query one level inside it; comments keep the indentation of what they describe.
- Separate rulesets by a blank line (with PostCSS). Put a blank line before a Doxygen-style or single-line comment that describes a ruleset.
- Rulesets with no blank line between them must be logically related; otherwise add a blank line and a comment for the second.
- Line endings: there MUST NOT be trailing whitespace; files should end with a single blank line; use Unix `LF` endings. Drupal 8+ ships an EditorConfig file.

## Comments
Source: [format.md](../standards/docs/css/format.md), section "Comments".
- Each file should start with a comment describing it, followed by a blank line; keep lines to 80 columns when possible (follows the PHP file-comment standard).
- A short ruleset description may be one line. A ruleset comment needing 2 or more lines (wrapped at 80) must use the Doxygen docblock style.
- Multi-line comments inside a ruleset use `/* ... */` with text left-aligned. A comment that fits in 80 columns may use a simple CSS comment.

## Properties where browsers do not have or support CSS logical properties
Source: [format.md](../standards/docs/css/format.md), section "Properties where browsers do not have or support CSS logical properties".
- For direction-specific properties with no logical equivalent (e.g. `transform`), add `/* LTR */` on the same line after a single space, then add a second ruleset (or nested ruleset) with the inverse values, e.g. `[dir="rtl"] .my-component`.

## Rulesets
Source: [format.md](../standards/docs/css/format.md), section "Rulesets".
- One selector per line in comma-separated groups; one declaration per line.
- When possible, consider functional pseudo-classes (`:is()`, `:not()`, `:where()`) to combine selectors.

## Properties
Source: [format.md](../standards/docs/css/format.md), section "Properties".
- Format: `property: value;` with one space after the colon and a semicolon on every declaration.
- Use double quotes for values that need quotes and for attribute selectors (`input[type="checkbox"]`).
- Default to `rem` units unless it causes an undesired effect (automatic with the PostCSS PxToRem plugin).
- Omit units on zero values where allowed (`margin: 0;`).
- A space after each comma in values; no spaces inside function parentheses; lower-case function names (`rgba(0, 0, 0, 0.8)`).

## Declaration order
Source: [format.md](../standards/docs/css/format.md), section "Declaration order".
- Clarity is the guiding principle. Order: (1) positioning (`position`, `float`, `clear`, `inset`, `top/right/bottom/left`, `direction`, `z-index`, logical equivalents); (2) box model (display, sizing, margins, paddings, borders, `box-sizing`, with logical equivalents); (3) everything else.
- Within groups, alphabetical or grouped by relatedness is acceptable (the standard is deliberately vague).
- Vendor-prefixed properties, when not added by autoprefixer, go directly before the unprefixed version; document any deviation.
- Comments on a ruleset matter more than property order.

## Goals
Source: [architecture.md](../standards/docs/css/architecture.md), section "Goals".
- CSS should be predictable, reusable, maintainable, and scalable.

## The Component
Source: [architecture.md](../standards/docs/css/architecture.md), section "The Component".
- Components are discrete, purpose-built UI elements (HTML, CSS, often JS); they may be composed of other components.

## Common CSS Pitfalls
Source: [architecture.md](../standards/docs/css/architecture.md), section "Common CSS Pitfalls".
- Pitfalls to avoid: modifying a component by context (`.sidebar .component`); relying on HTML structure (complex selectors, qualified selectors like `a.button`); overly generic class names (`.widget .title`); rules doing too much; needing to undo styles (`.component-no-padding`).

## Best Practices
Source: [architecture.md](../standards/docs/css/architecture.md), section "Best Practices" (subsections 1 to 6 and "Closing Note: Specificity, ids and `!important`").
- 1. Avoid reliance on HTML structure: use classes for appearance; never use id selectors in CSS; keep selectors short (ideally one class or element).
- Multi-part selectors are sometimes pragmatic, with care: avoid non-semantic elements (`div`, `span`); avoid the descendant selector where possible (prefer `.my-list > li`); avoid more than 2 combinators; if in doubt add a class.
- 2. (Heading text is garbled in the source: " using their own classes".) Name component elements `.component__element` (component name, two underscores). Do not mirror DOM depth (`.menu__link`, not `.menu__item__link`).
- 3. Modifiers use a suffix with two dashes (`.button--primary`); a modifier contains only the extra styles, so base and modifier classes **must** both appear in the markup.
- 4. Separate concerns: components are not responsible for their own position or layout; never apply widths or heights except to elements that natively have them (e.g. images); separate structural from stylistic rules inside components.
- JavaScript hooks use dedicated classes prefixed `js-`, which must never be used for styling. Avoid inline styles via JavaScript; for state changes apply a class (e.g. `is-active`); use inline styles only when the value must be computed at runtime.
- SMACSS categories for Drupal 8/9: Base (HTML element styling only, never class selectors; simplest appearance); Layout (arrangement, grids); Component (bulk of CSS); State (`is-` classes, pseudo-classes, state attributes, media queries); Theme (purely visual, swappable).
- 5. Name components by design semantics, not content semantics (`.notification--info`, not `.blue-box`); presentational utility names (e.g. `.text-center`) are allowed. Core default markup should be exceedingly cautious about classes; module developers should reuse an existing design-derived class and let themers replace or augment module-provided classes.
- 6. Class names use full words (`button`, not `btn`) and dashes between words (`button-group`). Patterns: `.component-name`, `--variant`, `__sub-object`, `__sub-object--variant` (should be uncommon); layout `.layout-*`, `.grid-*`; state `.is-state`; JS hooks `.js-*` (never in stylesheets).
- Avoid the id selector in CSS (specificity); ids are fine as JS hooks, anchors, and label/ARIA associations.
- `!important` should be used sparingly, generally restricted to themes, and suits states that must always win (error, disabled). Never use it to fix specificity in general CSS. Core and contrib modules should avoid it.

## Case Study
Source: [architecture.md](../standards/docs/css/architecture.md), section "Case Study".
- Worked progress-bar example. Variant sub-objects are styled with a descendant selector (`.progress--small .progress__bar`) rather than names like `.progress--small__bar`; this is the recommended exception.

## File Structure
Source: [file-organization.md](../standards/docs/css/file-organization.md), section "File Structure".
- Group rulesets into files by concern so they aggregate efficiently and are easy to override.
- Module CSS goes in a `css/` subdirectory: `module_name.module.css` (minimal functional styles), `.theme.css` (aesthetic styles), `.admin.css`, `.admin.theme.css`. Modules should never have base styles.
- A CSS file attached to a template is named after it (`system-plugin-ui-form.css` for `system-plugin-ui-form.html.twig`).
- Themes: always separate Base, Layout, and Component styles into their own files; complex themes should consider one file per component or family; state rules (including media queries) go with the component; theme rules may have their own files (starter themes encouraged) or go with their component.
- Module styles always load before theme styles; SMACSS groups cannot be interlaced between modules and themes.

## Aggregating CSS
Source: [file-organization.md](../standards/docs/css/file-organization.md), section "Aggregating CSS" (and "SMACSS and Sass/Compass").
- Describes a two-aggregate strategy (every-page and conditionally-loaded) and weight constants; there should never be conditionally-loaded base styles. Open the source for details.

## What to look for when reviewing CSS
Source: [review.md](../standards/docs/css/review.md), headings "Architecture guidelines" and "Formatting guidelines".
- Architecture checks: is all code still in use; is anything redundant (including overrides of identical browser defaults); are components named for design semantics; should it be abstracted into a reusable class; are selectors short and simple; is the code in the right file (one component and its sub-components per file).
- Formatting checks: file comment at top; comment format; whitespace and indentation; ruleset, property, and media query format; existing RTL styles formatted correctly.

## CSScomb (csscomb.md)
Source: [csscomb.md](../standards/docs/css/csscomb.md), only the first ~60 lines were read for this digest.
- A formatter and property-sorting configuration reference (CSScomb settings, `.csscomb.json`). Open it only when working with CSScomb; inspect its `exclude` list first, which covers broad Drupal paths.

## Legacy and version cautions
- architecture.md is scoped to Drupal 8/9 and says it may need updating; file-organization.md states its aggregation strategy has not been implemented, so do not promise aggregate counts, ordering, or constants (`drupal_add_css()` and `CSS_*` are Drupal 7 era).
- Base is defined differently: architecture.md says element-only; file-organization.md also lists typography, custom properties, resets, and utility classes. Follow project/core configuration and disclose a material conflict.
- format.md: nesting, logical properties, rem conversion, and autoprefixing examples do not prove the target project's PostCSS pipeline provides them; use the installed pipeline and verify RTL when changing directional styles.
- The declaration-order text cites "no consensus (as of 2013)".
- CSScomb: do not copy global install, old Gulp versions, or recursive rewrite commands; formatting is not architecture validation.
