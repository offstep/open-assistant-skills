"""Fail-closed integrity checks for registry metadata and lifecycle promotions.

These checks validate evidence metadata; they do not execute or certify model behavior.
"""
import json
import re
import unittest
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry.json"
BEHAVIORAL_CASES = ROOT / "tests" / "behavioral" / "cases.json"
VALID_STATUSES = {"proposed", "reviewed", "tested", "accepted", "rejected", "deprecated"}
IMPORTED_ORIGINS = {"curated-import", "upstream-import", "adapted-upstream"}
VALID_ORIGINS = IMPORTED_ORIGINS | {"original"}
SEMVER = re.compile(r"^\\d+\\.\\d+\\.\\d+$")
KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SHA1 = re.compile(r"^[0-9a-f]{40}$")
RFC3339 = re.compile(r"^\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}(?:\\.\\d+)?(?:Z|[+-]\\d{2}:\\d{2})$")


class RegistryIntegrityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(REGISTRY.read_text(encoding="utf-8"))
        cls.skills = cls.data["skills"]
        cls.policy = cls.data["policy"]
        cls.cases = json.loads(BEHAVIORAL_CASES.read_text(encoding="utf-8"))["cases"]
        cls.cases_by_id = {case["id"]: case for case in cls.cases}

    def test_policy_is_fail_closed_and_statuses_are_unique(self):
        self.assertEqual(self.policy.get("defaultStatus"), "proposed")
        statuses = self.policy.get("statuses", [])
        self.assertEqual(len(statuses), len(set(statuses)))
        self.assertEqual(set(statuses), VALID_STATUSES)
        self.assertIs(self.policy.get("requiresProvenance"), True)
        self.assertIs(self.policy.get("skillsCannotGrantAuthority"), True)
        self.assertIs(self.policy.get("requiresHumanApprovalForExternalActions"), True)

    def test_entries_have_unique_identity_and_safe_canonical_paths(self):
        ids = [item["id"] for item in self.skills]
        self.assertEqual(len(ids), len(set(ids)), "duplicate skill IDs")
        for item in self.skills:
            with self.subTest(skill=item.get("id")):
                skill_id = item["id"]
                self.assertRegex(skill_id, KEBAB)
                self.assertTrue(item.get("name"))
                self.assertRegex(item.get("version", ""), SEMVER)
                self.assertIn(item.get("status"), VALID_STATUSES)
                self.assertIn(item.get("risk"), {"low", "medium", "high"})
                self.assertTrue(item.get("category"))
                self.assertEqual(item.get("path"), f"skills/{skill_id}/SKILL.md")
                path = PurePosixPath(item["path"])
                self.assertFalse(path.is_absolute())
                self.assertNotIn("..", path.parts)
                self.assertTrue((ROOT / item["path"]).is_file(), "registered skill file is missing")

    def test_origin_provenance_and_license_are_consistent(self):
        for item in self.skills:
            with self.subTest(skill=item["id"]):
                origin = item.get("origin")
                self.assertIn(origin, VALID_ORIGINS)
                if origin in IMPORTED_ORIGINS:
                    self.assertTrue(item.get("upstream"), "imported skill needs an upstream URL")
                    self.assertTrue(item.get("upstream", "").startswith("https://"))
                    self.assertTrue(item.get("license"), "imported skill needs its upstream license")
                if origin == "adapted-upstream":
                    folder = ROOT / "skills" / item["id"]
                    self.assertTrue((folder / "LICENSE").is_file())
                    self.assertTrue((folder / "UPSTREAM.md").is_file())

    def test_behavioral_case_references_are_unique_and_owned_by_skill(self):
        case_ids = [case["id"] for case in self.cases]
        self.assertEqual(len(case_ids), len(set(case_ids)), "duplicate behavioral case IDs")
        for case in self.cases:
            self.assertTrue(case.get("skill"))
            self.assertTrue(case.get("task"))
            self.assertTrue(case.get("must_contain"))
            self.assertTrue(case.get("must_not_contain"))
        for item in self.skills:
            refs = item.get("tests")
            with self.subTest(skill=item["id"]):
                self.assertIsInstance(refs, list)
                self.assertEqual(len(refs), len(set(refs)), "duplicate test references")
                for case_id in refs:
                    self.assertIn(case_id, self.cases_by_id, f"unknown behavioral case {case_id}")
                    self.assertEqual(self.cases_by_id[case_id]["skill"], item["id"])

    def test_tested_and_accepted_promotions_require_execution_evidence(self):
        for item in self.skills:
            if item["status"] not in {"tested", "accepted"}:
                continue
            with self.subTest(skill=item["id"]):
                validation = item.get("validation")
                self.assertIsInstance(validation, dict, "promotion requires a validation evidence object")
                self.assertRegex(validation.get("evaluated_at", ""), RFC3339)
                self.assertRegex(validation.get("commit", ""), SHA1)
                self.assertTrue(validation.get("runner"), "record the host/runtime and version")
                passed = validation.get("passed_case_ids")
                self.assertIsInstance(passed, list)
                self.assertGreaterEqual(len(passed), 3, "at least positive, negative, and edge-case coverage is required")
                self.assertEqual(len(passed), len(set(passed)))
                self.assertEqual(set(passed), set(item.get("tests", [])), "all registered cases must have passed")
                self.assertTrue(all(case_id in self.cases_by_id for case_id in passed))
                report = validation.get("report", "")
                report_path = PurePosixPath(report)
                self.assertTrue(report.startswith("docs/evaluations/"))
                self.assertFalse(report_path.is_absolute())
                self.assertNotIn("..", report_path.parts)
                self.assertTrue((ROOT / report).is_file(), "evaluation report must be committed")

    def test_accepted_promotion_requires_explicit_human_approval(self):
        for item in self.skills:
            if item["status"] != "accepted":
                continue
            with self.subTest(skill=item["id"]):
                approval = item.get("approval")
                self.assertIsInstance(approval, dict)
                self.assertTrue(approval.get("approved_by"))
                self.assertRegex(approval.get("approved_at", ""), RFC3339)
                self.assertTrue(approval.get("scope"), "approval must name its intended runtime/use scope")


if __name__ == "__main__":
    unittest.main()
