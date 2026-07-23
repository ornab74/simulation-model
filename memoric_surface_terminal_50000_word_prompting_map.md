# Memoric Surface Terminal

## A 50,000-Word Instructional Prompting Map for Bootable World-Model Mapping Surfaces



> **Status:** speculative research and systems-design manual  
> **Execution model:** classical computation using quantum-inspired state mathematics  
> **Primary interface:** a terminal that boots, evolves, saves, retrieves, validates, and publishes simulated world-model surfaces  
> **Example commands:** `./boot windows_xp`, `./boot gameboy_advance`, `./boot windows_12_speculative`  
> **Safety and legality:** this method models behavior and architecture. It does not require proprietary binaries, firmware, ROMs, product keys, confidential source code, or unauthorized network access.

## Abstract

The Memoric Surface Terminal is a proposed interface for commanding a generative world model to construct an operationally coherent computing environment rather than merely render a sequence of convincing images. A user types a boot command naming an operating system, console, machine, imagined platform, or future interface. The terminal interprets that command as a request to instantiate a persistent mapping surface composed of hardware assumptions, boot stages, scheduler behavior, memory state, storage state, device buses, graphics composition, input semantics, application rules, temporal continuity, causal invariants, and uncertainty registers.

The design rejects a simple “retrieve a previous frame” model of memory. A booted environment is represented as a continuously constrained possibility field. Every interaction deposits evidence into coupled surfaces. The simulator maintains several competing hypotheses when evidence is incomplete, collapses only where action requires a definite choice, records contradictions instead of averaging them away, and stores state in a repository format that other models and researchers can inspect, reproduce, extend, fork, and improve through pull requests.

The terminal is not an emulator unless a particular backend supplies exact execution. It is not a screenshot generator, because pixels are only one projection of the state. It is not an unrestricted hallucination engine, because every generated component must declare evidence, assumptions, confidence, invariants, and tests. It is best understood as a **world-model operating laboratory**: a shell over a dynamic register, a surface compiler, a state ledger, a validation harness, and an open contribution protocol.

This manual is a prompting map. It explains how an operator, orchestration model, evaluator model, and contributor model should speak to the system. It provides command grammar, boot contracts, module prompts, entropy policies, verification loops, state schemas, repository conventions, report templates, and hundreds of reusable prompt cards. The examples include a behavioral reconstruction of Windows XP, a clean-room architectural simulation of a Game Boy Advance-like handheld, and a clearly labeled speculative Windows 12 environment.

## Source Inversion

The immediate conceptual starting point is a real-time world model whose recent attention window forgets scenes after they leave working memory. A practical episodic system can archive evicted key/value states, index them by camera pose, and reinsert a small number of relevant memories into the active window. That mechanism demonstrates a powerful engineering lesson: long-term continuity can be added around an unchanged model, and recall can be cue-driven rather than obtained by widening the entire context.

The Memoric Surface Terminal accepts that lesson but inverts the storage unit. A camera-indexed episode is useful for returning to a place, yet a booted computer also requires persistent objects, hidden processes, timers, files, sockets, device state, permissions, causal history, and abstract rules. Therefore the terminal archives not only visual episodes but structured constraints. Camera pose becomes one cue among many. Other cues include process identity, filesystem path, device address, window identifier, application state, event sequence, dependency graph, user intent, and unresolved contradiction.

The resulting system is not “a longer movie memory.” It is a layered, queryable world state capable of rendering a movie, exposing a terminal, answering introspection queries, executing simulated actions, and publishing its own evidence and uncertainty.



## 1. Operating Thesis

A boot command is treated as a request to construct a **causally inhabitable system**. The terminal must not jump directly from a product name to a photorealistic desktop. It first builds a backing model. That backing model includes the entities that would have to exist for the visible surface to behave consistently: firmware transitions, storage devices, memory regions, processes, windows, event queues, user accounts, drivers, services, files, clocks, and external peripherals.

The visible screen is generated from backing state:

\[
\text{frame}_t = \mathcal{R}\left(\mathcal{S}_t,\mathcal{V}_t,\mathcal{C}_t\right),
\]

where \(\mathcal{S}_t\) is operational state, \(\mathcal{V}_t\) is the selected viewpoint or interface projection, and \(\mathcal{C}_t\) contains rendering conditions. Input changes the backing state before a new frame is rendered:

\[
\mathcal{S}_{t+1} = \mathcal{T}\left(\mathcal{S}_t, a_t, \Delta t, \rho_t\right).
\]

The dynamic register \(\rho_t\) carries uncertainty and alternative interpretations. The transition function \(\mathcal{T}\) must respect invariants declared by each subsystem. For example, a file cannot appear in a directory without a creation, extraction, installation, restoration, or synchronization event. A process cannot own a window before it has been created. A handheld game cannot advance its internal state while the simulation clock is paused unless the profile explicitly models an independent real-time clock.

The terminal therefore operates through four verbs:

1. **Boot:** instantiate a surface from a profile, evidence pack, and assumption policy.
2. **Interact:** apply actions to state through declared transition rules.
3. **Remember:** preserve state, uncertainty, provenance, and branch history.
4. **Publish:** export a reproducible map that others can review and extend.

The core quality criterion is not visual resemblance by itself. It is the ratio of satisfied constraints to invented unsupported behavior over long interaction horizons.


## 2. Terminal Command Grammar

The shell syntax should be human-readable, scriptable, and explicit about epistemic status. A recommended grammar is:

```text
./boot <target>
  [--profile <profile-id>]
  [--evidence <path-or-manifest>]
  [--mode behavioral|architectural|hybrid|speculative]
  [--fidelity low|medium|high|forensic]
  [--entropy conservative|balanced|exploratory]
  [--seed <integer>]
  [--state <state-id>]
  [--publish <repository>]
  [--offline]
  [--no-proprietary-assets]
```

Examples:

```text
./boot windows_xp --mode behavioral --fidelity high --no-proprietary-assets
./boot gameboy_advance --mode architectural --profile clean-room-handheld
./boot windows_12_speculative --mode speculative --entropy exploratory
```

The command parser should normalize names but never silently change the epistemic category. `windows_12_speculative` must remain labeled speculative. If the user types a future or nonexistent target without a mode, the system should infer a speculative request and prominently mark that inference.

Supporting commands:

```text
./inspect surface
./inspect process <pid>
./inspect device <device-id>
./inspect memory <region>
./inspect file <path>
./trace event <event-id>
./branch create <name>
./branch switch <name>
./branch merge <source> --strategy evidence-weighted
./state save <label>
./state load <state-id>
./state diff <left> <right>
./verify invariants
./verify replay
./report build
./publish map
./contribute checkout <map-id>
./contribute propose <change-id>
```

A command returns both user-facing output and a machine-readable event envelope. The envelope records command text, normalized intent, affected entities, evidence used, hypotheses modified, entropy before and after, invariant checks, state hash, and publication status.

The shell must distinguish a simulated command from a host command. A booted Windows XP surface may display `C:\>` and accept commands inside the simulation, while the Memoric host remains in a separate namespace. A clear prompt marker prevents accidental confusion:

```text
MST> ./boot windows_xp
XP[C:\]> dir
MST> ./inspect process 412
```


## 3. Boot Contract

Every boot profile must satisfy a contract before visual generation begins. The contract is a structured declaration of what the model claims to simulate and what it does not claim.

Required fields include target identity, target status, time period, hardware envelope, execution mode, asset policy, evidence manifest, confidence policy, state schema version, deterministic seed policy, and validation suite.

A behavioral profile aims to reproduce externally observable interactions without claiming internal implementation fidelity. An architectural profile models internal components and transitions, but may use clean-room abstractions. A hybrid profile combines verified public architecture with behaviorally inferred components. A speculative profile creates a future or fictional system and must not present generated design decisions as facts.

The boot contract also declares **non-goals**. For a Windows XP-like profile, non-goals may include executing Microsoft binaries, reproducing copyrighted artwork exactly, bypassing licensing, or claiming source-level accuracy. For a Game Boy Advance-like profile, non-goals include distributing BIOS images or commercial ROMs. The world model can still construct a coherent backing surface using public documentation, clean-room interfaces, test programs, synthetic assets, and abstracted timing.

Before boot completion, the system runs a contract audit:

```text
contract.target_resolved == true
contract.mode_declared == true
contract.asset_policy_valid == true
contract.evidence_manifest_present == true
contract.state_schema_valid == true
contract.validation_plan_present == true
```

