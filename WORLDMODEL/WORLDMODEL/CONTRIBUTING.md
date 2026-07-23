# Contributing Mapping Surfaces

Contributions should be small enough to review semantically. A change that improves a renderer,
adds evidence, changes a transition, and rewrites confidence all at once should be split.

Every proposal must include:

- base and proposed state identities;
- a focused summary;
- evidence additions and lineage;
- changed schemas or transition rules;
- a human-readable semantic state diff;
- failing-before and passing-after tests;
- deterministic replay results;
- rights and privacy notes;
- generated-content disclosure;
- remaining uncertainty.

Do not add proprietary binaries, ROMs, firmware, copyrighted media, product keys, credentials,
private logs, or circumvention logic. Do not promote inferred or speculative claims to observed
without evidence.

Run:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

Create a local proposal:

```bash
worldmodel --home .worldmodel contribute propose \
  --base-ref branch-main \
  --summary "Describe the focused semantic change." \
  --evidence "evidence-id" \
  --failing-before "name the reproduced failure" \
  --passing-after "name the passing check" \
  --uncertainty "state what remains unresolved"
```

The generated JSON is a review artifact. It does not publish, push, or merge automatically.

