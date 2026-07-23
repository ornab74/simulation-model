# WORLDMODEL

WORLDMODEL is an expanded, provenance-first reconstruction of the **Memoric Surface Terminal** concept: a terminal that can boot a persistent mapping surface for a software world, interact with it, save and replay its state, fork alternative timelines, and publish reviewable model-to-model contributions.

```text
./boot windows_xp --profile home_sp3
./boot gameboy_advance --mode architectural
./boot windows_12 --mode speculative
```

The included prototype is real software, but it is **not** a virtual machine, emulator, operating-system image, or proof that a generated world is historically exact. It is a deterministic research scaffold for combining evidence, typed state, causal transition hypotheses, uncertainty, interaction traces, provenance, and public review.

![Memoric Surface Terminal](assets/generated/worldmodel_memoric_surface_terminal_2026.png)

## What is in this repository

- `src/worldmodel/`: runnable Python terminal, state engine, entropy register, content-addressed store, replay verifier, and report builder.
- `profiles/`: evidence-bounded example targets for Windows XP, Game Boy Advance, and a clearly fictional Windows 12 counterfactual.
- `schemas/`: JSON Schemas for maps, events, states, evidence, and contributions.
- `prompts/`: the expanded instructional prompting map and machine-readable prompt-card matrices.
- `paper/`: a full research paper, bibliography, evaluation plan, and limitations.
- `archive/`: the recovered chronological prompts, original artifact manifest facts, image descriptions, and reconstruction notes.
- `research/`: the recovered “thinking model” / Chromatic Ribbon Safety notes and the new integration design.
- `assets/`: a new generated terminal visual plus records for the unavailable historical image bytes.
- `examples/`: deterministic interaction scripts, including the Start Menu and Windows Media Player sequence.
- `tests/`: standard-library tests for determinism, entropy behavior, persistence, branching, and reporting.

## Quick start

No runtime dependencies are required beyond Python 3.11+.

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -e .

worldmodel --home .worldmodel boot windows_xp \
  --profile home_sp3 \
  --mode hybrid \
  --entropy balanced \
  --seed 42

worldmodel --home .worldmodel interact click start-menu
worldmodel --home .worldmodel interact launch windows-media-player
worldmodel --home .worldmodel interact open-file MEMES/DRAMATIC_CHIPMUNK.MP4
worldmodel --home .worldmodel inspect
worldmodel --home .worldmodel state save xp-media-demo
worldmodel --home .worldmodel verify replay
worldmodel --home .worldmodel report build
```

Run the tests:

```bash
python -m unittest discover -s tests -v
```

## The core contract

Every boot declares:

1. target identity and epistemic status;
2. time period and hardware envelope;
3. behavioral, architectural, hybrid, or speculative mode;
4. evidence manifest and asset policy;
5. confidence and entropy policy;
6. state schema version and deterministic seed;
7. validation suite and publication policy.

Every claim is classified as one of:

- `observed`: directly supported by a declared source or captured trace;
- `inferred`: a model-supported interpretation with confidence;
- `counterfactual`: an alternative branch;
- `speculative`: a designed possibility, never presented as recovered fact;
- `unknown`: deliberately unresolved.

## Ten backing layers

| Layer | Name | Responsibility |
|---|---|---|
| L0 | Sensorium | Raw frames, events, bytes, timing, and observations |
| L1 | Signals | Parsed low-level features and device/UI signals |
| L2 | Objects | Entities, controls, files, windows, devices, and properties |
| L3 | States | System configuration and durable state variables |
| L4 | Events | Actions, transitions, messages, and causal ordering |
| L5 | Goals | User intent, task value, preferences, and constraints |
| L6 | Plans | Policies, procedures, schedules, and candidate action paths |
| L7 | Causal Model | Mechanisms, invariants, counterfactuals, and transition laws |
| L8 | Meta-Model | Model disagreement, calibration, failure memory, and repair |
| L9 | Identity | Target identity, self/world boundary, rights, and disclosure |

The rendering contract is:

```math
\mathrm{frame}_t = R(S_t, V_t, C_t)
```

and state evolves as:

```math
S_{t+1}=T(S_t,a_t,\Delta t,\rho_t)
```

where `rho_t` is a classical, quantum-inspired uncertainty register. “Quantum-inspired” here means an amplitude-like weighted hypothesis ensemble with phase tags and entropy control. It does **not** claim quantum speedup, nonlocal information access, or execution on quantum hardware.

## Rights and clean-room boundary

This repository includes no Windows binaries, ROMs, firmware, proprietary media, copyrighted desktop assets, or decryption/circumvention tools. The profiles are metadata and behavioral research examples. Supply only material you have the right to analyze. A future adapter may connect to a lawful emulator or VM, but that is outside this package.

## Historical recovery status

The source conversation’s private page was not downloadable in the build environment. The preserved conversation index recovered the exact source prompts, filenames, original manual checksum, card counts, command grammar, boot contract, known image descriptions, and several schema details. Those facts live in `archive/`.

The historical binary/image bytes and complete historical 50,000-word manual were not directly recoverable. This repository therefore:

- preserves their names, IDs, descriptions, checksum facts, and provenance;
- never mislabels reconstructed text as byte-identical;
- supplies a new, larger prompting map and card matrix;
- adds a runnable engine, tests, schemas, paper, and new visual.

See `archive/RECOVERY_STATUS.md` for the exact boundary.

## License

Code and original documentation in this reconstruction are released under GPL-3. Historical artifact descriptions remain factual metadata. Third-party names and marks belong to their owners.