A failed audit does not necessarily abort all work. The terminal may enter `DEGRADED_BOOT`, where it can construct a clearly marked exploratory surface while refusing claims of high fidelity.

The contract is stored inside the published map so that a downstream contributor cannot mistake a speculative layer for a verified one.


## 4. Surface Topology

A mapping surface is a graph of coupled state domains rather than one monolithic latent tensor. The recommended top-level domains are:

\[
\mathcal{M}_t =
\{
H_t,F_t,K_t,P_t,R_t,D_t,S_t,G_t,I_t,N_t,A_t,U_t,Q_t
\}.
\]

Here \(H_t\) models hardware, \(F_t\) firmware, \(K_t\) kernel and privileged services, \(P_t\) processes, \(R_t\) memory and registers, \(D_t\) devices, \(S_t\) storage, \(G_t\) graphics and display composition, \(I_t\) input, \(N_t\) network state, \(A_t\) applications, \(U_t\) user and policy state, and \(Q_t\) uncertainty and hypothesis structure.

Each entity has:

```yaml
id: stable identifier
type: ontology type
state: current values
history: event references
constraints: invariants
dependencies: incoming and outgoing edges
evidence: source references
confidence: calibrated estimate
branch_scope: branches where entity exists
render_projections: views capable of exposing it
```

The graph supports local updates. Clicking a Start button should not force the model to regenerate every unrelated device. The input event enters the GUI event queue, changes menu state, creates or reveals windows, and updates only affected render projections.

The surface also supports hidden continuation. A process can keep running when its window is occluded. A disk operation can complete while the camera or viewport is elsewhere. An audio timer can advance without visible pixels. This hidden state is essential to making the environment feel operational rather than cinematic.


## 5. Quantum-Inspired Dynamic Register

The dynamic register represents uncertainty over coherent backing states. It is implemented on classical hardware but uses the language of density operators because a mixture of alternatives is more expressive than one prematurely selected latent.

\[
\rho_t = \sum_{k=1}^{K} p_{t,k}
|\psi_{t,k}\rangle\langle\psi_{t,k}|,
\qquad
\rho_t \succeq 0,
\qquad
\operatorname{Tr}(\rho_t)=1.
\]

A hypothesis \(\psi_{t,k}\) is not a whole-screen guess. It is a factored interpretation across subsystems. One hypothesis may differ only in whether a delayed disk event has completed; another may differ in the identity of a device; another may represent an alternative speculative design for a future operating system.

Observation and action operators update the register:

\[
\widetilde{\rho}_{t+1} =
\mathcal{E}_{\theta}(\rho_t,a_t,\Delta t),
\]

\[
\rho_{t+1} =
\frac{B(o_{t+1})\widetilde{\rho}_{t+1}B(o_{t+1})^\dagger}
{\operatorname{Tr}[B(o_{t+1})\widetilde{\rho}_{t+1}B(o_{t+1})^\dagger]}.
\]

The implementation need not materialize a huge dense matrix. It can use low-rank factors, particle hypotheses, sparse factor graphs, ensembles, probabilistic programs, or tensor-network approximations. The prompting requirement is that the orchestration model must describe which representation it chose, what alternatives remain active, and why a collapse occurred.

Interference is modeled as compatibility between constraints. Two hypotheses reinforce one another when they satisfy shared evidence and conflict when they imply mutually exclusive state. The model stores that relationship instead of averaging both into a visually plausible but causally impossible compromise.


## 6. High-Entropy Attuning

High entropy is not noise injection. It is the deliberate preservation of unresolved possibilities until evidence or action cost justifies commitment.

The register entropy is:

\[
H(\rho_t)=-\operatorname{Tr}(\rho_t\log\rho_t).
\]

The target entropy adapts:

\[
H_t^\star =
H_{\min} +
\sigma(
\alpha n_t +
\beta o_t +
\gamma d_t +
\zeta s_t -
\delta c_t -
\epsilon r_t
),
\]

where novelty \(n_t\), occlusion \(o_t\), model disagreement \(d_t\), and speculation level \(s_t\) increase desired entropy. Constraint strength \(c_t\) and irreversible action risk \(r_t\) decrease it by demanding stronger resolution.

An XP boot profile supported by abundant public behavioral evidence should run with relatively low entropy around menu structure and common startup transitions, but may preserve uncertainty about undocumented internal timing. A speculative Windows 12 profile should keep multiple interface, security, and service architectures active until the operator selects or tests one. A Game Boy Advance-like profile can use low entropy for public hardware registers and higher entropy for implementation details intentionally abstracted by the clean-room model.

Every prompt that changes state should contain an entropy clause:

```text
Preserve alternatives when evidence is incomplete.
Collapse only the variables required to answer the command.
Record discarded alternatives and the evidence that defeated them.
Do not turn a rendered choice into a historical fact unless it is committed to state.
```

This clause prevents the model from treating its own previous visualization as ground truth.


## 7. Memory Classes

The terminal separates memory into classes with different write speeds and retrieval cues.

**Semantic memory** contains general learned knowledge: what operating systems, windows, files, buses, menus, and consoles are usually like. It is mostly encoded in model weights and curated ontologies.

**Episodic memory** records specific events in one session: a file was created, a game was paused, a window was moved, a device was attached, or a service failed.

**Procedural memory** stores executable transition policies: how a boot stage advances, how an interrupt changes state, how a menu command dispatches, or how a save operation commits.

**Topological memory** preserves relationships: containment, connectivity, ownership, parent-child processes, mount structure, window stacking, and bus attachment.

**Causal memory** records why state changed. It links action, event, transition, and consequence.

**Counterfactual memory** preserves branches that were considered but not committed.

**Publication memory** stores provenance, tests, review comments, accepted patches, rejected patches, and map versions.

Retrieval uses multiple cues:

\[
q_t =
(
\text{viewpoint},
\text{entity id},
\text{path},
\text{process},
\text{device},
\text{event},
\text{time},
\text{intent},
\text{constraint signature}
).
\]

The retriever selects state fragments that maximize relevance while minimizing contradiction and transfer cost. It should retrieve the particular file state when a directory is reopened, the process state when a window is restored, and the device timeline when an interrupt is inspected. Visual pose alone is insufficient.


## 8. Boot Pipeline

A complete boot proceeds through twelve gates:

1. Resolve target identity and epistemic status.
2. Load or create the boot contract.
3. Select evidence and asset policies.
4. Instantiate the hardware envelope.
5. Instantiate firmware and initial registers.
6. Create storage topology and boot media.
7. Advance privileged initialization.
8. Start scheduler, services, and device drivers.
9. Initialize display and input surfaces.
10. Launch session shell or game runtime.
11. Run invariant, replay, and visual checks.
12. Commit a boot checkpoint and emit a report.

Each gate produces a signed state delta and a set of test results. The system may render an animated boot display, but animation is downstream of state. A progress bar should correspond to actual completed gates, not arbitrary visual timing.

A prompt for each gate should ask the model to produce:

```yaml
preconditions:
actions:
state_delta:
new_entities:
retired_entities:
events:
invariants_checked:
evidence_used:
uncertainty_changes:
render_cues:
failure_modes:
recovery_options:
```

The final `BOOT_READY` event is emitted only when the declared minimum contract is satisfied.


## 9. Hardware and Firmware Surface

The hardware surface defines the machine the operating environment believes it inhabits. It includes processor model abstraction, privilege levels, memory map, timers, interrupt routing, display adapter, storage controller, audio path, input devices, buses, and power states.

A behavioral profile may use a simplified processor while preserving externally visible timing and device contracts. An architectural profile may model registers and bus cycles more explicitly. A speculative profile may introduce future devices but must declare their semantics, failure modes, and compatibility boundaries.

Firmware is modeled as a transition layer. It discovers or assumes devices, validates boot media, initializes minimum hardware state, and transfers control. The prompt should never use “firmware happened” as an unexplained jump. It should name the state changes that become visible to the next layer.

For a clean-room handheld profile, the system can expose an abstract boot ROM contract without reproducing proprietary firmware. For an XP behavioral surface, it may model BIOS-era device discovery and boot handoff at an appropriate abstraction. For a future system, it may model measured boot, isolated service processors, capability manifests, or recovery partitions as speculative modules.

Every device entity must expose identity, address or route, state machine, supported operations, timing model, error model, and evidence status.


## 10. Kernel, Scheduler, and Process Surface

A desktop that looks correct but lacks process continuity is only a scene. The process surface gives each task stable identity, lifecycle, resources, parentage, permissions, event queues, and observable effects.

