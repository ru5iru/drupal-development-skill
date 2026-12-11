# Drupal Development Skill

[![CI](https://github.com/ru5iru/drupal-development-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/ru5iru/drupal-development-skill/actions/workflows/ci.yml)

An agent skill that helps a coding agent write, review, refactor, and audit
Drupal code against the Drupal coding standards and the Sonar way rules for PHP,
HTML, CSS, and JavaScript. It is not tied to one vendor: it works with any agent
that reads `SKILL.md`, including Claude Code, Gemini CLI, GitHub Copilot, and
OpenAI Codex, and it has a fallback for agents that do not.

The skill is guidance for the agent, not an analyzer. It tells the agent to
inspect the project's installed versions, load only the standards a task needs,
make scoped changes, and report what was and was not verified. It never claims a
passing Sonar analysis: only your configured analyzer can produce one.

## Contents

- [Quick start](#quick-start)
- [Supported agents](#supported-agents)
- [Installation](#installation)
- [Usage](#usage)
- [How the skill loads guidance](#how-the-skill-loads-guidance)
- [What is included](#what-is-included)
- [Versions and legacy examples](#versions-and-legacy-examples)
- [Troubleshooting](#troubleshooting)
- [Contributing and validation](#contributing-and-validation)
- [Versioning](#versioning)
- [License and attribution](#license-and-attribution)

## Quick start

```bash
git clone https://github.com/ru5iru/drupal-development-skill.git
mkdir -p ~/.agents/skills && cp -R drupal-development-skill/skills/drupal-development ~/.agents/skills/
```

Then ask your agent: `Use the drupal-development skill to review web/modules/custom/example.`

`~/.agents/skills` is read by Codex and Gemini CLI. For another agent, use its
folder from the table below. Windows and project-level installs are covered under
[Installation](#installation).

## Supported agents

| Agent | Project install | Personal install |
| --- | --- | --- |
| Claude Code | `.claude/skills/drupal-development/` | `~/.claude/skills/drupal-development/` |
| Gemini CLI | `.gemini/skills/` or `.agents/skills/` | `~/.gemini/skills/` or `~/.agents/skills/` |
| GitHub Copilot (VS Code and CLI) | `.github/skills/drupal-development/` | `~/.copilot/skills/drupal-development/` |
| OpenAI Codex | `.agents/skills/drupal-development/` | `~/.agents/skills/drupal-development/` |
| Other agents | See [Agents without skill support](#agents-without-skill-support) | |

These locations come from the
[VS Code agent skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference.md)
and the [Gemini CLI documentation](https://geminicli.com/docs/cli/skills/). Skills follow the open [Agent Skills format](https://agentskills.io/specification.md),
so any other agent that reads `SKILL.md` can use the same folder. Check your
agent's documentation for its directory. See
[docs/agent-compatibility.md](docs/agent-compatibility.md) for how the skill stays
vendor-neutral and which agents have been tested (none are recorded yet).

## Installation

The installable unit is the `skills/drupal-development/` folder. Copy or symlink
the whole folder; keep the references, scripts, and license notices together.
This is a skill repository, not a Drupal module. It needs no Drupal, PHP, Node.js,
Composer, API key, or database. Python 3.10+ is optional and used only by the
verifier and the rule lookup script.

### Linux, macOS, or WSL

Run from this repository's root. The example uses the cross-agent personal
location; set `skill_destination` to the path for your agent from the table. The existence check prevents overwriting an existing installation:

```bash
skill_destination="$HOME/.agents/skills/drupal-development"
if [ -e "$skill_destination" ] || [ -L "$skill_destination" ]; then
  echo "An installation already exists at $skill_destination; review it before updating."
else
  mkdir -p "$(dirname "$skill_destination")"
  cp -R skills/drupal-development "$skill_destination"
fi
```

### Windows PowerShell

Run from this repository's root. The example uses the cross-agent personal
location; set `$skillDestination` to the path for your agent from the table:

```powershell
$skillDestination = Join-Path $HOME '.agents/skills/drupal-development'
if (Test-Path -LiteralPath $skillDestination) {
    throw "An installation already exists at $skillDestination; review it before updating."
}
New-Item -ItemType Directory -Force (Split-Path $skillDestination) | Out-Null
Copy-Item -LiteralPath 'skills/drupal-development' -Destination $skillDestination -Recurse
```

### One project, shared with a team

Copy the folder into your Drupal repository at the project path from the table
and commit it. Review an existing copy before replacing it.

### Agents without skill support

Some tools read only a project instruction file such as `AGENTS.md`. Copy the
folder anywhere in your repository, then paste
[integrations/AGENTS.md.snippet](integrations/AGENTS.md.snippet) into that
file and fix the path in it. The snippet is plain Markdown. It has not been
tested with specific tools. Agents such as Cursor, Windsurf, Cline, and Aider are
not covered by the checked documentation; use the snippet or your agent's own
skills folder.

### Confirm the installation

From the installed skill directory:

```bash
python3 scripts/verify_bundle.py
```

The output should end with `PASS` lines and no `FAIL` lines. On Windows, use
`py -3` in place of `python3` if needed.

### Updates and removal

To update a cloned source repository, run `git pull --ff-only`, then validate it
again. Compare local skill customizations before replacing an installation with
the complete updated `skills/drupal-development` directory. Replace the directory
as a unit so files removed by a later release do not remain behind. To uninstall,
remove only the installed `drupal-development` directory from the skill location
you selected.

## Usage

Open a Drupal project in your coding agent and ask for the `drupal-development`
skill by name with a concrete task (some agents add shortcuts, such as
`$drupal-development` in Codex or a slash command in Claude Code and Copilot;
the plain-language form works everywhere). Include the module or
theme path and any scope constraints.

**Implement a feature**

```text
Use the drupal-development skill to add the requested configuration form in
web/modules/custom/example. Inspect the installed Drupal and PHP versions,
follow the bundled standards, and run the relevant existing project checks.
```

**Review without editing**

```text
Use the drupal-development skill to review web/modules/custom/example for coding-standard
violations. Do not edit files. Include file locations, the relevant bundled
source rule, and a suggested correction for each confirmed finding.
```

**Review a theme change**

```text
Use the drupal-development skill to review this theme's Twig templates, JavaScript
behaviors, and CSS together. Check documentation and integration boundaries,
and distinguish required corrections from recommendations.
```

**Perform a scoped cleanup**

```text
Use the drupal-development skill to fix PHPDoc issues only in this module. Preserve
behavior, group the cleanup by rule, and report checks that could not run.
```

Expect the agent to open with a short scope summary, state its assumptions, and
finish with a report of findings, checks run, and anything it could not verify.
In a headless run, where no one can answer questions, it records assumptions and
continues. A review report follows the
[report template](skills/drupal-development/references/report-template.md).

Read full Sonar rule descriptions without Python by opening the Markdown file for
a rule, for example
[`php:S100`](skills/drupal-development/references/sonar/rules/php/S100.md). With
Python:

```bash
python3 skills/drupal-development/scripts/sonar_rules.py list --language php --search Drupal
python3 skills/drupal-development/scripts/sonar_rules.py show php:S100 php:S1781
```

## How the skill loads guidance

The skill keeps the agent's context small by loading guidance in tiers.

```text
SKILL.md (workflow)
 |
 |-- 1. Digest for each language ---------- covers most tasks
 |        |
 |        '-- Full standards file ---------- only for nuance, review,
 |                                           or no digest coverage
 |
 '-- 2. Sonar rule index
          |
          '-- Per-rule Markdown file ------- only the rules that apply
```

1. `SKILL.md` is short and describes the workflow.
2. A digest per language (PHP, PHP documentation, JavaScript, CSS, Twig, SQL,
   configuration) covers most tasks and links to the exact source section.
3. The full standards file is read when a rule needs nuance or when reviewing for
   compliance.
4. Sonar rules are read one at a time from the index, and only the rules that
   apply to the task.

## What is included

| Path | Purpose |
| --- | --- |
| [skills/drupal-development/SKILL.md](skills/drupal-development/SKILL.md) | Skill entry point: workflow and loading tiers |
| [references/digests/](skills/drupal-development/references/digests/) | One short quick reference per language |
| [references/routing.md](skills/drupal-development/references/routing.md) | Direct links to every full standards file, by task |
| [references/standards/](skills/drupal-development/references/standards/) | The original Drupal standards files, unchanged |
| [references/sonar/](skills/drupal-development/references/sonar/) | Sonar way rule exports, a rule index, and one Markdown file per rule |
| [references/legacy-to-modern.md](skills/drupal-development/references/legacy-to-modern.md) | Outdated Drupal calls and their modern replacements |
| [references/compatibility.md](skills/drupal-development/references/compatibility.md) | Source limits, version cautions, and conflict handling |
| [references/review-and-validation.md](skills/drupal-development/references/review-and-validation.md) | Review coverage and verification guidance |
| [references/report-template.md](skills/drupal-development/references/report-template.md) | Shape of a review report |
| [scripts/](skills/drupal-development/scripts/) | Bundle verifier and offline Sonar lookup (Python, optional) |
| `skills/drupal-development/agents/openai.yaml` | Optional Codex display metadata |
| [integrations/AGENTS.md.snippet](integrations/AGENTS.md.snippet) | Pointer for agents that read only a project instruction file |
| [docs/](docs/) | Architecture and provenance of the bundled sources |

## Versions and legacy examples

The bundled standards are a fixed snapshot of the Drupal Coding Standards. Some of
their examples come from Drupal 6, 7, and early 8. The skill tells the agent to
follow the project's installed APIs, not the examples, and the
[legacy-to-modern map](skills/drupal-development/references/legacy-to-modern.md)
helps it translate outdated calls. The Sonar rules are likewise a fixed snapshot:
their analyzer version, active parameters, and quality gate are unknown, and the
skill does not invent them.

The bundle's standards and Sonar rules are fixed snapshots. The
[development guides](skills/drupal-development/references/development/README.md)
are short, authored summaries of Drupal 10 and 11 patterns. They are not a full
manual for architecture, security hardening, accessibility, or deployment, and
the installed core always wins over them.

## Troubleshooting

- **The agent does not use the skill.** Confirm the folder is named
  `drupal-development` and sits in the agent's skills directory, then restart the
  agent. Ask for the skill by name.
- **Python is not installed.** The skill still works. Read the Markdown files and
  use `grep` in place of the scripts.
- **The agent reads too much.** It should start from a digest. Ask it to follow the
  skill's tiered loading, and report a case where it did not.
- **The agent says Sonar passed.** It should not. Only a configured analyzer
  establishes that. Report it as a bug.
- **Windows path or line-ending errors.** Use `py -3`, and check that Git has not
  converted line endings in `references/`; the repository's `.gitattributes`
  prevents this for normal clones.

## Contributing and validation

See [CONTRIBUTING.md](CONTRIBUTING.md) for the development checks, how to change
the skill, and how to refresh the bundled sources. Quick check:

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/check_repository.py
python3 -m unittest discover -s tests -v
```

For how the pieces fit together, see [docs/architecture.md](docs/architecture.md).

## Versioning

Releases follow [semantic versioning](https://semver.org/). The skill's version is
in the `metadata.version` field of `SKILL.md`; changes are recorded in
[CHANGELOG.md](CHANGELOG.md).

## License and attribution

Original skill instructions, tooling, and repository files are provided under
the [MIT License](LICENSE). Bundled Drupal material retains its upstream terms
and is excluded from that MIT grant. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)
for source attribution, the documentation license, the GPL terms for upstream
Git-hosted files and sample code, and trademark information. Keep these notices
when redistributing the installable skill.

The Sonar way rule text is SonarSource material. Its redistribution terms are not
yet established; see [docs/provenance.md](docs/provenance.md) before copying or
republishing it.
