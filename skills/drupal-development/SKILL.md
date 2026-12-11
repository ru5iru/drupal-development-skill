---
name: drupal-development
description: Develop, review, refactor, and audit Drupal modules, themes, and integrations (PHP, hooks, services, Twig, JavaScript behaviors, CSS, SQL, YAML, Composer) against the bundled Drupal coding standards and Sonar way rules, with short Drupal 10/11 development guides (services, hooks, plugins, routing, entities, caching, security, updates, tests). Use when writing or reviewing Drupal code, checking coding-standards or code-quality compliance, or fixing standards findings.
license: MIT for original files. The bundled Drupal standards and Sonar rule text keep their upstream terms (see THIRD_PARTY_NOTICES.md).
compatibility: Works in any agent that reads SKILL.md. The helper scripts need Python 3.10+; without Python, read the Markdown files and use grep.
metadata:
  version: "0.2.0"
  repository: "https://github.com/ru5iru/drupal-development-skill"
---

# Drupal Development

Write, review, refactor, or audit Drupal code against the bundled Drupal coding standards and the exported Sonar way rules. Preserve behavior and public contracts unless the task requires otherwise. Treat readability and simplicity as acceptance criteria alongside correctness and standards compliance (see [simplicity](references/simplicity.md)).

Resolve every path in this skill against the folder that contains this file, not the target project. Run the commands below from that folder.

## Workflow

### 1. Scope the work

Before development, review, refactoring, or analysis, give a short summary: the requested scope, the guidance that applies, and either `Clarifications needed: none` or the specific open questions and the decisions that depend on them.

- **Interactive session:** if an answer is essential, ask and wait before dependent changes, and keep doing independent read-only discovery meanwhile. State reasonable assumptions instead of asking about routine choices. Do not repeat answered questions.
- **No one to answer** (headless run, CI, subagent, scheduled task): record the assumptions in the summary and continue. Do not wait.
- **Small edit** (a typo, one rename, a one-line fix): skip the summary and go straight to step 3 with the one relevant digest.

### 2. Understand the project

1. Read repository instructions and inspect the working tree before editing. Identify the requested change and its allowed scope.
2. Determine Drupal core, PHP, JavaScript tooling, Twig, and database versions from project files, lockfiles, installed packages, and CI configuration. Find the real Drupal root; it is not always the repository root or `web/`.
3. Identify the owning module or theme, machine name, libraries, routes, services, configuration, templates, and existing tests. Follow the installed APIs and nearby supported patterns.
4. Read [compatibility and source limits](references/compatibility.md) before using any example. The bundled material is a fixed snapshot, and old examples may not match the installed APIs. [Legacy to modern](references/legacy-to-modern.md) maps common outdated calls to current ones.
5. Infer missing details from repository evidence. Ask only when a material choice cannot be resolved; for a standalone snippet, state the version assumptions.
6. Inspect any Sonar configuration, analyzer version, active rule parameters, file suffixes, exclusions, and existing reports. The bundled exports do not supply them, so do not invent thresholds or claim scanner parity. Check that Drupal file types (`.module`, `.install`, `.theme`, `.inc`, `.twig`) are covered.

### 3. Load guidance in tiers

1. **Digest first.** Open the digest for each language you touch. Digests are short and faithful, and cover most tasks.

   | Working on | Digest |
   | --- | --- |
   | PHP code | [php](references/digests/php.md) |
   | PHP comments, docblocks, hook and callback documentation | [php-documentation](references/digests/php-documentation.md) |
   | JavaScript and jQuery | [javascript](references/digests/javascript.md) |
   | CSS | [css](references/digests/css.md) |
   | Twig templates | [twig](references/digests/twig.md) |
   | SQL and database queries | [sql](references/digests/sql.md) |
   | YAML configuration, Composer names, spelling | [config-composer-spelling](references/digests/config-composer-spelling.md) |