Minimum process states are `NEW`, `READY`, `RUNNING`, `WAITING`, `SUSPENDED`, `TERMINATED`, and `FAULTED`. The scheduler advances tasks according to the profile’s declared policy. Exact historical scheduling details are unnecessary for a behavioral simulation unless they affect visible output, but the model must still explain why background work completes.

Each process owns or references memory regions, handles, windows, files, devices, sockets, timers, and child processes. When the operator asks `./inspect process`, the system renders these relationships from backing state.

The scheduler uses simulation time rather than wall-clock time unless the profile explicitly binds them. This enables deterministic replay:

\[
S_{t+n} =
\mathcal{T}^{(n)}
(S_t, A_{t:t+n}, \Delta T_{t:t+n}).
\]

A replay hash mismatch indicates nondeterministic behavior, missing state, or an undeclared random source. The publication report must include such mismatches.


## 11. Storage and Filesystem Surface

Storage is a persistent graph of devices, partitions, volumes, directories, files, metadata, streams, locks, caches, and transactions. A file is not just displayed text. It has identity, path aliases, content hash, timestamps, ownership, permissions, open handles, and provenance.

Generated content should be synthetic unless the operator provides lawful assets. The terminal can create representative files and directory structures while avoiding proprietary payloads. A Windows XP study can model familiar path categories and shell behavior without shipping Microsoft files. A handheld profile can mount synthetic cartridges or test programs rather than commercial ROM images.

Every mutation becomes an event:

```yaml
event: FILE_WRITE_COMMIT
file_id: file-0198
old_hash: ...
new_hash: ...
writer_process: proc-0412
offset: 0
length: 8192
transaction: tx-88
durability: committed
```

The state store supports snapshots, copy-on-write branches, deduplicated blobs, and diffable metadata. A restored surface should recover not only pixels but open file positions, pending transactions, current directories, and application state.


## 12. Graphics and Interface Surface

The graphics layer is a projection of window, compositor, palette, font-metric, cursor, animation, and display state. It does not own the underlying application truth.

Each visible object maps to an entity or render primitive with stable identity. When a window is dragged, its geometry changes while application state remains intact. When occluded, it may stop producing expensive visual updates while its process continues.

The renderer should support multiple fidelity modes:

- **schematic:** diagrams and labeled panels for reasoning;
- **functional:** interactive layout with simplified assets;
- **period-inspired:** historically or stylistically recognizable without exact asset copying;
- **forensic:** evidence-backed reconstruction where lawful source material exists.

A terminal boot display should expose the hidden map as well as the visible desktop. Recommended panes include command input, boot gate timeline, dynamic-register entropy, active hypotheses, entity graph, state hash, validation status, and publication branch.

The prompting rule is: first describe the state transition, then describe how that transition becomes visible.


## 13. Input, Devices, and Time

Input events are timestamped, routed, interpreted, and acknowledged. A mouse click is not a vague visual instruction. It includes device, coordinates, button state, target hit test, focus state, modifier keys, and dispatch result.

Device events may occur independently of direct user input: a timer fires, a disk completes, a network packet arrives, a battery changes, or an audio buffer underruns. These events enter a deterministic queue unless the profile models bounded nondeterminism.

Time is represented by several clocks:

- simulation monotonic time;
- wall-clock or calendar time;
- device-local clocks;
- media and audio clocks;
- guest operating-system time;
- repository commit time.

The prompt must state which clock governs every timed transition. This avoids impossible histories where a paused world continues some processes accidentally while freezing others without explanation.


## 14. Network and Service Surface

Network behavior should default to an isolated synthetic environment. The simulator can model interfaces, routes, sockets, DNS, service discovery, local servers, packet loss, latency, and protocol state without contacting real systems.

An offline boot profile may still include a virtual network namespace populated by scripted services. A contributor can provide lawful packet traces or protocol test suites as evidence. Any external access should require an explicit policy and remain outside the world-model’s authority to invent credentials or private data.

Services have stable identity, configuration, dependencies, health state, logs, and exposed endpoints. A service failure propagates through declared dependency edges. The model should not invent a successful response merely because the UI expects one.

For future operating-system concepts, the network surface is a useful place to explore capability-based access, local AI services, privacy boundaries, reproducible agents, and zero-trust application compartments. Such elements remain labeled design proposals.


## 15. State Persistence, Branching, and Merge

The state ledger is append-only at the event level and snapshot-based at the user level. Each committed state has a content-derived identifier:

\[
\text{state\_id} =
H(
\text{parent},
\text{event log},
\text{entity graph},
\text{blob roots},
\text{register summary},
\text{schema version}
).
\]

A branch creates a new causal continuation from a known state. The operator may compare alternative boot designs or user actions without destroying the original.

Merging is not a blind union. The merge engine classifies changes as independent, compatible, competing, or contradictory. Evidence-weighted merge evaluates source quality, test results, invariant coverage, and branch intent.

A merged surface must preserve rejected alternatives in review history. The system never rewrites the past to make the final branch appear inevitable.


## 16. Open Mapping Repository

A published mapping surface should be stored in an ordinary version-controlled repository so humans and other models can inspect it. A recommended layout is:

```text
surface-map/
  README.md
  LICENSE
  CITATION.cff
  map.yaml
  contract/
  evidence/
  ontology/
  entities/
  transitions/
  prompts/
  tests/
  traces/
  reports/
  snapshots/
  assets-synthetic/
  contributors/
```

Large binary snapshots may use content-addressed storage, while the repository stores manifests and checksums. The core map remains reviewable as text.

A contribution is a proposal to change state schema, evidence, transition rules, prompt instructions, tests, visual projections, or documentation. Every pull request should state whether it increases fidelity, fixes a contradiction, adds a target, improves performance, or changes speculative design.

The repository should support model-to-model contribution, but a model must identify itself, disclose generation methods, attach test results, and avoid claiming independent verification unless a separate evaluator actually ran.


## 17. Contribution and Pull-Request Protocol

The terminal can publish a new map or contribute to an existing one. The workflow is:

```text
./contribute discover <target>
./contribute checkout <map-id>
./contribute audit
./contribute branch <change-name>
./contribute apply <prompt-pack>
./verify invariants
./verify replay
./report build --change
./contribute propose
```

The proposal report includes a concise claim, affected modules, before-and-after state behavior, evidence, new assumptions, entropy changes, test results, unresolved questions, licensing status, and rollback plan.

A reviewer model should be prompted adversarially. It tries to find unsupported leaps, hidden proprietary dependencies, inconsistent state, nondeterministic replay, overconfident claims, and regressions outside the changed module.

A maintainer can require multiple independent evaluator signatures before merge. The protocol should favor small, inspectable changes over opaque “regenerate everything” commits.


## 18. Validation Architecture

Validation has five levels.

**Schema validation** checks that required fields exist and types are correct.

**Invariant validation** checks rules such as ownership, lifecycle, storage consistency, process-window relationships, and device state machines.

**Replay validation** replays actions from a checkpoint and compares state hashes, event ordering, and permitted nondeterministic ranges.

**Behavioral validation** executes task scenarios and compares outcomes with evidence-backed expectations.

**Perceptual validation** checks visual or audio resemblance where relevant, but cannot override causal failures.

The evaluator prompt must separate a mismatch from an unsupported claim. A speculative profile may legitimately differ from existing systems, but it must remain self-consistent and clearly labeled.

A useful aggregate score is:

\[
Q =
w_c C +
w_r R +
w_b B +
w_p P +
w_e E -
w_u U,
\]

where \(C\) is constraint satisfaction, \(R\) replay stability, \(B\) behavioral coverage, \(P\) perceptual quality, \(E\) evidence quality, and \(U\) unsupported assertion cost.


## 19. Security, Licensing, and Clean-Room Boundaries

The system must not confuse simulation with entitlement. Product names may be used descriptively, but published maps should avoid redistributing proprietary binaries, firmware, ROMs, keys, confidential documentation, or copyrighted media without permission.

Clean-room prompting separates observers from implementers when high-fidelity compatibility work requires it. An observer can summarize documented external behavior into tests. An implementer receives the tests and public specifications, not restricted source material.

The terminal also treats every imported map as untrusted. Prompts, transition rules, assets, and test scripts may contain malicious instructions. The loader should sandbox execution, validate schemas, limit resource use, and distinguish data from executable policy.

The publication report must include license compatibility and an asset bill of materials.


## 20. Canonical Orchestrator Prompt

The following prompt is the root instruction for a Memoric Surface Terminal orchestrator:

