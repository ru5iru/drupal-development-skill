"""Keep the evaluation fixture and its expected findings consistent."""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVALS = ROOT / "evals"


class EvalFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.expected = json.loads((EVALS / "expected-findings.json").read_text(encoding="utf-8"))
        cls.fixture = ROOT / cls.expected["fixture"]

    def test_fixture_exists(self):
        self.assertTrue(self.fixture.is_dir())

    def test_finding_ids_are_unique(self):
        ids = [finding["id"] for finding in self.expected["findings"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_every_seeded_violation_is_present(self):
        for finding in self.expected["findings"]:
            with self.subTest(finding=finding["id"]):
                text = (self.fixture / finding["file"]).read_text(encoding="utf-8")
                self.assertTrue(re.search(finding["pattern"], text, re.MULTILINE),
                                f"{finding['id']} not found in {finding['file']}")

    def test_cited_sources_exist(self):
        for finding in self.expected["findings"]:
            with self.subTest(finding=finding["id"]):
                self.assertTrue((ROOT / finding["source"]).is_file(), finding["source"])

    def test_decoy_files_have_no_seeded_violation(self):
        for decoy in self.expected["decoy_files"]:
            text = (self.fixture / decoy).read_text(encoding="utf-8")
            for finding in self.expected["findings"]:
                with self.subTest(decoy=decoy, finding=finding["id"]):
                    self.assertIsNone(re.search(finding["pattern"], text, re.MULTILINE))

    def test_every_fixture_source_file_is_covered(self):
        covered = {finding["file"] for finding in self.expected["findings"]} | set(
            self.expected["decoy_files"])
        sources = {p.relative_to(self.fixture).as_posix()
                   for p in self.fixture.rglob("*") if p.suffix in {".php", ".js"}}
        self.assertEqual(sources - covered, set())


if __name__ == "__main__":
    unittest.main()
