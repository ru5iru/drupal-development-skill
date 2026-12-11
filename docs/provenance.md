# Provenance and licensing

This page records where the bundled reference material came from and what is still
unknown. Update it whenever a bundled source is refreshed.

## Sources

| Source | Where it lives | Identified by |
| --- | --- | --- |
| Drupal Coding Standards | `skills/drupal-development/references/standards/` | Upstream project <https://git.drupalcode.org/project/coding_standards>, revision `4a57bff6fa183323ddbab5aea7ff284fce92904b`, archive `coding_standards-main.zip` with the SHA-256 in `references/source-manifest.json` |
| Sonar way rule exports (PHP, HTML, CSS, JavaScript) | `skills/drupal-development/references/sonar/exports/` | Archive `rules.zip` with the SHA-256 in `references/sonar/manifest.json`, received 2026-10-16 |

The original archives are not distributed. Hashes of every bundled file are in the two
manifests, and `verify_bundle.py` checks them.

## Known unknowns for the Sonar exports

The exports do not record the SonarQube server or analyzer versions, the export time,
quality profile keys, active rule parameters, or the quality gate. The skill treats all of
these as unknown and never invents them. It also does not claim that the snapshot equals
the current Sonar way defaults.

## Licensing status

| Material | Status |
| --- | --- |
| Original skill instructions, scripts, tests, and generated indexes | MIT (see `LICENSE`) |
| Drupal Coding Standards snapshot | Upstream terms: Drupal.org documentation is CC BY-SA 2.0; Git-hosted files and sample code are GPL-2.0-or-later. See `THIRD_PARTY_NOTICES.md` |
| Sonar rule exports and the per-rule files generated from them | **Redistribution terms not established.** Attribute to SonarSource; do not treat as MIT |

## Open item: Sonar redistribution

The exported Sonar rule names, descriptions, and examples are SonarSource material, and
neither the exports nor this project establish a license that permits public
redistribution. Until that is resolved, anyone copying or republishing this repository
should treat the Sonar text as not cleared.

Options for the maintainer, from most to least conservative:

1. **Import-only.** Stop publishing the exports and the generated per-rule files. Keep
   `sonar_rules.py` and let each user build the index and rule files from their own
   export with `rebuild`.
2. **Keep rule keys and own summaries.** Publish only rule keys, names, and short original
   summaries, and link to SonarSource for the full text.
3. **Obtain permission or confirm a license** from SonarSource that covers redistribution
   of the rule text, then record it here and in `THIRD_PARTY_NOTICES.md`.

## Decision recorded

On 2026-12-11 the maintainer chose to keep the Sonar text published while seeking permission
(option 3). Until permission or a license is confirmed in writing, the status above does not
change: the text is not cleared, and this repository does not grant rights to it.

To do:

- [ ] Send the request drafted in [sonar-permission-request.md](sonar-permission-request.md)
      to SonarSource through their official channels.
- [ ] Record the answer here and in `THIRD_PARTY_NOTICES.md`, with the date and who replied.
- [ ] If permission is refused or there is no answer, switch to option 1 or 2 before cutting
      a public release.

Whichever option is chosen, update the notices and the README.
