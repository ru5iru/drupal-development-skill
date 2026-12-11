# Review report template

Use this shape for a review, audit, or analysis so every finding can be checked. Keep it short: report findings, not a recap of the work.

## Structure

1. **Scope and assumptions.** Files or modules reviewed, versions assumed, and any Sonar configuration that was or was not available.
2. **Findings**, ordered by impact. Group them as confirmed defects, style or standards deviations, security hotspots that need assessment, and open version or parameter questions.
3. **Checks.** What ran and the result, and what could not run and why.
4. **Not verified.** Anything the review could not establish.

## Finding format

Give each finding these fields. Cite a Drupal standard by file and section, and a Sonar rule by its full key.

```markdown
### F1. Lowercase boolean constant in Drupal code

- **Location:** `modules/custom/example/example.module:42`
- **Source:** Sonar `php:S1781` (Drupal fallback: uppercase `TRUE`, `FALSE`, `NULL`)
- **Evidence:** `return true;`
- **Impact:** Style deviation. No behavior change.
- **Fix:** `return TRUE;`
- **Confidence:** Confirmed by reading the rule's Drupal exception. Not confirmed against the project's configured parameters.
```

## Rules for the report

- Report a Sonar finding as a Sonar result only when a configured analyzer produced it. Otherwise label it "manual review against rule `php:S1781`".
- Name the exact standard section or rule key. Do not cite "the Drupal standards" in general.
- Mark a finding as a security hotspot when the rule says so, and describe the risk to assess instead of declaring a defect.
- State open questions plainly (unknown core version, unknown rule parameter) instead of guessing.
- For a review-only request, report; do not change files.
