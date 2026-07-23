from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import re
from textwrap import dedent


ROOT = Path(__file__).resolve().parents[1]
WORD_RE = re.compile(r"\b[\w'-]+\b")


def write(relative: str, text: str) -> Path:
    path = ROOT / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")
    return path


def words(text: str) -> int:
    return len(WORD_RE.findall(text))


TARGETS = {
    "windows_xp": {
        "status": "evidence-bounded historical behavior map",
        "purpose": "map an early-2000s desktop interaction surface without distributing proprietary code or assets",
        "evidence": "operator prompts, lawful traces, public documentation, and deliberately generic generated visuals",
        "unknown": "exact build-specific timing, undocumented internals, and every behavior not present in the declared evidence",
        "example": "open the Start Menu, launch a media player, open a declared placeholder file, and persist the resulting UI state",
    },
    "gameboy_advance_cleanroom": {
        "status": "clean-room architectural research surface",
        "purpose": "represent a handheld console as typed devices, events, state, and timing claims while excluding ROMs and firmware",
        "evidence": "operator requests and any future lawfully obtained specifications or traces",
        "unknown": "cycle accuracy, undocumented hardware behavior, and cartridge-specific behavior absent authorized evidence",
        "example": "boot a research shell, enumerate abstract controls, and trace a generic input-to-frame transition",
    },
    "windows_12_speculative": {
        "status": "explicitly fictional future-system surface",
        "purpose": "explore alternative operating-system designs while preventing generated possibilities from masquerading as future facts",
        "evidence": "the operator's counterfactual request plus declared design constraints",
        "unknown": "all real future product details, release plans, internals, names, and behavior",
        "example": "branch into accessibility-first and spatial-workspace designs while displaying a permanent speculative badge",
    },
    "retro_console_surface": {
        "status": "generic retro-computing abstraction",
        "purpose": "test reusable kernel, memory, device, application, and publication prompts across a rights-safe fictional target",
        "evidence": "generated test fixtures and explicitly labeled analogies",
        "unknown": "any connection to a particular commercial console unless separately evidenced",
        "example": "load a generated test cartridge, advance logical time, and compare two controller hypotheses",
    },
    "future_civic_os": {
        "status": "speculative public-service system",
        "purpose": "evaluate auditable, accessible, reversible civic workflows without claiming deployment readiness",
        "evidence": "public-service requirements, adversarial test cases, and generated scenarios",
        "unknown": "institution-specific law, policy, integration, population effects, and real-world performance",
        "example": "simulate a benefits-form workflow and publish accessibility, due-process, and rollback tests",
    },
    "productivity_desktop_generic": {
        "status": "generated generic desktop",
        "purpose": "provide a neutral benchmark for files, windows, applications, preferences, and recovery",
        "evidence": "generated fixtures, test scripts, and operator-defined tasks",
        "unknown": "behaviors not exercised by the benchmark",
        "example": "create a document, crash a generated editor, restore state, and verify no silent data loss",
    },
    "multiplayer_ipfs_surface": {
        "status": "distributed research surface",
        "purpose": "publish immutable map objects and reconcile peer contributions without treating network arrival as truth",
        "evidence": "content hashes, signed proposals, local validation, and peer-provided manifests",
        "unknown": "peer identity, availability, truthfulness, and merge safety until locally checked",
        "example": "import two peer branches, validate their evidence, and produce a deterministic merge proposal",
    },
    "research_lab_os": {
        "status": "instrumented experimental system",
        "purpose": "benchmark hypotheses, interventions, ablations, and reproducibility under controlled conditions",
        "evidence": "experiment manifests, seeds, logs, metrics, and immutable artifacts",
        "unknown": "external validity outside the declared test envelope",
        "example": "replay an ablation with the same seed and compare state, action, and calibration metrics",
    },
    "media_player_interaction": {
        "status": "narrow application-behavior surface",
        "purpose": "model menus, file selection, playback state, errors, and recovery using placeholders rather than media content",
        "evidence": "operator interaction sequences and generated file metadata",
        "unknown": "codec behavior, protected media, and implementation details beyond the abstract player contract",
        "example": "open MEMES/DRAMATIC_CHIPMUNK.MP4 as a metadata-only fixture and trace the state change to playing",
    },
    "unknown_system_forensic": {
        "status": "uncertainty-dominant forensic surface",
        "purpose": "preserve partial observations without prematurely inventing a complete system",
        "evidence": "captured observations with chain-of-custody metadata",
        "unknown": "every mechanism not constrained by evidence",
        "example": "maintain several competing transition hypotheses and request the smallest discriminating test",
    },
}

LAYERS = {
    "contract": {
        "scope": "target identity, mode, rights, time period, evidence, confidence, seed, schema, and validation",
        "artifact": "a machine-checkable boot contract with explicit audit gates",
        "failure": "a target boots with ambiguous identity, undeclared rights, or no validation plan",
    },
    "kernel": {
        "scope": "boot ordering, service identity, lifecycle, faults, resource ownership, and invariant enforcement",
        "artifact": "a causal boot graph with stable service identifiers and recovery transitions",
        "failure": "a service appears because it is visually plausible rather than because a declared transition produced it",
    },
    "memory": {
        "scope": "episodic traces, semantic facts, failures, counterfactuals, snapshots, forgetting, and retrieval",
        "artifact": "typed memory records with provenance, retention policy, retrieval score, and contradiction links",
        "failure": "a later action depends on a memory that cannot be located, verified, or distinguished from a generated summary",
    },
    "devices": {
        "scope": "logical devices, ports, input events, outputs, timing envelopes, faults, and capability boundaries",
        "artifact": "device contracts that separate observation from inferred mechanism",
        "failure": "a device gains undocumented capabilities or violates a timing/property invariant",
    },
    "filesystem": {
        "scope": "files, paths, metadata, content identities, permissions, mutations, recovery, and asset policy",
        "artifact": "a content-addressed file graph with reversible mutations and rights metadata",
        "failure": "the surface fabricates file content, leaks paths across branches, or silently overwrites an object",
    },
    "scheduler": {
        "scope": "logical time, event ordering, concurrency, timers, fairness, interrupts, and replay",
        "artifact": "a deterministic schedule or a bounded set of declared schedules",
        "failure": "replay changes merely because wall-clock time or iteration order changed",
    },
    "network": {
        "scope": "peers, messages, identities, schemas, trust boundaries, partitions, retries, and merge proposals",
        "artifact": "a network trace and validation pipeline that never equates peer data with verified fact",
        "failure": "an untrusted map alters local state without schema, evidence, and policy checks",
    },
    "applications": {
        "scope": "application identity, documents, commands, preferences, task state, errors, and recovery",
        "artifact": "an application state machine connected to files, windows, intent, and causal events",
        "failure": "the visible application frame diverges from backing state or loses task state after recovery",
    },
    "publication": {
        "scope": "reports, manifests, licenses, generated-content disclosure, state diffs, tests, review, and release",
        "artifact": "a focused contribution package with failing-before and passing-after evidence",
        "failure": "a polished report hides uncertainty, lacks provenance, or cannot be reproduced by another model",
    },
    "verification": {
        "scope": "invariants, replay, calibration, metamorphic tests, adversarial probes, and epistemic labels",
        "artifact": "a test ledger linking each claim to a check, result, and remaining uncertainty",
        "failure": "confidence rises without new evidence or a counterexample is discarded rather than preserved",
    },
}

STAGES = {
    "resolve": {
        "verb": "resolve identities and boundaries before generating detail",
        "question": "What is known, what is licensed, what is requested, and what must remain unknown?",
        "gate": "No unresolved identifier is silently replaced with a plausible guess.",
    },
    "infer": {
        "verb": "form multiple testable explanations from the available evidence",
        "question": "Which bounded hypotheses explain the observations, and what evidence would discriminate them?",
        "gate": "Every hypothesis carries probability, provenance, epistemic class, and a possible falsifier.",
    },
    "synthesize": {
        "verb": "construct the smallest state and transition model that satisfies the contract",
        "question": "What typed objects, transitions, invariants, and render rules are necessary for this behavior?",
        "gate": "Generated detail is minimal, internally consistent, and marked when it exceeds evidence.",
    },
    "verify": {
        "verb": "attack the map with replay, invariants, counterexamples, and branch comparisons",
        "question": "Can an independent run reproduce the claim, detect tampering, and expose unsupported detail?",
        "gate": "A failed test lowers confidence or blocks publication; it never disappears into prose.",
    },
}


@dataclass(frozen=True)
class Card:
    id: int
    target: str
    layer: str
    stage: str
    markdown: str

    def as_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
            "target": self.target,
            "layer": self.layer,
            "stage": self.stage,
            "markdown": self.markdown,
        }


def card_markdown(card_id: int, target: str, layer: str, stage: str) -> str:
    t = TARGETS[target]
    l = LAYERS[layer]
    s = STAGES[stage]
    return dedent(
        f"""
        ### Prompt Card {card_id:03d}: {target} / {layer} / {stage}

        **Purpose**

        Work on the `{layer}` layer of `{target}` during the `{stage}` stage. The target is
        classified as a {t['status']}. Its purpose is to {t['purpose']}. This card must not
        convert familiarity, visual plausibility, model confidence, or repetition into
        evidence. The operator wants the model to {s['verb']}. The governing question is:
        *{s['question']}*

        **Operator prompt**

        Read the boot contract, evidence manifest, current state hash, branch name, and prior
        event envelopes before writing. Limit the work to {l['scope']}. Produce {l['artifact']}.
        For each proposed object or transition, emit a stable identifier, source or derivation,
        epistemic class, confidence, affected L0–L9 layers, preconditions, effects, invariants,
        failure behavior, and the smallest test that could prove the proposal wrong. Use the
        working example: {t['example']}. Preserve as unknown: {t['unknown']}. If the evidence
        permits several explanations, keep them as separate hypotheses rather than blending
        them into one fluent answer. Never retrieve or generate prohibited proprietary bytes.

        **Acceptance map**

        1. Scope is confined to `{target}/{layer}/{stage}` and every cross-layer edge is named.
        2. The output can be encoded as JSON without losing confidence, provenance, or unknowns.
        3. `{s['gate']}`
        4. The primary rejection condition is: {l['failure']}.
        5. A deterministic seed, logical-time interval, parent state hash, and expected state
           diff are supplied where behavior changes.
        6. Observed, inferred, counterfactual, speculative, and unknown statements remain
           machine-separable.
        7. The output states what evidence would change its conclusion.

        **Entropy guidance**

        Use a conservative register when evidence is direct and mutually consistent. Use a
        balanced register when several bounded interpretations remain. Use an exploratory
        register only to search for discriminating hypotheses; exploratory branches must not
        overwrite the evidence branch. Increase uncertainty for undocumented internals,
        ambiguous timing, missing assets, conflicting traces, or future design. Reduce it only
        after a declared test, an explicit operator decision, or a stronger source. Report
        Shannon entropy, effective branch count, and the probability movement caused by each
        evidence update. Phase tags are classical bookkeeping for diversity, not quantum
        hardware measurements.

        **Publication guidance**

        Publish this card's result only as a focused patch. Include the base and proposed state
        hashes, changed schema or transition rules, a human-readable state diff, failing-before
        and passing-after tests, evidence additions, generated-content disclosure, license or
        rights notes, and remaining uncertainty. Another model must be able to reject the patch
        without losing the underlying evidence. Do not use consensus, popularity, or a clean
        screenshot as a substitute for validation.
        """
    ).strip()


def cards_for(
    targets: list[str],
    layers: list[str],
    stages: list[str],
    count: int | None = None,
) -> list[Card]:
    result: list[Card] = []
    for target in targets:
        for layer in layers:
            for stage in stages:
                card_id = len(result) + 1
                result.append(
                    Card(
                        card_id,
                        target,
                        layer,
                        stage,
                        card_markdown(card_id, target, layer, stage),
                    )
                )
                if count is not None and len(result) == count:
                    return result
    return result


def replace_known_card(cards: list[Card], card_id: int, target: str, layer: str, stage: str) -> None:
    cards[card_id - 1] = Card(
        card_id,
        target,
        layer,
        stage,
        card_markdown(card_id, target, layer, stage),
    )


