# Web:AvoidCommentedOutCodeCheck: Sections of code should not be commented out
Type: CODE_SMELL | Severity: MAJOR
Applies to: Any code in this language (heuristic based on the rule name)
Impacts: [{"softwareQuality": "MAINTAINABILITY", "severity": "MEDIUM"}]

## root_cause

Commented-out code distracts the focus from the actual executed code. It creates a noise that increases maintenance code. And because it is never
executed, it quickly becomes out of date and invalid.


Commented-out code should be deleted and can be retrieved from source control history if required.
