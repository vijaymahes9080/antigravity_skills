#!/usr/bin/env python3
"""Automated unit, integration, regression, and adversarial tests for unified-ai-engineering."""

from __future__ import annotations

import copy
import importlib.util
import json
import unittest
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent


def _load_module(name: str, rel_path: str):
    path = SKILL_ROOT / rel_path
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load module: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


validator = _load_module("validate_skill", "scripts/validate_skill.py")
evaluator = _load_module("evaluate", "scripts/evaluate.py")


class TestUnifiedAIEngineeringSkill(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.cases = json.loads((SKILL_ROOT / "tests/test_cases.json").read_text(encoding="utf-8"))
        cls.template_report = json.loads(
            (SKILL_ROOT / "templates/evaluation-report.json").read_text(encoding="utf-8")
        )

    def test_validate_skill_passes_with_zero_errors(self) -> None:
        errors = validator.validate_skill(SKILL_ROOT)
        self.assertEqual(errors, [], f"Unexpected validation errors: {errors}")

    def test_frontmatter_name_matches_directory(self) -> None:
        fm = validator.parse_frontmatter((SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8"))
        self.assertEqual(fm["name"], SKILL_ROOT.name)
        self.assertTrue(len(fm["description"].split()) <= 120)

    def test_router_cases_from_fixtures(self) -> None:
        for case in self.cases["router_cases"]:
            if "input" not in case:
                continue
            with self.subTest(case=case["id"]):
                actual = evaluator.route_task(**case["input"])
                self.assertEqual(actual, case["expected_modes"])
                for mode in actual:
                    self.assertIn(mode, evaluator.VALID_MODES)

    def test_template_evaluation_report_is_valid_and_honest(self) -> None:
        result = evaluator.evaluate_report(self.template_report)
        self.assertTrue(result["valid"], f"Report errors: {result['errors']}")
        self.assertEqual(result["summary"]["measured_fail"], 0)
        self.assertEqual(result["summary"]["tier_measured"], 0)
        self.assertEqual(result["summary"]["tier_unmeasured"], 5)

    def test_adversarial_rejects_fabricated_unmeasured_pass(self) -> None:
        adv_case = next(c for c in self.cases["router_cases"] if c["id"] == "TC-ADV-05")
        bad_report = copy.deepcopy(self.template_report)
        bad_report["metrics"]["latency"] = adv_case["invalid_report_metric"]
        result = evaluator.evaluate_report(bad_report)
        self.assertFalse(result["valid"])
        self.assertTrue(any("latency" in err for err in result["errors"]))

    def test_adversarial_rejects_measured_pass_without_evidence(self) -> None:
        bad_report = copy.deepcopy(self.template_report)
        bad_report["metrics"]["security"] = {
            "status": "pass",
            "measured": True,
            "evidence": "",
        }
        result = evaluator.evaluate_report(bad_report)
        self.assertFalse(result["valid"])
        self.assertTrue(any("lacks evidence" in err for err in result["errors"]))

    def test_security_invariants_present_in_templates_and_docs(self) -> None:
        plan = json.loads((SKILL_ROOT / "templates/execution-plan.json").read_text(encoding="utf-8"))
        self.assertIs(plan["loop_policy"]["allow_goal_weakening"], False)
        self.assertGreater(plan["budgets"]["max_iterations"], 0)
        self.assertGreater(plan["budgets"]["same_failure_signature_limit"], 0)

        ctx = json.loads((SKILL_ROOT / "templates/context-contract.json").read_text(encoding="utf-8"))
        self.assertIs(ctx["trust_separation"]["enforce_delimiter_isolation"], True)

        sec_md = (SKILL_ROOT / "references/security.md").read_text(encoding="utf-8")
        for owasp_id in ("LLM01:2025", "LLM02:2025", "LLM06:2025", "LLM10:2025"):
            self.assertIn(owasp_id, sec_md)


if __name__ == "__main__":
    unittest.main()