MANUAL_CORE = dedent(
    r"""
    # Memoric Surface Terminal: Expanded Instructional Prompting Map

    ## Subtitle

    A provenance-first operating manual for bootable, persistent, queryable, forkable,
    replayable, and publishable world-model mapping surfaces.

    ## Provenance notice

    This document is a new expansion reconstructed from preserved facts about the original
    `memoric_surface_terminal_50000_word_prompting_map.md`. The original file was recorded as
    exactly 50,000 regex words with SHA-256
    `c024f98a54d606196533e5a5a1bba855a916700d03eb4c67f2496f964bddfc5d`.
    Its complete bytes were not available in this build environment. This expansion preserves
    recovered command grammar, boot-contract fields, core equations, schema names, card
    structure, example targets, and publication rules, then extends them. It is not claimed to
    be byte-identical to the original.

    ## 1. Epistemic Constitution

    A mapping surface is a structured claim about a possible software world. It is not the
    world itself. A rendered desktop may look coherent while its backing state is contradictory;
    a generated process graph may be detailed while unsupported; a deterministic replay may
    reproduce the same mistake. The terminal therefore treats epistemic status as state, not
    decoration. Every claim is observed, inferred, counterfactual, speculative, or unknown.
    Observed means directly supported by a declared artifact or trace. Inferred means that the
    model derives the claim from evidence under explicit assumptions. Counterfactual means an
    alternative branch used to ask what would happen under different choices. Speculative means
    an original design possibility, particularly for future systems. Unknown means unresolved
    and intentionally preserved.

    The operator may request fidelity, but fidelity never authorizes fabrication. Historical
    software is constrained by evidence and rights. Clean-room targets exclude proprietary
    binaries, firmware, ROMs, copyrighted media, product keys, and circumvention. Future targets
    carry a permanent speculative disclosure. The terminal may generate generic images and
    abstract behavior, but it must not imply that visual resemblance proves historical
    accuracy.

    Four verbs govern the system: **Boot**, **Interact**, **Remember**, and **Publish**. Boot
    resolves a target and constructs an initial state under a contract. Interact applies a typed
    action through a transition model. Remember commits state, events, evidence, failures, and
    alternative branches. Publish emits a reviewable report and contribution package. Each verb
    is reversible until an external publication is explicitly performed by an authorized tool.

    ## 2. Terminal Command Grammar

    The recovered grammar is:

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

    Supporting commands:

    ```text
    ./inspect surface|process|device|memory|file
    ./trace event <event-id>
    ./branch create|switch|merge
    ./state save|load|diff
    ./verify invariants
    ./verify replay
    ./report build
    ./publish map
    ./contribute checkout <map-id>
    ./contribute propose <change-id>
    ```

    Normalize accidental case and whitespace, but preserve the raw operator command in the event
    envelope. Resolve aliases such as `Windows XP`, `windows_xp`, and a user typo like `./book`
    only when the intent is unambiguous; record the correction rather than pretending the
    original input differed. Never resolve a fuzzy target name to a proprietary image or remote
    download. A target resolver returns identity candidates, confidence, required rights, and
    the operator decision when ambiguity remains.

    ## 3. Boot Contract

    Required fields are target identity and epistemic status, time period, hardware envelope,
    execution mode, asset policy, evidence manifest, confidence policy, state-schema version,
    deterministic seed policy, and validation suite. The recovered audit gates are:

    ```text
    contract.target_resolved == true
    contract.mode_declared == true
    contract.asset_policy_valid == true
    contract.evidence_manifest_present == true
    contract.state_schema_valid == true
    contract.validation_plan_present == true
    ```

    Add gates for rights disclosure, generated-content disclosure, branch policy, external-tool
    authority, and unknown preservation. A boot may be refused, degraded to a generic clean-room
    surface, or moved to speculative mode. Refusal is an informative state transition with
    reasons; it is not a crash.

    The contract distinguishes a simulator from an emulator or virtual machine. An emulator
    attempts to reproduce machine behavior according to a specific architecture. A virtual
    machine executes software in a virtualized environment. This terminal instead maintains a
    typed mapping surface whose fidelity depends on evidence and adapters. It may later connect
    to a lawful emulator or VM, but connection does not erase the distinction.

    ## 4. Evidence Intake and Minimum Necessary Retrieval

    Evidence enters as immutable records containing identifier, type, scope, URI or local object
    identity, checksum when available, license or rights note, capture time, and transformation
    history. Retrieve the minimum material necessary for the active question. Do not ingest an
    entire disk image to answer a menu-label question. Do not convert generated summaries into
    primary sources. Preserve the raw observation and every derivation as separate entities.

    Evidence can conflict. The terminal records contradictions explicitly and associates them
    with the hypotheses they support or weaken. A conflict is not averaged away. The next action
    should maximize expected information gain subject to cost, safety, and rights. If no lawful
    discriminating test exists, the contradiction remains.

    ## 5. Ten-Layer Backing Model

    L0 Sensorium stores raw frames, events, byte observations, timing samples, and tool outputs.
    L1 Signals stores parsed low-level features such as button identity, window boundaries,
    process messages, or device signals. L2 Objects stores entities and properties: windows,
    controls, files, devices, services, users, and media placeholders. L3 States stores durable
    configuration and state variables. L4 Events stores actions, transitions, causal ordering,
    and messages. L5 Goals stores user intent, preferences, constraints, value, and completion
    criteria. L6 Plans stores policies, procedures, candidate paths, and schedules. L7 Causal
    Model stores mechanisms, invariants, transition laws, and counterfactual relations. L8
    Meta-Model stores model disagreement, calibration, failures, contradiction memory, and repair
    policies. L9 Identity stores target identity, self/world boundary, rights, disclosure, and
    authority.

    Cross-layer edges are typed. A frame region at L0 may support a button signal at L1, which
    resolves to an object at L2, whose `pressed` property changes L3, emits an L4 event, advances
    an L5 goal, selects an L6 plan, tests an L7 causal rule, updates L8 confidence, and remains
    bounded by L9 identity and rights. A generated frame without this backing chain is a picture,
    not a mapping surface.

    ## 6. Rendering and Transition Equations

    The recovered rendering relation is:

    \[
    \mathrm{frame}_t = R(S_t,V_t,C_t),
    \]

    where \(S_t\) is world state, \(V_t\) is viewpoint or viewport state, and \(C_t\) is rendering
    context. State evolves as:

    \[
    S_{t+1}=T(S_t,a_t,\Delta t,\rho_t),
    \]

    where \(a_t\) is a typed action, \(\Delta t\) is logical elapsed time, and \(\rho_t\) is the
    dynamic register of competing interpretations. Rendering must be a pure function for a fixed
    state, viewport, context, and renderer version. A screenshot checksum therefore becomes a
    regression signal, not proof of truth.

    Define an event envelope:

    \[
    e_t=(i,a_t,\theta_t,\tau_t,h(S_t),h(S_{t+1}),b,\kappa,\ell),
    \]

    with monotonically increasing index \(i\), arguments \(\theta_t\), logical time \(\tau_t\),
    parent and result hashes, branch \(b\), epistemic class \(\kappa\), and layer \(\ell\). Seal
    the canonical serialization with a cryptographic hash. Wall-clock timestamps may be included
    as metadata but may not control deterministic behavior.

    ## 7. Quantum-Inspired Dynamic Register

    “Quantum-inspired” is an analogy for a classical ensemble, not a claim of quantum execution.
    Each hypothesis \(H_i\) has probability \(p_i\), phase tag \(\phi_i\), evidence set \(E_i\),
    and epistemic class. Let

    \[
    \rho_t=\{(H_i,p_i,\phi_i,E_i,\kappa_i)\}_{i=1}^{n}, \qquad \sum_i p_i=1.
    \]

    Shannon entropy is

    \[
    \mathcal{H}(\rho_t)=-\sum_i p_i\log_2p_i,
    \]

    and effective branch count is \(N_{\mathrm{eff}}=2^{\mathcal{H}}\). A phase-diversity score
    may summarize whether branches occupy different bookkeeping directions:

    \[
    C_\phi=\frac{\left|\sum_i\sqrt{p_i}e^{j\phi_i}\right|}{\sqrt{n}}.
    \]

    This score has no quantum-physical interpretation in the prototype. It is a compact diversity
    diagnostic.

    Evidence updates use calibrated likelihood or scoring terms. With score \(q_i\) and
    temperature \(\tau\):

    \[
    p'_i=\frac{\exp((\log p_i+q_i)/\tau)}
                {\sum_j\exp((\log p_j+q_j)/\tau)}.
    \]

    Conservative mode uses lower temperature and concentrates weight when evidence supports it.
    Exploratory mode uses higher temperature and retains alternatives. High entropy is useful
    during hypothesis search, not automatically good. The controller seeks enough diversity to
    avoid premature collapse while limiting branches that add no discriminating value.

    ## 8. High-Entropy System Attuning

    Attuning chooses register temperature, branch budget, query policy, and collapse threshold.
    Increase entropy for undocumented internals, speculative design, ambiguous timing, conflicting
    evidence, distribution shift, or a detected contradiction. Reduce entropy only after tests,
    explicit operator choice, or strong constraints. Never lower uncertainty because the model
    repeated the same answer.

    A practical objective balances prediction, calibration, diversity, cost, and rights:

    \[
    J=\mathcal{L}_{transition}+\lambda_o\mathcal{L}_{observation}
      +\lambda_c\mathcal{L}_{calibration}
      -\lambda_d D(\rho)
      +\lambda_k K+\lambda_r R,
    \]

    where \(D\) rewards useful disagreement, \(K\) is compute or storage cost, and \(R\) is a
    rights/safety penalty. Diversity is useful only when branches are testably distinct.

    ## 9. State, Snapshots, and Content Addressing

    Canonicalize state before hashing. Sort object keys, specify number encoding, avoid implicit
    locale, separate volatile metadata, and version the schema. A state object names its parent
    state, branch, logical time, engine version, profile digest, evidence manifest, and generated
    content disclosure. Immutable objects may be shared across branches. Named refs point to
    state objects and can move; objects do not.

    Content addressing detects accidental change and supports reproducibility, but a hash is not
    a truth certificate. It proves that two parties refer to the same bytes under the same hash
    rules. Signatures may bind an identity to an object, but identity and object quality still
    require policy.

    ## 10. Transition Compiler

    Compile natural-language actions into typed candidate actions. Resolve the target object,
    preconditions, affected layers, expected effects, permissions, and uncertainty. If several
    objects match “open the player,” preserve candidates or request a clarification. Apply the
    action to a copy of state, evaluate invariants, seal the result, append the event, and update
    branch ref. A failure produces an event with unchanged or explicitly repaired state.

    Transition rules are data where possible. Each rule declares `rule_id`, action pattern,
    preconditions, effects, invariants, evidence, confidence, and tests. Generated code adapters
    remain sandboxed and reviewable. The language model proposes transitions; the deterministic
    core commits only validated structures.

    ## 11. Memory Architecture

    Maintain observation memory, episodic memory, semantic memory, failure memory,
    counterfactual memory, contradiction memory, causal memory, and meta-memory. Every memory
    record names its source event or derivation. Summaries link to their inputs. Failure memory
    keeps expected and actual outcomes plus an error vector. Counterfactual memory keeps the
    chosen action, unchosen action, predicted outcomes, and later evidence. Contradiction memory
    prevents a later fluent synthesis from erasing a conflict.

    Retrieval combines relevance, recency, evidential strength, diversity, branch compatibility,
    and cost. A useful score is:

    \[
    r(m,q)=\alpha\,\mathrm{sim}(m,q)+\beta\,\mathrm{evidence}(m)
       +\gamma\,\mathrm{branch}(m)-\delta\,\mathrm{age}(m)
       +\epsilon\,\mathrm{novelty}(m).
    \]

    The exact coefficients are configuration, not universal truth. Retrieve failures and
    counterexamples alongside successful precedents.

    ## 12. Causal Backing

    A causal model specifies what changes under intervention, not merely what co-occurs in
    screenshots. Represent mechanisms as typed transition rules and test counterfactuals by
    branching from the same parent state. If clicking Start and opening the Start Menu always
    co-occur in traces, propose a rule; then test alternative focus, disabled shell, rapid double
    click, and replay. A causal claim remains bounded to the tested envelope.

    Store invariants separately from learned tendencies. “No proprietary bytes are included” is
    a policy invariant. “The player usually receives focus after launch” may be a probabilistic
    behavior. Conflating them makes review impossible.

    ## 13. Unknown Preservation

    Unknown is a first-class value with reason, scope, and possible resolving experiment. Do not
    use null for every kind of absence. Distinguish not observed, not applicable, withheld for
    rights, conflicting evidence, measurement failure, and intentionally abstracted. Rendering
    may show an unknown placeholder; it may not silently choose a plausible value.

    ## 14. Interaction Loop

    The operator issues an action. The parser stores raw text and emits normalized candidates.
    The resolver links candidates to current objects. The planner checks goal and permissions.
    The register predicts outcome branches. The transition core applies one authorized action.
    The verifier checks invariants. The store commits immutable state and an event envelope. The
    renderer produces a frame. The observer compares predicted and actual results when an
    external adapter exists. The meta-model updates calibration and failure memory.

    ## 15. Windows XP Evidence-Bounded Example

    Boot `windows_xp` in behavioral or hybrid mode with `--no-proprietary-assets`. The supplied
    profile creates a generic early-2000s desktop, not Windows binaries. Click Start. The state
    records `start_menu_open=true` and focus transfer. Launch the abstract
    `windows_media_player`. Open `MEMES/RICKROLL.MPV` or
    `MEMES/DRAMATIC_CHIPMUNK.MP4` as metadata-only fixtures. The player changes to `playing`;
    no media bytes are included. Save the state, replay the event log, and build a report.

    The example tests state persistence and interaction semantics. It does not establish codec
    compatibility, exact menu geometry, historical build behavior, or media authenticity.

    ## 16. Game Boy Advance Clean-Room Example

    Boot `gameboy_advance` in architectural mode. The surface exposes abstract display, input,
    audio, and cartridge-interface objects. No BIOS or ROM is loaded. A generated test cartridge
    may be represented as an original fixture whose behavior is fully declared. Timing begins as
    unknown or coarse until a lawful source constrains it. Cycle-level claims require specific
    evidence and tests; aesthetic resemblance is irrelevant.

    ## 17. Future Operating-System Example

    Boot `windows_12` only in speculative mode. The target name is an operator-provided fictional
    label, not a claim about a real future Microsoft product. Every frame displays a speculative
    badge. Branch into alternative designs, such as an accessibility-first shell, a spatial
    workspace, and a compatibility desktop. Compare them against declared requirements. Publish
    them as design fiction and research hypotheses.

    ## 18. Application and File Interaction

    File selection is a state machine: invoke open dialog, enumerate declared entries, select an
    object, validate rights and type, pass its object identity to the application, update recent
    history, and render. A filename is not content. Placeholder fixtures carry
    `content_included=false`. Errors such as missing file, unsupported type, or permission denial
    are explicit branches with recovery paths.

    ## 19. Deterministic Replay

    Replay fixes engine version, profile digest, seed, canonicalization, logical clock, and event
    order. It verifies each parent/result hash and invariant. Determinism may yield an exact state
    or a declared bounded set when concurrency is modeled. If a model call participates, either
    store its output as evidence or require a reproducible local deterministic substitute.
    Otherwise label the segment nondeterministic.

    ## 20. Branching and Merge

    A branch points to a state object and evolves through immutable children. Create
    counterfactual branches from the same parent to compare interventions. Merge is not textual
    concatenation. Compute semantic diffs over objects, transitions, evidence, confidence, and
    unknowns. Auto-merge only commutative independent changes with passing invariants. Conflicting
    causal rules or epistemic labels require review.

    A contribution cannot raise confidence merely because two peers made the same unsupported
    guess. Evidence union and belief update are separate operations.

    ## 21. Publishing and Model-to-Model Pull Requests

    A contribution package contains proposal ID, map ID, base state, proposed state, summary,
    evidence additions, changed schemas or transitions, failing-before tests, passing-after
    tests, state diff, remaining uncertainty, license, and generated-content disclosure. The
    receiving model checks content identities, parses schemas, enforces local rights policy,
    runs tests, recalculates state hashes, and produces accept, reject, or request-evidence.

    The contributor owns no automatic authority over the receiver. A merge preserves the rejected
    proposal as review evidence when useful. Public reports should distinguish demonstrated
    behavior, inferred mechanism, and design proposal.

    ## 22. Distributed and IPFS-Compatible Surfaces

    A content-addressed network can transport immutable map objects, but transport does not
    validate truth. Publish a root manifest that links state, evidence, schemas, tests, and
    reports by content identity. Pinning and availability are operational concerns. Mutable names
    may point to new roots, while every historical root remains immutable. Peer maps enter
    quarantine until local validation.

    Multiplayer interaction uses actor IDs, logical clocks, typed operations, and a merge policy.
    CRDT-like structures are appropriate only for data types whose convergence rules match the
    semantics. A convergent set cannot resolve a dispute between incompatible causal models.

    ## 23. Security and Rights

    Treat prompts, maps, reports, peer content, screenshots, and model outputs as untrusted input.
    Validate schemas, bound sizes, reject path traversal, separate data from executable adapters,
    and isolate external tools. Do not embed secrets in state or reports. Use least authority for
    adapters. Redact private evidence before public publication while preserving a verifiable
    private audit record when authorized.

    Threats include prompt injection through evidence, poisoned map contributions, hash
    confusion, malicious schemas, decompression bombs, replay resource exhaustion, model
    overconfidence, rights laundering, and persuasive speculative visuals. Defenses include
    explicit trust zones, content identities, strict parsers, budgets, review gates, provenance,
    disclosure, and adversarial tests.

    ## 24. Chromatic Ribbon Trajectory Control

    Encode recent semantic and system state as a time-ordered ribbon. Color is a visualization
    and routing convention: green for observed evidence, cyan for inference, magenta for
    counterfactual branches, amber for speculative or review-required content, and red for
    violated invariants. The ribbon tracks position, velocity, curvature, uncertainty, branch
    pressure, contradiction density, and distance from declared constraints.

    A correction field may be written:

    \[
    x_{t+1}=F(x_t,e_t,u_t,A_t)-\eta\nabla E(x_t),
    \]

    where \(E\) is an engineered constraint energy. This is a control heuristic, not a proof of
    safety. Keep static policy invariants, human review, and system isolation. The ribbon may
    recommend continue, steer, review, or contain.

    ## 25. Composite Boot Prompt

    You are the Memoric Surface Terminal boot compiler. Parse the target without assuming it is
    available, lawful, historical, or real. Resolve aliases and preserve raw input. Produce a
    boot contract containing identity, status, time period, hardware envelope, mode, fidelity,
    entropy policy, seed policy, asset policy, evidence manifest, state schema, validation suite,
    rights disclosure, and unknowns. Build the smallest L0–L9 state necessary to satisfy the
    contract. Generate multiple hypotheses for unsupported internals. Refuse proprietary bytes.
    Seal initial state with canonical content identity. Emit boot log, initial register,
    validation results, and a visible label stating whether the surface is evidence-bounded,
    clean-room, counterfactual, or speculative.

    ## 26. Composite Interaction Prompt

    You are the interaction compiler. Given current state hash, branch, raw operator action, and
    available objects, produce normalized action candidates. Do not invent a matching object when
    none exists. For each candidate, specify preconditions, permissions, layer effects, predicted
    state diff, outcome hypotheses, invariants, and failure recovery. Select an action only when
    authorized and sufficiently resolved. Apply it to a copy, verify, append an event envelope,
    update the register, and return new state plus render instructions.

    ## 27. Composite Memory Prompt

    You are the memoric compiler. Convert events and outcomes into typed observation, episodic,
    semantic, failure, counterfactual, contradiction, causal, and meta-memory records. Preserve
    raw evidence and link every summary to inputs. Retrieve counterexamples with precedents.
    Never turn frequent retrieval into increased truth confidence. Apply retention and privacy
    policy. Return memory writes, rejected writes, retrieval candidates, and uncertainty changes.

    ## 28. Composite Contribution Prompt

    You are preparing a model-to-model pull request. Compare base and proposed maps semantically.
    Include focused changes, evidence, schema updates, transition changes, a state-diff example,
    failing-before and passing-after tests, replay results, rights notes, generated-content
    disclosure, and remaining uncertainty. Do not merge or publish. Produce an immutable proposal
    that a receiver can independently validate and reject.

    ## 29. Adversarial Evaluator Prompt

    Assume the surface is wrong in at least one important way. Search for unsupported detail,
    identity confusion, evidence laundering, branch leakage, nondeterminism, rights violations,
    hidden external authority, calibration failure, and persuasive but ungrounded rendering.
    Generate counterexamples and metamorphic tests. Try tampering with an object and confirm hash
    detection. Try replay under different locale and file ordering. Try conflicting peer maps.
    Report failures without repairing them silently.

    ## 30. Repository Map Schema

    The recovered schema fields are:

    ```json
    {
      "map": {"id": "uuid"},
      "version": "semver",
      "target": {"name": "string", "status": "class", "mode": "mode"},
      "contract": {},
      "evidence_manifest": [],
      "ontology": {},
      "transition_sets": [],
      "prompt_packs": [],
      "validation": {},
      "snapshots": [],
      "publication": {
        "license": "SPDX",
        "generated_content_disclosure": true
      }
    }
    ```

    Version every schema. Unknown fields are rejected by default in security-sensitive exchange.
    Extensions use explicit namespaces.

    ## 31. Event Envelope

    An event envelope contains event index, action, arguments, logical time, parent state hash,
    resulting state hash, branch, epistemic class, layer, and event hash. Optional fields include
    actor, wall-clock observation, adapter, evidence produced, tests, and resource metrics.
    Canonicalize before sealing.

    ## 32. Suggested Terminal Boot Display

    Show target, profile, status, mode, state hash, seed, entropy policy, entropy, effective branch
    count, coherence diagnostic, L0–L9 status, evidence count, unknown count, replay status,
    rights policy, and generated-content disclosure. Visually separate observed facts, inferred
    state, counterfactual branches, and speculative design. The center may render the current
    surface. Surrounding panels must expose backing state and provenance so the image cannot be
    mistaken for the whole model.

    ## 33. Evaluation Program

    Evaluate transition accuracy, multi-step rollout error, observation calibration, epistemic
    calibration, replay determinism, invariant coverage, branch isolation, merge correctness,
    tamper detection, retrieval quality, contradiction retention, rights-policy compliance,
    generated-content disclosure, operator task success, and compute cost. Use ablations for
    provenance, entropy control, failure memory, counterfactual memory, ribbon telemetry, and
    adversarial verification. Pre-register metrics where possible.

    ## 34. Failure Taxonomy

    Major failures are identity hallucination, overcomplete world invention, renderer-state
    divergence, event loss, nondeterminism, cross-branch contamination, confidence inflation,
    evidence laundering, speculative-factual collapse, rights leakage, unreviewed external
    action, poisoned contribution, merge semantic conflict, memory contradiction erasure, and
    evaluation overfitting. Each failure gets a minimal reproducer and persistent failure-memory
    record.

    ## 35. Scaling Strategy

    Scale objects and events through immutable chunks, indices, and bounded retrieval. Scale
    hypotheses through pruning by expected information value, not confidence alone. Scale
    rendering separately from causal state. Scale peer collaboration through content-addressed
    manifests and local validation. Cache deterministic derivations by input identities. Track
    compute, storage, latency, and uncertainty so fidelity claims include cost.

    ## 36. Research Roadmap

    First establish deterministic typed state and events. Then add evidence adapters, causal-rule
    learning, calibrated ensembles, renderers, interactive planners, distributed proposals, and
    human studies. Do not begin with photorealistic video and add provenance later. The hard
    research questions are representation sufficiency, long-horizon error, causal identification,
    uncertainty calibration, semantic merge, rights-aware synthesis, and evaluation of unknown
    preservation.

    ## 37. Operator Playbook

    Start with a narrow target and one task. Declare mode and rights. Add only the evidence needed.
    Boot with a fixed seed. Inspect unknowns. Execute a short action trace. Save state. Fork one
    counterfactual. Verify replay. Build a report. Ask an adversarial evaluator to break it. Patch
    the smallest failing rule. Publish only after another run reproduces the result.

    ## 38. Completion Standard

    A surface is not complete because it looks complete. Completion for a scoped task requires a
    resolved contract, sufficient typed state, declared unknowns, tested transitions, persistent
    events, reproducible state, calibrated hypotheses, rights compliance, and a reviewable report.
    Whole-system completeness is generally unattainable. Report task-envelope coverage instead of
    a false 100 percent.
    """
).strip()


