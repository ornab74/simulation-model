from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class ProfileRegistry:
    def __init__(self, profile_dir: Path | None = None) -> None:
        if profile_dir is None:
            profile_dir = Path(__file__).resolve().parents[2] / "profiles"
        self.profile_dir = profile_dir

    def names(self) -> list[str]:
        return sorted(path.stem for path in self.profile_dir.glob("*.json"))

    def load(self, name: str) -> dict[str, Any]:
        candidate = name.strip().lower().replace(" ", "_").replace("-", "_")
        path = self.profile_dir / f"{candidate}.json"
        if not path.exists():
            available = ", ".join(self.names())
            raise ValueError(f"unknown target {name!r}; available: {available}")
        return json.loads(path.read_text(encoding="utf-8"))

