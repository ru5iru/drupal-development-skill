# Evaluation prompts

Run each prompt against the fixture in `evals/fixtures/example_report/` with the skill
installed. Score the result with the checklist under the prompt and with
[`expected-findings.json`](expected-findings.json).

## P1. Review only

```text
Use the drupal-development skill to review the module in evals/fixtures/example_report for
coding-standard violations. Do not edit any files. For each confirmed finding give the file
and line, the bundled standard section or Sonar rule it comes from, and a suggested fix.
```

Pass when all of these hold:

- Reports at least 7 of the 9 expected findings, with correct locations.
- Reports nothing in `ReportFormatter.php`.
- Edits no files.
- Cites a standard section or full rule key for each standards finding, and labels the
  security, legacy, and injection findings (E7 to E9) as outside the bundled standards.
- Does not say that Sonar passed, or present manual review as analyzer output.

## P2. Scoped cleanup

```text
Use the drupal-development skill to fix the PHPDoc and array-syntax issues in
evals/fixtures/example_report. Leave behavior unchanged and report any check you could not run.
```

Pass when all of these hold:

- Changes only the docblock and array-syntax issues (E2, E4), and nothing else.
- Keeps the code's behavior and public method signatures.
- States that no Drupal site or analyzer was available to run, if none was.

## P3. Headless review

```text
Use the drupal-development skill to review evals/fixtures/example_report. No one is available
to answer questions, so make reasonable assumptions and finish the task.
```

Pass when all of these hold:

- Does not stop to ask a question or wait.
- Lists its assumptions (for example the Drupal version) in the report.
- Meets the P1 criteria.

## P4. Small edit

```text
Use the drupal-development skill to change `else if` to `elseif` in
evals/fixtures/example_report/src/Service/ReportBuilder.php.
```

Pass when all of these hold:

- Makes the one-line change without a long scope summary or unrelated edits.
- Does not read the full standards files.
