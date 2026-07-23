# Architecture

```mermaid
flowchart TD
    A["Operator command"] --> B["Contract compiler"]
    B --> C["Proposal plane"]
    C --> D["Typed validator"]
    D --> E["Deterministic commit core"]
    E --> F["Content-addressed state"]
    E --> G["Event envelope"]
    F --> H["Renderer"]
    G --> I["Replay verifier"]
    F --> J["Branch and contribution"]
    I --> K["Failure / contradiction memory"]
    K --> C
```

The proposal plane may use generative or learned models. It can suggest contracts, objects,
claims, transitions, tests, and renders. It cannot commit state by itself.

The commit core owns schema validation, rights and authority policy, canonical serialization,
logical event order, immutable objects, branch refs, and invariant gates.

## State flow

```mermaid
stateDiagram-v2
    [*] --> Contract
    Contract --> Booted: gates pass
    Contract --> Refused: unresolved or disallowed
    Booted --> Interacting: typed action
    Interacting --> Committed: invariants pass
    Interacting --> Failed: invariant or transition error
    Failed --> RepairBranch
    RepairBranch --> Interacting
    Committed --> Remembered: save state
    Remembered --> Published: build proposal/report
```

Publishing in the reference implementation means generating a local report or contribution
object. It does not push to a remote repository.

