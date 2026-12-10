# PHP documentation digest

This is a condensed quick reference of the bundled Drupal PHP API documentation standard, not a substitute for it. Open the linked full file when a rule has nuance, when reviewing for standards compliance, or when this digest does not cover the case.

## General considerations for API module parsing
Source: [documentation.md](../standards/docs/php/documentation.md), section "General considerations for API module parsing".
- Only docblocks starting with `/**` are parsed; `//` and `/*` comments are not docblocks.
- A docblock normally has `*` at the start of each line. A blank line makes a paragraph break; the first paragraph is the summary.
- A docblock must appear directly before the documented item, with no blank line between (free-standing only for files and topics).
- Blank lines are not supported inside a single tag's documentation.
- PHP files with syntax errors can cause parsing problems.

## General documentation
Source: [documentation.md](../standards/docs/php/documentation.md), section "General documentation".
- Comments form proper sentences, single space between sentences, a space after `*` or `//`. Use US English.
- Document the current code, not differences from past code or future plans (except `@todo` and `@deprecated`).
- Refer to modules as "the Foo Bar module" (the name is a proper noun, without the word "module").
- All caps only when referencing constants such as TRUE.
- Comment lines (including docblocks) must wrap as close to 80 characters as possible without going over, with a few exceptions noted in the tag reference.
- Lines after tags such as `@param` and `@return` are indented two spaces.
- Every function, constant, class, interface, class member (function, property, constant), and file must be documented, even private members.
- Summaries (first line) must be under 80 characters, start with a capital letter, and end with a period.
- Hook implementations use a short summary like "Implements hook_menu()." and omit parameter and return documentation.

## Classes and namespaces
Source: [documentation.md](../standards/docs/php/documentation.md), section "Classes and namespaces".
- All classes and all their methods (including private, excluding constructors) must be documented.
- If an override's documentation is identical to the parent's, use a docblock containing only `{@inheritdoc}`.
- Start class, interface, and method summaries with a third person verb ("Provides...", "Represents...").
- Document exceptions with `@throws`.
- Fully qualify class names in documentation (leading backslash); immediately after an `@tag`, class and interface names must always include the fully-qualified namespace.

## Data types in documentation
Source: [documentation.md](../standards/docs/php/documentation.md), section "Data types in documentation".
- `@var`, `@param`, and `@return` types follow PHPDoc type syntax as documented by PHPStan.
- Prefer interface names, or the most general class, over a specific class. Prefix classes and interfaces with a leading backslash (also for the global namespace).
- Description may be omitted for `@return $this` or `@return static`.
- Spelling: `array`, `bool` (use `true` or `false` if only one value is possible), `int`, `null`, `object` (not "Array", "boolean", "integer", "NULL", "stdClass", "TRUE", "FALSE").

## Functions
Source: [documentation.md](../standards/docs/php/documentation.md), section "Functions".
- Each parameter must have `@param`. It needs a description unless ALL hold: type-hinted; a single class, interface, or scalar that does not allow null (class param name derived from the type name, scalar name self-documenting); a description adds nothing useful; the `@param` type is identical to the signature type.
- A function with a return value must have `@return`. With no return value there must not be a `@return` tag.
- `@return` needs a description unless ALL hold: return is type-hinted; a single class or interface that does not allow null; a description adds nothing useful.
- For most functions, the summary starts with a third person singular present tense verb ("Calculates the maximum weight for a list.").
- A function easily described in one line may have only the summary (parameters and return omitted).

### Hook definition, Hook implementation
- Hook definition: summary starts with an imperative verb saying why a module would implement it ("Respond to node deletion."). Defined in a `.api.php` file as a fake function named `hook_...` whose body is a sample implementation. Document parameters and return values the implementer must use.
- Hook implementation: `Implements hook_help().`; optional extra paragraph for specifics; do not document parameters or return. With a variable hook name: `Implements hook_form_FORM_ID_alter() for node_type_form().`

### Update functions (implementations of hook_update_N())
- The first line is shown to users in update.php, so it must start with an imperative verb ("Add several fields to the {node_revision} table.").

### Callbacks for built-in PHP functions, Callback definitions and implementations
- PHP-function callbacks: standard summary, then a paragraph "Callback for uasort() within system_themes_page()." naming the function(s) it is passed to.
- Callback definitions live in `*.api.php`: dummy function named `callback_...` with a sample body, an imperative summary, a following line "Callback for ___:", and `@ingroup callbacks`. The using hook or function refers to the definition by name.
- A real callback implementation uses the summary "Implements callback_NAME()."

### Form-generating functions, hook_menu page router callback functions
- Form constructor, validation handler, and submit handler are documented as a set: "Form constructor for ...", "Form validation handler for ...()", "Form submission handler for ...()", with `@see` between them; constructor gets `@ingroup forms`. Omit `@param`/`@return` for standard `$form` and `$form_state`; document form-specific parameters.
- Router (page) callbacks: first line states the type, "Page callback: Displays a list of content."; include an `@see` to each hook implementation that registers it (this standard dates from Drupal 8 hook_menu() era but still applies to router callbacks). Form constructors used as page callbacks: "Page callback: Constructs a form for ...".

### Render API callback functions, Themeable functions, Template preprocess functions
- Render API callbacks: summary "Render API callback: <what it does>."; no parameter or return docs; a paragraph saying where it is assigned and for which callback.
- Themeable functions: first line "Returns HTML for a ..."; document all `$variables` components; include `@ingroup themeable`.
- Preprocess functions: first line "Prepares variables for [description] templates."; second paragraph "Default template: foo-bar.html.twig."; document all `$variables` components.

