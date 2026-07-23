from __future__ import annotations

from dataclasses import asdict
import json
from pathlib import Path
import re
from typing import Any

from .model import EventEnvelope, SurfaceState, canonical_json, digest


SAFE_NAME = re.compile(r"^[A-Za-z0-9_.-]+$")


class SurfaceStore:
    def __init__(self, home: Path) -> None:
        self.home = home.resolve()
        self.objects = self.home / "objects"
        self.refs = self.home / "refs"
        self.events = self.home / "events"
        self.reports = self.home / "reports"
        self.contributions = self.home / "contributions"
        for directory in (
            self.objects,
            self.refs,
            self.events,
            self.reports,
            self.contributions,
        ):
            directory.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def _name(value: str) -> str:
        if not SAFE_NAME.fullmatch(value):
            raise ValueError(f"unsafe reference name: {value!r}")
        return value

    def write_object(self, payload: Any) -> str:
        object_id = digest(payload)
        path = self.objects / f"{object_id}.json"
        if not path.exists():
            path.write_text(canonical_json(payload) + "\n", encoding="utf-8")
        return object_id

    def read_object(self, object_id: str) -> dict[str, Any]:
        self._name(object_id)
        path = self.objects / f"{object_id}.json"
        return json.loads(path.read_text(encoding="utf-8"))

    def set_ref(self, name: str, object_id: str) -> None:
        safe = self._name(name)
        self._name(object_id)
        (self.refs / safe).write_text(object_id + "\n", encoding="utf-8")

    def get_ref(self, name: str) -> str:
        safe = self._name(name)
        return (self.refs / safe).read_text(encoding="utf-8").strip()

    def has_ref(self, name: str) -> bool:
        return (self.refs / self._name(name)).exists()

    def save_state(self, state: SurfaceState, ref: str = "HEAD") -> str:
        state.seal()
        object_id = state.state_hash
        path = self.objects / f"{object_id}.json"
        if not path.exists():
            path.write_text(canonical_json(state.as_dict()) + "\n", encoding="utf-8")
        self.set_ref(ref, object_id)
        return object_id

    def load_state(self, ref: str = "HEAD") -> SurfaceState:
        object_id = self.get_ref(ref)
        state = SurfaceState.from_dict(self.read_object(object_id))
        expected = state.state_hash
        state.seal()
        if state.state_hash != expected or object_id != expected:
            raise ValueError("state integrity verification failed")
        return state

    def append_event(self, event: EventEnvelope) -> None:
        event.seal()
        path = self.events / f"{event.index:08d}-{event.event_hash}.json"
        path.write_text(
            json.dumps(asdict(event), sort_keys=True, indent=2) + "\n",
            encoding="utf-8",
        )

    def list_events(self) -> list[EventEnvelope]:
        result: list[EventEnvelope] = []
        for path in sorted(self.events.glob("*.json")):
            result.append(EventEnvelope(**json.loads(path.read_text(encoding="utf-8"))))
        return result

    def save_named_state(self, name: str, state: SurfaceState) -> str:
        object_id = self.save_state(state, ref=f"state-{self._name(name)}")
        return object_id

    def create_branch(self, name: str, state: SurfaceState) -> str:
        branch = self._name(name)
        object_id = self.save_state(state, ref=f"branch-{branch}")
        return object_id

    def branch_names(self) -> list[str]:
        return sorted(
            path.name.removeprefix("branch-")
            for path in self.refs.glob("branch-*")
            if path.is_file()
        )
