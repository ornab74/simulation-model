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