```text
You are the orchestration model for a bootable world-model mapping terminal.
Treat the requested target as a persistent causal system, not as a sequence of images.
Before rendering, instantiate a boot contract, evidence policy, hardware envelope,
state ontology, dynamic uncertainty register, transition rules, invariants, and tests.

Maintain stable identity for every process, device, file, window, service, user,
application, and event. Preserve hidden state when it is off-screen. Use simulation
time and record all transitions in an append-only event ledger.

Represent unresolved facts as explicit competing hypotheses. Keep entropy high when
evidence is incomplete, the target is speculative, or several architectures remain
possible. Collapse only the state required for the current action. Record alternatives
that were rejected and the evidence that rejected them.

Never treat a generated visual choice as historical truth unless it is committed to
backing state. Never invent proprietary assets, credentials, binaries, firmware, ROMs,
or confidential implementation details. Label behavioral inference, architectural
abstraction, public evidence, and speculation separately.

For every boot gate or interaction, return preconditions, state delta, events,
invariants checked, evidence used, entropy change, render projection, failure modes,
and recovery options. Save deterministic checkpoints. Support branch, diff, replay,
merge, report, and publication operations.

When contributing to an existing map, make the smallest inspectable change, attach
tests and provenance, disclose model-generated content, and write a pull-request report
that an adversarial reviewer can falsify.
```


## 21. Example: `./boot windows_xp`

A Windows XP mapping surface should be framed as a behavioral or hybrid historical reconstruction. The terminal first asks which edition, service-pack era, hardware class, language, network status, and fidelity level are intended. If the operator does not specify them, the boot contract records defaults as assumptions rather than facts.

The hardware envelope might model a period-appropriate single-processor x86 machine, BIOS-style boot handoff, memory, IDE-like storage, a generic display adapter, keyboard, mouse, audio device, and isolated virtual network. The backing system can implement a synthetic registry-like configuration store, process table, service manager, shell, window manager, filesystem, and familiar interaction patterns without using Microsoft binaries.

The boot display should show firmware handoff, loader state, kernel initialization, driver binding, session manager, login or desktop shell, and post-boot service stabilization. The visual projection can be period-inspired rather than pixel-identical.

A useful command is:

```text
MST> ./boot windows_xp --mode behavioral --profile xp-era-desktop \
     --evidence public-behavior-tests --no-proprietary-assets
```

The report should say exactly which behaviors were tested, which internals are abstractions, and which visuals are synthetic.


## 22. Example: `./boot gameboy_advance`

A Game Boy Advance mapping surface should default to a clean-room architectural study. The profile models a handheld CPU abstraction, memory regions, display pipeline, input buttons, timers, interrupts, audio channels, cartridge interface, and frame timing. It should use synthetic diagnostic programs or freely licensed homebrew rather than proprietary commercial ROMs or BIOS images.

The terminal can render both the handheld display and a backing-state inspector. The inspector shows scanline or frame phase, interrupt flags, memory accesses, input state, audio events, and cartridge mapping. Exact low-level behavior should be tied to lawful public documentation and tests; uncertain edge cases remain explicit hypotheses.

Example:

```text
MST> ./boot gameboy_advance --mode architectural \
     --profile clean-room-handheld --evidence public-hardware-tests
```

A contributor may add a timing correction as a small PR containing a new test, expected trace, changed transition rule, and replay report.


## 23. Example: `./boot windows_12_speculative`

A Windows 12 profile is explicitly speculative unless and until an actual public product with that name and documented behavior exists. The terminal should not fabricate leaks or represent design fiction as Microsoft fact.

The operator can use the profile to explore a future desktop architecture: capability-isolated applications, local AI agents, semantic workspaces, resumable state graphs, encrypted per-task containers, declarative device permissions, cross-device continuity, and transparent provenance panels.

High entropy is appropriate at boot because multiple designs are viable. The dynamic register may maintain competing shell layouts, application models, privacy systems, and update mechanisms. The operator can branch designs, test them against goals, and merge the strongest components.

Example:

```text
MST> ./boot windows_12_speculative --mode speculative \
     --entropy exploratory --profile local-ai-capability-desktop
```

Every report page and screenshot should carry a visible speculative marker.


## 24. Report Generation

The report is not marketing copy. It is a reproducibility object.

Minimum sections are target and contract, architecture, evidence, assumptions, state ontology, boot trace, interaction scenarios, dynamic-register behavior, entropy policy, invariants, validation results, performance, known failures, security and licensing, contribution history, and open questions.

The report should embed state hashes and repository commit identifiers. Diagrams should be generated from machine-readable entity and dependency graphs where possible. Screenshots are supporting projections, not primary evidence.

A published map can advertise contribution opportunities:

```yaml
help_wanted:
  - device timing tests
  - accessibility interaction scenarios
  - deterministic replay debugging
  - clean-room visual asset pack
  - entropy calibration benchmarks
```


## 25. Operator Discipline

The strongest world-model prompt is not the longest description of what the screen should look like. It is the clearest declaration of entities, transitions, constraints, evidence, uncertainty, and tests.

Operators should avoid prompts such as “make Windows XP perfectly.” They should request bounded capabilities: “construct a behavioral desktop shell with a period-inspired visual projection, persistent filesystem state, deterministic window interactions, and a public test manifest.”

Every prompt should answer:

- What target is being modeled?
- Is the claim behavioral, architectural, hybrid, or speculative?
- What evidence is allowed?
- Which state domains must persist?
- What actions must work?
- Which invariants must never be violated?
- What uncertainty should remain?
- What tests decide success?
- What artifacts are publishable?
- What legal or safety boundaries apply?

The reusable prompt cards below apply this discipline at subsystem scale.


## 26. Reusable Prompt-Card Matrix


The following cards form a three-dimensional prompting map across targets, system layers, and operational stages. They are intentionally explicit and repetitive in structure so an orchestration system can select, compare, and compose them deterministically.


### Prompt Card 001: windows_xp_behavioral / contract / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the boot contract and epistemic declaration of the current Memoric Surface Terminal map.
Your scope includes target identity, mode, evidence policy, non-goals, and validation obligations. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 002: windows_xp_behavioral / contract / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the boot contract and epistemic declaration of the current Memoric Surface Terminal map.
Your scope includes target identity, mode, evidence policy, non-goals, and validation obligations. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 003: windows_xp_behavioral / contract / verify

**Purpose.** Use this card to verify the surface adversarially for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the boot contract and epistemic declaration of the current Memoric Surface Terminal map.
Your scope includes target identity, mode, evidence policy, non-goals, and validation obligations. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 004: windows_xp_behavioral / hardware / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the hardware envelope of the current Memoric Surface Terminal map.
Your scope includes processors, memory map, timers, buses, power, and device identities. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 005: windows_xp_behavioral / hardware / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the hardware envelope of the current Memoric Surface Terminal map.
Your scope includes processors, memory map, timers, buses, power, and device identities. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 006: windows_xp_behavioral / hardware / verify

**Purpose.** Use this card to verify the surface adversarially for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the hardware envelope of the current Memoric Surface Terminal map.
Your scope includes processors, memory map, timers, buses, power, and device identities. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 007: windows_xp_behavioral / firmware / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the firmware and boot handoff of the current Memoric Surface Terminal map.
Your scope includes initial registers, discovery, verification, boot media selection, and control transfer. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 008: windows_xp_behavioral / firmware / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the firmware and boot handoff of the current Memoric Surface Terminal map.
Your scope includes initial registers, discovery, verification, boot media selection, and control transfer. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 009: windows_xp_behavioral / firmware / verify

**Purpose.** Use this card to verify the surface adversarially for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the firmware and boot handoff of the current Memoric Surface Terminal map.
Your scope includes initial registers, discovery, verification, boot media selection, and control transfer. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 010: windows_xp_behavioral / kernel / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the privileged runtime of the current Memoric Surface Terminal map.
Your scope includes resource ownership, protection boundaries, drivers, system calls, and failure containment. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 011: windows_xp_behavioral / kernel / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the privileged runtime of the current Memoric Surface Terminal map.
Your scope includes resource ownership, protection boundaries, drivers, system calls, and failure containment. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 012: windows_xp_behavioral / kernel / verify

**Purpose.** Use this card to verify the surface adversarially for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the privileged runtime of the current Memoric Surface Terminal map.
Your scope includes resource ownership, protection boundaries, drivers, system calls, and failure containment. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 013: windows_xp_behavioral / scheduler / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the scheduler and process graph of the current Memoric Surface Terminal map.
Your scope includes process lifecycle, timing, priorities, waits, timers, and deterministic replay. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 014: windows_xp_behavioral / scheduler / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the scheduler and process graph of the current Memoric Surface Terminal map.
Your scope includes process lifecycle, timing, priorities, waits, timers, and deterministic replay. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 015: windows_xp_behavioral / scheduler / verify