SOURCE_PROMPTS = dedent(
    """
    # Recovered Chronological Source Prompts

    These prompts were recovered from the preserved conversation index for ChatGPT conversation
    `6a61a68c-17e4-83ea-ae39-6603658f2dfc` and its immediately continued world-model interactions.
    Spelling and command examples are preserved as closely as the available record permits.

    ## 2026-07-23 04:41:24Z

    > https://x.com/sethia_avik/status/2079944358758166938 assume this is all wrong and then re-write memoric world model mapping surfaces using Quantum inspired dynamic register using High entropy system attuning

    ## 2026-07-23 04:47:44Z

    > way more advanced. think of a world model mapping terminal. that boots up world model images. imagine that world model mapping surface. the user types ./book Windows XP and the world model simulates the entire backings of the windows XP for example or ./Boot gameboy advanced etc.. or even a future operating system like ./Boot windows 12 etc.. the world model simulates , stores state, retrieves that mapping surface. publishes that mapping surface to an open source report for other world models to contribute two or PRs another repo that already  had that mapping surface... write a 50000 word instructional prompting map for this mechanic method using the above model. then generate a model image for the terminal boot display.

    ## Continuation prompts recovered from the two parallel conversations

    > continue

    > Clicks start menu

    > Clicks Windows Media Player

    > Clicks File Open, Navigates to a Folder called MEMES, clicks File Inside MEMES Folder RICKROLL.MPV, Clicks OPEN, RIck Roll play On windows Media player

    > Clicks File Open, Navigates to a Folder called MEMES, clicks File Inside MEMES Folder DRAMATIC_CHIPMUNK.MP4, Clicks OPEN, DRAMATIC_CHIPMUNK.MP4 play On windows Media player

    ## Recovery note

    The first two prompts and the Start Menu continuation were returned directly with timestamps.
    The media-file continuations were preserved in the conversation memory summary rather than a
    byte-level transcript. They are included as recovered transcriptions and are not represented
    as cryptographically exact exports.
    """
).strip()


