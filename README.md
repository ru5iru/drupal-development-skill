# Drupal Development Skill

A reusable AI coding skill for developing and reviewing Drupal modules, themes,
and integrations against complete preserved Drupal coding standards and 566
user-supplied Sonar way PHP, HTML, CSS, and JavaScript rules.

Repository: [ru5iru/drupal-development-skill](https://github.com/ru5iru/drupal-development-skill).

The skill covers PHP, API documentation, namespaces, PSR-4, exceptions,
JavaScript, JSDoc, jQuery, CSS, Twig, SQL, YAML, Composer naming, and spelling.
It tells the agent to inspect the project's installed versions, read every
applicable standard, make scoped changes, and verify the result.

Before development, reviews, refactors, or analysis, the agent lists the scope,
applicable guidance, clarification needs, and verification limits. When context
is sufficient it explicitly states `Clarifications needed: none`. Sonar rules'
explicit Drupal fallbacks take precedence over their generic defaults, including
the Drupal casing and function-naming branches in `php:S1781` and `php:S100`.

## Contents

- [Drupal Development Skill](#drupal-development-skill)
  - [Contents](#contents)
  - [What is included](#what-is-included)
  - [Installation](#installation)
    - [Linux, macOS, or WSL](#linux-macos-or-wsl)
    - [Windows PowerShell](#windows-powershell)
    - [One project, shared with a team](#one-project-shared-with-a-team)
    - [Agents without skill support](#agents-without-skill-support)
    - [Confirm the installation](#confirm-the-installation)
    - [Updates and removal](#updates-and-removal)
  - [Usage](#usage)
  - [Validation and CI](#validation-and-ci)
  - [License and attribution](#license-and-attribution)

## What is included

| Path | Purpose |
| --- | --- |
| [skills/drupal-development/SKILL.md](skills/drupal-development/SKILL.md) | Skill instructions and direct routes to every applicable standard |
| `skills/drupal-development/agents/openai.yaml` | Optional Codex display metadata, icon paths, and invocation policy |
| [integrations/AGENTS.md.snippet](integrations/AGENTS.md.snippet) | Pointer for agents that read only a project instruction file |
| [assets/icon.svg](skills/drupal-development/assets/) | Original skill icon |
| [references/standards/](skills/drupal-development/references/standards/) | All 40 original standards files, unchanged |
| [references/source-map.md](skills/drupal-development/references/source-map.md) | Navigation for 32 Markdown documents and 297 literal headings |
| [references/source-manifest.json](skills/drupal-development/references/source-manifest.json) | File sizes, hashes, headings, archive hash, and source revision |
| [references/compatibility.md](skills/drupal-development/references/compatibility.md) | Legacy examples, version compatibility, and incomplete source sections |
| [references/review-and-validation.md](skills/drupal-development/references/review-and-validation.md) | Review coverage and project-specific verification guidance |
| [scripts/verify_bundle.py](skills/drupal-development/scripts/verify_bundle.py) | Dependency-free standards integrity verifier |
| [Sonar application guidance](skills/drupal-development/references/sonar-guidance.md) | Combined workflow, Drupal fallbacks, context handling, and security assessments |
| [Complete Sonar index](skills/drupal-development/references/sonar/index.md) | All 566 rules: 178 PHP, 49 HTML, 24 CSS, and 315 JavaScript |
| [Sonar source manifest](skills/drupal-development/references/sonar/manifest.json) | Original JSON hashes, rule keys, 1,343 sections, 43 contextual sections, and provenance limits |
| [Offline Sonar lookup](skills/drupal-development/scripts/sonar_rules.py) | Full rule descriptions, examples, exceptions, framework variants, and original JSON retrieval |
| [Upstream Drupal Coding Standards](https://git.drupalcode.org/project/coding_standards) | Source repository for reference and future standards updates |
| [scripts/check_repository.py](scripts/check_repository.py) | Repository, metadata, local-link, and CI configuration validation |
| [tests/](tests/) | Failure-detection tests for the bundle verifier and repository validator |
| [.github/workflows/ci.yml](.github/workflows/ci.yml) | Checks on pushes, pull requests, and manual runs |

This is a skill repository, not a Drupal module. It needs no Drupal, PHP, Node.js,
Composer, API key, or database to install. Python 3.10+ is needed only for the
bundled integrity verifier. Repository development checks also use PyYAML.

The Sonar export files are a fixed user-supplied snapshot. Their server/analyzer
versions, active parameters, profile identifiers, and export time were not
provided. The skill preserves those unknowns and does not invent thresholds or
claim that manual review equals a passing Sonar analysis or quality gate.

The original `coding_standards-main.zip` is not included. Refer to the
[upstream repository](https://git.drupalcode.org/project/coding_standards)
for the source; the complete extracted standards remain bundled with the skill.

## Installation

Get the skill:

```bash
git clone https://github.com/ru5iru/drupal-development-skill.git
cd drupal-development-skill
```

The installable unit is the `skills/drupal-development/` folder. Copy or
symlink that whole folder into the skills directory your agent reads. Keep the
references, scripts, and license notices together.

| Agent | Project install | Personal install |
| --- | --- | --- |
| OpenAI Codex | `.agents/skills/drupal-development/` | `~/.agents/skills/drupal-development/` |
| Claude Code | `.claude/skills/drupal-development/` | `~/.claude/skills/drupal-development/` |
| GitHub Copilot (VS Code and CLI) | `.github/skills/drupal-development/` | `~/.copilot/skills/drupal-development/` |

These locations come from the
[VS Code agent skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference.md).
Skills follow the open [Agent Skills format](https://agentskills.io/specification.md),
so any other agent that reads `SKILL.md` can use the same folder. Check your
agent's own documentation for its directory. If the skill does not appear,
restart the agent.

### Linux, macOS, or WSL

Run from this repository's root. Set `skill_destination` to a path from the
table. The existence check prevents overwriting an existing installation:

```bash
skill_destination="$HOME/.claude/skills/drupal-development"
if [ -e "$skill_destination" ] || [ -L "$skill_destination" ]; then
  echo "An installation already exists at $skill_destination; review it before updating."
else
  mkdir -p "$(dirname "$skill_destination")"
  cp -R skills/drupal-development "$skill_destination"
fi
```

### Windows PowerShell

Run from this repository's root. Set `$skillDestination` to a path from the
table:

```powershell
$skillDestination = Join-Path $HOME '.claude/skills/drupal-development'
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
tested with specific tools.

### Confirm the installation

From the installed skill directory:

```bash
python3 scripts/verify_bundle.py
```

The output should end with `PASS` lines and no `FAIL` lines. On Windows, use
`py -3` in place of `python3` if needed. Python is optional for using the skill;
it is needed only for the verifier and the rule lookup script.

### Updates and removal

To update a cloned source repository, run `git pull --ff-only`, then validate it
again. Compare local skill customizations before replacing an installation with
the complete updated `skills/drupal-development` directory. Replace the directory
as a unit so files removed by a later release do not remain behind. To uninstall,
remove only the installed `drupal-development` directory from the skill location
you selected.

## Usage

Open a Drupal project in your coding agent and ask for the `drupal-development`
skill by name with a concrete task (Codex also accepts `$drupal-development`;
Claude Code and Copilot can list it as a slash command). Include the module/theme path and any scope constraints.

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

The agent should establish the version context, read the full applicable
references, implement or report findings within scope, and summarize checks and
remaining limitations. The skill's verifier checks the reference bundle;
Drupal code still needs its own project's linting and behavior tests.

Read full Sonar descriptions offline from this repository:

```bash
python3 skills/drupal-development/scripts/sonar_rules.py list --language php --search Drupal
python3 skills/drupal-development/scripts/sonar_rules.py show php:S100 php:S1781
python3 skills/drupal-development/scripts/sonar_rules.py show php:S5808 --format json
```

The HTML export uses full `Web:` keys; JavaScript uses `javascript:` keys.
Security hotspots require assessment and are reported separately from confirmed
defects. Framework-specific rules apply only to matching code.

## Validation and CI

Run the standalone source check without installing packages:

```bash
python3 skills/drupal-development/scripts/verify_bundle.py
```

Run the complete repository checks in a virtual environment:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-dev.txt
python scripts/check_repository.py
python -m unittest discover -s tests -v
```

For PowerShell, activate with `.venv\Scripts\Activate.ps1`. If PowerShell
activation is unavailable, run `.venv\Scripts\python.exe` directly.

GitHub Actions runs the same checks on Python 3.10 and 3.13, plus Python syntax
compilation. Checks cover bundled source hashes and sizes, section indexing,
navigation, metadata, authored local links, and intentional failure cases.
This includes 18 Sonar snapshot/retrieval tests in addition to the existing 18
repository tests. The combined verifier checks both original source sets.
The workflow has read-only repository permissions, needs no secrets, and pins
its checkout/setup actions to full commit hashes. Dependabot proposes updates
to those actions and the development dependency.

Historical Markdown defects inside `references/standards/` are preserved, so CI
does not reformat or lint that upstream snapshot as newly authored Markdown.
The nested upstream GitLab CI and MkDocs configuration are reference material;
GitHub Actions runs only the workflow in this repository's `.github/workflows/`.

## License and attribution

Original skill instructions, tooling, and repository files are provided under
the [MIT License](LICENSE). Bundled Drupal material retains its upstream terms;
it is excluded from that MIT grant. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)
for source attribution, the documentation license, the GPL terms for upstream
Git-hosted files/sample code, and trademark information. Keep these notices when
redistributing the installable skill.