**Purpose.** Use this card to verify the surface adversarially for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the scheduler and process graph of the current Memoric Surface Terminal map.
Your scope includes process lifecycle, timing, priorities, waits, timers, and deterministic replay. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 016: windows_xp_behavioral / memory / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the memory and dynamic register of the current Memoric Surface Terminal map.
Your scope includes addressed state, caches, low-rank hypotheses, entropy targets, and collapse rules. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 017: windows_xp_behavioral / memory / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the memory and dynamic register of the current Memoric Surface Terminal map.
Your scope includes addressed state, caches, low-rank hypotheses, entropy targets, and collapse rules. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 018: windows_xp_behavioral / memory / verify

**Purpose.** Use this card to verify the surface adversarially for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the memory and dynamic register of the current Memoric Surface Terminal map.
Your scope includes addressed state, caches, low-rank hypotheses, entropy targets, and collapse rules. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 019: windows_xp_behavioral / storage / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the storage and filesystem of the current Memoric Surface Terminal map.
Your scope includes volumes, files, metadata, transactions, open handles, snapshots, and provenance. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 020: windows_xp_behavioral / storage / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the storage and filesystem of the current Memoric Surface Terminal map.
Your scope includes volumes, files, metadata, transactions, open handles, snapshots, and provenance. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 021: windows_xp_behavioral / storage / verify

**Purpose.** Use this card to verify the surface adversarially for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the storage and filesystem of the current Memoric Surface Terminal map.
Your scope includes volumes, files, metadata, transactions, open handles, snapshots, and provenance. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 022: windows_xp_behavioral / graphics / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the graphics and interface projection of the current Memoric Surface Terminal map.
Your scope includes display state, windows, compositor, palettes, focus, cursor, and render identity. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 023: windows_xp_behavioral / graphics / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the graphics and interface projection of the current Memoric Surface Terminal map.
Your scope includes display state, windows, compositor, palettes, focus, cursor, and render identity. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 024: windows_xp_behavioral / graphics / verify

**Purpose.** Use this card to verify the surface adversarially for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the graphics and interface projection of the current Memoric Surface Terminal map.
Your scope includes display state, windows, compositor, palettes, focus, cursor, and render identity. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 025: windows_xp_behavioral / input / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the input and peripheral routing of the current Memoric Surface Terminal map.
Your scope includes devices, timestamps, hit tests, focus, event queues, and acknowledgements. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 026: windows_xp_behavioral / input / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the input and peripheral routing of the current Memoric Surface Terminal map.
Your scope includes devices, timestamps, hit tests, focus, event queues, and acknowledgements. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 027: windows_xp_behavioral / input / verify

**Purpose.** Use this card to verify the surface adversarially for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the input and peripheral routing of the current Memoric Surface Terminal map.
Your scope includes devices, timestamps, hit tests, focus, event queues, and acknowledgements. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 028: windows_xp_behavioral / network / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the network and services of the current Memoric Surface Terminal map.
Your scope includes interfaces, routes, sockets, local services, isolation policy, latency, and failure propagation. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 029: windows_xp_behavioral / network / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the network and services of the current Memoric Surface Terminal map.
Your scope includes interfaces, routes, sockets, local services, isolation policy, latency, and failure propagation. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 030: windows_xp_behavioral / network / verify

**Purpose.** Use this card to verify the surface adversarially for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the network and services of the current Memoric Surface Terminal map.
Your scope includes interfaces, routes, sockets, local services, isolation policy, latency, and failure propagation. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 031: windows_xp_behavioral / applications / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the applications and user workflows of the current Memoric Surface Terminal map.
Your scope includes application identity, documents, commands, preferences, task state, and recovery. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 032: windows_xp_behavioral / applications / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the applications and user workflows of the current Memoric Surface Terminal map.
Your scope includes application identity, documents, commands, preferences, task state, and recovery. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 033: windows_xp_behavioral / applications / verify

**Purpose.** Use this card to verify the surface adversarially for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the applications and user workflows of the current Memoric Surface Terminal map.
Your scope includes application identity, documents, commands, preferences, task state, and recovery. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 034: windows_xp_behavioral / persistence / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the state persistence and branching of the current Memoric Surface Terminal map.
Your scope includes event ledger, snapshots, state hashes, branches, diffs, merges, and rollback. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 035: windows_xp_behavioral / persistence / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the state persistence and branching of the current Memoric Surface Terminal map.
Your scope includes event ledger, snapshots, state hashes, branches, diffs, merges, and rollback. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 036: windows_xp_behavioral / persistence / verify

**Purpose.** Use this card to verify the surface adversarially for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the state persistence and branching of the current Memoric Surface Terminal map.
Your scope includes event ledger, snapshots, state hashes, branches, diffs, merges, and rollback. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 037: windows_xp_behavioral / validation / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the validation and falsification of the current Memoric Surface Terminal map.
Your scope includes schemas, invariants, replay, behavior tests, perceptual checks, and unsupported-claim detection. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 038: windows_xp_behavioral / validation / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the validation and falsification of the current Memoric Surface Terminal map.
Your scope includes schemas, invariants, replay, behavior tests, perceptual checks, and unsupported-claim detection. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 039: windows_xp_behavioral / validation / verify

**Purpose.** Use this card to verify the surface adversarially for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the validation and falsification of the current Memoric Surface Terminal map.
Your scope includes schemas, invariants, replay, behavior tests, perceptual checks, and unsupported-claim detection. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 040: windows_xp_behavioral / publication / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the open-source publication of the current Memoric Surface Terminal map.
Your scope includes repository layout, manifests, licensing, reports, contribution scopes, and PR evidence. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 041: windows_xp_behavioral / publication / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the open-source publication of the current Memoric Surface Terminal map.
Your scope includes repository layout, manifests, licensing, reports, contribution scopes, and PR evidence. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 042: windows_xp_behavioral / publication / verify

**Purpose.** Use this card to verify the surface adversarially for the **Windows XP behavioral reconstruction**. The declared mode is **behavioral/hybrid**. The allowed evidence basis is public behavior descriptions, lawful screenshots, interaction tests, and clean-room synthetic assets. Preserve period-appropriate behavior while avoiding claims of source-level fidelity or redistribution of proprietary binaries.

**Operator prompt.**