2. **Full standard when needed.** Open the full source file through [full-source routing](references/routing.md) when a digest rule needs nuance, when reviewing for standards compliance, when reporting a standards finding, or when no digest covers the case. A search hit or checklist does not replace reading the section. Select every concern a task touches: a database service also needs SQL, namespace, exception, and documentation guidance.
3. **Sonar rules.** Read [Sonar application guidance](references/sonar-guidance.md), then scan the [rule index](references/sonar/index.md) for the languages you touch. Each key links to a Markdown file with the full description; read it before applying or reporting a rule, and keep the full key (`php:`, `Web:`, `css:`, `javascript:`) in citations. With Python, `python3 scripts/sonar_rules.py show php:S100` prints the same text (use `py -3` on Windows). The `Applies to` column marks rules for React, WordPress, AWS, Angular, or Mocha code; apply those only to matching code.

4. **Development guides.** When the task builds or changes behavior (not only style), read the matching [development guide](references/development/README.md) for how Drupal 10 and 11 code is structured. The guides are authored, short, and subordinate to the installed core: confirm each API against the project before using it.

Keep the difference between MUST, SHOULD, recommendations, exceptions, and historical examples. Do not turn a recommendation into a requirement or invent a rule where the source leaves a choice open.

When a Sonar rule defines a Drupal fallback, follow it for Drupal code. In this snapshot `php:S1781` uses uppercase `TRUE`, `FALSE`, and `NULL` in Drupal, and `php:S100` describes Drupal function naming when its default regex is unchanged. Confirm the framework context and any parameter override; do not apply the generic default or silently disable a rule. Report any remaining material conflict with both sources.

### 4. Implement or review

1. Turn the applicable standards and rules into a short checklist for this task. [Review and validation](references/review-and-validation.md) shows how to cover every file type and integration point.
2. Implement with APIs the inspected project supports. Check service definitions, signatures, autoload paths, configuration names, asset attachments, and template or preprocess contracts together with the code that uses them.
3. Write code, comments, and names in US English. Apply each language's own conventions: PHP `elseif` versus JavaScript `else if`, PHP constants versus lowercase PHPDoc types, and the different roles of CSS and JavaScript hooks.
4. Follow the full API-documentation rules: hook, update, and callback documentation, tag order, fully qualified types, inherited documentation. Do not copy incomplete sample docblocks.
5. For a standards-only cleanup, organize changes by rule across the agreed scope. For a functional task, keep style fixes to the code you touch.
6. For a review or analysis, report each finding using the [report template](references/report-template.md): location, source (standard section or full Sonar key), evidence, impact, and a concrete fix. Separate confirmed defects, style recommendations, security hotspots that need assessment, and open version or parameter questions. Do not modify files for a review-only request.
7. Treat the development guides and extra engineering checks as implementation checks, not as rules in the bundle. The bundle is not a complete security, accessibility, or deployment manual, so do not report a guide check as a standard or a Sonar rule.
8. Keep required hook and callback parameters, distinguish complete HTML pages from Twig fragments, and check browser support before using new JavaScript APIs. For a security hotspot, assess the described risk first; an empty `impacts` array does not prove safety.

### 5. Verify and report

1. Re-read the diff for readability and unnecessary complexity, then check it against the applicable standards and Sonar descriptions, including fallbacks and exceptions. Cover every touched file type, supporting YAML, and integration boundary. Disclose material deviations.
2. Run the project's own relevant checks with its pinned tools. Find the commands in repository scripts and CI, and use the patterns in [review and validation](references/review-and-validation.md) only after confirming their prerequisites.
3. Exercise the changed behavior with tests or a targeted manual check, including failure and empty cases. Say which checks ran and which could not.
4. Inspect the final working tree for unintended edits or generated files. Report what changed, what passed, and any specific limitation. Never report a check as passing because a tool is missing or a command ran against zero files.
5. Report Sonar results only from a configured analyzer's actual output. Reading rules, running the bundle verifier, or using another linter does not establish `Sonar passed`, zero findings, or a passing quality gate.

## Read-only snapshots

Everything under `references/standards/` and `references/sonar/exports/` is a verbatim snapshot. Never edit it. The source CI, debug settings, and historical tool examples in it are not for installing into a target project.
