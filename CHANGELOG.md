# Changelog

All notable changes to this project are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[semantic versioning](https://semver.org/).

## [Unreleased]

- Authored Drupal 10/11 development guides under `references/development/` (services, hooks and events, plugins, routing and forms, entities and config, caching, security, updates, tests), linked from `SKILL.md`.
- The Sonar redistribution decision is recorded in `docs/provenance.md` with a draft permission request. The text stays marked as not cleared.
- The Windows CI job is now a required check.

### Added

- Install instructions for Claude Code, Gemini CLI, GitHub Copilot, and OpenAI Codex, an
  `AGENTS.md` snippet for agents without skill support, and `docs/agent-compatibility.md`.
- `license`, `compatibility`, and `metadata.version` frontmatter in `SKILL.md`.
- Per-language digests of the bundled standards under `references/digests/`.
- One generated Markdown file per Sonar rule under `references/sonar/rules/`, and an
  "Applies to" column in the rule index that tags React, WordPress, AWS, Angular, and
  Mocha rules.
- `references/routing.md`, `references/simplicity.md`, `references/report-template.md`,
  and `references/legacy-to-modern.md`.
- `docs/architecture.md` and `docs/provenance.md`.
- Headless and small-edit paths in the `SKILL.md` workflow.
- `AGENTS.md` for contributors, `SECURITY.md`, and issue and pull request templates.
- `evals/`: a fixture module with seeded violations, expected findings, and evaluation prompts.
- A Windows CI job, a weekly external link check, and a release workflow that builds
  `drupal-development-<version>.zip` from the skill folder.

### Changed

- Cut `SKILL.md` roughly in half and load guidance in tiers: digest, full standard,
  then Sonar rule.
- Use skill-relative script paths and `python3` throughout.
- `agents/openai.yaml` is optional Codex metadata, and CI no longer requires it.
- CI validates frontmatter against the Agent Skills specification and enforces a size
  ceiling for `SKILL.md`.
- Rewrote the README around quick start, supported agents, and troubleshooting.
- Moved maintainer instructions from the skill into `CONTRIBUTING.md`, and moved the
  Sonar tests from the skill's `scripts/` folder to `tests/`.

### Removed

- Hard-coded counts from the README and the authoring-chat wording from public docs.

## [0.1.0]

- Initial release: Drupal coding standards snapshot, Sonar way rule exports, bundle
  verifier, offline rule lookup, and repository checks.
