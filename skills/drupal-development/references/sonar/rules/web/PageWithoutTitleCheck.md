# Web:PageWithoutTitleCheck: "<title>" should be present in all pages
Type: BUG | Severity: MAJOR
Applies to: Any code in this language (heuristic based on the rule name)
Impacts: [{"softwareQuality": "RELIABILITY", "severity": "MEDIUM"}]

## root_cause

Titles are important because they are displayed in search engine results as well as the browser’s toolbar.


This rule verifies that the <head> tag contains a <title> one, and the <html> tag a
<head> one.


Noncompliant code example



<html>         <!-- Non-Compliant -->

<body>
...
</body>

</html>



Compliant solution



<html>         <!-- Compliant -->

<head>
<title>Some relevant title</title>
</head>

<body>
...
</body>

</html>
