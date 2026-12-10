# PHP digest

This is a condensed quick reference of the bundled Drupal PHP coding standards, not a substitute for them. Open the linked full file when a rule has nuance, when reviewing for standards compliance, or when this digest does not cover the case.

## Arrays, Casting, Chaining, Class Constructor Calls
Source: [coding.md](../standards/docs/php/coding.md), sections "Arrays", "Casting", "Chaining", "Class Constructor Calls".
- Arrays use short syntax, a space after each comma, and spaces around `=>`.
- If the declaring line is longer than 80 characters, each element should go on its own line, indented one level. Multi-line arrays MUST have a comma after the last element.
- Cast has a space after it: `(int) $myNumber`.
- A method should return `$this` whenever there is no other logical return value (for example setters), rather than TRUE/FALSE or NULL. Multi-line fluent calls indent each call 2 spaces.
- Always include parentheses on constructor calls, even with no arguments (`new MyClassName()`, `new $bar()`).

## Comments, Example URLs, Function Calls
Source: [coding.md](../standards/docs/php/coding.md), sections "Comments", "Example URLs", "Function Calls".
- Comment standards are in the documentation standard; see [php-documentation.md](php-documentation.md).
- Use "example.com" for all example URLs (RFC 2606).
- Function calls: no space between name, `(`, and first argument; a space after each comma; no space before `)` or the semicolon.

## Control Structures
Source: [coding.md](../standards/docs/php/coding.md), section "Control Structures".
- Use `elseif`, never `else if`. `else`/`elseif` start on a new line after the closing curly.
- One space between the control keyword and `(`.
- Always use curly braces, even where optional. Opening curly on the same line after one space; closing curly on its own line at the statement's indent.
- `switch`: `case` indented once, blank line between cases, `default` last. `do { } while ($condition);` closes on one line.
- Templates may use the alternate `:` syntax: no space between `)` and `:`, and indent the HTML/PHP inside.

## Declaring Classes, Instantiation, Use of interfaces
Source: [coding.md](../standards/docs/php/coding.md), sections "Declaring Classes", "Instantiation", "Use of interfaces".
- Best practice is one class, interface, or trait per file, named for it (`FooInterface.php`). Classes autoload via PSR-4: `core/lib/` in core, `modulename/src` in modules.
- A class may be defined in a `.module` file only if it has no superclass that might be unavailable when the file loads; best practice is to move it to a PSR-4 directory.
- Creating classes directly is discouraged; use a factory function (adds indirection, and its return value can be chained, unlike a constructor).
- A separate interface is strongly encouraged and must be fully documented. If a class could possibly be swapped for another implementation, split off a formal interface; a class meant to be extended must always provide an interface.

## Function Declarations, Including Code
Source: [coding.md](../standards/docs/php/coding.md), sections "Function Declarations", "Including Code".
- Argument lists may be split across lines, each subsequent line indented once. When split: first argument on the next line, one argument per line, trailing comma on the last, and `) {` together on their own line.
- Anonymous functions have a space after `function`: `function ($item) use ($id) {`.
- Use `require_once` for unconditional inclusion of a class file and `include_once` for conditional inclusion (for example factory methods). They are statements; no parentheses around the path.

## Indenting and Whitespace
Source: [coding.md](../standards/docs/php/coding.md), section "Indenting and Whitespace".
- Indent 2 spaces, no tabs. No trailing whitespace. `\n` line endings. Text files end in a single newline.
- Blocks at the top of a PHP file (`@file` block, namespace, `use` statements, code) are separated by a blank line.
- Leave an empty line after the class/interface opening line, between a property and the next method, and before the class's closing brace.

## Line length and wrapping
Source: [coding.md](../standards/docs/php/coding.md), section "Line length and wrapping".
- Code lines should generally be at most 80 characters; longer function names, function/class definitions, and variable declarations may exceed it.
- Control structure conditions may exceed 80 characters if simple to read; non-obvious low-complexity conditions are acceptable but should always be documented (explain WHY).
- Conditions should not be wrapped across lines. Instead of dense conditions, prepare them in separate documented variables (recommended practice).
- Comment wrapping is stricter; see the documentation digest.

