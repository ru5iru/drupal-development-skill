# Web:MetaRefreshCheck: Meta tags should not be used to refresh or redirect
Type: CODE_SMELL | Severity: MAJOR
Applies to: Any code in this language (heuristic based on the rule name)
Impacts: [{"softwareQuality": "MAINTAINABILITY", "severity": "MEDIUM"}]

## root_cause

Use of <meta http-equiv="refresh"> is discouraged by the World Wide Web Consortium (W3C).


If a user clicks the 'Back' button, some browers will go back to the redirecting page, which will prevent the user from actually going back.


To refresh the page, a better alternative is to use Ajax, to refresh only what needs to be refreshed and not the whole page.


To redirect to another page, using the HTTP response status code 301 'Moved Permanently' and 302 'Found' is a better option.


Noncompliant code example



<head>
  <meta http-equiv="refresh" content="5">   <!-- Non-Compliant -->
  <meta name="description" content="...">
</head>



Compliant solution



<head>
  <meta name="description" content="...">
</head>
