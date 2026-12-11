#!/usr/bin/env python3
"""Validate the distributable skill, repository metadata, and source integrity."""

import argparse
import importlib.util
import re
import sys
from pathlib import Path
from zipfile import BadZipFile

try:
    import yaml
except ImportError:
    sys.exit("FAIL: install development dependencies: python -m pip install -r requirements-dev.txt")


class UniqueLoader(yaml.SafeLoader):
    """Reject duplicate keys rather than silently discarding configuration."""


def unique_mapping(loader, node, deep=False):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in result:
            raise ValueError(f"Duplicate YAML key: {key}")
        result[key] = loader.construct_object(value_node, deep=deep)
    return result


UniqueLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping
)


def bundle_module(skill):
    spec = importlib.util.spec_from_file_location(
        "verify_bundle", skill / "scripts/verify_bundle.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


REQUIRED_FRONTMATTER = {"name", "description"}
OPTIONAL_FRONTMATTER = {"license", "compatibility", "metadata"}
# Limits follow the open Agent Skills specification (https://agentskills.io/specification).
MAX_SKILL_LINES = 500
# Byte ceiling for SKILL.md; about 3,000 tokens; the specification's guidance for the body is 5,000.
MAX_SKILL_BYTES = 12000


def check_frontmatter(metadata, directory_name):
    """Validate SKILL.md frontmatter against the open Agent Skills specification."""
    if not isinstance(metadata, dict):
        return ["SKILL.md frontmatter must be a YAML mapping"]
    errors = []
    keys = set(metadata)
    if not REQUIRED_FRONTMATTER <= keys:
        errors.append("Skill frontmatter must contain name and description")
    unknown = keys - REQUIRED_FRONTMATTER - OPTIONAL_FRONTMATTER
    if unknown:
        errors.append("Skill frontmatter has unsupported keys: " + ", ".join(sorted(unknown)))
    if "name" in metadata and metadata["name"] != directory_name:
        errors.append("Skill name must match directory: drupal-development")
    description = metadata.get("description")
    if "description" in metadata and (
            not isinstance(description, str) or not description.strip()
            or len(description) > 1024 or "<" in description or ">" in description):
        errors.append("Skill description must be nonempty plain text, at most 1024 characters")
    if "license" in metadata and (not isinstance(metadata["license"], str)
                                  or not metadata["license"].strip()):
        errors.append("Skill license must be a nonempty string")
    if "compatibility" in metadata:
        compatibility = metadata["compatibility"]
        if not isinstance(compatibility, str) or not 1 <= len(compatibility) <= 500:
            errors.append("Skill compatibility must be a string of 1 to 500 characters")
    if "metadata" in metadata:
        extra = metadata["metadata"]
        if not isinstance(extra, dict) or not all(
                isinstance(k, str) and isinstance(v, str) for k, v in extra.items()):
            errors.append("Skill metadata must map string keys to string values")
    return errors


def check_repository(root):
    """Return errors; let the source verifier emit its own detailed diagnostics."""
    root = Path(root).resolve()
    skill = root / "skills/drupal-development"
    required = [
        "README.md", "LICENSE", "THIRD_PARTY_NOTICES.md", "CONTRIBUTING.md",
        "AGENTS.md", "CHANGELOG.md", "SECURITY.md",
        "docs/architecture.md", "docs/provenance.md", "docs/agent-compatibility.md", "integrations/AGENTS.md.snippet",
        ".github/PULL_REQUEST_TEMPLATE.md",
        "evals/README.md", "evals/prompts.md", "evals/expected-findings.json",
        "scripts/build_release.py", "scripts/check_external_links.py",
        ".github/workflows/release.yml", ".github/workflows/links.yml",
        ".gitignore", ".gitattributes", ".editorconfig", "requirements-dev.txt",
        ".github/workflows/ci.yml", ".github/dependabot.yml",
        "scripts/check_repository.py",
        "tests/test_validation.py", "skills/drupal-development/SKILL.md",
        "skills/drupal-development/LICENSE",
        "skills/drupal-development/THIRD_PARTY_NOTICES.md",
        "skills/drupal-development/LICENSES/GPL-2.0-or-later.txt",
        "skills/drupal-development/scripts/verify_bundle.py",
        "skills/drupal-development/scripts/sonar_rules.py",
        "skills/drupal-development/references/sonar-guidance.md",
        "skills/drupal-development/references/sonar/index.md",
        "skills/drupal-development/references/sonar/manifest.json",
        "skills/drupal-development/references/sonar/NOTICE.md",
        "tests/test_sonar.py",
    ]
    errors = [f"Missing required file: {name}" for name in required
              if not (root / name).is_file()]
    if errors:
        return errors

    verifier = bundle_module(skill)
    if list(root.rglob("coding_standards-main.zip")):
        errors.append("Do not include coding_standards-main.zip; refer to the upstream repository")
    if verifier.verify(skill):
        errors.append("Standards bundle validation failed")

    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    front = re.match(r"\A---\n(.*?)\n---\n", text, re.DOTALL)
    if not front:
        errors.append("SKILL.md must start with YAML frontmatter")
    else:
        metadata = yaml.load(front.group(1), Loader=UniqueLoader)
        errors.extend(check_frontmatter(metadata, skill.name))
    if len(text.splitlines()) >= MAX_SKILL_LINES:
        errors.append(f"Keep SKILL.md under {MAX_SKILL_LINES} lines; move details to references")
    if len(text.encode("utf-8")) > MAX_SKILL_BYTES:
        errors.append(f"Keep SKILL.md under {MAX_SKILL_BYTES} bytes; move details to references")

    # agents/openai.yaml is optional Codex display metadata; validate it only when present.
    agent_path = skill / "agents/openai.yaml"
    if agent_path.exists():
        agent = yaml.load(agent_path.read_text(encoding="utf-8"), Loader=UniqueLoader)
        interface = agent.get("interface", {})
        for key in ("display_name", "short_description", "default_prompt"):
            if not isinstance(interface.get(key), str) or not interface[key].strip():
                errors.append(f"Missing agent interface value: {key}")
        if not 25 <= len(interface.get("short_description", "")) <= 64:
            errors.append("Agent short description must contain 25 to 64 characters")
        if "drupal-development" not in interface.get("default_prompt", ""):
            errors.append("Agent default prompt must mention drupal-development")
        for key in ("icon_small", "icon_large"):
            value = interface.get(key)
            if not isinstance(value, str) or not value:
                errors.append(f"Missing agent icon: {key}")
                continue
            icon = (skill / value).resolve()
            if not icon.is_relative_to(skill) or not icon.is_file():
                errors.append(f"Missing or escaping agent icon: {key}")

    # BaseLoader keeps GitHub's YAML 1.2 'on' key a string (SafeLoader uses 1.1).
    workflow_path = root / ".github/workflows/ci.yml"
    workflow = yaml.load(workflow_path.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
    if not {"push", "pull_request", "workflow_dispatch"}.issubset(workflow.get("on", {})):
        errors.append("CI must run on push, pull_request, and workflow_dispatch")
    if "pull_request_target" in workflow.get("on", {}):
        errors.append("Use pull_request for checks of contributed code")
    if workflow.get("permissions") != {"contents": "read"}:
        errors.append("CI must use read-only contents permission")
    job = workflow.get("jobs", {}).get("validate", {})
    versions = job.get("strategy", {}).get("matrix", {}).get("python-version", [])
    if not {"3.10", "3.13"}.issubset(versions):
        errors.append("CI must cover Python 3.10 and 3.13")
    steps = job.get("steps", [])
    commands = "\n".join(step.get("run", "") for step in steps)
    for command in ("-r requirements-dev.txt", "scripts/check_repository.py",
                    "unittest discover -s tests", "compileall"):
        if command not in commands:
            errors.append(f"CI is missing validation command: {command}")
    actions = [step["uses"] for step in steps if "uses" in step]
    if not {"actions/checkout", "actions/setup-python"}.issubset(
            action.split("@", 1)[0] for action in actions):
        errors.append("CI must check out source and set up Python")
    for action in actions:
        if not re.fullmatch(r"[\w.-]+/[\w./-]+@[0-9a-f]{40}", action):
            errors.append(f"Pin each CI action to a full commit hash: {action}")
    # Parse these files too, catching invalid or duplicate keys without changing originals.
    yaml.load((root / ".github/dependabot.yml").read_text(encoding="utf-8"), Loader=UniqueLoader)

    authored = [root / "README.md", root / "CONTRIBUTING.md", root / "AGENTS.md",
                root / "CHANGELOG.md", root / "SECURITY.md",
                root / "THIRD_PARTY_NOTICES.md", skill / "THIRD_PARTY_NOTICES.md"]
    authored += sorted((root / "docs").glob("*.md")) + sorted((root / "evals").glob("*.md"))
    for path in authored:
        for target in verifier.local_links(path.read_text(encoding="utf-8")):
            resolved = (path.parent / target).resolve()
            if not resolved.is_relative_to(root) or not resolved.exists():
                errors.append(f"Broken or escaping local link in {path.relative_to(root)}: {target}")
    if (root / "LICENSE").read_bytes() != (skill / "LICENSE").read_bytes():
        errors.append("Installed skill must carry the same MIT license as the repository")
    if not (root / "LICENSE").read_text(encoding="utf-8").startswith("MIT License\n"):
        errors.append("Root LICENSE must contain the MIT license")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    try:
        errors = check_repository(args.repo_root)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, BadZipFile,
            yaml.YAMLError) as error:
        errors = [str(error)]
    for error in errors:
        print(f"FAIL: {error}", file=sys.stderr)
    if errors:
        return 1
    print("PASS: skill metadata, icons, repository documentation, licenses, and CI configuration")
    return 0


if __name__ == "__main__":
    sys.exit(main())