## In-line code comments
Source: [documentation.md](../standards/docs/php/documentation.md), section "In-line code comments".
- In-line comments are strongly encouraged, placed on a separate line immediately before the code they describe (same-line is allowed for a list where each line needs its own comment).
- `//` and `/* */` are both fine, but `/* */` is discouraged inside functions (repeat `//` instead). Perl/shell `#` comments are discouraged.
- Inline `@todo` follows the `@todo` docblock rules.
- `/** @var \Drupal\node\NodeInterface $node */` may type-hint a variable; use the double-asterisk delimiter, the fully qualified class or interface, and the variable name at the end.

## Lists in documentation
Source: [documentation.md](../standards/docs/php/documentation.md), section "Lists in documentation".
- List items start with a hyphen; items at the same level share the same indent; no blank lines between items in one list.
- The line before a list or a new nesting level must end with a colon. Each nesting level indents two spaces (hyphen aligned with the parent's text).
- Keyed lists use `key: description`. Array keys are not quoted; keys describing literal strings (such as parameter values) are quoted.
- Mark optional items `(optional)` and defaults `(default)`; with keys, place these just after the colon.

## Theme template files
Source: [documentation.md](../standards/docs/php/documentation.md), section "Theme template files".
- `*.tpl.php` files start with an `@file` block, available variables (all those set in the preprocess function), a note on any unsanitized data, and an `@see` to the preprocess function.
- `@ingroup themeable` goes only in the base template from the defining module, not in theme overrides. Twig has a separate page.

## Order of documentation sections
Source: [documentation.md](../standards/docs/php/documentation.md), section "Order of documentation sections".
- Order: summary, explanation paragraphs, `@var`, `@param`, `@return`, `@throws`, `@ingroup`, `@deprecated`, `@see`, `@todo`, `@Plugin`. Omit inapplicable sections; separate different-type sections by a blank line.

## PHPUnit tests
Source: [documentation.md](../standards/docs/php/documentation.md), section "PHPUnit tests".
- Follow the class standards with specifics (`@group`, `@covers`, `@coversDefaultClass`); see the full file's linked PHPUnit page.

## Tag reference
Source: [documentation.md](../standards/docs/php/documentation.md), section "Tag reference".
- `@code` / `@endcode`: each on its own line; no blank line between the explanatory text and the sample.
- `@defgroup`: its own docblock, defined once (use `@addtogroup` or `@ingroup` elsewhere). Everything inside `@{ ... @}` joins the group, including class members, so use `@ingroup` for a class. Use groups sparingly.
- `@deprecated`: `@deprecated in %deprecation-version% and is removed from %removal-version%. %extra-info%.` followed by `@see %cr-link%`. Versions look like `project:major.minor.patch` (or `project:8.x-minor.patch` for legacy contrib).
- `@Event`: describes when and why the event fires and the object subscribers receive; use `@see` for the triggering class and method and an example subscriber.
- `@file`: first paragraph is a one-line summary of up to 80 characters ending in a period (third person singular verb if it starts with one); followed by a blank line; no `@defgroup` or `@mainpage`. The block MUST be present in PHP files, except PSR-4 files (which SHOULD NOT have one) and the core `Drupal.php` file.
- `{@inheritdoc}`: must be the only line in the docblock; usable for methods and properties.
- `@link`: `@link target text @endlink` entirely on one line, surrounded by whitespace; may exceed 80 characters, and goes on its own line if combining it with text would exceed 80.
- `@param`: `@param type $name`, description on the next line indented two spaces; types required as of Drupal 8.x; mark `(optional)`; give the default only if not obvious from the signature.
- `@return`: same format and indent; types required; functions without a return value must not have it.
- `@Annotation`/`@Plugin`: put at the very end of the class docblock; prefer a specific type (such as `@EntityType`) over `@Plugin`; one key per line; do not wrap lines (annotations are functional code); comma after the last element, including nested annotations.
- `@see`: one reference per line, nothing else on the line; use a normal paragraph for explanation.
- `@throws`: exception class on the same line; explanation on following lines only if it adds information, in complete standalone sentences (do not assume "Throws" starts the sentence).
- `@todo`: usually create a drupal.org issue and reference it.
- `@var`: class properties get a docblock with a summary and `@var` with the fully qualified type. Typed properties may omit `@var`; the comment may be omitted if the variable name matches the type, or the type with "Interface" appended. Typed properties are recommended.
- `@section`/`@subsection`: own line; tag, one space, identifier (letters, numbers, underscores, hyphens), one space, title. `@ref` links to them with one space (not a newline) before the identifier. `@mainpage` must be in its own docblock.

## Examples page (documentation-examples.md)
Source: [documentation-examples.md](../standards/docs/php/documentation-examples.md), whole page.
- It collects sample docblocks for files (`.module`, `.install`, `.inc`, `.tpl.php` base and override, single class), functions (generic, callback, hook definition and implementation, update, page callback, themeable), classes (namespaced class, interface, overriding and interface-implementing methods), constants, `@code`, `@link`, `@see`, and `@ingroup`.
- Use it as sample shapes only; documentation.md governs wherever they differ.

## Legacy and version cautions
Source: [compatibility.md](../compatibility.md), section "Apply these source-specific cautions".
- documentation-examples.md contains "NEEDS STANDARDS UPDATE", "needs an example", old APIs, untyped `@param`/`@return`, and a sample using `@end` where the tag reference requires `@endcode`; apply documentation.md instead, and do not copy those samples.
- Do not add `@return void` when a function returns nothing; do not add `@file` to PSR-4 class files.
- Several documentation.md samples are Drupal 7 era (`theme_foo()`, `hook_menu()`, `$form_state` signatures, `hook_update_7002`); use the project's supported APIs.
- The Callback definitions "Example 2" is marked "D7 only".
