"""Check the release archive builder."""

import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_release  # noqa: E402


class ReleaseTests(unittest.TestCase):
    def test_archive_contains_only_the_skill_with_a_single_root(self):
        with tempfile.TemporaryDirectory() as directory:
            target = build_release.build(directory)
            self.assertEqual(target.name, f"drupal-development-{build_release.skill_version()}.zip")
            with zipfile.ZipFile(target) as archive:
                names = archive.namelist()
        self.assertIn("drupal-development/SKILL.md", names)
        self.assertIn("drupal-development/LICENSE", names)
        self.assertTrue(all(name.startswith("drupal-development/") for name in names))
        self.assertFalse([n for n in names if "__pycache__" in n or n.endswith(".pyc")])
        self.assertFalse([n for n in names if n.startswith("drupal-development/tests")])

    def test_archive_is_reproducible(self):
        with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
            self.assertEqual(build_release.build(first).read_bytes(),
                             build_release.build(second).read_bytes())

    def test_tag_must_match_version(self):
        self.assertEqual(build_release.main(["--output", tempfile.gettempdir(), "--check-tag", "v0.0.0"]), 1)


if __name__ == "__main__":
    unittest.main()
