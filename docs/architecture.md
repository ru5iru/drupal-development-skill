# Architecture

This repository ships one agent skill and the checks that keep it intact.

## Layout

| Path | Role |
| --- | --- |
| `skills/drupal-development/` | The installable skill. Everything an agent needs is inside this folder |
| `skills/drupal-development/SKILL.md` | Entry point: frontmatter plus a short workflow. Loaded whenever the skill is used |
| `skills/drupal-development/references/` | Guidance loaded on demand: digests, routing, compatibility, review, report template |
| `skills/drupal-development/references/standards/` | Verbatim snapshot of the Drupal Coding Standards. Read-only |
| `skills/drupal-development/references/sonar/` | Verbatim Sonar rule exports (read-only), plus a generated index and one generated Markdown file per rule |
| `skills/drupal-development/scripts/` | `verify_bundle.py` (source integrity) and `sonar_rules.py` (offline lookup and index generation) |
| `scripts/check_repository.py` | Repository-level checks: metadata, required files, links, CI |
| `tests/` | Failure-detection tests for the verifiers and the lookup script |
| `integrations/` | Copy-paste pointers for agents without skill support |

## How the skill loads guidance

`SKILL.md` stays small on purpose. It sends the agent to three tiers, so a task pays
only for the guidance it needs:

1. **Digests** (`references/digests/`) are short, faithful summaries of the standards,
   one per language. Each section links to the exact source file and section.
2. **Full standards** (`references/standards/`) are reached through
   `references/routing.md`, which links every source file by task.
3. **Sonar rules** are found in `references/sonar/index.md`. Each key links to a
   generated Markdown file under `references/sonar/rules/`.

## Integrity model

The bundled sources are read-only snapshots, and tools verify them:

- `references/source-manifest.json` records the size, SHA-256 hash, and headings of every
  standards file. `verify_bundle.py` recomputes them.
- `references/source-map.md` is generated from the manifest and checked against it.
- `references/sonar/manifest.json` records hashes and rule keys of the four exports.
  `sonar_rules.py verify` recomputes them and also checks that the index and every
  per-rule file match what the exports would generate.
- Every source file must be linked directly from `SKILL.md` or `routing.md`, and every
  authored reference and digest must have working local links.

`sonar_rules.py rebuild` regenerates the manifest, index, and per-rule files after an
authorized refresh. It never edits the exports.

## Repository checks and CI

`scripts/check_repository.py` validates the skill's frontmatter against the open Agent
Skills specification, enforces a size ceiling for `SKILL.md`, checks the optional Codex
metadata when present, runs the bundle verifier, and verifies documentation links, license
files, and CI configuration. `.github/workflows/ci.yml` runs these checks and the unit tests
on pushes and pull requests.

See [agent-compatibility.md](agent-compatibility.md) for where each agent looks for skills and how the skill stays vendor-neutral.

The checks prove the bundle is intact and consistent. They cannot prove that an agent
follows the skill well; judge that by running real tasks.
