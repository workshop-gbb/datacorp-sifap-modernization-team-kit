# SDD artifact templates

Use these concise templates to build a complete, traceable Spec-Driven Development package. Requirement statements use the [EARS notation](./ears-notation.md). Adapt paths and filenames to established repository conventions instead of creating a parallel structure.

## Artifact policy

| Logical responsibility | Spec-Kit file | Responsibility |
| --- | --- | --- |
| Constitution | `.specify/memory/constitution.md` | Non-negotiable principles, governance, and amendment rules; one per repository |
| Specification | `spec.md` | Normative EARS requirements, scope, actors, and acceptance |
| Source traceability | `spec.md` | Provenance for every active and historical requirement ID |
| Analysis | `research.md` | Evidence, gaps, risks, alternatives, and confidence |
| Decisions | `research.md`, plus ADRs for consequential choices | Decisions and revisit triggers |
| Design | `plan.md`, `data-model.md`, `contracts/` | Architecture, data, interfaces, errors, security, and trade-offs |
| Testing | `quickstart.md` and the test map in `tasks.md` | Validation scenarios, the test catalog, and verification status |
| Tasks | `tasks.md` | Dependency-ordered implementation and validation tasks |
| Cross-analysis | `tasks.md` | Dated `/speckit.analyze` summary of requirement-to-design-to-task-to-verification consistency |
| Verification | `tasks.md` | Planned checks and executed evidence |
| Checklist | `checklists/requirements.md`, `checklists/<domain>.md` | Reviewer gates on requirement quality |

Reuse the repository constitution; never create a feature-local one.

## Layout

```text
.specs/
  001-feature-name/
    spec.md
    research.md
    plan.md
    data-model.md
    contracts/
    quickstart.md
    tasks.md
    checklists/
      requirements.md
```