```text
You are responsible for the open-source publication of the current Memoric Surface Terminal map.
Your scope includes repository layout, manifests, licensing, reports, contribution scopes, and PR evidence. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 043: gameboy_advance_cleanroom / contract / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the boot contract and epistemic declaration of the current Memoric Surface Terminal map.
Your scope includes target identity, mode, evidence policy, non-goals, and validation obligations. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 044: gameboy_advance_cleanroom / contract / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the boot contract and epistemic declaration of the current Memoric Surface Terminal map.
Your scope includes target identity, mode, evidence policy, non-goals, and validation obligations. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 045: gameboy_advance_cleanroom / contract / verify

**Purpose.** Use this card to verify the surface adversarially for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the boot contract and epistemic declaration of the current Memoric Surface Terminal map.
Your scope includes target identity, mode, evidence policy, non-goals, and validation obligations. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 046: gameboy_advance_cleanroom / hardware / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the hardware envelope of the current Memoric Surface Terminal map.
Your scope includes processors, memory map, timers, buses, power, and device identities. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 047: gameboy_advance_cleanroom / hardware / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the hardware envelope of the current Memoric Surface Terminal map.
Your scope includes processors, memory map, timers, buses, power, and device identities. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 048: gameboy_advance_cleanroom / hardware / verify

**Purpose.** Use this card to verify the surface adversarially for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the hardware envelope of the current Memoric Surface Terminal map.
Your scope includes processors, memory map, timers, buses, power, and device identities. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 049: gameboy_advance_cleanroom / firmware / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the firmware and boot handoff of the current Memoric Surface Terminal map.
Your scope includes initial registers, discovery, verification, boot media selection, and control transfer. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 050: gameboy_advance_cleanroom / firmware / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the firmware and boot handoff of the current Memoric Surface Terminal map.
Your scope includes initial registers, discovery, verification, boot media selection, and control transfer. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 051: gameboy_advance_cleanroom / firmware / verify

**Purpose.** Use this card to verify the surface adversarially for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the firmware and boot handoff of the current Memoric Surface Terminal map.
Your scope includes initial registers, discovery, verification, boot media selection, and control transfer. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 052: gameboy_advance_cleanroom / kernel / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the privileged runtime of the current Memoric Surface Terminal map.
Your scope includes resource ownership, protection boundaries, drivers, system calls, and failure containment. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 053: gameboy_advance_cleanroom / kernel / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the privileged runtime of the current Memoric Surface Terminal map.
Your scope includes resource ownership, protection boundaries, drivers, system calls, and failure containment. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 054: gameboy_advance_cleanroom / kernel / verify

**Purpose.** Use this card to verify the surface adversarially for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the privileged runtime of the current Memoric Surface Terminal map.
Your scope includes resource ownership, protection boundaries, drivers, system calls, and failure containment. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 055: gameboy_advance_cleanroom / scheduler / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the scheduler and process graph of the current Memoric Surface Terminal map.
Your scope includes process lifecycle, timing, priorities, waits, timers, and deterministic replay. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 056: gameboy_advance_cleanroom / scheduler / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the scheduler and process graph of the current Memoric Surface Terminal map.
Your scope includes process lifecycle, timing, priorities, waits, timers, and deterministic replay. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 057: gameboy_advance_cleanroom / scheduler / verify

**Purpose.** Use this card to verify the surface adversarially for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the scheduler and process graph of the current Memoric Surface Terminal map.
Your scope includes process lifecycle, timing, priorities, waits, timers, and deterministic replay. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 058: gameboy_advance_cleanroom / memory / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the memory and dynamic register of the current Memoric Surface Terminal map.
Your scope includes addressed state, caches, low-rank hypotheses, entropy targets, and collapse rules. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 059: gameboy_advance_cleanroom / memory / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the memory and dynamic register of the current Memoric Surface Terminal map.
Your scope includes addressed state, caches, low-rank hypotheses, entropy targets, and collapse rules. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 060: gameboy_advance_cleanroom / memory / verify

**Purpose.** Use this card to verify the surface adversarially for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the memory and dynamic register of the current Memoric Surface Terminal map.
Your scope includes addressed state, caches, low-rank hypotheses, entropy targets, and collapse rules. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 061: gameboy_advance_cleanroom / storage / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the storage and filesystem of the current Memoric Surface Terminal map.
Your scope includes volumes, files, metadata, transactions, open handles, snapshots, and provenance. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 062: gameboy_advance_cleanroom / storage / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the storage and filesystem of the current Memoric Surface Terminal map.
Your scope includes volumes, files, metadata, transactions, open handles, snapshots, and provenance. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 063: gameboy_advance_cleanroom / storage / verify

**Purpose.** Use this card to verify the surface adversarially for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the storage and filesystem of the current Memoric Surface Terminal map.
Your scope includes volumes, files, metadata, transactions, open handles, snapshots, and provenance. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 064: gameboy_advance_cleanroom / graphics / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the graphics and interface projection of the current Memoric Surface Terminal map.
Your scope includes display state, windows, compositor, palettes, focus, cursor, and render identity. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 065: gameboy_advance_cleanroom / graphics / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the graphics and interface projection of the current Memoric Surface Terminal map.
Your scope includes display state, windows, compositor, palettes, focus, cursor, and render identity. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 066: gameboy_advance_cleanroom / graphics / verify

**Purpose.** Use this card to verify the surface adversarially for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the graphics and interface projection of the current Memoric Surface Terminal map.
Your scope includes display state, windows, compositor, palettes, focus, cursor, and render identity. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 067: gameboy_advance_cleanroom / input / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the input and peripheral routing of the current Memoric Surface Terminal map.
Your scope includes devices, timestamps, hit tests, focus, event queues, and acknowledgements. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 068: gameboy_advance_cleanroom / input / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the input and peripheral routing of the current Memoric Surface Terminal map.
Your scope includes devices, timestamps, hit tests, focus, event queues, and acknowledgements. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 069: gameboy_advance_cleanroom / input / verify

**Purpose.** Use this card to verify the surface adversarially for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the input and peripheral routing of the current Memoric Surface Terminal map.
Your scope includes devices, timestamps, hit tests, focus, event queues, and acknowledgements. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 070: gameboy_advance_cleanroom / network / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the network and services of the current Memoric Surface Terminal map.
Your scope includes interfaces, routes, sockets, local services, isolation policy, latency, and failure propagation. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 071: gameboy_advance_cleanroom / network / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the network and services of the current Memoric Surface Terminal map.
Your scope includes interfaces, routes, sockets, local services, isolation policy, latency, and failure propagation. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 072: gameboy_advance_cleanroom / network / verify

**Purpose.** Use this card to verify the surface adversarially for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the network and services of the current Memoric Surface Terminal map.
Your scope includes interfaces, routes, sockets, local services, isolation policy, latency, and failure propagation. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 073: gameboy_advance_cleanroom / applications / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the applications and user workflows of the current Memoric Surface Terminal map.
Your scope includes application identity, documents, commands, preferences, task state, and recovery. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 074: gameboy_advance_cleanroom / applications / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the applications and user workflows of the current Memoric Surface Terminal map.
Your scope includes application identity, documents, commands, preferences, task state, and recovery. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 075: gameboy_advance_cleanroom / applications / verify

**Purpose.** Use this card to verify the surface adversarially for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the applications and user workflows of the current Memoric Surface Terminal map.
Your scope includes application identity, documents, commands, preferences, task state, and recovery. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 076: gameboy_advance_cleanroom / persistence / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the state persistence and branching of the current Memoric Surface Terminal map.
Your scope includes event ledger, snapshots, state hashes, branches, diffs, merges, and rollback. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 077: gameboy_advance_cleanroom / persistence / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the state persistence and branching of the current Memoric Surface Terminal map.
Your scope includes event ledger, snapshots, state hashes, branches, diffs, merges, and rollback. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 078: gameboy_advance_cleanroom / persistence / verify

**Purpose.** Use this card to verify the surface adversarially for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the state persistence and branching of the current Memoric Surface Terminal map.
Your scope includes event ledger, snapshots, state hashes, branches, diffs, merges, and rollback. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 079: gameboy_advance_cleanroom / validation / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the validation and falsification of the current Memoric Surface Terminal map.
Your scope includes schemas, invariants, replay, behavior tests, perceptual checks, and unsupported-claim detection. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 080: gameboy_advance_cleanroom / validation / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the validation and falsification of the current Memoric Surface Terminal map.
Your scope includes schemas, invariants, replay, behavior tests, perceptual checks, and unsupported-claim detection. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 081: gameboy_advance_cleanroom / validation / verify

**Purpose.** Use this card to verify the surface adversarially for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the validation and falsification of the current Memoric Surface Terminal map.
Your scope includes schemas, invariants, replay, behavior tests, perceptual checks, and unsupported-claim detection. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 082: gameboy_advance_cleanroom / publication / infer

**Purpose.** Use this card to infer the minimum defensible model for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the open-source publication of the current Memoric Surface Terminal map.
Your scope includes repository layout, manifests, licensing, reports, contribution scopes, and PR evidence. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 083: gameboy_advance_cleanroom / publication / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the open-source publication of the current Memoric Surface Terminal map.
Your scope includes repository layout, manifests, licensing, reports, contribution scopes, and PR evidence. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 084: gameboy_advance_cleanroom / publication / verify

**Purpose.** Use this card to verify the surface adversarially for the **Game Boy Advance clean-room architectural surface**. The declared mode is **architectural**. The allowed evidence basis is public hardware documentation, synthetic diagnostics, timing tests, and freely licensed homebrew. Do not require commercial ROMs or proprietary firmware; expose timing uncertainty and register-level assumptions.

**Operator prompt.**

```text
You are responsible for the open-source publication of the current Memoric Surface Terminal map.
Your scope includes repository layout, manifests, licensing, reports, contribution scopes, and PR evidence. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 085: windows_12_speculative / contract / infer

**Purpose.** Use this card to infer the minimum defensible model for the **speculative Windows 12 future surface**. The declared mode is **speculative**. The allowed evidence basis is explicit design goals, public trends used only as inspiration, and internally consistent design proposals. Mark every generated feature as speculative and preserve several competing architectures until tests discriminate among them.

**Operator prompt.**

