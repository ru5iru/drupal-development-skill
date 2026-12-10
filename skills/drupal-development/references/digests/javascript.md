# JavaScript digest

This is a condensed quick reference of the bundled Drupal JavaScript standards, not a substitute for them. Open the linked full file when a rule has nuance, when reviewing for standards compliance, or when this digest does not cover the case. Keywords (MUST/SHOULD/MAY) follow the source.

## Indenting
Source: [coding.md](../standards/docs/javascript/coding.md), section "Indenting" (the opening paragraph says: use ESLint; Drupal uses `eslint-config-airbnb`, so the Airbnb guide is a reasonable reference).
- MUST indent with two spaces; MUST NOT use tabs; MUST NOT leave trailing whitespace.

## Semicolons
Source: [coding.md](../standards/docs/javascript/coding.md), section "Semicolons".
- Drupal does not rely on automatic semicolon insertion. All statements (except `for, function, if, switch, try, while`) MUST end with `;`.
- A return value MUST start on the same line as `return`.
- Exceptions that still need `;`: anonymous functions assigned to a variable, and `do/while` (`} while (condition);`).

## File-closure
Source: [coding.md](../standards/docs/javascript/coding.md), section "File-closure".
- All code MUST be inside a closure wrapping the whole file, e.g. `(() => { ... })();`, after the `@file` docblock.

## CamelCasing
Source: [coding.md](../standards/docs/javascript/coding.md), section "CamelCasing".
- Multi-word variables and functions (not constants or constructors) SHOULD be lowerCamelCased, no underscores.
- A variable holding a jQuery object MUST start with `$` (`let $form = $('#search-block-form');`).

## Variables and Arrays
Source: [coding.md](../standards/docs/javascript/coding.md), section "Variables and Arrays".
- Declare all variables with `let` or `const` before use; SHOULD declare once, at the beginning of a function; SHOULD use one declaration per line (including declared-only variables).
- Drupal JavaScript MUST NOT define global variables.
- Constants SHOULD be `UPPER_UNDERSCORED`. Variables added via PHP SHOULD be lowerCamelCased (e.g. `Drupal.settings.myModule.basePath`).
- Arrays SHOULD have one space between elements and the assignment operator (`let someArray = ['hello', 'world'];`).
- If an array line exceeds 80 characters, SHOULD put each element on its own line, indented one level; use a trailing comma after the last element in multi-line arrays.
- In `typeof` comparisons, the tested value MUST NOT be wrapped in parentheses.

## Functions
Source: [coding.md](../standards/docs/javascript/coding.md), section "Functions".
- Function names SHOULD begin with the name of the declaring module or theme, to avoid collisions.
- `function` keyword MUST be followed by one space; named functions MUST NOT have a space before the `(`.
- Optional arguments (defaults) SHOULD be last in the signature; every function SHOULD attempt to return a meaningful value.
- Calls SHOULD have no space between name, `(`, and first parameter; one space after each comma; no space before `)` and `;`; one space around `=` when assigning a return value.

## Constructors
Source: [coding.md](../standards/docs/javascript/coding.md), section "Constructors".
- Constructor names MUST start with an uppercase letter; a function with an uppercase initial MUST NOT be called without `new`.

## Comments
Source: [coding.md](../standards/docs/javascript/coding.md), section "Comments".
- Inline docs MUST follow the JavaScript documentation standard (JSDoc-based). Non-JSDoc comments are strongly RECOMMENDED.
- Non-JSDoc comments SHOULD be capitalized sentences with punctuation, on a separate line immediately before the code they describe.
- Per-line comments in a list MAY go on the same line with a uniform indent. Both `/* */` and `//` are allowed.

## String Concatenation
Source: [coding.md](../standards/docs/javascript/coding.md), section "String Concatenation".
- SHOULD put one space on each side of `+` and of `+=`.

## Control Structures
Source: [coding.md](../standards/docs/javascript/coding.md), section "Control Structures".
- MUST have one space between a control keyword and `(`. MUST always use curly braces (`if, for, while, switch`).
- Per the examples: `else`, `catch`, `finally` start on a new line after `}`; `case` is indented one level in `switch`, with blank lines between cases.
- `for in`: the body MUST be wrapped in an `if` filter; MUST use `hasOwnProperty` to identify true members, SHOULD be placed inside the loop, not on the same line.

## Operators
Source: [coding.md](../standards/docs/javascript/coding.md), section "Operators".
- Strict equality (`===`, `!==`) MUST be used.
- SHOULD NOT use the comma operator, except in the control part of `for`.

## JavaScript code placement
Source: [best-practice.md](../standards/docs/javascript/best-practice.md), section "JavaScript code placement".
- SHOULD NOT embed JavaScript in HTML where possible (page weight, no caching).

## Use literal expressions
Source: [best-practice.md](../standards/docs/javascript/best-practice.md), section "Use literal expressions".
- SHOULD use `[]` and `{}` instead of `new Array()` / `new Object()`.
- RECOMMENDED: literals instead of `new Number/String/Boolean` when equivalent; object instances MAY be used where the difference matters.

## "with" statement
Source: [best-practice.md](../standards/docs/javascript/best-practice.md), section ""with" statement".
- MUST NOT use `with` (invalid in strict mode). SHOULD use the explicit long form; MAY use a local reference.

## Avoiding unreachable code
Source: [best-practice.md](../standards/docs/javascript/best-practice.md), section "Avoiding unreachable code".
- A `return`, `break`, `continue`, or `throw` SHOULD be followed by `}`, `case`, or `default`.

## `eval()` is evil
Source: [best-practice.md](../standards/docs/javascript/best-practice.md), section "`eval()` is evil".
- SHOULD NOT use `eval()`, the `Function` constructor, or strings passed to `setTimeout()`/`setInterval()`.