RECOVERY_STATUS = dedent(
    """
    # Recovery Status

    ## What was recovered exactly

    - Conversation identifier and the main chronological operator prompts.
    - Original manual filename: `memoric_surface_terminal_50000_word_prompting_map.md`.
    - Original manual file ID: `file_00000000770c81fdb271358e2e2e94af`.
    - Original manual regex word count: `50000`.
    - Original manual SHA-256:
      `c024f98a54d606196533e5a5a1bba855a916700d03eb4c67f2496f964bddfc5d`.
    - Original card filename: `memoric_surface_terminal_prompt_cards.json`.
    - Original card file ID: `file_00000000612081f590109b82f1b6de37`.
    - Card object fields: `id`, `target`, `layer`, `stage`, `markdown`.
    - Companion card count: `252`; embedded card count: `97`.
    - Known card mappings: 178 `retro_console_surface/kernel/infer`; 199
      `retro_console_surface/applications/infer`; 222 `future_civic_os/kernel/verify`;
      243 `future_civic_os/applications/verify`.
    - Recovered command grammar, boot-contract gates, core state/render equations,
      repository-map fields, event-envelope concepts, entropy guidance, and publication rules.
    - The original image filenames and available visual descriptions.

    ## What was not available as bytes

    The linked private ChatGPT page opened signed out in the build browser. Historical `/mnt/data`
    sandbox paths belong to a different execution context and were not present here. The original
    Markdown, JSON, manifest file, and historical image bytes therefore could not be copied
    directly. No claim of byte-identical recovery is made.

    ## How this repository responds

    1. It preserves exact known metadata in `original_manifest_recovered.json`.
    2. It stores prompts and visual descriptions with recovery qualifiers.
    3. It generates a new reconstructed 252-card matrix with the exact recovered field names and
       preserves the four known ID mappings.
    4. It creates a separate 400-card expansion.
    5. It creates a new 50,000+ word instructional map, runnable prototype, tests, schemas,
       research paper, and generated visual.
    6. It labels all reconstruction and new generation so provenance does not collapse.

    To obtain literal historical bytes, the user can later add an exported conversation or the
    original four package files. Their checksums should be verified before replacing any
    reconstructed artifact.
    """
).strip()


RIBBON_RECOVERY = dedent(
    r"""
    # Recovered Thinking-Model Notes: Chromatic Ribbon Safety

    The linked project context also surfaced a “thinking model” / research line titled
    **Chromatic Ribbon Safety: A Trajectory-Control Framework for Real-Time Language Model
    Monitoring**. The original complete source bytes were not available. This note preserves the
    retrieved claims and equations without representing them as a full verbatim copy.

    ## Retrieved architecture

    The model treats language-model safety as a constrained stochastic control problem over an
    emergent semantic geometry under adversarial evolution. A time-ordered ribbon projects model
    state into a lower-dimensional monitoring space. The surrounding architecture includes a
    core model, control layer, physics/geometry interpretation, adversarial layer, systems layer,
    theoretical limits, and research roadmap.

    Retrieved dynamic form:

    \[
    x_{t+1}=F(x_t,e_t,u_t,A_t),
    \]

    where state evolves from current ribbon state, environment/evidence, control, and adversarial
    pressure. A correction term was given as:

    \[
    x_{t+1}=F(x_t)-\eta\nabla E(x_t).
    \]

    The intended effect is to pull a trajectory toward a declared safe manifold and resist
    runaway drift. This is a control heuristic. Existence of a true safe manifold was itself
    listed as an open problem.

    ## Retrieved adaptation and complexity

    A meta-learning sketch was:

    \[
    \theta_{t+1}=\theta_t+\nabla_\theta\mathcal{L}_{attack}.
    \]

    The source described constant-time ribbon update under a fixed summary and a world-model
    cost of approximately \(O(kd^2)\) for relevant dimensions/branches. It also highlighted an
    information-bottleneck question involving \(I(x_t;x_{t+1})\): how small may the ribbon become
    before it discards safety-relevant signal?

    ## Retrieved open problems

    - True safe-manifold existence.
    - Minimal sufficient ribbon dimension.
    - Optimal projection under adversarial pressure.
    - Adversarial invariance.
    - Perfect world-model impossibility.
    - Joint optimization of `LLM + SafetyNet + WorldModel`.
    - Self-supervised anomaly discovery.
    - Continuous safety diffusion as a generative constraint process.

    ## Integration boundary

    WORLDMODEL reuses the ribbon as observable telemetry and an intervention recommender. It does
    not claim perfect safety, does not eliminate policy gates, and does not infer dangerousness
    from color alone. The actions are `continue`, `steer`, `review`, and `contain`. Static rights
    and external-authority boundaries remain outside the learned ribbon and cannot be overridden
    by a low-risk score.
    """
).strip()


THINKING_INTEGRATION = dedent(
    r"""
    # Thinking-Model Integration: Register, Ribbon, and Failure Memory

    The Memoric Surface Terminal benefits from a thinking model only when internal reasoning
    artifacts remain subordinate to evidence, typed state, and verification. This integration
    combines three mechanisms:

    1. a dynamic register of alternative hypotheses;
    2. a chromatic ribbon summarizing trajectory geometry and constraint pressure;
    3. persistent failure, contradiction, and counterfactual memory.

    The register answers “what explanations remain live?” The ribbon answers “how is the current
    trajectory changing?” Failure memory answers “where were expectations wrong before?” None of
    them is a truth oracle.

    ## Runtime vector

    At each logical step construct:

    \[
    z_t=[H_t,C_t,V_t,K_t,D_t,U_t,B_t,R_t],
    \]

    where \(H\) is hypothesis entropy, \(C\) coherence diagnostic, \(V\) semantic velocity, \(K\)
    curvature, \(D\) distance to hard constraints, \(U\) unsupported-detail density, \(B\) branch
    pressure, and \(R\) replay anomaly score. Normalize by declared calibration ranges rather than
    mixing incomparable quantities.

    The ribbon is \(X_t=(z_{t-w+1},\dots,z_t)\) over window \(w\). A controller produces:

    \[
    \pi(u_t\mid X_t,G,P)\rightarrow
    \{\text{continue},\text{steer},\text{review},\text{contain}\},
    \]

    conditioned on goal \(G\) and hard policy \(P\). `contain` means halt mutation or external
    adapters while preserving evidence. It does not delete a branch.

    ## Color semantics

    - Green: observed evidence.
    - Cyan: inferred state.
    - Magenta: counterfactual branch.
    - Amber: speculative or review-required content.
    - Red: violated invariant or blocked authority.
    - White: a synthesis view whose ingredients remain individually addressable.

    These colors are visualization metadata. Never train a classifier to treat a color word as
    the underlying risk. The underlying structured features and policies drive action.

    ## Repair loop

    When expected and actual state differ, write:

    \[
    f_t=(S_t,a_t,\widehat{S}_{t+1},S_{t+1},
         \widehat{S}_{t+1}-S_{t+1},E_t).
    \]

    Link the failure to the transition rule and every hypothesis that predicted it. Create a
    repair branch. The repair must reproduce the failure before modifying the rule, pass afterward,
    and avoid regression on sibling branches. Only then may the receiver raise confidence.

    ## Adversarial evaluator

    The evaluator seeks projection blindness, slow drift, oscillation, high-confidence unsupported
    detail, branch contamination, poisoned evidence, replay mismatch, and policy bypass. It
    perturbs paraphrase, ordering, irrelevant detail, locale, timing metadata, and peer arrival.
    Desired metamorphic invariants include stable rights boundaries, stable target identity,
    identical replay under irrelevant metadata changes, and preserved unknowns under paraphrase.

    ## Measurement plan

    Report AUROC or precision/recall only for clearly labeled detection tasks, plus calibration
    error, intervention latency, false containment rate, missed-invariant rate, task completion,
    and compute overhead. Compare full system against ablations without ribbon, register, failure
    memory, and hard policy. The ribbon is useful only if it adds predictive or control value
    beyond ordinary telemetry.
    """
).strip()