The [SDD artifacts instruction](../../../instructions/sdd-artifacts.instructions.md)
owns this layout and the file contracts, and the [kit binding](../SKILL.md#binding-to-this-participant-kit)
explains how the modes use it. Each section below is the template for one file
or one section of a file. Use `REQ-NNN` with `source_legacy:` even where a
generic table labels a category FR or NFR.

Do not create uppercase files, a second specification tree, a second
constitution, or missing generators. A file that does not apply records why.

## .specify/memory/constitution.md

```markdown
# Constitution: <Repository or Product>

- Status: Draft | Ready for review | Approved
- Owner: <accountable owner>
- Last reviewed: <YYYY-MM-DD or not-reviewed>

## Scope
<What this constitution governs and excludes.>

## Principles

### CON-001: <Principle>
- Rule: <non-negotiable rule>
- Rationale: <why>
- Evidence: <source>
- Enforcement: <gate or review>
- Exception authority: <role>

## Governance
- Approval authority: <role>
- Amendment process: <steps>
- Review trigger: <event or interval>
```

## spec.md

```markdown
# Specification: <Feature>

- Feature ID: <NNN or repository convention>
- Status: Draft
- Sources: <SRC-IDs>
- Constitution: <path or not-applicable with rationale>

## Problem and outcome
<Problem, actors, and desired observable outcome.>

## Scope and non-goals
- In scope: <items>
- Out of scope: <items>

## Actors and dependencies
| Actor or dependency | Role | Source |
| --- | --- | --- |
| <name> | <responsibility> | SRC-... |

## Requirements

### REQ-NNN: <Title>
- Pattern: <EARS pattern>
- Priority: <P0-P3>
- Source: <SRC-###>
source_legacy: <actual supported source path or [GREENFIELD] with team justification>
- Status: Proposed
> <EARS statement>

**Acceptance signals**
- AC-REQ-NNN-NN: <pass/fail signal>

**Verification**
- <planned method and evidence>

## Assumptions, blockers, and open questions
| ID | Type | Statement | Owner | Impact |
| --- | --- | --- | --- | --- |
| <ID> | assumption/blocker/question | <text> | <owner> | <impact> |
```

## research.md

```markdown
# Research: <Feature>

- Status: Draft
- Scope: <requirement IDs>

## Evidence inventory
| Source ID | Evidence | Relevance | Confidence |
| --- | --- | --- | --- |
| SRC-001 | <path, user decision, or official URL> | <requirements> | high/medium/low |

## Gap analysis
| Finding ID | Severity | Affected IDs | Finding | Resolution |
| --- | --- | --- | --- | --- |
| <gap ID> | <impact> | REQ-NNN | <gap> | <action> |

## Options and trade-offs
| Option | Benefits | Costs and risks | Decision status |
| --- | --- | --- | --- |
| <option> | <benefits> | <trade-offs> | selected/rejected/open |

## Risk register
| Risk ID | Trigger | Impact | Mitigation | Owner |
| --- | --- | --- | --- | --- |
| RISK-001 | <trigger> | <impact> | <mitigation> | <owner> |
```

## plan.md

````markdown
# Implementation Plan: <Feature>

## Table of Contents

- [Feature Metadata](#feature-metadata)
- [Architecture Overview](#architecture-overview)
- [System Context](#system-context)
- [Architectural Invariants](#architectural-invariants)
- [Deployment View](#deployment-view)
- [State Model](#state-model)
- [Critical Sequences](#critical-sequences)
- [Data Model](#data-model)
- [Interfaces and Contracts](#interfaces-and-contracts)
- [Error Model](#error-model)
- [Security Design](#security-design)
- [Threat Model](#threat-model)
- [Observability Design](#observability-design)
- [Testing Strategy](#testing-strategy)
- [Implementation Surface](#implementation-surface)
- [Delivery and Traceability View](#delivery-and-traceability-view)
- [Risks and Trade-Offs](#risks-and-trade-offs)
- [Phased Development](#phased-development)
- [Change Log](#change-log)
- [References](#references)

## Feature Metadata

| Field | Value |
| --- | --- |
| Feature ID | <NNN> |
| Slug | <kebab-slug> |
| Status | Draft |
| Traces | <requirement IDs> |

## Architecture Overview
<Components, boundaries, and rationale.>

## System Context
```mermaid
%%{init: {'theme':'neutral','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','primaryColor':'#F5F5F5','primaryTextColor':'#171717','primaryBorderColor':'#171717','lineColor':'#525252','secondaryColor':'#FFFFFF','tertiaryColor':'#FAFAFA','background':'#FFFFFF'}}}%%
flowchart LR
  classDef default fill:#F5F5F5,stroke:#171717,color:#171717
  classDef zone fill:#FFFFFF,stroke:#525252,color:#171717
  classDef external fill:#FAFAFA,stroke:#A3A3A3,color:#404040
  Actor["Actor"] -->|"requests"| Boundary["Feature boundary"]
  Boundary -->|"delegates"| Component["Owned component"]
  Dependency["Neighbor specification"] -->|"provides contract"| Component
  class Boundary zone
  class Actor,Dependency external
```

## Component Map
| Component | Responsibility | Interfaces | Requirement IDs |
| --- | --- | --- | --- |
| <name> | <responsibility> | <contracts> | REQ-NNN |

## Deployment View
<Runtime zones, current deployment, planned surfaces, and external services.>

## State Model
<Lifecycle states, transitions, blockers, and terminal outcomes.>

## Critical Sequences
<Success, denial, failure, retry, rollback, and human-gate sequences.>

## Data Flow and Lifecycle
<Entities, ownership, movement, retention, deletion, and prohibited flows.>

## Data Model
| Entity | Key fields | Content policy | Requirement IDs |
| --- | --- | --- | --- |
| <name> | <fields> | <retention and sensitivity> | REQ-NNN |

## Interfaces and Contracts
<Inputs, outputs, errors, versioning, idempotency, and compatibility.>

## Error Model
| Failure | Detection | System response | Requirement IDs |
| --- | --- | --- | --- |
| <failure> | <signal> | <recovery or degradation> | REQ-NNN |

## Architectural Invariants

| Invariant | Why it holds | Where enforced |
| --- | --- | --- |
| <invariant> | <reason> | <path> |

## Security Design

<Trust boundaries, identity, authorization, data protection, and abuse cases.>

## Threat Model

| Threat | Vector | Mitigation | Residual risk |
| --- | --- | --- | --- |
| <threat> | <vector> | <mitigation> | <residual> |

## Testing Strategy

Name the tiers, what each proves, and where the evidence lands.

## Observability Design
<Correlations, metrics, traces, logs, evidence, redaction, and ownership.>

## Implementation Surface
| Surface | Current state | Planned change |
| --- | --- | --- |
| <path or component> | exists/partial/planned/blocked | <bounded delta> |

## Delivery and Traceability View
| Requirements | Design components | Tasks or plan | Dependencies | Tests or evidence | Current versus target |
| --- | --- | --- | --- | --- | --- |
| REQ-NNN | <components> | <task / plan item> | <dependency IDs/specs> | <test/evidence> | <actual state> |

## Risks and Trade-Offs

<Link decisions, current state, partial state, blockers, target state, migration, and rollback.>
## Phased Development

| Phase | Scope | Exit criteria |
| --- | --- | --- |
| P1.1 | <scope> | <criteria> |

## Change Log

| Version | Date | Change |
| --- | --- | --- |
| 0.1.0 | <YYYY-MM-DD> | Initial design. |

## References

- [spec.md](spec.md)
- [tasks.md](tasks.md)
````

Every additional Mermaid block uses the same universal theme directive. Add the
canonical `default`, `zone`, and `external` classes to flowchart, graph, state,
and class diagrams. Sequence, ER, and gantt diagrams inherit the theme without
`classDef`.

## tasks.md

````markdown
# Tasks: <Feature>

## Table of Contents

- [Feature Metadata](#feature-metadata)
- [Pre-Implementation Gate](#pre-implementation-gate)
- [Execution Rules](#execution-rules)
- [Dependency Graph](#dependency-graph)
- [Test Case Mapping](#test-case-mapping)
- [Completion Gate](#completion-gate)
- [Change Log](#change-log)
- [References](#references)

## Feature Metadata

| Field | Value |
| --- | --- |
| Feature ID | <NNN> |
| Slug | <kebab-slug> |
| Status | Planned |
| Approved scope | <requirement IDs or not-approved> |

## Pre-Implementation Gate
- [ ] Requirements are ready for review or approved as required by repository policy.
- [ ] Design covers every in-scope requirement.
- [ ] Blockers have owners and no blocker is hidden in a task.
- [ ] Constitution checks pass or approved exceptions exist.

## Execution Rules
- `[S]` means sequential.
- `[P]` means dependency- and change-surface independent.
- RED precedes GREEN.
- `[x]` requires complete acceptance evidence and a matching execution-ledger entry.

## Dependency Graph
```mermaid
%%{init: {'theme':'neutral','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','primaryColor':'#F5F5F5','primaryTextColor':'#171717','primaryBorderColor':'#171717','lineColor':'#525252','secondaryColor':'#FFFFFF','tertiaryColor':'#FAFAFA','background':'#FFFFFF'}}}%%
flowchart TD
  classDef default fill:#F5F5F5,stroke:#171717,color:#171717
  classDef zone fill:#FFFFFF,stroke:#525252,color:#171717
  classDef external fill:#FAFAFA,stroke:#A3A3A3,color:#404040
  T001 --> T002
```

## Test Case Mapping
| Task | Tests | Requirement IDs |
| --- | --- | --- |
| T001 | TST-C001 | REQ-NNN |
| T002 | TST-C001 | REQ-NNN |

## Phase 1
- [ ] **T001 [S] [Plan:P1.1] RED** Add the failing contract test. Traces REQ-NNN.
  - Files: `<test path>`.
  - Acceptance: TST-C001 fails for the missing behavior.

- [ ] **T002 [S] [Plan:P1.1] GREEN** Implement the minimum behavior. Traces REQ-NNN.
  - Files: `<implementation path>`, `<test path>`.
  - Acceptance: TST-C001 passes with retained evidence.

## Completion Gate
- [ ] Every task has evidence.
- [ ] No requirement or test is orphaned.
- [ ] Actual verification results or blockers are recorded in `tasks.md`.

## Execution log (<YYYY-MM-DD>)
Task closure: **0 of 2**. No task is checked until acceptance evidence exists.

## Change Log

| Version | Date | Change |
| --- | --- | --- |
| 0.1.0 | <YYYY-MM-DD> | Initial task set. |

## References

- `spec.md`
- `plan.md`
- `tasks.md` (including actual verification evidence)
````

Use `[P]` only when the dependency graph and change surfaces both permit
parallel work. A checked task must appear in a single-line
`Marked complete by verification sweep: T001, ...` ledger.

## checklists/requirements.md

Checklist items test the quality of the written requirements, never the running
system. They stay unchecked until a reviewer judges them.

```markdown
# Requirements Quality Checklist: <Feature>

## Requirement completeness
- [ ] CHK001 Are EARS pattern, source, priority, and acceptance recorded for every requirement? [Completeness]
- [ ] CHK002 Are scope, non-goals, and actors explicit? [Completeness]

## Design coverage
- [ ] CHK003 Does every in-scope requirement have a component, interface, data, security, and failure treatment in `plan.md`? [Coverage]

## Implementation readiness
- [ ] CHK004 Are tasks dependency ordered and traced to requirements? [Traceability]
- [ ] CHK005 Is every blocker owned, with handoff stopped until it is resolved? [Dependency]

## Verification
- [ ] CHK006 Does each acceptance signal have a planned check in `tasks.md` and a scenario in `quickstart.md`? [Measurability]
```

## tasks.md — cross-artifact analysis section

Record the dated summary of the read-only `/speckit.analyze` report.

```markdown
## Cross-artifact analysis (<YYYY-MM-DD>)

| Requirement ID | Source | Design | Tasks | Acceptance | Verification | Result |
| --- | --- | --- | --- | --- | --- | --- |
| REQ-NNN | <source> | <design component> | <task> | AC-REQ-NNN-NN | <verification> | <actual coverage> |

## Orphan analysis
- Requirements without downstream coverage: <none or IDs>
- Design elements without requirements: <none or IDs>
- Tasks without requirements: <none or IDs>
- Verification without requirements: <none or IDs>
```

## tasks.md — verification ledger section

```markdown
## Verification ledger

- Status: Planned

| Verification ID | Requirement and AC | Method | Environment | Expected result | Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- |
| <verification> | REQ-NNN / AC-REQ-NNN-NN | test/inspection/analysis/measurement | <context> | <pass rule> | <path or pending> | <actual status> |

## Deviations
| ID | Expected | Actual | Impact | Decision |
| --- | --- | --- | --- | --- |
| DEV-001 | <expected> | <actual> | <impact> | <decision or open> |
```

Change `Planned` to a stronger status only after evidence exists.

## research.md — decisions section

Promote a consequential decision to an ADR in `02-modern-spec/ADRs/` and link it.

```markdown
## Decisions

### DEC-001: <Decision>
- Status: proposed | accepted | superseded
- Date: <YYYY-MM-DD>
- Requirement IDs: <IDs>
- Context: <decision driver>
- Options: <considered alternatives>
- Decision: <selected option>
- Rationale: <why chosen>
- Alternatives considered: <what else was evaluated>
- Consequences: <positive and negative>
- Evidence: <sources>
- Revisit trigger: <condition>
```

## spec.md — source traceability section

```markdown
## Source traceability

### Source register
| Source ID | Class | Location or decision | Date | Authority | Notes |
| --- | --- | --- | --- | --- | --- |
| SRC-001 | user/repository/official/assumption | <path, URL, or decision> | <date> | <owner> | <notes> |

### Active requirements
| Requirement ID | Primary source | Supporting sources | Governing decision | Source excerpt or summary |
| --- | --- | --- | --- | --- |
| REQ-NNN | <source_legacy and supplementary SRC-ID> | <SRC-IDs or none> | <decision ID or none> | <bounded summary> |

### Historical dispositions
| Historical ID | Last source | Disposition | Replacement IDs | Decision |
| --- | --- | --- | --- | --- |
| <ID> | SRC-... | transferred/superseded/split/merged/retired | <IDs or none> | DEC-... |
```

## data-model.md

```markdown
# Data Model: <Feature>

| Entity | Field | Source DDM field and line | Type and precision | Nullability | MU/PE handling | Validation | Requirement |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <entity> | <field> | `<DDM>.ddm#L<n>` | <type> | <rule> | <rule or not applicable> | <rule> | REQ-NNN |

## State transitions
<Lifecycle states and the requirement that governs each transition.>
```

## contracts/

One versioned contract per exposed interface, such as `contracts/<resource>.openapi.yaml`
for `/api/v1/{resource}`. When the feature exposes no interface, add
`contracts/README.md` stating why.

## quickstart.md

```markdown
# Quickstart: <Feature>

## Prerequisites
<Tools, data snapshot, and configuration, without secrets.>

## Scenarios
| Scenario | Requirement and AC | Command | Expected result |
| --- | --- | --- | --- |
| <scenario> | REQ-NNN / AC-REQ-NNN-NN | `<command>` | <observable outcome> |
```

Link to contracts and the data model; do not paste implementation code.

## Supporting records

- Migration or rollout: link the DBA records in `docs/data-migration/` from `plan.md` and `tasks.md`; do not duplicate them.
- Domain gates: add `checklists/<domain>.md` through `/speckit.checklist`, for example `data-migration.md` or `security.md`.
- Machine-readable test manifest: use only when repository automation consumes a documented schema.

## Consistency rules

- One active requirement ID has one canonical normative statement.
- Other artifacts link to the ID and may summarize without redefining it.
- Every active requirement has source, design, task, acceptance, and verification coverage.
- Every historical ID has an explicit disposition.
- Status is evidence-based: `Draft`, `Ready for review`, `Approved`, `Implemented`, or `Verified`.
- No artifact claims current external behavior without a dated first-party source.