## Preventing XSS
Source: [best-practice.md](../standards/docs/javascript/best-practice.md), section "Preventing XSS".
- User-provided output to the browser SHOULD be escaped through `Drupal.checkPlain()` first.

## Modifying the DOM
Source: [best-practice.md](../standards/docs/javascript/best-practice.md), section "Modifying the DOM".
- SHOULD NOT use `document.createElement()` to add elements; SHOULD use the jQuery equivalent (`$('<div id="autocomplete"></div>')[0]`), for cross-browser and file-size reasons.

## Specific Stuff
Source: [best-practice.md](../standards/docs/javascript/best-practice.md), section "Specific Stuff".
- Theming: modules whose JavaScript produces HTML MUST provide default theme functions in the `Drupal.theme.prototype` namespace.
- Translation: strings in JS files SHOULD be wrapped in `Drupal.t()`; plural via `Drupal.formatPlural()`; parameter order matches the server-side `t()` / `format_plural()`.

## Documentation (JSDoc)
Source: [documentation.md](../standards/docs/javascript/documentation.md), opening list and sections "Tag order", "Documenting a JavaScript file", "Documenting behaviors", "Documenting usual constructs".
- Follows the PHP documentation standard with JSDoc3 modifications. All JS items (functions, constructors, properties, variables) need a documentation header or the parser will not recognize them; behaviors are documented specially.
- Types go in braces: `@param {TheType} name`, `@return {TheType}`. Use `number, string, bool, null, undefined, object, function, Array`; constructor names for objects (`Date`, `HTMLElement`, `Drupal.Ajax`).
- `@fires` documents events a function triggers. A custom event gets one `@event` block just before the first line of code that triggers it; use `@fires` in every triggering function.
- Use `@prop {type} name` for properties of an object that is not a namespace or class.
- `@name` when the name differs from the code; `@constructor`; `@namespace`; `@function` usually unnecessary.
- Tag order: @global; @typedef, @var, @name, @namespace, @constructor, @callback, @event, @function; @augments, @lends; @type, @prop; @param, @return; @throws, @fires, @listens; @ingroup, @deprecated, @see, @todo, @ignore.
- Extra blank line between the `@file` docblock and the file closure is called important.
- Behaviors: `@type {Drupal~behavior}` with `@prop {Drupal~behaviorAttach} attach` and `@prop {Drupal~behaviorDetach} detach`.

## ESLint (eslint.md)
Source: [eslint.md](../standards/docs/javascript/eslint.md), whole page (opening text, "Contrib modules", "Checking custom JavaScript with ESLint").
- ESLint is used as of Drupal 8; core ships `.eslintrc.json` and `.eslintignore`, auto-detected inside the code base.
- Contrib modules should also conform; a module may add its own `.eslintrc.json` to toggle rules or declare globals (e.g. `"ga": true`); configs in the directory tree are merged.
- The page suggests `eslint-config-drupal` and `npx eslint modules/custom/` / `themes/custom/`.

## jQuery
Source: [jquery.md](../standards/docs/javascript/jquery.md), sections "Prefix variables that point to jQuery objects with a dollar sign($)", "Chaining", "Event Delegation", "Functions", "Context", "Using #id or .class", "jQuery.attr()", "jQuery.each()".
- Prefix variables and object properties holding jQuery objects with `$` (`var $foo = $('.foo');`, `{ $bar: $('.bar') }`).
- Keep up with jQuery syntax best practices; sites may run newer jQuery via jQuery Update.
- Chaining: CSS-style selector or `.find()` chaining; reduce selector weight; where `.children()` and `.find()` return the same, use `.find()`. Example: keep the first `.find()` on the object's line, then break before later chain calls.
- Event delegation: bind once on a parent. Do not `return false;` to cancel; call `event.preventDefault()` and/or `event.stopPropagation()` explicitly. Drupal 8: `$menus.on('click', '.item', fn)`; Drupal 7: `.delegate('.item', 'click', fn)`.
- Functions: extract handlers into named functions instead of anonymous inline ones, so they can be reused.
- Context: give selectors a context; with a cached selection, use `.find()`.
- Prefer `#id` for a single element; for multiple, use a class but descend from an `#id`.
- `.attr()` rules apply only to D6/D7 (D8 ships jQuery 1.9+ and uses `.prop()`): set booleans, not `''`; do not compare `.attr('checked')` to `true`.
- `.each()`: for plain arrays or objects use a native `for` loop, not `$.each()` (source claims 300-1000 times faster).

## Legacy and version cautions
- Mixed eras: modern `let`/`const` and arrow closures coexist with `Drupal.settings`, old `#attached` PHP shapes, `Drupal.behaviors.x = function (context)`, and `var`; use the project's installed settings and behavior APIs.
- Some snippets are invalid (e.g. `let string += 'Foo'`, `const settings = settings || ...` redeclaring a parameter, missing semicolons in documentation examples); do not copy them.
- The "Modifying the DOM" jQuery-over-`createElement` advice is historical cross-browser guidance; do not add jQuery solely for it. Verify the installed escaping API for XSS handling.
- best-practice.md has Drupal 6/7 framing (a Drupal 7 note on adding JavaScript, "Drupal 6 saw the introduction of JavaScript theming and translation"); check the installed Drupal version.
- jQuery: respect version labels for `.delegate()`, `.on()`, `.attr()`, `.prop()`; benchmark speed claims are old, not current measurements; do not use obsolete event APIs blindly.
- ESLint: the `.eslintrc` examples and install commands are legacy; use the project's pinned version and effective config, do not replace an existing config or install "latest".