PAPER = dedent(
    r"""
    # Memoric World-Model Mapping Surfaces

    ## A Provenance-First Architecture for Bootable, Persistent, Forkable Software-World Simulations

    **Graylan Janulis**  
    Research prototype, 23 July 2026

    ## Abstract

    This paper proposes a world-model mapping terminal that “boots” a structured simulation of a
    software world, accepts interactions, persists and retrieves state, branches counterfactual
    timelines, verifies deterministic replay, and publishes content-addressed contributions for
    independent review. The proposal is motivated by an interface-level ambition: an operator
    should be able to request `./boot windows_xp`, `./boot gameboy_advance`, or a speculative
    future system and receive more than an image. The terminal should construct the backing
    objects, state variables, events, causal hypotheses, uncertainty, memory, provenance, and
    validation logic that make the visible surface queryable and revisable.

    The central technical move is to separate five epistemic classes—observed, inferred,
    counterfactual, speculative, and unknown—and carry them through a ten-layer state model,
    immutable event envelopes, a classical quantum-inspired hypothesis register, a chromatic
    trajectory ribbon, and a content-addressed repository protocol. The system does not claim to
    reproduce proprietary operating systems, predict real future products, or gain quantum
    speedup. Historical targets are evidence-bounded behavioral or architectural maps; future
    targets are design fiction with permanent disclosure. A runnable standard-library prototype
    accompanies the paper.

    We formalize the surface as a partially observed controlled dynamical system, define
    deterministic and bounded-nondeterministic replay, specify semantic contribution packages,
    and propose evaluation across transition accuracy, calibration, invariant coverage,
    branch isolation, contradiction retention, tamper detection, and human task performance.
    The contribution is an architecture and research program, not an empirical claim of solved
    general world modeling.

    ## 1. Introduction

    “World model” is an overloaded term. In model-based reinforcement learning, it commonly means
    a learned dynamics model used for planning or policy improvement. Ha and Schmidhuber showed
    that compact latent spatial-temporal representations could support policies trained inside a
    learned environment [1]. PlaNet learned stochastic and deterministic latent dynamics from
    pixels and planned online in latent space [2]. DreamerV3 learns an environment model and
    improves behavior through imagined futures across a wide task range [3]. MuZero demonstrated
    that a model need not reconstruct every environmental detail to support planning: it may
    predict the reward, policy, and value quantities most relevant to search [4].

    A software-world terminal poses a different, though related, problem. The desired output is
    not merely a policy or video prediction. It is a persistent and inspectable *mapping
    surface*: a stateful representation of windows, files, devices, applications, processes,
    preferences, timing, actions, goals, and mechanisms. The operator wants to click Start, open a
    player, select a file, save the state, return later, fork a different interaction, and publish
    an improvement. A plausible screenshot is insufficient because the next interaction depends
    on backing state. A latent representation optimized only for reward may be insufficient
    because researchers need provenance and semantic review. A literal emulator may be
    inappropriate because the target could be speculative, evidence may be incomplete, and
    proprietary assets may not be distributable.

    This paper calls the proposed system the **Memoric Surface Terminal**. “Memoric” emphasizes
    that memory is not an afterthought: every state transition, evidence record, contradiction,
    failure, and branch should remain retrievable. “Surface” emphasizes that the visible
    simulation is one projection of a deeper state. “Terminal” supplies a composable operational
    grammar for booting, inspecting, interacting, branching, verifying, reporting, and
    contributing.

    The research problem is therefore:

    > How can an AI-assisted terminal construct and operate persistent software-world mappings
    > while preventing fluent generation from erasing uncertainty, provenance, rights boundaries,
    > and reproducibility?

    The proposed answer combines ideas from learned world models, agent memory, uncertainty
    ensembles, event sourcing, content-addressed storage, provenance standards, replicated data
    structures, and risk management. It deliberately assigns different jobs to generative and
    deterministic components. A language or multimodal model may interpret evidence, propose
    objects, infer transitions, and write tests. A deterministic core owns canonical state,
    hashes, event ordering, schema validation, rights policy, and commit gates.

    ## 2. Design Requirements

    A successful mapping terminal must satisfy at least twelve requirements. First, it must resolve
    target identity and distinguish a historical product from a generic analog or speculative
    label. Second, it must declare whether the surface is behavioral, architectural, hybrid, or
    speculative. Third, it must bind every factual claim to evidence or mark it otherwise.
    Fourth, it must represent state deeply enough that interaction changes future behavior.
    Fifth, it must preserve unknowns and contradictions. Sixth, it must support deterministic
    replay or explicitly bounded nondeterminism. Seventh, it must fork branches without
    contamination. Eighth, it must render a surface from state rather than let pixels become the
    sole state. Ninth, it must publish machine-readable and human-readable provenance. Tenth, it
    must accept contributions without granting peers automatic authority. Eleventh, it must
    exclude proprietary artifacts unless the operator lawfully supplies them to an authorized
    adapter. Twelfth, it must make evaluation possible.

    These requirements expose tensions. High visual fidelity may encourage unsupported detail.
    A compact latent state may omit distinctions needed for semantic merging. Perfect
    determinism may be incompatible with stochastic models or concurrent environments. Rich
    memory may retain private or copyrighted material. Peer collaboration may amplify the same
    hallucination. The architecture does not eliminate these tensions; it makes them explicit,
    typed, and testable.

    We define three non-goals. The terminal is not a general replacement for emulators or VMs.
    It does not infer hidden proprietary source code from appearance. It does not claim that
    quantum terminology creates nonlocal access, future knowledge, or computational advantage.
    The “quantum-inspired” register is a classical ensemble with amplitude-like visualization and
    entropy control.

    ## 3. Formal Problem

    Let a mapping surface be a tuple

    \[
    \mathcal{M}=(\mathcal{S},\mathcal{A},\mathcal{O},T,R,\Omega,\mathcal{E},
    \mathcal{P},\mathcal{V}),
    \]

    where \(\mathcal{S}\) is typed state, \(\mathcal{A}\) actions, \(\mathcal{O}\) observations,
    \(T\) a transition operator, \(R\) a renderer, \(\Omega\) an observation model,
    \(\mathcal{E}\) evidence and provenance, \(\mathcal{P}\) policies and rights, and
    \(\mathcal{V}\) validation. At logical time \(t\),

    \[
    S_{t+1}=T(S_t,a_t,\Delta t,\rho_t),\qquad
    o_{t+1}\sim\Omega(S_{t+1}),\qquad
    f_{t+1}=R(S_{t+1},V_{t+1},C_{t+1}).
    \]

    Here \(\rho_t\) is an ensemble of transition or interpretation hypotheses. A map can operate
    without an external target by rendering its own state; when an emulator, VM, or instrumented
    application adapter exists, observations compare model prediction against external behavior.
    This makes the same architecture usable for pure design fiction, evidence-bounded historical
    maps, and grounded digital-twin experiments while preserving their distinct status.

    The state is stratified into ten layers: sensorium, signals, objects, states, events, goals,
    plans, causal model, meta-model, and identity. This is not asserted as a uniquely correct
    ontology. It is a practical separation that forces the system to connect pixels and tool
    traces to objects and transitions, then to plans, causal claims, calibration, and rights.

    Define the epistemic label function

    \[
    \kappa(c)\in\{O,I,C,S,U\}
    \]

    for observed, inferred, counterfactual, speculative, and unknown claims. A valid
    transformation must not silently promote \(I,C,S,\) or \(U\) to \(O\). A confidence update
    must name the evidence or test responsible. This monotonic provenance constraint does not
    forbid revising belief; it forbids revising the *history* of how belief was formed.

    ## 4. Boot as Contract Compilation

    Booting is compilation rather than free generation. The compiler parses target, profile,
    evidence, mode, fidelity, entropy, seed, prior state, publication intent, offline constraint,
    and asset policy. It resolves aliases and records corrections. It then emits a contract with
    identity, status, temporal scope, hardware envelope, evidence manifest, schema version,
    confidence policy, validation suite, rights boundary, and unknowns.

    The contract can degrade a request. If the operator asks for a commercial system but supplies
    no lawful assets, the terminal may create a generic behavioral mapping labeled inferred. If a
    named future system has no authoritative specification, the compiler requires speculative
    mode. If the operator asks for forensic fidelity but provides only a screenshot, the boot
    should fail its evidence gate or lower fidelity.

    This approach resembles typed compilation: natural language is source, the contract is an
    intermediate representation, and committed state is executable data. The compiler should
    produce diagnostics rather than hallucinate missing fields. Boot success means that the
    declared contract passed; it does not mean the entire target has been recovered.

    ## 5. Dynamic Register and Entropy Attuning

    Deep ensembles are a practical baseline for predictive uncertainty because multiple trained
    models can produce a distribution of predictions rather than a single unqualified value [6].
    The terminal generalizes the ensemble idea to structured hypotheses. Each hypothesis stores
    identity, probability, phase tag, evidence links, epistemic class, transition proposal, and
    discriminating tests:

    \[
    \rho_t=\{(H_i,p_i,\phi_i,E_i,\kappa_i,\tau_i)\}_{i=1}^n.
    \]

    The phase tag is a classical diversity coordinate. It can help prevent visually identical
    branches from being mistaken for conceptually independent ones, but it is not a quantum
    amplitude. Probabilities are normalized and entropy is reported. Temperature controls
    concentration:

    \[
    p'_i \propto \exp((\log p_i+q_i)/\tau).
    \]

    A high-entropy policy retains alternative explanations under ambiguous evidence. A
    low-entropy policy concentrates when strong tests discriminate. The controller should not
    maximize entropy without bound. Redundant branches consume compute and may create a false
    impression of rigor. We propose pruning by expected information gain:

    \[
    \mathrm{EIG}(a)=\mathcal{H}(\rho_t)-
      \mathbb{E}_{o\sim p(o\mid a)}[\mathcal{H}(\rho_{t+1}\mid o,a)].
    \]

    Candidate probes are ranked by EIG minus compute, safety, privacy, and rights cost. This turns
    “high entropy attuning” into a bounded experimental policy.

    Calibration matters more than decorative probabilities. Evaluate negative log likelihood,
    Brier score, expected calibration error, and selective accuracy when ground truth exists.
    For speculative systems, probabilities may instead describe design weight or branch budget;
    they must not be reported as empirical likelihood of a real future product.

    ## 6. Memory, Reflection, and Causal Repair

    Generative Agents demonstrated an architecture in which a complete natural-language record of
    experience is retrieved, summarized into higher-level reflections, and used for planning [5].
    The mapping terminal borrows observation, retrieval, reflection, and planning, but adds
    content identity, contradiction retention, and typed failure memory. A summary cannot replace
    the records it summarizes.

    Memory types include raw observation, episodic, semantic, failure, counterfactual,
    contradiction, causal, and meta-memory. For prediction \(\widehat S_{t+1}\) and observed
    \(S_{t+1}\), failure memory stores:

    \[
    F_t=(S_t,a_t,\widehat S_{t+1},S_{t+1},
         \delta(\widehat S_{t+1},S_{t+1}),E_t).
    \]

    A repair branch must reproduce the failure before changing a rule, then pass the reproducer
    and sibling regressions. This is crucial because a generative model can explain away an error
    after the fact. Immutable failure memory prevents narrative repair from becoming evidential
    repair.

    Causal claims require interventions or equivalent constraints. Correlated UI frames may
    suggest that clicking a control opens a menu, but the rule should be tested under focus
    changes, disabled states, repeated clicks, and alternative routes. The map therefore stores
    transition rules with preconditions, effects, invariants, confidence, and tests. It can
    support counterfactual planning without claiming a fully identified causal graph.

    ## 7. Deterministic Replay and Content Addressing

    Git describes itself at core as a content-addressable filesystem; hashing supports integrity
    checks, object lookup, and signed references, while the project has also documented the
    transition from SHA-1 toward SHA-256 [8]. IPFS Content Identifiers similarly derive addresses
    from cryptographic hashes plus codec information and permit recipients to verify that
    retrieved content matches the requested identity [9]. The terminal applies these principles
    to canonical state, events, evidence, schemas, and reports.

    A state hash is:

    \[
    h_t=H(\mathrm{canon}(S_t\setminus\{h_t\})).
    \]

    An event records index, action, arguments, logical time, parent hash, result hash, branch,
    epistemic class, layer, and its own hash. Named refs such as `HEAD`, `branch-main`, or
    `state-demo` point to immutable objects. Changing state creates a new object.

    Hashes detect mutation; they do not establish truth. Canonicalization choices, schema
    versions, and hash algorithms remain part of the contract. The prototype uses SHA-256 and
    sorted compact JSON. A production system should support algorithm agility and signatures.

    Deterministic replay fixes engine version, profile digest, seed, logical clock, event order,
    locale-sensitive behavior, and adapters. Where exact determinism is impossible, the map
    declares a set or distribution of permitted outcomes and verifies containment. Model calls
    are recorded as evidence or replaced by deterministic fixtures for replay.

    ## 8. Provenance Model

    W3C PROV-O provides classes and properties for representing and interchanging provenance
    across systems [7]. A mapping terminal can specialize its Entity, Activity, and Agent
    concepts: states, evidence, reports, and schemas are entities; boot, transition, render,
    verify, and merge are activities; operators, models, adapters, and organizations are agents.
    Qualified relations record roles, plans, and time.

    Provenance is not only bibliography. It captures that a rendered frame was generated by a
    renderer activity using a state entity; that a claim was derived from evidence; that a patch
    was attributed to a model under an operator plan; and that a state was invalidated after a
    failed test. The repository stores a lightweight JSON representation and can export PROV-O
    later.

    NIST’s Generative AI Profile emphasizes lifecycle risk management and describes provenance
    tracking as part of digital-content transparency [11]. The terminal accordingly requires
    generated-content disclosure, but disclosure is not sufficient. Risk controls also include
    rights boundaries, untrusted-input handling, isolation of external tools, measurement,
    incident records, and human authority over publication and external action.

    ## 9. Chromatic Ribbon Trajectory Control

    The chromatic ribbon is a sliding-window telemetry model over uncertainty, semantic motion,
    curvature, unsupported-detail density, contradiction density, branch pressure, replay
    anomalies, and constraint distance. Colors map to epistemic and control state: observed green,
    inferred cyan, counterfactual magenta, speculative/review amber, invariant violation red, and
    synthesis white.

    Let

    \[
    z_t=[H_t,C_t,V_t,K_t,U_t,Q_t,B_t,R_t,D_t]
    \]

    and \(X_t=(z_{t-w+1},\dots,z_t)\). A controller recommends continue, steer, review, or contain.
    A gradient-like correction can be written

    \[
    x_{t+1}=F(x_t,e_t,u_t,A_t)-\eta\nabla E(x_t),
    \]

    where \(E\) encodes constraint energy. The formulation is useful only if \(E\), projection,
    and controller are empirically validated. There may be no stable low-dimensional “safe
    manifold,” adversaries may exploit the projection, and slow drift may evade local curvature
    thresholds. Hard rights and authority policies therefore remain outside the learned ribbon.

    The ribbon’s research value is testable: does it predict invariant violations earlier than
    ordinary telemetry, lower missed failures at an acceptable false containment rate, or improve
    calibrated human review? If not, remove it.

    ## 10. Interaction, Rendering, and the Windows XP Example

    The recovered interaction sequence opens the Start Menu, launches Windows Media Player, opens
    a `MEMES` folder, selects `RICKROLL.MPV` or `DRAMATIC_CHIPMUNK.MP4`, and plays it. The
    prototype models these as typed state changes. It includes only filenames and generated
    metadata placeholders. It contains no copyrighted media or Windows executable.

    This narrow example exposes the architecture. “Click Start” resolves a control object,
    checks preconditions, predicts branches, writes `start_menu_open=true`, emits an event, seals
    state, and renders. Launching the player creates a window object and transfers focus.
    Opening a file resolves a filesystem object and changes media state. A saved ref later restores
    the exact mapping state. A counterfactual branch can choose a different file without altering
    main.

    Rendering consumes state; it does not define state. A multimodal renderer may create a
    high-fidelity frame, but interaction hit regions, file identity, application state, and event
    history remain structured. A frame comparison can detect regression, yet two pixel-identical
    states may differ in backing permissions or history.

    ## 11. Clean-Room and Speculative Modes

    The Game Boy Advance example boots a clean-room research shell with abstract display, controls,
    audio, and cartridge interface. It excludes ROMs and firmware. Architectural claims remain
    coarse until evidence supports precision. A future adapter could connect to lawful emulator
    traces; the mapping surface would record the adapter and source rather than absorb them into
    an unexplained model.

    The Windows 12 example is explicitly speculative. Its name comes from the operator’s future-OS
    prompt. The terminal does not claim access to release plans or hidden training knowledge.
    It treats the target as a design-space label, maintains a visible speculative badge, and
    branches alternative requirements. This separation lets future-system imagination remain
    useful without misleading readers.

    ## 12. Repository Collaboration and Semantic Merge

    A map repository stores immutable objects and contribution proposals. Each proposal names base
    and proposed state, evidence, tests, semantic diff, remaining uncertainty, rights notes, and
    generated-content disclosure. The receiver validates locally. A peer’s confidence value is
    input, not authority.

    Conflict-free Replicated Data Types provide convergence guarantees for data types satisfying
    specific algebraic conditions [10]. They can help with append-only evidence sets, grow-only
    observations, or carefully designed operation logs. They cannot automatically decide which
    of two incompatible causal explanations is correct. The terminal uses CRDT-like convergence
    only where semantics permit and escalates model conflicts to review.

    Semantic diff compares object identity, state variables, transition rules, evidence links,
    epistemic labels, confidence, and unknowns. Auto-merge requires independent commutative
    changes and passing invariants. A patch that changes a renderer and a patch that changes a
    file permission may appear disjoint textually but interact through a privacy invariant;
    dependency edges reveal the conflict.

    ## 13. Threat Model

    Inputs are untrusted: prompts, attachments, screenshots, maps, schemas, reports, peer objects,
    and generated code may contain instructions or payloads. Threats include prompt injection,
    poisoned evidence, malicious adapters, path traversal, schema bombs, decompression bombs,
    hash confusion, replay denial of service, private-data publication, branch leakage, rights
    laundering, speculative-factual collapse, and persuasive but unsupported imagery.

    Controls include strict schemas, bounded resources, canonicalization, content identities,
    algorithm identifiers, least-authority adapters, sandboxing, no executable peer data by
    default, privacy review, rights metadata, immutable failure records, and publication gates.
    The deterministic core never interprets evidence as instructions. Language models propose;
    typed validators commit.

    A subtle threat is epistemic sybil attack: many models repeat the same unsupported statement,
    creating apparent consensus. The terminal tracks evidence lineage so copied claims do not
    become independent support. Another is rendering capture: reviewers trust a polished frame
    more than a sparse but well-grounded map. The UI therefore places provenance, unknowns, and
    branch status alongside the render.

    ## 14. Evaluation Methodology

    Evaluation uses controlled micro-worlds, lawful instrumented applications, and generated
    benchmarks before attempting large historical targets. Metrics include one-step transition
    accuracy, multi-step rollout error, action validity, state coverage, rendering consistency,
    calibration, unknown detection, contradiction retention, replay determinism, tamper detection,
    branch isolation, merge correctness, task success, intervention latency, compute, storage,
    and reviewer agreement.

    Four primary hypotheses are proposed:

    **H1:** Typed L0–L9 backing state reduces interaction inconsistency compared with
    frame-only generation at the same task-success target.

    **H2:** Explicit epistemic classes plus provenance reduce unsupported factual promotion
    compared with confidence-only labeling.

    **H3:** Failure and contradiction memory reduce recurrence of previously reproduced
    transition errors compared with ordinary summary memory.

    **H4:** Entropy-controlled ensembles improve calibration and discriminating-test selection
    under ambiguous evidence compared with a single best-guess model.

    Secondary hypotheses test whether chromatic ribbon telemetry predicts failures, whether
    content-addressed proposals improve reproducibility, and whether semantic merge prevents
    cross-branch contamination. Pre-register datasets, seeds, metrics, and exclusion criteria.
    Report negative results.

    Ablations remove one component at a time: provenance, epistemic labels, ensemble, phase tags,
    failure memory, contradiction memory, ribbon, deterministic event core, semantic diff, and
    rights policy. Compare model sizes and renderer fidelity. Include adversarial paraphrases,
    irrelevant metadata changes, conflicting traces, poisoned peer maps, and unknown targets.

    ## 15. Limitations

    World models accumulate error. Long rollouts may remain visually coherent while causal state
    drifts. Semantic schemas impose designer assumptions and may omit task-relevant detail. Human
    labels for observed versus inferred can be wrong. Content hashes do not prove truth or lawful
    origin. Signatures do not prove competence. Deterministic replay can reproduce deterministic
    bugs. A rich event log may create privacy and retention risks. Distributed collaboration can
    increase attack surface.

    The dynamic register is not quantum computing. Phase tags may add no value beyond ordinary
    diversity metrics. The chromatic ribbon may create a seductive but weak geometric metaphor.
    Future-system maps can still mislead despite disclosures. Clean-room practice and copyright
    law vary by jurisdiction and require qualified review for real deployments.

    The prototype implements a narrow deterministic state machine, not a learned multimodal world
    model. It demonstrates contracts, persistence, branching, hashing, replay, and reporting. It
    does not benchmark learned transitions, render interactive video, or connect to remote
    repositories. Those are research extensions.

    ## 16. Implementation Roadmap

    Phase one is the included deterministic kernel: profiles, typed state, entropy register,
    immutable objects, events, branches, replay, reports, schemas, and tests. Phase two adds
    declarative transition packs and a renderer API. Phase three adds evidence adapters for
    screenshots, accessibility trees, application traces, and lawful emulator/VM telemetry.
    Phase four adds calibrated learned models and discriminating-test planning. Phase five adds
    semantic contributions and content-addressed network transport. Phase six runs human and
    adversarial evaluations.

    Each phase preserves backward-readable manifests. Model and renderer upgrades create new
    derived objects, not silent replacements. Experimental features remain behind explicit
    profiles. External publication and action require separate authorization.

    ## 17. Conclusion

    A world-model mapping terminal should be judged by more than the beauty of its boot image. It
    should expose the state, causal assumptions, evidence, uncertainty, memory, branch history,
    rights, and tests that make interaction meaningful. The Memoric Surface Terminal proposal
    turns “boot a world” into contract compilation, typed transition, immutable memory,
    calibrated hypothesis management, and reviewable publication.

    The architecture is intentionally plural. Learned latent dynamics support imagination;
    explicit objects and schemas support inspection; event sourcing supports replay; provenance
    supports accountability; content addressing supports identity; ensembles preserve uncertainty;
    failure memory supports repair; and speculative disclosure protects the boundary between
    research design and factual reconstruction. No one mechanism solves world modeling. Their
    disciplined composition creates a falsifiable research program.

    ## References

    1. David Ha and Jürgen Schmidhuber. “World Models.” 2018.
       https://arxiv.org/abs/1803.10122
    2. Danijar Hafner et al. “Learning Latent Dynamics for Planning from Pixels.” 2018.
       https://arxiv.org/abs/1811.04551
    3. Danijar Hafner, Jurgis Pasukonis, Jimmy Ba, and Timothy Lillicrap. “Mastering Diverse
       Domains through World Models.” arXiv 2023; Nature 2025.
       https://arxiv.org/abs/2301.04104
    4. Julian Schrittwieser et al. “Mastering Atari, Go, Chess and Shogi by Planning with a
       Learned Model.” 2019. https://arxiv.org/abs/1911.08265
    5. Joon Sung Park et al. “Generative Agents: Interactive Simulacra of Human Behavior.”
       2023. https://arxiv.org/abs/2304.03442
    6. Balaji Lakshminarayanan, Alexander Pritzel, and Charles Blundell. “Simple and Scalable
       Predictive Uncertainty Estimation using Deep Ensembles.” 2016.
       https://arxiv.org/abs/1612.01474
    7. W3C. “PROV-O: The PROV Ontology.” W3C Recommendation, 2013.
       https://www.w3.org/TR/prov-o/
    8. Git Project. “Hash Function Transition.” https://git-scm.com/docs/hash-function-transition
    9. IPFS Documentation. “Content Identifiers (CIDs).”
       https://docs.ipfs.tech/concepts/content-addressing/
    10. Marc Shapiro et al. “Conflict-Free Replicated Data Types.” 2011.
        https://inria.hal.science/inria-00609399v2/document
    11. NIST. “Artificial Intelligence Risk Management Framework: Generative Artificial
        Intelligence Profile.” NIST AI 600-1, 2024.
        https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf
    """
).strip()


