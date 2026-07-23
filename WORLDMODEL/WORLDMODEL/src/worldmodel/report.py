from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path

from .engine import WorldModelEngine


def build_report(engine: WorldModelEngine) -> Path:
    state = engine.current()
    verification = engine.verify_replay()
    events = engine.store.list_events()
    path = engine.store.reports / f"{state.map_id}-{state.branch}.md"
    claims = "\n".join(
        f"- `{claim.epistemic_class}` ({claim.confidence:.2f}) "
        f"[{claim.layer}] {claim.statement}"
        for claim in state.claims
    ) or "- No claims declared."
    timeline = "\n".join(
        f"- t={event.logical_time} `{event.action}` → `{event.resulting_state_hash[:16]}` "
        f"({event.epistemic_class})"
        for event in events
        if event.branch == state.branch
    )
    hypotheses = "\n".join(
        f"- {item.label}: {item.probability:.4f}, phase={item.phase:.4f}, "
        f"class={item.epistemic_class}"
        for item in state.hypotheses
    )
    content = f"""# World-Model Surface Report

Generated: {datetime.now(timezone.utc).isoformat()}

## Identity

- Map ID: `{state.map_id}`
- Target: `{state.target}`
- Profile: `{state.profile}`
- Mode: `{state.mode}`
- Branch: `{state.branch}`
- Logical time: `{state.logical_time}`
- State hash: `{state.state_hash}`
- Parent state: `{state.parent_state_hash or "ROOT"}`

## Epistemic status

This is a generated mapping surface, not a claim that the target has been
perfectly recovered and not a substitute for a lawful emulator or virtual
machine. Observed, inferred, counterfactual, speculative, and unknown claims are
kept distinct.

{claims}

## Dynamic register

- Entropy policy: `{state.entropy_policy}`
- Shannon entropy: `{state.entropy_bits:.6f}` bits
- Phase coherence score: `{state.coherence:.6f}`

{hypotheses}

## Interaction timeline

{timeline}

## Current UI state

```json
{json.dumps(state.ui, sort_keys=True, indent=2)}
```

## Replay verification

```json
{json.dumps(verification, sort_keys=True, indent=2)}
```

## Provenance

```json
{json.dumps(state.provenance, sort_keys=True, indent=2)}
```
"""
    path.write_text(content, encoding="utf-8")
    return path

