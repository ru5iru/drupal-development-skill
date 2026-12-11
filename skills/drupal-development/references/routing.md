# Full-source routing

Open the full source files below when a digest rule needs nuance, when reviewing code for standards compliance, when reporting a standards finding, or when no digest covers the case. Read the digest for the language first (see the table in `SKILL.md`). Read the [general standards](standards/docs/index.md) first when a task spans several languages, and use the [complete source map](source-map.md) to find any file or section, including the table of contents for long original documents.

Include secondary concerns: a PHP database service also needs the SQL, namespace, exception, and documentation standards; a theme behavior may need JavaScript, jQuery, CSS, Twig, and spelling standards. A checklist or search hit is not a substitute for reading the applicable section.

Find one rule without reading a whole file: `rg -n "keyword" references/standards/` (or `grep -rn`) from the skill directory, then read the surrounding section. The reserved-word list is a lookup table: search it, do not read it in full.

| Task or concern | Read these full source files |
| --- | --- |
| Building or changing Drupal behavior: services, hooks, plugins, routes, entities, caching, security, updates, tests | [Development guides](development/README.md) (authored, not source files) |
| PHP formatting, arrays, control structures, operators, naming, constructors, chaining, types, interfaces, visibility, strict declarations, includes, and legacy autoloading | [PHP introduction](standards/docs/php/index.md), [PHP coding](standards/docs/php/coding.md) |
| PHP comments, file/class/member documentation, hooks and updates, callbacks, forms, preprocess functions, templates, lists, events, deprecations, annotations, and all documentation tags | [API documentation](standards/docs/php/documentation.md), [documentation examples](standards/docs/php/documentation-examples.md) |
| Class imports, aliases, namespaces, source/test placement, and module/theme autoloading | [Namespaces](standards/docs/php/namespaces.md), [PSR-4](standards/docs/php/psr4.md) |
| Request attributes and reserved framework attribute names | [Services and Symfony naming](standards/docs/php/naming-services.md) |
| Exception naming, messages, subclasses, inheritance, and catch formatting | [Exceptions](standards/docs/php/exceptions.md) |
| Content-processing placeholders and delimiter matching | [Placeholders and delimiters](standards/docs/php/placeholders-delimiters.md) |
| Undefined values, zero/empty/null semantics, and error-reporting examples | [E_ALL compliance](standards/docs/php/e_all.md) |
| JavaScript syntax, file closures, names, variables, constants, arrays, functions, constructors, comments, control structures, and operators | [JavaScript coding](standards/docs/javascript/coding.md) |
| JavaScript placement, literals, prohibited constructs, user output, DOM updates, theming, and translation | [JavaScript best practices](standards/docs/javascript/best-practice.md) |
| JSDoc tags/order, file headers, behavior attach/detach documentation, constructors, namespaces, properties, and custom events | [JavaScript documentation](standards/docs/javascript/documentation.md), [shared PHP documentation conventions](standards/docs/php/documentation.md) |
| ESLint configuration and custom/contributed JavaScript checks | [ESLint](standards/docs/javascript/eslint.md) |
| Existing jQuery code, object-variable prefixes, chaining, delegated events, selector context, properties, and iteration | [jQuery](standards/docs/javascript/jquery.md) |
| Any CSS work | [CSS introduction](standards/docs/css/coding.md), [formatting](standards/docs/css/format.md), [architecture](standards/docs/css/architecture.md), [file organization](standards/docs/css/file-organization.md), [review](standards/docs/css/review.md) |
| CSS property sorting, CSScomb/CSScombx configuration, or existing formatter integrations | [Complete CSScomb settings and tooling](standards/docs/css/csscomb.md) |
| Twig expressions, variables, attributes, comments, filters, whitespace, and base/override template documentation | [Twig](standards/docs/twig/coding.md), [theme-template documentation](standards/docs/php/documentation.md) |
| SQL queries, identifiers, schema/constraint/index naming, database portability, and selected fields | [SQL conventions](standards/docs/sql/conventions.md), [reserved-word list (search it; do not read it in full)](standards/docs/sql/keywords.md), [SELECT field guidance and exceptions](standards/docs/sql/select-from.md) |
| YAML configuration syntax, ownership, simple/entity/bundle naming, length limits, comments, and indentation | [YAML configuration files](standards/docs/yaml/configuration-files.md) |
| Composer project/subproject/component names and replacement declarations | [Composer package names](standards/docs/composer/package-name.md) |
| Names, comments, and CSpell handling | [Spelling](standards/docs/spelling/spelling.md), [supplied project dictionary](standards/.cspell-project-words.txt) |
| Markup or accessibility changes | [Markup source](standards/docs/markup/style.md), [accessibility source](standards/docs/accessibility/accessibility.md); account for their limited contents using the compatibility guidance |
| Auditing the standards site's own build, navigation, or CI | [Source README](standards/README.md), [MkDocs configuration](standards/mkdocs.yml), [GitLab CI](standards/.gitlab-ci.yml), [source ignore file](standards/.gitignore) |
| All PHP, HTML/Twig, CSS, or JavaScript development, review, refactoring, or analysis | [Sonar application guidance](sonar-guidance.md), [complete rule index](sonar/index.md), then the full applicable rule entries through [offline lookup](../scripts/sonar_rules.py) |
| Exact Sonar PHP / HTML / CSS / JavaScript source or metadata | Original JSON exports: [PHP](sonar/exports/php.json), [HTML](sonar/exports/html.json), [CSS](sonar/exports/css.json), [JavaScript](sonar/exports/js.json); preserve all description sections, contexts, exceptions, examples, and impacts |