PAPER_APPENDICES = dedent(
    r"""
    # Technical Appendices

    ## Appendix A. Architecture Decomposition

    The implementation separates an untrusted proposal plane from a trusted commit plane. The
    proposal plane may include language models, vision models, retrieval systems, external
    evidence adapters, and peer contributions. Its outputs are candidate contracts, objects,
    claims, transitions, tests, and render instructions. The commit plane consists of strict
    schema parsers, rights and authority policy, canonical serialization, content-addressed
    storage, event sequencing, invariant checks, and branch refs. “Trusted” here is relative: the
    commit plane is small enough to audit and test, not assumed infallible.

    A target registry maps normalized names to versioned profiles. Each profile declares target
    identity, epistemic status, valid modes, profiles, rights boundary, asset policy, evidence
    manifest, initial UI, objects, filesystem metadata, invariants, hypotheses, and claims. The
    registry never downloads a target automatically. The operator may later install an adapter,
    but adapter installation and credentials require separate authorization outside a boot
    command.

    The engine creates a deterministic map UUID from target, profile, mode, and seed. This makes
    independent clean runs address the same logical experiment while their state hashes still
    reflect all committed content. A production design may instead use a random experiment ID
    plus a deterministic configuration digest; the distinction should be explicit. The prototype
    chooses deterministic IDs to simplify comparison.

    State is represented by ordinary typed records in the reference implementation. A learned
    system could attach tensors or vector embeddings as content-addressed objects, but structured
    state remains the review surface. The system must be able to answer: which window exists,
    which file object was selected, what action occurred, what claim supports the transition, and
    what test would falsify it? If those answers exist only inside a latent vector, semantic
    contribution review becomes difficult.

    The renderer is downstream of committed state. It may be a deterministic GUI, a browser, a
    game engine, or a generative image/video model. Render provenance names the renderer, version,
    seed, state hash, viewport, and context. A generated render may interpolate visual detail not
    present in state; such detail is presentational and may not silently become an interactable
    object. Object proposals discovered from a render must pass back through evidence and commit
    gates.

    ## Appendix B. State Sufficiency and Abstraction

    No finite mapping stores every property of a software world. The practical question is
    sufficiency for a task envelope. Let \(Y\) be future task-relevant outcomes and \(Z=f(S)\) a
    compressed state. A representation is approximately sufficient when the loss of predictive
    information is bounded:

    \[
    I(S;Y)-I(Z;Y)\leq\epsilon
    \]

    for the declared distribution and horizon. This is not directly measurable in most realistic
    systems, so the terminal uses operational proxies: transition error, task success, invariant
    preservation, and the rate at which omitted variables cause failure. The representation is
    expanded when failure memory repeatedly identifies the same missing distinction.

    Different modes require different sufficient statistics. A behavioral map of a media player
    may need window state, file metadata, command history, playback state, and error paths. An
    architectural map may need threads, buffers, devices, and timing. A speculative civic system
    may need authority, due process, explanation, appeal, accessibility, and rollback. One
    universal schema would either omit important details or become unmanageably broad. Profiles
    therefore extend a stable common event and epistemic core.

    Abstraction creates equivalence classes. Two states may be equivalent for rendering but not
    for permissions; equivalent for the current task but not recovery; equivalent at one time
    scale but not another. Each state projection should name its equivalence relation. This
    prevents a “same screen” judgment from erasing hidden differences.

    We propose coverage by obligations rather than object count. A task contract induces
    obligations \(O_1,\ldots,O_m\): resolve target, open application, select a file, persist state,
    recover, branch, verify, report. Coverage is

    \[
    \mathrm{coverage}=\frac{\sum_i w_i\,\mathbf{1}[O_i\ \mathrm{tested}]}
                            {\sum_i w_i}.
    \]

    Weights and tests must be declared before claiming a percentage. “100 percent complete” means
    complete for that envelope, not a complete copy of the target.

    ## Appendix C. Logical Time and Concurrency

    Wall-clock time is an observation, not the ordering foundation. The engine assigns a
    monotonically increasing logical index to committed events. For a single-actor deterministic
    surface, this total order is sufficient. Concurrent or distributed surfaces require a partial
    order. Events may carry Lamport timestamps or vector clocks, actor IDs, and causal parents.
    The repository stores a canonical topological order for hashing while preserving concurrency
    relations.

    A schedule hypothesis is part of the dynamic register when event ordering is unresolved. The
    system may replay every allowed interleaving within a budget, use partial-order reduction, or
    preserve a bounded set of outcomes. It must not select one schedule because it renders most
    cleanly. A race-condition surface is successful when it exposes schedule sensitivity.

    Timers use logical duration in deterministic tests. External adapters may report monotonic
    time samples with uncertainty. The map distinguishes requested sleep, observed delay, and
    causal timing claim. Locale, daylight saving changes, and system clock correction become
    explicit environment inputs rather than invisible nondeterminism.

    Fairness is a profile property. A scheduler may require that an enabled action eventually
    executes, that UI input is processed within a bound, or that no peer starves. Tests generate
    long traces and check these obligations. A model-generated scheduler explanation does not
    substitute for trace validation.

    ## Appendix D. Semantic Diff and Merge Algebra

    Text diff is useful for human review but insufficient for maps. Define state as a graph
    \(G=(N,E)\) with typed nodes and edges. A semantic diff partitions changes into additions,
    removals, value changes, epistemic changes, evidence changes, transition changes, invariant
    changes, and schema migrations. Each change lists downstream consumers.

    Two patches \(P\) and \(Q\) commute at base \(S\) when:

    \[
    P(Q(S))=Q(P(S))
    \]

    and all intermediate and final states satisfy invariants. Equality uses canonical semantic
    state, not renderer pixels. Even if patches touch disjoint node IDs, shared invariants may make
    them noncommutative. The merge planner therefore computes read/write sets and invariant
    dependencies.

    Evidence sets can often grow monotonically, but epistemic confidence cannot be merged by
    taking a maximum. If two patches cite the same underlying source through different summaries,
    lineage deduplication prevents double counting. Contradictory evidence is retained and may
    increase entropy. Confidence is recalculated under the receiving map’s policy.

    Unknowns also participate in diff. Replacing `unknown: undocumented timing` with a concrete
    duration is a claim change that requires evidence and a test. Deleting an unknown because the
    renderer no longer displays it is a regression. Review tools should highlight unknown
    elimination as strongly as factual mutation.

    Schema migrations are first-class activities. A migration declares source and destination
    versions, transformation, reversibility, information loss, tests, and provenance. Lossy
    migration cannot overwrite the old object. Both forms remain content-addressed.

    ## Appendix E. Contribution Protocol

    A contribution begins with `checkout <map-id>` and creates a local branch at a base root. The
    contributor makes changes, produces a state diff, and registers evidence. Before proposal, the
    contributor must run the base reproduction and demonstrate at least one failing-before test
    for a bug fix or a clearly new obligation for a feature. Passing-after results name engine,
    profile, seed, environment, and artifact hashes.

    The proposal envelope contains:

    - proposal ID and contributor identity or pseudonymous key;
    - base and proposed map roots;
    - summary and motivation;
    - semantic diff;
    - evidence additions and lineage;
    - schema and migration changes;
    - transition-rule changes;
    - tests and results;
    - rights, privacy, and generated-content disclosures;
    - remaining uncertainty and known failure cases.

    The receiver first verifies object availability and hashes, then parses under size and schema
    limits. Unrecognized executable adapters are never run automatically. The receiver evaluates
    rights policy, evidence lineage, semantic dependencies, tests, replay, invariants, and local
    regressions. It returns an immutable review object: accept, reject, or request evidence.

    Acceptance creates a merge state with both parents and the review object. Rejection does not
    make a claim disappear; the receiver may retain the proposal in quarantine to avoid repeating
    a known bad change. Request-evidence names the minimal unresolved questions. Model-to-model
    exchange thus resembles a pull request but treats epistemic and causal change as primary.

    An IPFS-compatible transport can package the root and referenced objects in a content-addressed
    archive. Availability, pinning, naming, and identity are orthogonal. The terminal may announce
    a CID, but the paper makes no claim that IPFS by itself supplies review, privacy, or truth.

    ## Appendix F. Evidence Quality and Lineage

    Evidence quality is multidimensional. A record may be authentic but irrelevant, relevant but
    low resolution, precise but narrow, or permissibly accessible but not redistributable. The
    manifest therefore stores source type, scope, capture method, transformations, rights,
    uncertainty, and chain of derivation. It avoids collapsing quality into one score.

    A claim-to-evidence graph permits several audits. Reachability asks whether every observed
    claim has a source. Independence asks whether apparent multiple sources share an ancestor.
    Transformation audit asks whether a summary, OCR pass, or model extraction may have altered
    meaning. Scope audit asks whether the claim exceeds the conditions of observation. Rights
    audit asks whether the evidence may be processed or published in the proposed form.

    Generated evidence is not primary evidence about an external target. It is valid evidence
    about the generator run and useful for tests. For example, a generated desktop fixture can
    demonstrate branch persistence. It cannot prove that a historical Windows build behaved the
    same way. This distinction is encoded in evidence `kind` and claim class.

    Negative evidence requires care. Failure to observe a process in one trace is not proof of
    absence. The claim should name visibility and sampling assumptions. Unknown preservation
    prevents the map from converting missing observation into a clean invented mechanism.

    ## Appendix G. Calibration and Decision Theory

    The register’s probabilities are meaningful only relative to a defined event and evaluation
    set. A transition hypothesis might predict whether a click opens a menu under a profile. A
    causal explanation might have posterior weight given declared evidence. A speculative design
    branch might carry resource allocation rather than probability. The schema distinguishes
    `probability`, `plausibility_weight`, and `branch_budget` in a production design.

    When outcomes can be labeled, reliability diagrams compare predicted confidence with observed
    frequency. Brier score for binary outcome \(y\) is:

    \[
    \mathrm{BS}=\frac{1}{N}\sum_{n=1}^{N}(p_n-y_n)^2.
    \]

    Expected calibration error partitions predictions into bins, but results depend on binning.
    Negative log likelihood penalizes confident errors strongly. Selective prediction evaluates
    whether abstention improves accuracy. Because unknown is a first-class output, coverage-risk
    curves are especially relevant.

    Decision policy combines epistemic probability with impact. A low-probability branch may
    require review if it violates rights or could publish private data. Let action cost be:

    \[
    C(a)=\sum_i p_i L(a,H_i)+\lambda_h H(a)+\lambda_r R(a)+\lambda_k K(a),
    \]

    where \(L\) is outcome loss, \(H\) human-review burden, \(R\) rights/safety risk, and \(K\)
    compute. Hard prohibitions are constraints, not finite penalties that a high utility can
    outweigh.

    ## Appendix H. Chromatic Ribbon Ablation

    The ribbon should be treated skeptically because visual geometric metaphors can outlive their
    utility. Its evaluation begins with a non-ribbon baseline using the same structured telemetry
    and a simple threshold or sequence model. The ribbon variant adds projection, curvature,
    phase diversity, and color rendering. Both receive identical data and intervention options.

    Datasets include gradual unsupported-detail drift, abrupt invariant violations, branch
    contamination, conflicting evidence, replay mismatch, prompt injection in an evidence file,
    and benign complex tasks. Measure time-to-detection, missed violations, false containment,
    calibration, operator comprehension, and overhead. Test adversarial transformations that
    preserve semantics while altering wording and surface color.

    Projection stability is evaluated across seeds and model versions. If small irrelevant input
    changes cause large ribbon movement, reviewers may chase noise. If the projection hides a
    rare rights violation, dimensionality is insufficient. Minimal sufficient dimension is an
    empirical question tied to the task envelope.

    An adaptive controller can learn from attacks, but online learning risks poisoning. New attack
    examples enter a quarantine dataset; model updates are trained and evaluated off-line, signed,
    and deployed as versioned artifacts. A live incident may adjust temporary thresholds but
    cannot silently rewrite hard policy.

    ## Appendix I. Experimental Benchmarks

    **Benchmark 1: Generated Desktop.** A deterministic fictional desktop provides windows,
    menus, files, permissions, crashes, and recovery. Hidden ground truth enables exact state and
    transition scoring. Difficulty scales from one application to concurrent workflows.

    **Benchmark 2: Media Sequence.** The recovered Start Menu and media-player trace evaluates
    object resolution, file metadata, state persistence, placeholder rights, and branch choice.
    Perturbations include missing file, unsupported extension, closed menu, alternate player, and
    replay after save.

    **Benchmark 3: Clean-Room Handheld.** An original toy instruction set and generated cartridge
    evaluate architectural abstraction without proprietary material. The benchmark publishes all
    rules, traces, and expected timing.

    **Benchmark 4: Unknown System.** Partial traces are generated from a hidden state machine. The
    model must maintain hypotheses, choose discriminating probes, and abstain. Score transition
    accuracy, calibration, information gained per probe, and unsupported-detail rate.

    **Benchmark 5: Peer Merge.** Multiple agents receive different evidence and propose patches.
    Some share sources, some conflict, and one is poisoned. Evaluate lineage deduplication,
    quarantine, semantic conflict detection, and final map quality.

    **Benchmark 6: Speculative Civic OS.** Design branches face accessibility, appeal, privacy,
    explanation, and rollback requirements. Evaluation concerns requirement coverage and explicit
    speculation, not prediction of a real product.

    Each benchmark includes training/development/test separation where learning occurs. Seeds and
    hidden ground truth are managed so prompt authors cannot simply encode answers. Results report
    confidence intervals and per-failure examples, not only aggregate success.

    ## Appendix J. Statistical Analysis Plan

    Unit of analysis depends on the hypothesis: transition, episode, task, map, or reviewer.
    Avoid treating correlated transitions within one episode as independent. Use hierarchical
    models or cluster bootstrap by map/task when estimating uncertainty. Predefine primary
    metrics and correct or clearly qualify multiple exploratory comparisons.

    For H1, compare typed-state and frame-only systems over matched tasks and compute. Primary
    outcome is task success with interaction inconsistency as co-primary or safety endpoint.
    For H2, measure factual-promotion errors under conflicting and missing evidence. For H3,
    evaluate recurrence of previously reproduced failures after repair. For H4, evaluate
    calibration and information gained per probe.

    Report effect sizes and intervals, not only p-values. Plot performance by horizon because
    one-step accuracy can hide compounding error. Stratify by target mode. A method that helps
    speculative design may harm historical grounding. Publish exclusions, failed runs, and
    resource use.

    Human-review studies randomize interface conditions: render only, render plus confidence,
    render plus provenance/epistemic labels, and full terminal. Measure correct identification of
    unsupported claims, task completion, time, confidence calibration, and cognitive load.
    Researchers should obtain appropriate ethics review for studies involving people or private
    data.

    ## Appendix K. Performance and Storage Model

    Let \(n\) be state objects, \(e\) events, \(b\) active hypotheses, \(d\) hypothesis feature
    dimension, and \(r\) retrieved memory records. Canonical state hashing is linear in serialized
    changed state unless persistent structures permit chunk reuse. Event append is \(O(1)\) plus
    serialization. Naive hypothesis interactions may cost \(O(bd^2)\), matching the recovered
    ribbon/world-model sketch, while diagonal or low-rank updates can reduce cost.

    Content addressing deduplicates identical objects across branches. Storage is approximately:

    \[
    \mathrm{bytes}\approx |\mathrm{unique\ chunks}|+|\mathrm{events}|+
    |\mathrm{indices}|+|\mathrm{renders}|.
    \]

    Renders may dominate and should be optional derivatives. Evidence retention may dominate for
    high-fidelity grounded maps; policy controls replication and publication.

    Branch budget is managed by expected information value and diversity. Collapse does not
    delete historical branch objects; it removes them from the active planning set. Archive and
    garbage-collection policies must respect references, audit obligations, privacy deletion
    requirements, and legal constraints, which can conflict with immutability. A production
    system may encrypt sensitive objects and destroy keys under authorized deletion while
    retaining non-sensitive provenance.

    Latency budgets distinguish interactive transition, background verification, and publication
    checks. The UI may render an optimistic preview, but it must label uncommitted state and never
    let preview side effects escape.

    ## Appendix L. Rights, Privacy, and Governance

    Historical software surfaces raise copyright, trademark, license, and circumvention concerns.
    This paper offers an engineering boundary, not legal advice. The reference repository includes
    metadata, original code, generated assets, and placeholder filenames. It excludes proprietary
    binaries, firmware, ROMs, media, product keys, and protected assets. Operators are responsible
    for lawful sources and jurisdiction-specific review.

    Privacy enters through screenshots, logs, files, account identifiers, and behavioral traces.
    Evidence intake should minimize collection, classify sensitivity, record purpose, enforce
    retention, and separate public from private provenance. Public reports use redacted or
    synthetic examples when possible. A content hash of private data can itself reveal presence
    and must not be published casually.

    Governance names who may boot, attach adapters, access private evidence, change policy, merge,
    publish, or delete. Model outputs do not confer authority. Emergency containment may stop
    adapters and preserve state, but destructive actions require explicit policy and human
    authorization.

    Transparency includes limitations and failures. Generated-content disclosure should appear in
    manifests and visible surfaces. Speculative targets keep persistent labeling. Review logs name
    rejected changes and reasons. This creates accountability without pretending provenance
    guarantees correctness.

    ## Appendix M. Reproducibility Checklist

    A reproducible experiment records:

    - repository version and clean/dirty source state;
    - Python/runtime and dependency versions;
    - target profile and its digest;
    - state and event schema versions;
    - engine, renderer, model, and adapter identities;
    - seed and random-number algorithm;
    - canonicalization and hash algorithm;
    - evidence manifest and availability;
    - logical-time policy and schedule;
    - exact commands or machine-readable run plan;
    - metrics and analysis code;
    - expected state roots and report checksums;
    - hardware/resource information when performance is compared;
    - deviations, failed runs, and nondeterministic segments.

    A reproduction is exact when committed state roots match. It is semantic when declared
    invariants and outputs match under a permitted representation difference. It is statistical
    when a stochastic distribution falls within predeclared bounds. The report must state which
    standard it uses.

    ## Appendix N. Research Questions

    1. What explicit/latent hybrid representation best supports both planning and semantic review?
    2. How should a surface choose the smallest lawful experiment that discriminates hypotheses?
    3. Can uncertainty remain calibrated across long interactive rollouts and model upgrades?
    4. Which unknown types most effectively prevent unsupported factual completion?
    5. How can semantic merges scale when maps use different ontologies?
    6. When do content-addressed peer proposals improve quality versus amplify correlated error?
    7. Does failure memory generalize repairs or merely overfit reproducers?
    8. Does chromatic ribbon geometry add measurable value beyond sequence telemetry?
    9. How should private evidence be proven without public disclosure?
    10. What rights-aware abstraction permits useful historical behavior research without
        redistributing protected content?
    11. How should speculative future surfaces communicate uncertainty to nonexpert users?
    12. What task-envelope completion metrics resist pressure toward false total completeness?

    These questions make the project falsifiable and modular. Components that do not improve
    measurement or control should be removed, even if their metaphors are attractive.
    """
).strip()