## Naming Conventions
Source: [coding.md](../standards/docs/php/coding.md), section "Naming Conventions".
- Functions: lowercase with underscores, prefixed with the module/grouping name. Persistent variables (`variable_get()`/`variable_set()`) likewise.
- Variables: lowercase; `$lowerCamelCase` or `$snake_case`, but be consistent and do not mix them within a file.
- Constants: all uppercase with underscores (including `TRUE`, `FALSE`, `NULL`); module constants are prefixed with the uppercase module name. In Drupal 8 and later use `const`, not `define()`; use `define()` for conditional or non-literal values.
- Globals: a single underscore, the module/theme name, another underscore, then the name.
- Classes and interfaces: UpperCamel. Methods and properties: lowerCamel (configuration entity properties are exempt and may use underscores).
- Acronyms are CamelCase too: `SampleXmlClass`, not `SampleXMLClass`.
- Classes should not use underscores unless absolutely necessary to derive inherited class names dynamically. Names should not include "Drupal"; class names should not contain "Class".
- Interfaces always end in `Interface`, traits in `Trait`, tests in `Test`; other things must never use those suffixes.
- Protected or private properties and methods should not use an underscore prefix.
- Names should stand alone, read well, and be as short as possible without ambiguity (add the last namespace component if needed). Exceptions: Drupal 8 engine-specific database classes omit the engine name; test classes need only be unambiguous within their module.
- Enum cases must use UpperCamelCase; otherwise enums follow the class conventions.
- Documentation files use `.txt` or `.md` (lowercase extension) with an uppercase base name (`README.md`).

## Operators
Source: [coding.md](../standards/docs/php/coding.md), section "Operators".
- Binary operators have a space on each side; unary operators (`++`) have none.
- Weak-typed inequality MUST use `!=`; `<>` MUST NOT be used.
- The short ternary `?:` must be used where the first operand matches the condition.
- `??` should be used instead of a ternary with an `isset()` condition.

## Parameter and return type hinting
Source: [coding.md](../standards/docs/php/coding.md), section "Parameter and return type hinting".
- Beginning with Drupal 9, parameter and return type hints should be used wherever possible. They should be included for all new functions and methods, including new child implementations of existing classes' and interfaces' methods.
- Adding hints to existing functions is a backwards compatibility break; it can (and should) be done in a major version if a deprecation warning is first raised in an earlier minor version.
- `mixed` only for rare cases where no more specific type can be identified; needing `mixed` or a union type is often a sign to refactor.
- Use nullable types where a value may be a type or null. Type hint the most specific interface covering all values (not a class); do not use `stdClass`. Use `void` when nothing is returned.

## PHP Code Tags, Quotes, Semicolons
Source: [coding.md](../standards/docs/php/coding.md), sections "PHP Code Tags", "Quotes", "Semicolons".
- Always use `<?php ?>`, never `<? ?>`. Omit the closing `?>` at the end of code files (including module and include files).
- Quotes: no hard standard, so stay consistent within a module. Use single quotes by default, except for deliberate inline interpolation or translated strings where double quotes avoid escaping an apostrophe.
- Semicolons are required even at the end of code blocks, including one-line blocks: `<?php print $tax; ?>`.

## Strict type declaration, String Concatenations
Source: [coding.md](../standards/docs/php/coding.md), sections "Strict type declaration", "String Concatenations".
- If strict types are declared, put `declare(strict_types=1);` on its own line after the opening tag (after the file DocBlock if present), surrounded by blank lines, with no spaces around `=`.
- Always put a space on each side of the dot, including `.=`. Simple variables may be embedded in double quotes (`"Foo $bar"`); otherwise use single quotes.

## Visibility
Source: [coding.md](../standards/docs/php/coding.md), section "Visibility".
- Visibility must be declared on all methods and properties. Method names must not use a leading underscore to signal visibility.
- No space between a method name and `(`, none after `(` or before `)`; the closing brace goes on the next line after the body.
- Public properties are strongly discouraged; properties are internal to a class.
- `abstract` and `final` must precede the visibility; `static` must follow it.

