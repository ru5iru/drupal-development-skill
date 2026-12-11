# Evaluations

These evaluations check what the repository's CI cannot: whether an agent that loads the
skill behaves well on real Drupal code. CI only proves the bundle is intact.

## Contents

| Path | Purpose |
| --- | --- |
| `fixtures/example_report/` | A small Drupal module with deliberate violations and one clean file |
| `expected-findings.json` | The seeded violations, each with a file, a search pattern, and its source |
| `prompts.md` | Four prompts with pass criteria: review, cleanup, headless, small edit |
| `results.md` | Recorded results per agent |

The fixture is not a working Drupal module and must not be installed in a site. It contains
violations on purpose, so no tool should run on it as a quality gate.

## How to run

1. Install the skill into the agent you are testing (see the README).
2. Copy `evals/fixtures/example_report/` to a scratch folder so the original stays untouched.
3. Run each prompt from `prompts.md` in a fresh session with that folder as the project.
4. Score the output against the pass criteria and `expected-findings.json`.
5. Record the agent, its version, the date, and the scores in `results.md`.

Run each prompt more than once if you can; agent output varies between runs.

## Keeping the fixture honest

`tests/test_evals.py` runs in CI. It checks that every seeded violation is still present in the
fixture, that the clean file has none, and that every cited source file exists. When you edit the
fixture, update `expected-findings.json` in the same commit.
