from __future__ import annotations

from dataclasses import asdict
import json
from pathlib import Path
from typing import Any

from .engine import WorldModelEngine
from .model import SurfaceState, digest


def semantic_diff(before: Any, after: Any, path: str = "$") -> list[dict[str, Any]]:
    if type(before) is not type(after):
        return [{"path": path, "kind": "type_change", "before": before, "after": after}]
    if isinstance(before, dict):
        changes: list[dict[str, Any]] = []
        before_keys = set(before)
        after_keys = set(after)
        for key in sorted(before_keys - after_keys):
            changes.append(
                {"path": f"{path}.{key}", "kind": "remove", "before": before[key]}
            )
        for key in sorted(after_keys - before_keys):
            changes.append(
                {"path": f"{path}.{key}", "kind": "add", "after": after[key]}
            )
        for key in sorted(before_keys & after_keys):
            changes.extend(semantic_diff(before[key], after[key], f"{path}.{key}"))
        return changes
    if isinstance(before, list):
        if before == after:
            return []
        return [{"path": path, "kind": "list_change", "before": before, "after": after}]
    if before != after:
        return [{"path": path, "kind": "value_change", "before": before, "after": after}]
    return []


def build_proposal(
    engine: WorldModelEngine,
    *,
    base_ref: str,
    summary: str,
    evidence: list[str] | None = None,
    failing_before: list[str] | None = None,
    passing_after: list[str] | None = None,
    remaining_uncertainty: list[str] | None = None,
) -> Path:
    base = engine.store.load_state(base_ref)
    proposed = engine.current()
    if base.map_id != proposed.map_id:
        raise ValueError("base and proposed states belong to different maps")
    if base.state_hash == proposed.state_hash:
        raise ValueError("proposal has no state change")
    changes = semantic_diff(base.as_dict(), proposed.as_dict())
    proposal_id = digest(
        {
            "map_id": proposed.map_id,
            "base": base.state_hash,
            "proposed": proposed.state_hash,
            "summary": summary,
        }
    )
    replay = engine.verify_replay()
    payload = {
        "proposal_id": proposal_id,
        "map_id": proposed.map_id,
        "base_state": base.state_hash,
        "proposed_state": proposed.state_hash,
        "summary": summary,
        "evidence": evidence or [],
        "tests": {
            "failing_before": failing_before or [],
            "passing_after": passing_after or [],
        },
        "state_diff": {
            "change_count": len(changes),
            "changes": changes,
        },
        "replay": replay,
        "remaining_uncertainty": remaining_uncertainty or [],
        "generated_content_disclosure": True,
    }
    path = engine.store.contributions / f"{proposal_id}.json"
    path.write_text(json.dumps(payload, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    return path

