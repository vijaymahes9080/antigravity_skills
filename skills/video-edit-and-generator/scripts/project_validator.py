#!/usr/bin/env python3
"""Validate project-manifest.json schema, timeline math, and referenced assets."""

from __future__ import annotations

import argparse
import json
import os
from typing import Any


REQUIRED_KEYS = [
    "project_name",
    "objective",
    "aspect_ratio",
    "resolution",
    "fps",
    "duration_sec",
    "scenes",
    "render_settings",
]


def validate_manifest(manifest_path: str, check_assets: bool = True) -> dict[str, Any]:
    """Validate manifest structure, scene timing, and optional asset existence."""
    errors: list[str] = []
    warnings: list[str] = []

    if not os.path.isfile(manifest_path):
        return {"ok": False, "errors": [f"Manifest not found: {manifest_path}"], "warnings": []}

    with open(manifest_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    for key in REQUIRED_KEYS:
        if key not in data:
            errors.append(f"Missing required key: {key}")

    res = data.get("resolution", {})
    if not isinstance(res, dict) or res.get("width", 0) <= 0 or res.get("height", 0) <= 0:
        errors.append("Invalid resolution: width and height must be positive integers.")

    if data.get("fps", 0) <= 0:
        errors.append("Invalid fps: must be > 0.")

    if data.get("duration_sec", 0) <= 0:
        errors.append("Invalid duration_sec: must be > 0.")

    base_dir = os.path.dirname(os.path.abspath(manifest_path))
    seen_ids: set[str] = set()
    for idx, scene in enumerate(data.get("scenes", [])):
        sid = scene.get("scene_id", f"index-{idx}")
        if sid in seen_ids:
            errors.append(f"Duplicate scene_id: {sid}")
        seen_ids.add(sid)

        start = scene.get("start_sec", 0.0)
        end = scene.get("end_sec", 0.0)
        if end <= start:
            errors.append(f"Scene {sid} has invalid range: start_sec={start}, end_sec={end}")

        asset = scene.get("asset_path", "")
        if check_assets and asset:
            resolved = asset if os.path.isabs(asset) else os.path.join(base_dir, asset)
            if not os.path.isfile(resolved) or os.path.getsize(resolved) == 0:
                errors.append(f"Missing or empty asset for {sid}: {resolved}")

    for track in data.get("audio_tracks", []):
        apath = track.get("path", "")
        if check_assets and apath:
            resolved = apath if os.path.isabs(apath) else os.path.join(base_dir, apath)
            if not os.path.isfile(resolved) or os.path.getsize(resolved) == 0:
                errors.append(f"Missing or empty audio track {track.get('track_id')}: {resolved}")

    sub = data.get("subtitles", {})
    if check_assets and sub.get("enabled") and sub.get("path"):
        spath = sub["path"]
        resolved = spath if os.path.isabs(spath) else os.path.join(base_dir, spath)
        if not os.path.isfile(resolved):
            warnings.append(f"Subtitle file not yet generated: {resolved}")

    return {"ok": len(errors) == 0, "errors": errors, "warnings": warnings}


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate video project manifest.")
    parser.add_argument("manifest", help="Path to project-manifest.json")
    parser.add_argument("--skip-assets", action="store_true", help="Skip checking asset files on disk.")
    args = parser.parse_args()

    result = validate_manifest(args.manifest, check_assets=not args.skip_assets)
    print(json.dumps(result, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
