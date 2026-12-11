#!/usr/bin/env python3
"""Check that external http(s) links in the authored documentation still resolve.

Uses only the standard library. A 403 or 429 reply is reported as a warning, because some
sites refuse automated requests. Any other failure makes the script exit with status 1.
"""

import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/drupal-development"
LINK = re.compile(r"\]\((https?://[^)\s]+)\)|<(https?://[^>\s]+)>")
SKIPPED_HOSTS = {"localhost", "127.0.0.1", "example.com"}
TIMEOUT_SECONDS = 20


def authored_files():
    files = [ROOT / name for name in
             ("README.md", "CONTRIBUTING.md", "AGENTS.md", "CHANGELOG.md", "SECURITY.md",
              "THIRD_PARTY_NOTICES.md")]
    files += sorted((ROOT / "docs").glob("*.md")) + sorted((ROOT / "evals").glob("*.md"))
    files += [SKILL / "SKILL.md", SKILL / "THIRD_PARTY_NOTICES.md"]
    files += sorted((SKILL / "references").glob("*.md"))
    files += sorted((SKILL / "references/digests").glob("*.md"))
    return files


def collect_links(files):
    links = {}
    for path in files:
        for match in LINK.finditer(path.read_text(encoding="utf-8")):
            url = (match.group(1) or match.group(2)).rstrip(".,;")
            host = url.split("/")[2].split(":")[0]
            if host not in SKIPPED_HOSTS:
                links.setdefault(url, []).append(path.relative_to(ROOT).as_posix())
    return links


def check(url):
    """Return (ok, detail). Fall back from HEAD to GET because some servers reject HEAD."""
    last = "no response"
    for method in ("HEAD", "GET"):
        request = urllib.request.Request(
            url, method=method, headers={"User-Agent": "drupal-development-skill-link-check"})
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
                return True, str(response.status)
        except urllib.error.HTTPError as error:
            last = f"HTTP {error.code}"
            if error.code in (403, 429):
                return None, last
        except (urllib.error.URLError, TimeoutError, OSError) as error:
            last = f"{type(error).__name__}: {error}"
    return False, last


def main():
    links = collect_links(authored_files())
    failures = 0
    for url in sorted(links):
        ok, detail = check(url)
        where = ", ".join(sorted(set(links[url])))
        if ok:
            continue
        label = "WARN" if ok is None else "FAIL"
        failures += ok is False
        print(f"{label}: {url} ({detail}) in {where}")
    print(f"Checked {len(links)} external links; {failures} failed.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
