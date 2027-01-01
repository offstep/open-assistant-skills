"""Fast structural checks for the skill registry (stdlib only)."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry.json"


class RegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(REGISTRY.read_text(encoding="utf-8"))
        cls.skills = cls.data["skills"]

    def test_unique_ids_and_paths(self):
        ids = [item["id"] for item in self.skills]
        paths = [item["path"] for item in self.skills]
        self.assertEqual(len(ids), len(set(ids)), "duplicate skill IDs")
        self.assertEqual(len(paths), len(set(paths)), "duplicate skill paths")

    def test_every_registry_entry_has_skill_file_and_valid_frontmatter(self):
        for item in self.skills:
            with self.subTest(skill=item["id"]):
                path = ROOT / item["path"]
                self.assertTrue(path.is_file(), f"missing {item['path']}")
                content = path.read_text(encoding="utf-8")
                match = re.match(r"^---\n(.*?)\n---\n", content, re.S)
                self.assertIsNotNone(match, "missing YAML frontmatter")
                frontmatter = match.group(1)
                self.assertRegex(frontmatter, r"(?m)^name:\s*\S")
                self.assertRegex(frontmatter, r"(?m)^description:\s*\S")
                name = re.search(r"(?m)^name:\s*(.+)$", frontmatter).group(1).strip().strip("\"'")
                self.assertEqual(name, item["id"])
                self.assertRegex(frontmatter, r"(?m)^version:\s*\d+\.\d+\.\d+")
                self.assertTrue(content.strip())

    def test_upstream_skills_have_provenance_and_license(self):
        for item in self.skills:
            if item.get("origin") != "adapted-upstream":
                continue
            with self.subTest(skill=item["id"]):
                folder = ROOT / "skills" / item["id"]
                self.assertTrue((folder / "LICENSE").is_file())
                self.assertTrue((folder / "UPSTREAM.md").is_file())
                self.assertTrue(item.get("upstream"))
                self.assertTrue(item.get("license"))

    def test_all_skill_files_are_registered(self):
        registered = {item["path"] for item in self.skills}
        actual = {str(path.relative_to(ROOT)) for path in (ROOT / "skills").glob("*/SKILL.md")}
        self.assertEqual(actual, registered, f"unregistered={actual-registered}, missing={registered-actual}")

    def test_registered_behavioral_cases_match_skill_ids(self):
        cases_path = ROOT / "tests" / "behavioral" / "cases.json"
        cases_data = json.loads(cases_path.read_text(encoding="utf-8"))
        cases = cases_data["cases"]
        case_ids = [case["id"] for case in cases]
        self.assertEqual(len(case_ids), len(set(case_ids)), "duplicate behavioral case IDs")
        registered = {item["id"]: item for item in self.skills}
        cases_by_skill = {}
        for case in cases:
            self.assertIn(case["skill"], registered, f"unknown skill in case {case['id']}")
            cases_by_skill.setdefault(case["skill"], set()).add(case["id"])
            self.assertTrue(case.get("must_contain"), f"missing positive assertions in {case['id']}")
            self.assertTrue(case.get("must_not_contain"), f"missing negative assertions in {case['id']}")
        for skill in self.skills:
            for case_id in skill.get("tests", []):
                self.assertIn(case_id, case_ids, f"missing behavioral case {case_id}")
                self.assertIn(case_id, cases_by_skill.get(skill["id"], set()))

    def test_scenario_plans_exist(self):
        scenarios = list((ROOT / "tests" / "scenarios").glob("*.md"))
        self.assertGreaterEqual(len(scenarios), 2)
        for path in scenarios:
            self.assertTrue(path.read_text(encoding="utf-8").strip())


    def test_batch_01_security_and_quality_regressions(self):
        """Guard against known defects found in the first ten-skill review."""
        root = ROOT / "skills"
        read = lambda skill: (root / skill / "SKILL.md").read_text(encoding="utf-8")

        ecommerce_ab = read("ab-testing-ecommerce")
        self.assertIn("45,000 visitors per variant", ecommerce_ab)
        self.assertIn("Google Optimize was discontinued", ecommerce_ab)
        self.assertNotIn("8,600 sessions per variant", ecommerce_ab)
        self.assertNotIn("Create a Google Optimize account", ecommerce_ab)

        pricing_ab = read("ab-testing-pricing")
        self.assertIn("function normalCDF", pricing_ab)
        self.assertIn("Invalid experiment counts", pricing_ab)
        self.assertIn("Variant weights must be positive and sum to 100", pricing_ab)
        self.assertNotIn("100 conversions per variant", pricing_ab)

        commerce_a11y = read("accessibility-commerce")
        self.assertIn("overlays are not substitutes", commerce_a11y)
        self.assertNotIn("AccessiBe", commerce_a11y)
        self.assertNotIn("EqualWeb", commerce_a11y)

        account_security = read("account-security")
        self.assertIn("do not strip plus-addressing", account_security)
        self.assertNotIn("strip `+` aliases", account_security)
        self.assertIn("maxAge: 30 * 60", account_security)

        ap = read("accounts-payable-management")
        self.assertIn("do not release payment automatically", ap)
        self.assertIn("maker-checker", ap)

        ar = read("accounts-receivable-automation")
        self.assertIn("payment state, disputes", ar)
        self.assertIn("request approval", ar)

        affiliate = read("affiliate-program")
        self.assertIn("const safePath", affiliate)
        self.assertIn("commissionAmountCents: commissionCents", affiliate)
        self.assertNotIn("res.redirect(req.query.redirect", affiliate)

        audit = read("agent-architecture-audit")
        self.assertIn("Default to a read-only audit", audit)
        self.assertIn("untrusted data", audit)
        self.assertIn("Do not print secret values", audit)

        evaluation = read("agent-eval")
        self.assertIn("A worktree is not a security boundary", evaluation)
        self.assertIn("network disabled by default", evaluation)


if __name__ == "__main__":
    unittest.main(verbosity=2)
