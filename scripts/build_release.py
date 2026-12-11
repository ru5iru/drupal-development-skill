#!/usr/bin/env python3
"""Build the installable skill archive: drupal-development-<version>.zip.

The archive contains only the skill folder, with `drupal-development/` as its root, so a user
can unzip it straight into an agent's skills directory.
"""

import argparse
import re
import sys
import zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/drupal-development"
EXCLUDED_PARTS = {"__pycache__"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo"}
# A fixed timestamp keeps the archive reproducible for the same content.
FIXED_TIME = (2020, 1, 1, 0, 0, 0)


def skill_version(skill=SKILL):
    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    front = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    if not front:
        raise ValueError("SKILL.md has no frontmatter")
    metadata = yaml.safe_load(front.group(1)) or {}
    version = (metadata.get("metadata") or {}).get("version")
    if not isinstance(version, str) or not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError("SKILL.md needs metadata.version in MAJOR.MINOR.PATCH form")
    return version


def included_files(skill=SKILL):
    for path in sorted(skill.rglob("*")):
        if not path.is_file() or path.is_symlink():
            continue
        relative = path.relative_to(skill)
        if EXCLUDED_PARTS & set(relative.parts) or path.suffix in EXCLUDED_SUFFIXES:
            continue
        yield path, relative


def build(output_dir, skill=SKILL):
    version = skill_version(skill)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / f"drupal-development-{version}.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for path, relative in included_files(skill):
            info = zipfile.ZipInfo(f"drupal-development/{relative.as_posix()}", FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())
    return target


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="dist", help="directory for the archive")
    parser.add_argument("--check-tag", help="fail unless this tag equals v<metadata.version>")
    args = parser.parse_args(argv)
    if args.check_tag and args.check_tag != f"v{skill_version()}":
        print(f"FAIL: tag {args.check_tag} does not match SKILL.md version v{skill_version()}",
              file=sys.stderr)
        return 1
    print(build(args.output))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
