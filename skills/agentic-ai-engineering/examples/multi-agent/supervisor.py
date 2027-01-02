#!/usr/bin/env python3
"""Minimal zero-dependency Supervisor-Worker example enforcing disjoint ownership & typed envelopes."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class TaskEnvelope:
    agent_id: str
    role: str
    task_id: str
    parent_goal_id: str
    owned_paths: tuple[str, ...]
    status: str = "pending"
    evidence_refs: list[str] = field(default_factory=list)
    verification_status: str = "unverified"


def validate_disjoint_ownership(tasks: list[TaskEnvelope]) -> None:
    seen: dict[str, str] = {}
    for task in tasks:
        for path in task.owned_paths:
            if path in seen:
                raise ValueError(
                    f"Ownership conflict on '{path}' between '{seen[path]}' and '{task.task_id}'"
                )
            seen[path] = task.task_id


def run_supervisor(parent_goal_id: str, tasks: list[TaskEnvelope]) -> dict:
    validate_disjoint_ownership(tasks)
    completed: list[dict] = []
    for task in tasks:
        if task.parent_goal_id != parent_goal_id:
            raise ValueError(f"Task '{task.task_id}' belongs to mismatched goal '{task.parent_goal_id}'")
        task.status = "completed"
        task.evidence_refs.append(f"verified://{task.task_id}")
        task.verification_status = "pass"
        completed.append(
            {
                "task_id": task.task_id,
                "agent_id": task.agent_id,
                "owned_paths": list(task.owned_paths),
                "status": task.status,
                "verification_status": task.verification_status,
            }
        )
    return {"parent_goal_id": parent_goal_id, "completed_count": len(completed), "tasks": completed}


def main() -> int:
    goal = "goal-demo-001"
    plan = [
        TaskEnvelope("agent-research", "research", "t-1", goal, ("docs/research.md",)),
        TaskEnvelope("agent-impl", "coding", "t-2", goal, ("src/service.py",)),
        TaskEnvelope("agent-test", "testing", "t-3", goal, ("tests/test_service.py",)),
    ]
    summary = run_supervisor(goal, plan)
    print(f"multi-agent supervisor completed={summary['completed_count']} goal={summary['parent_goal_id']}")
    return 0 if summary["completed_count"] == 3 else 1


if __name__ == "__main__":
    raise SystemExit(main())
