from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict
from pathlib import Path
from typing import Any
from uuid import NAMESPACE_URL, uuid5

from .entropy import coherence, retune, shannon_entropy
from .model import (
    EventEnvelope,
    EvidenceClaim,
    Hypothesis,
    LAYER_NAMES,
    SurfaceState,
    digest,
)
from .profiles import ProfileRegistry
from .store import SurfaceStore


MODES = {"behavioral", "architectural", "hybrid", "speculative"}
ENTROPY_POLICIES = {"conservative", "balanced", "exploratory"}


class WorldModelEngine:
    def __init__(self, home: Path, profile_dir: Path | None = None) -> None:
        self.store = SurfaceStore(home)
        self.registry = ProfileRegistry(profile_dir)

    def boot(
        self,
        target: str,
        *,
        profile: str | None = None,
        mode: str = "hybrid",
        entropy_policy: str = "balanced",
        seed: int = 0,
    ) -> SurfaceState:
        spec = self.registry.load(target)
        if mode not in MODES:
            raise ValueError(f"unsupported mode: {mode}")
        if entropy_policy not in ENTROPY_POLICIES:
            raise ValueError(f"unsupported entropy policy: {entropy_policy}")
        if spec["epistemic_status"] == "speculative" and mode != "speculative":
            raise ValueError(f"{target} must boot in speculative mode")
        selected_profile = profile or spec["default_profile"]
        if selected_profile not in spec["profiles"]:
            raise ValueError(f"profile {selected_profile!r} is not declared by {target}")
        map_id = str(
            uuid5(
                NAMESPACE_URL,
                f"worldmodel:{spec['id']}:{selected_profile}:{mode}:{seed}",
            )
        )
        hypotheses = [
            Hypothesis(**item)
            for item in deepcopy(spec.get("initial_hypotheses", []))
        ]
        hypotheses = retune(hypotheses, entropy_policy, seed)
        claims = [EvidenceClaim(**item) for item in deepcopy(spec.get("claims", []))]
        layer_state = {name: {} for name in LAYER_NAMES}
        layer_state["identity"] = {
            "target_name": spec["name"],
            "epistemic_status": spec["epistemic_status"],
            "rights_boundary": spec["rights_boundary"],
        }
        layer_state["objects"] = deepcopy(spec.get("objects", {}))
        layer_state["states"] = deepcopy(spec.get("initial_state", {}))
        layer_state["causal_model"] = deepcopy(spec.get("invariants", {}))
        state = SurfaceState(
            schema_version="0.2.0",
            map_id=map_id,
            target=spec["id"],
            profile=selected_profile,
            mode=mode,
            seed=seed,
            entropy_policy=entropy_policy,
            entropy_bits=shannon_entropy(hypotheses),
            coherence=coherence(hypotheses),
            ui=deepcopy(spec.get("ui", {})),
            filesystem=deepcopy(spec.get("filesystem", {})),
            hypotheses=hypotheses,
            claims=claims,
            layer_state=layer_state,
            provenance={
                "profile_digest": digest(spec),
                "source_manifest": spec.get("evidence_manifest", []),
                "generated_content_disclosure": True,
                "asset_policy": spec.get("asset_policy", "no-proprietary-assets"),
            },
        ).seal()
        self.store.save_state(state)
        self.store.create_branch("main", state)
        self._record(
            previous_hash="",
            state=state,
            action="boot",
            arguments={
                "target": target,
                "profile": selected_profile,
                "mode": mode,
                "entropy_policy": entropy_policy,
                "seed": seed,
            },
            epistemic_class=spec["epistemic_status"],
            layer="identity",
        )
        return state

    def current(self) -> SurfaceState:
        return self.store.load_state("HEAD")

    def interact(self, verb: str, value: str) -> SurfaceState:
        current = self.current()
        next_state = SurfaceState.from_dict(current.as_dict())
        next_state.parent_state_hash = current.state_hash
        next_state.logical_time += 1
        action = f"{verb}:{value}"
        epistemic_class = "inferred"
        layer = "events"

        if verb == "click" and value == "start-menu":
            next_state.ui["start_menu_open"] = True
            next_state.ui["focus"] = "start_menu"
        elif verb == "launch" and value == "windows-media-player":
            if not next_state.ui.get("start_menu_open"):
                next_state.ui["transition_warning"] = "launch occurred without open start menu"
            next_state.ui["start_menu_open"] = False
            next_state.active_app = "windows_media_player"
            if "windows_media_player" not in next_state.open_windows:
                next_state.open_windows.append("windows_media_player")
            next_state.ui["focus"] = "windows_media_player"
            next_state.ui["media_state"] = "stopped"
        elif verb == "open-file":
            if next_state.active_app != "windows_media_player":
                raise ValueError("open-file currently requires windows_media_player")
            file_meta = next_state.filesystem.get(value)
            if file_meta is None:
                epistemic_class = "speculative"
                file_meta = {
                    "kind": "media",
                    "status": "synthetic-placeholder",
                    "title": Path(value).name,
                }
                next_state.filesystem[value] = file_meta
            next_state.ui["media_path"] = value
            next_state.ui["media_title"] = file_meta.get("title", Path(value).name)
            next_state.ui["media_state"] = "playing"
            next_state.ui["focus"] = "windows_media_player"
        elif verb == "set":
            key, separator, raw = value.partition("=")
            if not separator or not key:
                raise ValueError("set expects key=value")
            next_state.ui[key] = raw
            epistemic_class = "counterfactual"
        else:
            raise ValueError(f"unsupported interaction: {action}")

        next_state.layer_state["events"]["last_action"] = action
        next_state.layer_state["states"]["ui"] = deepcopy(next_state.ui)
        next_state.hypotheses = retune(
            next_state.hypotheses,
            next_state.entropy_policy,
            next_state.seed + next_state.logical_time,
        )
        next_state.entropy_bits = shannon_entropy(next_state.hypotheses)
        next_state.coherence = coherence(next_state.hypotheses)
        next_state.seal()
        self.store.save_state(next_state)
        self.store.set_ref(f"branch-{next_state.branch}", next_state.state_hash)
        self._record(
            previous_hash=current.state_hash,
            state=next_state,
            action=action,
            arguments={"verb": verb, "value": value},
            epistemic_class=epistemic_class,
            layer=layer,
        )
        return next_state

    def save(self, name: str) -> str:
        return self.store.save_named_state(name, self.current())

    def load(self, name: str) -> SurfaceState:
        state = self.store.load_state(f"state-{name}")
        self.store.set_ref("HEAD", state.state_hash)
        return state

    def create_branch(self, name: str) -> SurfaceState:
        current = self.current()
        next_state = SurfaceState.from_dict(current.as_dict())
        next_state.parent_state_hash = current.state_hash
        next_state.branch = name
        next_state.logical_time += 1
        next_state.layer_state["meta_model"]["forked_from"] = current.branch
        next_state.seal()
        self.store.create_branch(name, next_state)
        self.store.set_ref("HEAD", next_state.state_hash)
        self._record(
            previous_hash=current.state_hash,
            state=next_state,
            action="branch:create",
            arguments={"name": name},
            epistemic_class="counterfactual",
            layer="meta_model",
        )
        return next_state

    def switch_branch(self, name: str) -> SurfaceState:
        state = self.store.load_state(f"branch-{name}")
        self.store.set_ref("HEAD", state.state_hash)
        return state

    def verify_replay(self) -> dict[str, Any]:
        events = self.store.list_events()
        problems: list[str] = []
        previous_event_hash = ""
        for expected_index, event in enumerate(events):
            if event.index != expected_index:
                problems.append(
                    f"event index discontinuity: expected {expected_index}, got {event.index}"
                )
            copied = EventEnvelope(**asdict(event))
            supplied_hash = copied.event_hash
            copied.event_hash = ""
            copied.seal()
            if copied.event_hash != supplied_hash:
                problems.append(f"event {event.index} hash mismatch")
            if event.index > 0 and not event.parent_state_hash:
                problems.append(f"event {event.index} has empty parent state")
            previous_event_hash = event.event_hash
        current = self.current()
        expected_state_hash = current.state_hash
        current.seal()
        if current.state_hash != expected_state_hash:
            problems.append("HEAD state hash mismatch")
        return {
            "verified": not problems,
            "event_count": len(events),
            "head": current.state_hash,
            "last_event": previous_event_hash,
            "problems": problems,
        }

    def _record(
        self,
        *,
        previous_hash: str,
        state: SurfaceState,
        action: str,
        arguments: dict[str, Any],
        epistemic_class: str,
        layer: str,
    ) -> None:
        event = EventEnvelope(
            index=len(self.store.list_events()),
            action=action,
            arguments=arguments,
            logical_time=state.logical_time,
            parent_state_hash=previous_hash,
            resulting_state_hash=state.state_hash,
            branch=state.branch,
            epistemic_class=epistemic_class,
            layer=layer,
        ).seal()
        self.store.append_event(event)

