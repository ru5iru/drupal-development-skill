# Agent compatibility

The skill is written for the open [Agent Skills format](https://agentskills.io/specification.md):
a folder with a `SKILL.md` file and optional `references/` and `scripts/` folders. It is not tied to
one vendor. This page records where each agent looks for skills, how the skill stays neutral, and what
has and has not been tested.

## Where agents look for skills

| Agent | Project location | Personal location | Source |
| --- | --- | --- | --- |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | [VS Code agent skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference.md) |
| Gemini CLI | `.gemini/skills/` or `.agents/skills/` | `~/.gemini/skills/` or `~/.agents/skills/` | [Gemini CLI skills documentation](https://geminicli.com/docs/cli/skills/) |
| GitHub Copilot (VS Code and CLI) | `.github/skills/` | `~/.copilot/skills/` | [VS Code agent skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference.md) |
| OpenAI Codex | `.agents/skills/` | `~/.agents/skills/` | [VS Code agent skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference.md) |

`.agents/skills/` is read by Codex and Gemini CLI, so it is the safest single location when you use
more than one agent. Other agents (Cursor, Windsurf, Cline, Aider, and so on) are not listed because
their documentation was not checked here. If your agent reads `SKILL.md`, copy the folder where its
documentation says. If it reads only a project instruction file, use
[integrations/AGENTS.md.snippet](../integrations/AGENTS.md.snippet).

Agents differ in how they discover and invoke skills, and these locations can change. Confirm against
your agent's current documentation.

## What keeps the skill neutral

- `SKILL.md` frontmatter uses only fields from the specification: `name`, `description`, `license`,
  `compatibility`, and `metadata`.
- Instructions name no agent-specific tool, command, or syntax. The agent is told to read files,
  search with `rg` or `grep`, and run optional `python3` scripts.
- All paths are relative to the skill folder, so the skill works from any install location.
- Python is optional. Every script's output is also available as Markdown: digests, the routing table,
  and one file per Sonar rule.
- The workflow works when no one can answer questions: it records assumptions and continues.
- Invocation is plain language ("Use the drupal-development skill to..."). Agent-specific shortcuts,
  such as `$drupal-development` in Codex or a slash command where the agent offers one, are
  conveniences, not requirements.
- Agent-specific files are optional and isolated: `agents/openai.yaml` is Codex display metadata, and
  CI does not require it.

## Test status

| Agent | Tested with this skill |
| --- | --- |
| Claude Code | Not recorded |
| Gemini CLI | Not recorded |
| GitHub Copilot | Not recorded |
| OpenAI Codex | Not recorded |

The repository's checks prove the bundle is intact and consistent. They do not prove any agent follows
the skill. Run the [evaluations](../evals/README.md) and record the results in
[evals/results.md](../evals/results.md), then update this table. If you try the skill with an agent, an
[agent compatibility report](https://github.com/ru5iru/drupal-development-skill/issues/new?template=agent_compatibility.md)
helps.
