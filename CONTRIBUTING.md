# Contributing

Keep the skill usable as a complete directory at `skills/drupal-development/`.
Keep human installation instructions in the root README, repository internals in
`docs/`, and task instructions in `SKILL.md` and its references.

## Development checks

Use Python 3.10+ and a virtual environment:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-dev.txt
python scripts/check_repository.py
python -m unittest discover -s tests -v
```

The standalone source verifier needs only Python's standard library:

```bash
python3 skills/drupal-development/scripts/verify_bundle.py
```

## Change the skill or tooling

- Keep `name: drupal-development` aligned with the installable directory.
- Keep the optional `agents/openai.yaml` aligned with the skill's scope and icon paths.
- Test script changes with meaningful success and failure cases.
- Check authored local links and installation instructions after moving files.
- Use a fresh task to review substantial behavioral changes to the skill. The
  deterministic CI checks cannot establish the quality of an agent's reasoning.
- Describe the problem, resulting behavior, and validation in each pull request.

## Refresh the standards snapshot

1. Obtain a complete snapshot from the
   [upstream Drupal Coding Standards repository](https://git.drupalcode.org/project/coding_standards)
   in a temporary directory outside this repository. Record its source URL,
   revision, archive root, and checksum. Do not commit the downloaded archive.
2. Extract every original file to `references/standards/` under the skill. Retain
   source bytes, images, dotfiles, and incomplete pages. Never patch the original
   text to satisfy lint tools or remove sections because they appear obsolete.
3. Update all manifest fields, file records, hashes, sizes, and literal heading
   records to describe that exact snapshot. Keep manifest paths sorted. Retain
   archive metadata as provenance without including the archive in the repository.
4. Regenerate `references/source-map.md` using `render_source_map()` in the
   bundled verifier. Route every original non-image source directly from
   `references/routing.md`; inspect the new navigation and document additions/removals.
5. Review the full changed standards and update compatibility notes, routing,
   attribution, README counts, and test expectations where needed. Do not merely
   edit checksums to make validation pass.
6. Run all repository checks and exercise representative Drupal tasks. If the
   downloaded snapshot is an archive compatible with the verifier, also run
   `verify_bundle.py --archive /absolute/path/to/the/local/archive.zip` before
   discarding it. Include the source revision and results in the pull request.

## Refresh the Sonar snapshot

Keep `skills/drupal-development/references/sonar/exports/` byte-for-byte aligned
with the complete supplied JSON exports. Preserve all section arrays, repeated
framework contexts, classifications, and empty hotspot impact arrays. Record
known profile/version/parameter provenance and leave unknown values null.

After an authorized refresh, run the following from the repository root:

```bash
python3 skills/drupal-development/scripts/sonar_rules.py rebuild
```

Review the source changes, then run the full repository checks. Never rebuild
hashes to hide unintended source edits. Do not add `rules.zip` or the Drupal
source ZIP. Establish the applicable redistribution terms before publishing
exported SonarSource descriptions.

## Licensing

Submit original contributions under the MIT license. Preserve upstream copyright
and license notices, and identify adaptations of upstream material under their
applicable terms. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Maintaining the bundled sources

These rules apply to anyone changing `skills/drupal-development/`. They are kept here, not in `SKILL.md`, so agents using the skill do not load them.

- Keep every original file under `references/standards/` byte-for-byte unchanged, including images, the dictionary, site configuration, and incomplete or obsolete sections. Navigate with the generated source map; do not rewrite originals. Do not run the source CI or install its historical tool examples into a target project.
- Keep the four Sonar exports under `references/sonar/exports/` byte-for-byte unchanged. Preserve SonarSource attribution. Record known provenance and leave unavailable metadata null. The exports do not establish redistribution terms; resolve them (see `THIRD_PARTY_NOTICES.md`) before relying on the public copies.
- Verify the bundle with `python3 scripts/verify_bundle.py` from the skill directory. Add `--archive /path/to/coding_standards-main.zip` to also compare every original archive file and its hash.
- After an explicitly authorized Sonar refresh, replace the full exports, update provenance, run `python3 scripts/sonar_rules.py rebuild` from the skill directory (it regenerates the manifest, the index, and the per-rule files), and review every change. Never regenerate hashes to conceal an accidental edit. Then run `python3 scripts/sonar_rules.py verify`, `python3 scripts/verify_bundle.py`, and `python3 -m unittest discover -s tests` from the repository root.
- Do not commit the original source archives (`coding_standards-main.zip`, `rules.zip`).
- Keep `SKILL.md` small: `scripts/check_repository.py` enforces a byte ceiling. Put detail in `references/` and link every source file directly from `SKILL.md` or `references/routing.md`.

## Evaluations

CI proves the bundle is intact, not that an agent uses the skill well. The `evals/` folder holds a
fixture module with seeded violations, the expected findings, and prompts with pass criteria. Run
them against each agent you support and record the results in `evals/results.md`. When you change
the fixture, update `evals/expected-findings.json` in the same commit; `tests/test_evals.py` fails
if they drift apart.

## Continuous integration

- `ci.yml` validates the repository and runs the tests on Ubuntu with Python 3.10 and 3.13. A
  Windows job runs the same checks as an advisory job (`continue-on-error`). Remove that setting
  from `ci.yml` once the job has run green.
- `links.yml` checks external links weekly and on demand with `scripts/check_external_links.py`. It
  is not part of pull request checks, because remote sites fail for reasons unrelated to a change.
- Third-party actions must be pinned to a full commit hash.

## Releases

1. Update `metadata.version` in `SKILL.md` and move the `Unreleased` entries in `CHANGELOG.md` under
   the new version.
2. Merge to the default branch, then tag it: `git tag vX.Y.Z && git push origin vX.Y.Z`.
3. `release.yml` runs the checks, refuses a tag that does not match `metadata.version`, builds
   `drupal-development-X.Y.Z.zip` with `scripts/build_release.py`, and publishes it as a GitHub release.

Build the archive locally with `python3 scripts/build_release.py --output dist`.

