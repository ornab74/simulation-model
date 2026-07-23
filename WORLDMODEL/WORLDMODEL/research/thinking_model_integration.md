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