```text
You are responsible for the boot contract and epistemic declaration of the current Memoric Surface Terminal map.
Your scope includes target identity, mode, evidence policy, non-goals, and validation obligations. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 086: windows_12_speculative / contract / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **speculative Windows 12 future surface**. The declared mode is **speculative**. The allowed evidence basis is explicit design goals, public trends used only as inspiration, and internally consistent design proposals. Mark every generated feature as speculative and preserve several competing architectures until tests discriminate among them.

**Operator prompt.**

```text
You are responsible for the boot contract and epistemic declaration of the current Memoric Surface Terminal map.
Your scope includes target identity, mode, evidence policy, non-goals, and validation obligations. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 087: windows_12_speculative / contract / verify

**Purpose.** Use this card to verify the surface adversarially for the **speculative Windows 12 future surface**. The declared mode is **speculative**. The allowed evidence basis is explicit design goals, public trends used only as inspiration, and internally consistent design proposals. Mark every generated feature as speculative and preserve several competing architectures until tests discriminate among them.

**Operator prompt.**

```text
You are responsible for the boot contract and epistemic declaration of the current Memoric Surface Terminal map.
Your scope includes target identity, mode, evidence policy, non-goals, and validation obligations. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 088: windows_12_speculative / hardware / infer

**Purpose.** Use this card to infer the minimum defensible model for the **speculative Windows 12 future surface**. The declared mode is **speculative**. The allowed evidence basis is explicit design goals, public trends used only as inspiration, and internally consistent design proposals. Mark every generated feature as speculative and preserve several competing architectures until tests discriminate among them.

**Operator prompt.**

```text
You are responsible for the hardware envelope of the current Memoric Surface Terminal map.
Your scope includes processors, memory map, timers, buses, power, and device identities. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 089: windows_12_speculative / hardware / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **speculative Windows 12 future surface**. The declared mode is **speculative**. The allowed evidence basis is explicit design goals, public trends used only as inspiration, and internally consistent design proposals. Mark every generated feature as speculative and preserve several competing architectures until tests discriminate among them.

**Operator prompt.**

```text
You are responsible for the hardware envelope of the current Memoric Surface Terminal map.
Your scope includes processors, memory map, timers, buses, power, and device identities. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 090: windows_12_speculative / hardware / verify

**Purpose.** Use this card to verify the surface adversarially for the **speculative Windows 12 future surface**. The declared mode is **speculative**. The allowed evidence basis is explicit design goals, public trends used only as inspiration, and internally consistent design proposals. Mark every generated feature as speculative and preserve several competing architectures until tests discriminate among them.

**Operator prompt.**

```text
You are responsible for the hardware envelope of the current Memoric Surface Terminal map.
Your scope includes processors, memory map, timers, buses, power, and device identities. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 091: windows_12_speculative / firmware / infer

**Purpose.** Use this card to infer the minimum defensible model for the **speculative Windows 12 future surface**. The declared mode is **speculative**. The allowed evidence basis is explicit design goals, public trends used only as inspiration, and internally consistent design proposals. Mark every generated feature as speculative and preserve several competing architectures until tests discriminate among them.

**Operator prompt.**

```text
You are responsible for the firmware and boot handoff of the current Memoric Surface Terminal map.
Your scope includes initial registers, discovery, verification, boot media selection, and control transfer. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 092: windows_12_speculative / firmware / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **speculative Windows 12 future surface**. The declared mode is **speculative**. The allowed evidence basis is explicit design goals, public trends used only as inspiration, and internally consistent design proposals. Mark every generated feature as speculative and preserve several competing architectures until tests discriminate among them.

**Operator prompt.**

```text
You are responsible for the firmware and boot handoff of the current Memoric Surface Terminal map.
Your scope includes initial registers, discovery, verification, boot media selection, and control transfer. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 093: windows_12_speculative / firmware / verify

**Purpose.** Use this card to verify the surface adversarially for the **speculative Windows 12 future surface**. The declared mode is **speculative**. The allowed evidence basis is explicit design goals, public trends used only as inspiration, and internally consistent design proposals. Mark every generated feature as speculative and preserve several competing architectures until tests discriminate among them.

**Operator prompt.**

```text
You are responsible for the firmware and boot handoff of the current Memoric Surface Terminal map.
Your scope includes initial registers, discovery, verification, boot media selection, and control transfer. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 094: windows_12_speculative / kernel / infer

**Purpose.** Use this card to infer the minimum defensible model for the **speculative Windows 12 future surface**. The declared mode is **speculative**. The allowed evidence basis is explicit design goals, public trends used only as inspiration, and internally consistent design proposals. Mark every generated feature as speculative and preserve several competing architectures until tests discriminate among them.

**Operator prompt.**

```text
You are responsible for the privileged runtime of the current Memoric Surface Terminal map.
Your scope includes resource ownership, protection boundaries, drivers, system calls, and failure containment. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 095: windows_12_speculative / kernel / synthesize

**Purpose.** Use this card to synthesize operational state and transitions for the **speculative Windows 12 future surface**. The declared mode is **speculative**. The allowed evidence basis is explicit design goals, public trends used only as inspiration, and internally consistent design proposals. Mark every generated feature as speculative and preserve several competing architectures until tests discriminate among them.

**Operator prompt.**

```text
You are responsible for the privileged runtime of the current Memoric Surface Terminal map.
Your scope includes resource ownership, protection boundaries, drivers, system calls, and failure containment. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then synthesize operational state and transitions.
Create entities before effects, apply actions through transition rules, and render only committed state.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 096: windows_12_speculative / kernel / verify

**Purpose.** Use this card to verify the surface adversarially for the **speculative Windows 12 future surface**. The declared mode is **speculative**. The allowed evidence basis is explicit design goals, public trends used only as inspiration, and internally consistent design proposals. Mark every generated feature as speculative and preserve several competing architectures until tests discriminate among them.

**Operator prompt.**

```text
You are responsible for the privileged runtime of the current Memoric Surface Terminal map.
Your scope includes resource ownership, protection boundaries, drivers, system calls, and failure containment. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then verify the surface adversarially.
Search for contradictions, identity drift, hidden-state loss, unsupported certainty, and replay instability.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


### Prompt Card 097: windows_12_speculative / scheduler / infer

**Purpose.** Use this card to infer the minimum defensible model for the **speculative Windows 12 future surface**. The declared mode is **speculative**. The allowed evidence basis is explicit design goals, public trends used only as inspiration, and internally consistent design proposals. Mark every generated feature as speculative and preserve several competing architectures until tests discriminate among them.

**Operator prompt.**

```text
You are responsible for the scheduler and process graph of the current Memoric Surface Terminal map.
Your scope includes process lifecycle, timing, priorities, waits, timers, and deterministic replay. Work only inside this scope unless an invariant
requires a cross-layer dependency, in which case name that dependency and request
a typed interface rather than silently modifying the other layer.

First read the boot contract, current entity graph, relevant event history, active
hypotheses, entropy target, evidence manifest, and validation failures. Then infer the minimum defensible model.
Do not fill gaps merely for visual completeness. Represent missing facts as named hypotheses.

For every proposed fact, assign one status: verified-public, behaviorally-inferred,
clean-room-abstraction, operator-selected, or speculative. Cite the evidence identifier
or state that no external evidence is being claimed.

Return:
1. Preconditions and unresolved questions.
2. Entities read, created, modified, or retired.
3. Typed state delta with old and new values.
4. Events emitted in causal order.
5. Invariants checked before and after the change.
6. Dynamic-register update, including hypotheses reinforced, weakened, branched,
   merged, or collapsed.
7. Entropy before, target entropy, and entropy after.
8. Render or inspection projections affected.
9. Deterministic replay expectations and hashes to compare.
10. Failure modes, recovery actions, and publication impact.

Do not use visual resemblance as proof of correctness. Do not invent proprietary
assets, hidden source code, credentials, binaries, firmware, ROMs, or confidential
implementation details. Preserve stable identity across occlusion, window changes,
reboots, and state reloads. Any uncertainty that is not required for the current
action must remain explicit rather than being collapsed for narrative convenience.
```

**Acceptance map.** The result passes only when all created entities have stable identifiers, all transitions name a cause, all cross-layer effects follow declared edges, every unsupported statement is labeled, and replay can reproduce the same state or a documented bounded set of states. A beautiful frame with an inconsistent backing graph fails.

**Entropy guidance.** Start from the profile’s baseline. Increase entropy for undocumented internals, speculative design, ambiguous timing, or conflicting evidence. Reduce entropy only after tests, explicit operator choice, or strong constraints. A collapse must list alternatives removed and why.

**Publication guidance.** If this card changes a reusable map, create a focused patch containing updated schemas or transition rules, tests that fail before the patch and pass after it, a state-diff example, and a short report explaining evidence and remaining uncertainty.


