# How the refinement loop evolved

These seven diagrams trace the design of [Boomer Zoomer](../README.md). The first four explore the idea and a possible future canvas. The last three explain how the skill preserves functionality, divides the work among agents and feeds evidence into the next revision.

| Stage | Diagrams |
|---|---|
| Early direction | [First refinement loop](#first-refinement-loop) · [Branching canvas](#branching-canvas) |
| Two kinds of iteration | [Improving a mockup](#improving-a-mockup) · [Improving the skill](#improving-the-skill) |
| Current workflow | [Functional checks](#functional-checks) · [Independent agents](#independent-agents) · [Designer handoff](#designer-handoff) |

## First refinement loop

The original idea was to keep a stronger design available throughout the run. An unsuccessful experiment could still inform a different approach.

```mermaid
flowchart TD
    A[Existing working interface] --> B[Capture realistic user journeys]
    B --> C[Independent usability review]
    C --> D[Identify specific friction]
    D --> E[Implement smallest useful improvement]
    E --> F[Replay journeys and compare versions]
    F --> G{Measurable improvement?}
    G -->|Yes| H[Keep improvement]
    H --> I{Remaining meaningful friction?}
    I -->|Yes| C
    I -->|No| J[Present result to you]
    G -->|No| K[Restore stronger version]
    K --> L{Worth another approach?}
    L -->|Yes| D
    L -->|No| J
```

## Branching canvas

This deferred concept would let someone open a playable HTML mockup at any node, compare branches and continue from an earlier version. The current skill keeps the versions as files.

```mermaid
flowchart LR
    O[Original mockup] --> A[Iteration 1]
    O --> B[Alternative direction]
    A --> C[Iteration 2]
    A --> D[Alternative direction]
    C --> E[Iteration 3]
    D --> F[Iteration 3]
```

## Improving a mockup

The inner loop changes the interface while keeping the task and scoring rules fixed.

```mermaid
flowchart LR
    A[Mockup] --> B[Evaluate]
    B --> C[Identify friction]
    C --> D[Generate revision]
    D --> E[Compare]
    E --> A
```

## Improving the skill

The proposed outer loop uses disagreements between reviewer predictions and human preferences to test changes to the skill. It belongs between runs. Automated preference collection remains a future idea.

```mermaid
flowchart LR
    A[Your preferences] --> B[Analyze disagreements]
    B --> C[Refine skill or evaluator]
    C --> D[Test on fresh examples]
    D --> A
```

## Functional checks

Each attempt starts from the best accepted version. The original inventory remains the reference for every functional check. A failed check consumes an attempt and leaves the best version in place. An unverified critical behavior prevents promotion.

```mermaid
flowchart TD
    A[Original interactive mockup] --> P[Check product and existing routes]
    P --> B[Freeze capabilities and task evidence]
    B --> C[Independent baseline evaluation]
    C --> D[Designer generates revision]
    D --> E[Verify original functionality]
    E --> F{All capabilities preserved?}
    F -->|No| G[Reject revision and record failure]
    F -->|Yes| H[Fresh independent evaluator]
    H --> I[Score all applicable criteria]
    I --> J{Improvement verified?}
    J -->|Yes| K[Promote revision]
    J -->|No| L[Retain previous best]
    K --> M{Iterations remaining?}
    L --> M
    G --> M
    M -->|Yes| D
    M -->|No| N[Reserved comparison and validation]
    N --> V{Critical task failures resolved?}
    V -->|No| W[Withhold recommendation]
    V -->|Yes| X[Report supported results]
    W --> Y[Key changes, unresolved issues and all screens]
    X --> Y
```

## Independent agents

The evaluation step expands into four independent assignments for one paired task. Each behavioral tester sees a single version so learning one interface cannot influence the first attempt on the other. After the first round, the incumbent takes the place of the original in the paired trial.

```mermaid
flowchart TD
    O[Orchestrator] --> D[Designer]
    D --> M[Revised mockup]
    M --> F{Functionality preserved?}
    F -->|No| R[Reject revision]
    F -->|Yes| A[Fresh rubric evaluator]
    F -->|Yes| B1[Fresh user testing original]
    F -->|Yes| B2[Fresh user testing revision]
    F -->|Yes| C[Fresh comparative evaluator]
    A --> J[Orchestrator collects evidence]
    B1 --> J
    B2 --> J
    C --> J
    J -->|Exact core tie and reported fix| T[Fresh verifier replays defect and deliberate action]
    T --> K[Apply promotion rules and retain best version]
    J -->|Otherwise| K
    K --> D
```

## Designer handoff

The coordinator separates the version to edit from the evidence to consider. A rejected idea can inform the next designer without carrying its code forward. The rubric scores craft separately from core usability.

```mermaid
flowchart TD
    A[Current best mockup] --> D[Fresh designer]
    P[Seven design principles] --> D
    F[Product inventory and original theme] --> D
    H[Previous evaluation findings] --> D

    D --> R[Revised interactive mockup]
    R --> G{Preservation checks}
    G -->|Pass| E1[Rubric evaluation]
    G -->|Pass| E2[Behavioral evaluation]
    G -->|Pass| E3[Blind comparison]
    G -->|Fail| X[Reject and record failure]

    E1 --> O[Orchestrator]
    E2 --> O
    E3 --> O

    O --> B[Select best version]
    O --> N[Prepare next designer handoff]
    B --> A
    N --> H
```
