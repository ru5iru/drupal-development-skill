# Web:DoctypePresenceCheck: "<!DOCTYPE>" declarations should appear before "<html>" tags
Type: BUG | Severity: MAJOR
Applies to: Any code in this language (heuristic based on the rule name)
Impacts: [{"softwareQuality": "RELIABILITY", "severity": "MEDIUM"}]

## root_cause

The <!DOCTYPE> declaration tells the web browser which (X)HTML version is being used on the page, and therefore how to interpret
the various elements.


Validators also rely on it to know which rules to enforce.


It should always preceed the <html> tag.


Noncompliant code example



<html>  <!-- Noncompliant -->
...
</html>



Compliant solution



<!DOCTYPE html>
<html>  <!-- Compliant -->
...
</html>
