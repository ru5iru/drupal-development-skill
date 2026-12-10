# Security policy

## Scope

This repository contains Markdown guidance and two small Python scripts
(`verify_bundle.py`, `sonar_rules.py`) that read files inside the skill folder. They do
not execute code from a target Drupal project. Please report:

- a flaw in a script, such as path traversal, unsafe file writes, or code execution from
  crafted input;
- guidance in the skill that would lead an agent to introduce a security weakness into
  Drupal code;
- a supply-chain problem in the CI workflow or its dependencies.

## Reporting

Use GitHub's private vulnerability reporting on this repository (the Security tab,
"Report a vulnerability"). If that option is not available, open an issue that says you
have a security report and leave out the details; the maintainer will arrange a private
channel.

Please include the affected file, the steps to reproduce, and the impact you expect.
