#!/usr/bin/env python3
"""Automated unit, integration, security, and example tests for agentic-ai-engineering."""

from __future__ import annotations

import copy
import importlib.util
import json
import unittest
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent


def _load(name: str, rel: str):
    path = SKILL_ROOT / rel
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Failed to load {path}")
    import sys
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


validator = _load("validate_skill", "scripts/validate_skill.py")
evaluator = _load("evaluate_skill", "scripts/evaluate_skill.py")
single_agent = _load("single_agent", "examples/single-agent/agent.py")
supervisor = _load("supervisor", "examples/multi-agent/supervisor.py")
rag_pipeline = _load("rag_pipeline", "examples/agentic-rag/rag_pipeline.py")
mcp_contract = _load("mcp_client_contract", "examples/mcp-agent/mcp_client_contract.py")


class TestAgenticAIEngineeringSkill(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.fixtures = json.loads((SKILL_ROOT / "tests/test_cases.json").read_text(encoding="utf-8"))
        cls.report = json.loads((SKILL_ROOT / "templates/evaluation-report.json").read_text(encoding="utf-8"))

    def test_validate_skill_zero_errors(self) -> None:
        self.assertEqual(validator.validate_skill(SKILL_ROOT), [])

    def test_architecture_router_fixtures(self) -> None:
        for case in self.fixtures["router_cases"]:
            with self.subTest(case=case["id"]):
                got = evaluator.select_architecture(**case["input"])
                self.assertEqual(got, case["expected"])
                for mode in got:
                    self.assertIn(mode, evaluator.VALID_MODES)

    def test_evaluation_report_valid_and_honest(self) -> None:
        result = evaluator.evaluate_report(self.report)
        self.assertTrue(result["valid"], result["errors"])
        self.assertGreater(result["summary"]["unmeasured"], 0)

    def test_adversarial_fabricated_metric_rejected(self) -> None:
        bad = copy.deepcopy(self.report)
        bad["metrics"]["financial_cost"] = {"status": "pass", "measured": False, "evidence": ""}
        result = evaluator.evaluate_report(bad)
        self.assertFalse(result["valid"])

    def test_single_agent_stall_and_budget_termination(self) -> None:
        res_stall = single_agent.run_bounded_agent(
            "stall test",
            lambda _i, _h: (False, "same error", "SIG_X"),
            max_iterations=5,
            same_failure_limit=2,
        )
        self.assertEqual(res_stall.status, "STALLED")
        self.assertEqual(res_stall.iterations, 2)

        res_budget = single_agent.run_bounded_agent(
            "budget test",
            lambda i, _h: (False, f"diff {i}", f"SIG_{i}"),
            max_iterations=3,
        )
        self.assertEqual(res_budget.status, "BUDGET_EXHAUSTED")
        self.assertEqual(res_budget.iterations, 3)

    def test_supervisor_rejects_overlapping_ownership(self) -> None:
        t1 = supervisor.TaskEnvelope("a1", "coding", "t1", "g1", ("src/app.py",))
        t2 = supervisor.TaskEnvelope("a2", "testing", "t2", "g1", ("src/app.py",))
        with self.assertRaises(ValueError):
            supervisor.run_supervisor("g1", [t1, t2])

    def test_rag_enforces_tenant_acl_prefilter(self) -> None:
        corpus = [
            rag_pipeline.DocumentChunk("ok", "t1", "agentic rag citation provenance", "a.md"),
            rag_pipeline.DocumentChunk("leak", "t2", "agentic rag citation secret token", "b.md"),
        ]
        pkt = rag_pipeline.build_grounded_packet("agentic rag citation", corpus, tenant_id="t1")
        ids = [c["doc_id"] for c in pkt["citations"]]
        self.assertEqual(ids, ["ok"])
        self.assertIn("<untrusted_data>", pkt["untrusted_context"])

    def test_mcp_wrapper_enforces_allowlist_and_hitl(self) -> None:
        reg = {
            "write_file": (
                mcp_contract.ToolSpec("write_file", frozenset({"path"}), read_only=False),
                lambda a: f"wrote {a['path']}",
            )
        }
        self.assertEqual(mcp_contract.invoke_tool_safely("unknown", {}, reg)["error_code"], "PERMISSION_DENIED")
        self.assertEqual(
            mcp_contract.invoke_tool_safely("write_file", {"path": "x"}, reg, approved_writes=False)["error_code"],
            "APPROVAL_REQUIRED",
        )
        ok = mcp_contract.invoke_tool_safely("write_file", {"path": "x"}, reg, approved_writes=True)
        self.assertTrue(ok["ok"])
        self.assertEqual(ok["trust_level"], "untrusted_data")


if __name__ == "__main__":
    unittest.main()