## "use"-ing classes
Source: [namespaces.md](../standards/docs/php/namespaces.md), section ""use"-ing classes".
- Classes with a backslash in their fully-qualified name must not be used by full name in code; add a `use` statement if the namespace differs from the file's.
- Global classes (no backslash, such as `\Exception`) must be fully qualified in code; do not `use` them. In a file without a namespace, any non-global class needs a `use`.
- No leading `\` in a `use` statement. One class per `use` statement. There is no standard import order; do something sensible.
- Class names in strings use the full name without leading `\`; escape separators in double-quoted strings, not in single-quoted ones.
- `.api.php` documentation should use full class names; a class used in several hook signatures must still be imported and only short names used in the function.

## Class aliasing, Modules
Source: [namespaces.md](../standards/docs/php/namespaces.md), sections "Class aliasing", "Modules".
- Alias only to avoid a name collision; alias both colliding classes by prefixing the next higher namespace portion (`Foo\Bar\Baz as BarBaz`).
- Module classes use `Drupal\module_name\...`; the `src/` folder is omitted from the namespace.

## Summary, Namespace resolution (PSR-4)
Source: [psr4.md](../standards/docs/php/psr4.md), sections "Summary", "Namespace resolution".
- Drupal follows PSR-4 for modules and themes. `Drupal\$modulename\` maps to `modules/$modulename/src/`; module PHPUnit tests use `Drupal\Tests\$modulename\` mapped to `modules/$modulename/tests/src/`.
- Core: `Drupal\Component\` to `core/lib/Drupal/Component/`, `Drupal\Core\` to `core/lib/Drupal/Core/`, `Drupal\Tests\` to `core/tests/Drupal/Tests/`.
- Each class, interface, or trait lives in a separate file; `\` becomes `/` and `.php` is appended. Module machine names are lowercase characters and underscores.

## Basic Exception Naming Conventions, Exception Subclasses, Try-catch blocks, Inheritance
Source: [exceptions.md](../standards/docs/php/exceptions.md), sections "Basic Exception Naming Conventions", "Exception Subclasses", "Try-catch blocks", "Inheritance".
- Exception class names must end in "Exception" and should be `[Subsystem][ErrorType]Exception`.
- Messages should not be translated (only user-facing install/update system messages are). They should hint at the offending values, in single quotes, built by concatenation or `sprintf()`; do not use `SafeMarkup::format()`.
- Subclassed exceptions are preferred over one generic class with different messages. Subsystems with several exceptions should extend a common base exception.
- In try-catch, each `catch` starts on a new line (same pattern as if-else).

## Manipulating the Request object:
Source: [naming-services.md](../standards/docs/php/naming-services.md), section "Manipulating the Request object:".
- Request attributes added by a module or service should have a leading `_`, except values that come from the path (such as `{node}`).
- Do not overwrite core/Symfony attributes: `_system_path`, `_title`, `_account` (being removed), `_route`, `_route_object`, `_controller`, `_content`.

## Temporary place-holders and delimiters
Source: [placeholders-delimiters.md](../standards/docs/php/placeholders-delimiters.md), section "Temporary place-holders and delimiters".
- Do not use obscure or non-printing characters as placeholders. Use an alphanumeric string prefixed with the module name and `-` or `_`, surrounded by `[`...`]`; a closing delimiter may use `[/` and may suffix the module name.

## Use of isset() or !empty()
Source: [e_all.md](../standards/docs/php/e_all.md), section "Use of isset() or !empty()".
- Test possibly-undefined values with `isset()` or `!empty()`, not bare `if ($var)`; array indexes must be checked even when the array exists.
- `isset()` is TRUE for `''` and `0` (and FALSE for NULL); `!empty()` is not. Choose by whether `''` or `0` are valid values. `is_null()` may be better, especially for SQL results.
- Section "Adjusting the error reporting level" describes Drupal 6/7 edits; see the cautions below.

## Legacy and version cautions
Source: [compatibility.md](../compatibility.md), section "Apply these source-specific cautions".
- coding.md examples using `db_query()`, `db_select()`, `variable_get()`, `DRUPAL_ROOT`, and `module_load_include()` are historical; use APIs the project's version supports.
- The coding.md Drupal 7 `.inc`/`files[]` autoloading section is version-scoped; do not apply it to newer projects. The Grammar Parser helper is Drupal 7 only.
- Do not add type hints to existing public methods or strict typing mechanically; they are compatibility changes.
- psr4.md shows both `src/Tests/` and `tests/src/` test layouts; inspect the project's test discovery first.
- namespaces.md leaves import ordering open; do not invent a mandatory order.
- naming-services.md governs Request attribute prefixes only, not service-ID naming.
- e_all.md core edits and `.htaccess` settings are Drupal 6/7 examples; do not change core error handlers or production error reporting to follow them.
- Exception hierarchies and signatures should follow the installed Drupal version.
