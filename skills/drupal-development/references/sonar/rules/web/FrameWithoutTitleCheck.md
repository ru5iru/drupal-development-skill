# Web:FrameWithoutTitleCheck: "<frames>" should have a "title" attribute
Type: BUG | Severity: MINOR
Applies to: Any code in this language (heuristic based on the rule name)
Impacts: [{"softwareQuality": "RELIABILITY", "severity": "LOW"}]

## root_cause

Frames allow different web pages to be put together on the same visual space. Users without disabilities can easily scan the contents of all frames
at once. However, visually impaired users using screen readers hear the page content linearly.


The title attribute is used to list all the page’s frames, enabling those users to easily navigate among them. Therefore, the
<frame> and <iframe> tags should always have a title attribute.


Noncompliant code example



<frame src="index.php?p=menu">                                      <-- Non-Compliant -->
<frame src="index.php?p=home" name="contents">                      <-- Non-Compliant -->



Compliant solution



<frame src="index.php?p=menu" title="Navigation menu">              <-- Compliant -->
<frame src="index.php?p=home" title="Main content" name="contents"> <-- Compliant -->