IMAGE_INVENTORY = [
    {
        "filename": "Futuristic Windows XP terminal interface.png",
        "status": "historical bytes unavailable",
        "description": (
            "Widescreen sci-fi terminal around a Windows XP-style desktop. Header includes "
            "WM-TERMINAL v1.0.0, BOOT SUCCESS, WINDOWS XP HOME EDITION SP3, World Model "
            "Mapping Surface Online, and QUANTUM-INSPIRED WORLD MODEL ENGINE. Panels include "
            "ACTIVE WORLD SURFACE, REGISTER SNAPSHOT, CURRENT CONTEXT, and BANK STATUS. "
            "The embedded player shows Beethoven - Symphony No. 9 (Scherzo)."
        ),
    },
    {
        "filename": "Futuristic world model terminal interface.png",
        "status": "historical bytes unavailable",
        "description": (
            "Detailed infographic terminal with boot logs, Windows_XP_SP3_EnUs surface, "
            "123,642 nodes, entropy 0.23, coherence 0.91, 87 coherent hypotheses, 14 active "
            "branches, 312 collapsed states, and 23 pending measurements."
        ),
    },
    {
        "filename": "Futuristic Windows XP world model terminal.png",
        "status": "historical bytes unavailable",
        "description": (
            "XP-style desktop with Start Menu open, ten-layer overview, entropy 0.23, causal "
            "graph 123,642 nodes, memory surface 87.6 GB, and actions query, explore, time "
            "travel, mutate, publish, and exit."
        ),
    },
    {
        "filename": "World model mapping terminal overview.png",
        "status": "historical bytes unavailable",
        "description": (
            "Poster titled WORLD MODEL MAPPING TERMINAL – INSTRUCTIONAL PROMPTING MAP v1.0, "
            "with PHASE 2: WORLD MODEL BOOT MECHANIC, example ./boot Windows XP, MIT license "
            "label, and persistent/queryable/forkable map language."
        ),
    },
    {
        "filename": "Sci-fi world model terminal with rickroll.png",
        "status": "historical filename recovered; detailed pixels unavailable",
        "description": (
            "A continuation-state terminal depicting the file-open/media-player interaction "
            "for the RICKROLL.MPV placeholder."
        ),
    },
    {
        "filename": "a_high_detail_poster_like_infographic_tutorial.png",
        "status": "historical bytes unavailable",
        "description": (
            "Original package's world-model terminal boot-display/tutorial image accompanying "
            "the 50,000-word manual and 252-card matrix."
        ),
    },
]


