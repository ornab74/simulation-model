from __future__ import annotations

from dataclasses import asdict, dataclass, field
from hashlib import sha256
import json
from typing import Any


LAYER_NAMES = (
    "sensorium",
    "signals",
    "objects",
    "states",
    "events",
    "goals",
    "plans",
    "causal_model",
    "meta_model",
    "identity",
)

EPISTEMIC_CLASSES = {
    "observed",
    "inferred",
    "counterfactual",
    "speculative",
    "unknown",
}


def canonical_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def digest(value: Any) -> str:
    return sha256(canonical_json(value).encode("utf-8")).hexdigest()


@dataclass(slots=True)
class EvidenceClaim:
    claim_id: str
    statement: str
    epistemic_class: str
    confidence: float
    source_ids: list[str] = field(default_factory=list)
    layer: str = "meta_model"

    def __post_init__(self) -> None:
        if self.epistemic_class not in EPISTEMIC_CLASSES:
            raise ValueError(f"unsupported epistemic class: {self.epistemic_class}")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be in [0, 1]")
        if self.layer not in LAYER_NAMES:
            raise ValueError(f"unsupported layer: {self.layer}")


@dataclass(slots=True)
class Hypothesis:
    hypothesis_id: str
    label: str
    probability: float
    phase: float = 0.0
    epistemic_class: str = "inferred"
    evidence_ids: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.probability < 0.0:
            raise ValueError("probability cannot be negative")
        if self.epistemic_class not in EPISTEMIC_CLASSES:
            raise ValueError(f"unsupported epistemic class: {self.epistemic_class}")


@dataclass(slots=True)
class EventEnvelope:
    index: int
    action: str
    arguments: dict[str, Any]
    logical_time: int
    parent_state_hash: str
    resulting_state_hash: str
    branch: str
    epistemic_class: str
    layer: str
    event_hash: str = ""

    def seal(self) -> "EventEnvelope":
        payload = asdict(self)
        payload["event_hash"] = ""
        self.event_hash = digest(payload)
        return self


@dataclass(slots=True)
class SurfaceState:
    schema_version: str
    map_id: str
    target: str
    profile: str
    mode: str
    seed: int
    logical_time: int = 0
    branch: str = "main"
    parent_state_hash: str = ""
    state_hash: str = ""
    entropy_policy: str = "balanced"
    entropy_bits: float = 0.0
    coherence: float = 1.0
    active_app: str | None = None
    open_windows: list[str] = field(default_factory=list)
    ui: dict[str, Any] = field(default_factory=dict)
    filesystem: dict[str, dict[str, Any]] = field(default_factory=dict)
    hypotheses: list[Hypothesis] = field(default_factory=list)
    claims: list[EvidenceClaim] = field(default_factory=list)
    layer_state: dict[str, dict[str, Any]] = field(
        default_factory=lambda: {name: {} for name in LAYER_NAMES}
    )
    provenance: dict[str, Any] = field(default_factory=dict)

    def payload(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["state_hash"] = ""
        return payload

    def seal(self) -> "SurfaceState":
        self.state_hash = digest(self.payload())
        return self

    def as_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, payload: dict[str, Any]) -> "SurfaceState":
        raw = dict(payload)
        raw["hypotheses"] = [Hypothesis(**item) for item in raw.get("hypotheses", [])]
        raw["claims"] = [EvidenceClaim(**item) for item in raw.get("claims", [])]
        return cls(**raw)

