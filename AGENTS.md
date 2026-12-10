# Working in this repository

This repository packages one agent skill, `skills/drupal-development/`, plus the
tooling that validates it. Read `CONTRIBUTING.md` before changing anything.

## Layout

- `skills/drupal-development/` is the installable skill. `SKILL.md` is the entry
  point; everything else loads on demand.
- `skills/drupal-development/references/standards/` is a verbatim copy of the
  upstream Drupal Coding Standards. Never edit these files; hashes in
  `references/source-manifest.json` enforce this.
- `skills/drupal-development/references/sonar/exports/` holds the original Sonar
  rule exports. Never edit them either.
- `scripts/check_repository.py` and `tests/` validate the repository.

## Checks

Run from the repository root before every commit:

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/check_repository.py
python3 -m unittest discover -s tests -v
```

## Rules

- Keep `SKILL.md` small. Put detail in `references/` and link it directly.
- Keep the skill agent-neutral: no instructions that only work in one agent.
- Do not hard-code counts in prose; generated files own them.
- Do not add the original source archives (`coding_standards-main.zip`, `rules.zip`).