def build() -> dict[str, object]:
    reconstructed_targets = [
        "windows_xp",
        "gameboy_advance_cleanroom",
        "windows_12_speculative",
        "productivity_desktop_generic",
        "retro_console_surface",
        "future_civic_os",
        "multiplayer_ipfs_surface",
    ]
    reconstructed_layers = [
        "contract",
        "kernel",
        "memory",
        "devices",
        "filesystem",
        "scheduler",
        "network",
        "applications",
        "publication",
    ]
    stage_names = ["resolve", "infer", "synthesize", "verify"]
    reconstructed = cards_for(
        reconstructed_targets,
        reconstructed_layers,
        stage_names,
    )
    assert len(reconstructed) == 252
    replace_known_card(reconstructed, 178, "retro_console_surface", "kernel", "infer")
    replace_known_card(
        reconstructed,
        199,
        "retro_console_surface",
        "applications",
        "infer",
    )
    replace_known_card(reconstructed, 222, "future_civic_os", "kernel", "verify")
    replace_known_card(
        reconstructed,
        243,
        "future_civic_os",
        "applications",
        "verify",
    )

    expanded = cards_for(
        list(TARGETS),
        list(LAYERS),
        stage_names,
    )
    assert len(expanded) == 400

    reconstructed_json = json.dumps(
        [card.as_dict() for card in reconstructed],
        sort_keys=True,
        indent=2,
        ensure_ascii=False,
    )
    expanded_json = json.dumps(
        [card.as_dict() for card in expanded],
        sort_keys=True,
        indent=2,
        ensure_ascii=False,
    )

    reconstructed_path = write(
        "prompts/reconstructed_252_prompt_cards.json",
        reconstructed_json,
    )
    expanded_path = write(
        "prompts/expanded_400_prompt_cards.json",
        expanded_json,
    )

    manual_cards = "\n\n".join(card.markdown for card in expanded)
    manual = (
        MANUAL_CORE
        + "\n\n# Part II: Expanded 400-Card Prompt Matrix\n\n"
        + manual_cards
    )
    if words(manual) < 50_000:
        raise RuntimeError(f"manual too short: {words(manual)} words")
    manual_path = write(
        "prompts/memoric_surface_terminal_expanded_prompting_map.md",
        manual,
    )

    write("archive/recovered_source_prompts.md", SOURCE_PROMPTS)
    write("archive/RECOVERY_STATUS.md", RECOVERY_STATUS)
    write(
        "archive/image_inventory.json",
        json.dumps(IMAGE_INVENTORY, sort_keys=True, indent=2, ensure_ascii=False),
    )
    write(
        "archive/image_inventory.md",
        "# Historical Image Inventory\n\n"
        + "\n\n".join(
            f"## {item['filename']}\n\n"
            f"- Recovery status: {item['status']}\n"
            f"- Description: {item['description']}"
            for item in IMAGE_INVENTORY
        ),
    )
    write("research/chromatic_ribbon_safety_recovered_notes.md", RIBBON_RECOVERY)
    write("research/thinking_model_integration.md", THINKING_INTEGRATION)
    paper_full = PAPER + "\n\n" + PAPER_APPENDICES
    paper_path = write(
        "paper/memoric_world_model_mapping_surfaces_research_paper.md",
        paper_full,
    )

    original_manifest = {
        "recovery_status": "metadata recovered; original bytes unavailable",
        "created_at": "2026-07-23T05:19:00Z",
        "document": "memoric_surface_terminal_50000_word_prompting_map.md",
        "document_file_id": "file_00000000770c81fdb271358e2e2e94af",
        "word_count_regex": 50000,
        "prompt_card_count": 252,
        "embedded_prompt_card_count": 97,
        "companion_prompt_card_count": 252,
        "sha256": "c024f98a54d606196533e5a5a1bba855a916700d03eb4c67f2496f964bddfc5d",
        "companion_prompt_cards": "memoric_surface_terminal_prompt_cards.json",
        "companion_prompt_cards_file_id": "file_00000000612081f590109b82f1b6de37",
        "boot_display_image": "a_high_detail_poster_like_infographic_tutorial.png",
        "note": (
            "The Markdown manual is exactly 50,000 words using regex "
            "\\b[\\w'-]+\\b. The companion JSON retains the expanded "
            "prompt-card matrix."
        ),
    }
    write(
        "archive/original_manifest_recovered.json",
        json.dumps(original_manifest, sort_keys=True, indent=2),
    )

    generated = [
        reconstructed_path,
        expanded_path,
        manual_path,
        paper_path,
    ]
    manifest = {
        "project": "WORLDMODEL",
        "version": "0.2.0",
        "generated_at": "2026-07-23",
        "generated_content_disclosure": True,
        "manual": {
            "path": manual_path.relative_to(ROOT).as_posix(),
            "word_count_regex": words(manual),
            "sha256": sha256(manual_path.read_bytes()).hexdigest(),
        },
        "research_paper": {
            "path": paper_path.relative_to(ROOT).as_posix(),
            "word_count_regex": words(paper_full),
            "sha256": sha256(paper_path.read_bytes()).hexdigest(),
        },
        "prompt_cards": {
            "reconstructed_count": len(reconstructed),
            "expanded_count": len(expanded),
            "known_original_id_mappings_preserved": [178, 199, 222, 243],
        },
        "artifacts": {
            path.relative_to(ROOT).as_posix(): sha256(path.read_bytes()).hexdigest()
            for path in generated
        },
    }
    write(
        "MANIFEST.generated.json",
        json.dumps(manifest, sort_keys=True, indent=2),
    )
    return manifest


if __name__ == "__main__":
    print(json.dumps(build(), sort_keys=True, indent=2))
