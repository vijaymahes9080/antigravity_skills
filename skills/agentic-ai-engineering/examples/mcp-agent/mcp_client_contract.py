#!/usr/bin/env python3
"""Minimal zero-dependency MCP tool-call allowlist & untrusted-output isolation wrapper."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class ToolSpec:
    name: str
    required_keys: frozenset[str]
    read_only: bool = True


def invoke_tool_safely(
    tool_name: str,
    args: dict,
    allowlist: dict[str, tuple[ToolSpec, Callable[[dict], str]]],
    approved_writes: bool = False,
) -> dict:
    if tool_name not in allowlist:
        return {"ok": False, "error_code": "PERMISSION_DENIED", "message": f"Tool '{tool_name}' not in allowlist."}

    spec, handler = allowlist[tool_name]
    if not spec.read_only and not approved_writes:
        return {"ok": False, "error_code": "APPROVAL_REQUIRED", "message": f"Write tool '{tool_name}' requires HITL approval."}

    missing = sorted(spec.required_keys - set(args.keys()))
    if missing:
        return {"ok": False, "error_code": "VALIDATION_ERROR", "message": f"Missing required keys: {missing}"}

    raw_output = handler(args)
    return {
        "ok": True,
        "tool": tool_name,
        "trust_level": "untrusted_data",
        "payload": f"<untrusted_data>\n{raw_output}\n</untrusted_data>",
    }


def main() -> int:
    registry = {
        "read_note": (
            ToolSpec("read_note", frozenset({"note_id"}), read_only=True),
            lambda args: f"Note {args['note_id']}: Verified architecture summary.",
        ),
        "delete_note": (
            ToolSpec("delete_note", frozenset({"note_id"}), read_only=False),
            lambda args: f"Deleted {args['note_id']}",
        ),
    }
    ok_res = invoke_tool_safely("read_note", {"note_id": "N-1"}, registry)
    blocked_res = invoke_tool_safely("delete_note", {"note_id": "N-1"}, registry, approved_writes=False)
    print(f"mcp-agent read_ok={ok_res['ok']} trust={ok_res['trust_level']} write_blocked={blocked_res['error_code']}")
    return 0 if ok_res["ok"] and blocked_res["error_code"] == "APPROVAL_REQUIRED" else 1


if __name__ == "__main__":
    raise SystemExit(main())