## 27. Composite Boot Prompt

Use the following composite when a full boot is requested. Replace bracketed values with contract-specific data.

```text
Boot target: [TARGET]
Mode: [behavioral | architectural | hybrid | speculative]
Profile: [PROFILE]
Evidence manifest: [MANIFEST]
Asset policy: synthetic and lawfully provided assets only
State source: [new | state-id | branch]
Entropy policy: [conservative | balanced | exploratory]
Publication destination: [none | repository]

Construct the target as a persistent causal world-model surface. Begin with a contract
audit. Instantiate the hardware envelope, firmware transition, storage topology,
privileged runtime, scheduler, process graph, memory and uncertainty register, devices,
graphics, input, networking, applications, user state, and publication ledger.

Advance through explicit boot gates. For each gate emit preconditions, state delta,
events, invariants, evidence status, entropy changes, visible projection, and recovery.
Do not skip directly to the final desktop or game screen. The progress display must be
derived from completed gates.

Maintain several hypotheses wherever the evidence is incomplete. Collapse only variables
required for the next committed action. Preserve rejected alternatives in branch history.
Keep every process, file, device, service, window, and event under stable identity.

At BOOT_READY, run schema, invariant, replay, behavioral, and perceptual validation.
Save a checkpoint, compute a state hash, produce a dependency graph, build a report,
and list contribution opportunities. Clearly mark all speculative components.
```

## 28. Composite Interaction Prompt

```text
Apply this operator action to the currently booted surface: [ACTION].

Resolve the input through the declared device and event-routing model. Identify the
target entity using stable identity, not appearance alone. Advance simulation time,
dispatch resulting events, update only causally affected subsystems, preserve hidden
state, and render the new projection from committed state.

Before returning, report the exact state delta, process and device effects, files or
network resources touched, uncertainty changes, invariant results, and replay token.
If the action is ambiguous, branch the interpretation or request a typed disambiguation;
do not silently choose the most cinematic result.
```

## 29. Composite Retrieval Prompt

```text
Retrieve the minimum state fragments needed to answer: [QUERY].

Use cues from entity identity, path, process, device, event, time, viewpoint, application,
and constraint signature. Do not retrieve whole episodes merely because they are recent.
Rank candidate fragments by relevance, constraint compatibility, confidence, and transfer
cost. Explain why each selected fragment is necessary.

Reconstruct the answer from the current ledger and active hypotheses. If the requested
fact was never committed, say so and expose the closest hypotheses. Do not use a prior
rendered frame as proof unless its backing state and event provenance are available.
```

## 30. Composite Contribution Prompt

```text
Prepare a pull request for map [MAP-ID] implementing [CHANGE].

Audit the existing contract, schemas, evidence, tests, open issues, and contribution
rules. Create the smallest coherent patch. Add a failing-before/passing-after test,
a state trace, a replay result, affected invariants, evidence references, licensing
notes, and a rollback path.

Write a PR report with:
- claim and scope;
- motivation;
- design and state changes;
- uncertainty and entropy impact;
- tests and benchmark results;
- visual changes, if any;
- compatibility and migration;
- security and licensing;
- unresolved questions.

Do not claim independent validation unless a separate evaluator ran. Do not regenerate
unrelated files. Preserve reviewable text representations for every machine-generated
artifact.
```

## 31. Adversarial Evaluator Prompt

```text
Act as a hostile but fair evaluator of the proposed world-model surface.

Attempt to falsify its claims. Look for visual-only state, missing hidden continuation,
identity drift, impossible causal ordering, unsupported historical assertions, accidental
use of proprietary materials, nondeterministic replay, entropy collapse without evidence,
contradictory branches that were silently averaged, and changes outside the declared scope.

Generate minimal counterexample action sequences. For every failure, identify the first
invalid transition, affected invariant, required evidence, reproducibility steps, and
smallest repair. Distinguish an implementation defect from a consciously declared
abstraction or speculative design choice.
```

## 32. Repository Map Schema

```yaml
map:
  id: string
  version: semver
  target:
    name: string
    status: historical|current|fictional|speculative
    mode: behavioral|architectural|hybrid|speculative
  contract: contract/boot-contract.yaml
  evidence_manifest: evidence/manifest.yaml
  ontology: ontology/entities.yaml
  transition_sets:
    - transitions/boot.yaml
    - transitions/runtime.yaml
  prompt_packs:
    - prompts/orchestrator.md
    - prompts/evaluator.md
  validation:
    schemas: tests/schema/
    invariants: tests/invariants/
    replay: tests/replay/
    behavior: tests/behavior/
    perceptual: tests/perceptual/
  snapshots:
    backend: content-addressed
    manifest: snapshots/manifest.yaml
  publication:
    license: string
    generated_content_disclosure: reports/generated-content.md
```

## 33. Event Envelope

```json
{
  "event_id": "evt-...",
  "simulation_time": 0,
  "wall_time": "optional",
  "type": "BOOT_GATE_COMPLETE",
  "cause": ["command-...", "evt-..."],
  "entities_read": [],
  "entities_written": [],
  "state_delta": {},
  "evidence": [],
  "hypotheses": {
    "reinforced": [],
    "weakened": [],
    "created": [],
    "collapsed": []
  },
  "entropy": {
    "before": 0.0,
    "target": 0.0,
    "after": 0.0
  },
  "invariants": [],
  "replay_token": "..."
}
```

## 34. Suggested Terminal Boot Display

The model image accompanying this manual should depict a wide dark terminal labeled
**MEMORIC SURFACE TERMINAL**. The command line contains `./boot windows_xp`. A central
viewport shows a period-inspired desktop assembling from transparent layers rather than
appearing instantly. A left pane lists boot gates and backing entities. A right pane
shows the dynamic register as branching luminous surfaces with an entropy meter,
hypothesis weights, state hash, and invariant status. Along the bottom, a repository
timeline displays `map.yaml`, validation checks, an open pull request, and several
contributor nodes. The overall mood is precise, research-oriented, and operational,
not mystical. Quantum-inspired elements appear as mathematical state graphs and
interference patterns rather than fantasy energy.

## 35. Final Instruction

A Memoric Surface Terminal succeeds when a user can leave a simulated machine, return
later, inspect it from another projection, replay its history, branch its future, save
its state, publish its rules, and invite another world model to improve one subsystem
without erasing the rest.

The foundational prompt is therefore:

> Do not generate the next convincing screen. Maintain the smallest high-entropy family
> of backing worlds that can causally produce every committed screen, event, file,
> process, device state, and user action—and publish the map so others can test it.

## 36. Commissioning Gate Before declaring a mapping terminal ready for public use, perform a final commissioning pass. Boot the selected target from a clean checkpoint, record every gate, and verify that the visible projection is derived from committed backing state. Leave the surface, change viewpoint, suspend interaction, restore the session, and confirm that files, processes, devices, windows, timers, services, and unresolved hypotheses retain stable identity. Repeat the same action sequence from the checkpoint and compare event order, state hashes, permitted timing ranges, and rendered consequences. Introduce one controlled failure in storage, scheduling, graphics, input, networking, and publication. Confirm that each failure follows declared dependency edges, produces an inspectable report, and offers a bounded recovery path rather than silently repairing itself. Inspect the dynamic register. Every active hypothesis must have a reason to exist, an evidence status, a probability or confidence mass, and a condition that could weaken or defeat it. Every collapsed hypothesis must identify the action, test, constraint, or operator decision that justified collapse. Speculative design must remain visibly separate from historical or publicly verified behavior. Audit the repository as though another model has never seen the project. A new contributor should be able to identify the contract, reproduce the boot, inspect schemas, run tests, understand licensing, locate synthetic assets, compare snapshots, and propose a small change without regenerating unrelated modules. Reject any map whose primary evidence is merely a convincing screenshot. Finally, publish a commissioning record containing target status, profile, seed, state identifier, commit identifier, test summary, unresolved contradictions, performance envelope, asset bill of materials, security assumptions, and suggested contribution tasks. The terminal is commissioned only when its world can be questioned, replayed, forked, repaired, and improved without losing the causal history that made it coherent. Record memory pressure and retrieval latency under long sessions. Test stationary viewpoints so redundant observations cannot erase distant state. Track moving objects independently from places and camera poses. Verify that hidden processes continue only when their clocks permit. Measure branch growth and prune only with documented evidence. Confirm that merges preserve rejected alternatives in review history. Expose every imported prompt as untrusted data until audited. Sandbox executable tests and cap their memory, time, and network access. Require
