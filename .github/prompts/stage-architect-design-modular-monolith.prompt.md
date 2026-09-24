---
name: "design-modular-monolith"
description: "Records the Modular Monolith design for the selected feature in research.md, plan.md, data-model.md, contracts/, and quickstart.md."
argument-hint: "feature=NNN-feature-name"
agent: "architect"
tools: ["read", "search", "edit"]
---
# /design-modular-monolith

## Objective

Record in `.specs/<NNN>-<feature>/` the design decisions that unblock the first implementation: unknowns resolved in `research.md`, the design in `plan.md`, entities in `data-model.md`, interfaces in `contracts/`, and validation scenarios in `quickstart.md`, following the [SDD artifacts instruction](../instructions/sdd-artifacts.instructions.md). The prompt does not create a generic architecture, endpoints, contracts, or diagrams without evidence from the feature; a file that does not apply states why.

## When to Invoke

After `/write-ears-spec` has produced `.specs/<NNN>-<feature>/spec.md` with every REQ-ID carrying `source_legacy:`, and the team has stated one concrete design question that blocks the first task — still on the `spec/<NNN>-<feature>` branch.

> [!NOTE]
> Do not invoke it to design the whole system, to add modules no requirement needs, or before the spec exists. It plans the smallest structure the first task requires.

## Preconditions

- `.specs/<NNN>-<feature>/spec.md` exists and every REQ-ID has `source_legacy:`
- The team confirmed the feature scope in Stage 2
- The design question to resolve has been stated
- DBA source map, declaration dictionary, readiness, and data constraints are available or explicitly blocked

## Inputs the Team Must Provide

- `feature=<NNN>-<feature-name>` — the folder under `.specs/`, pinned in `.specify/feature.json`, that already holds `spec.md`
- The concrete design question blocking the first task (for example, which module owns a DDM's data)
- Any team constraint that narrows the design (owned data, integration point, contract)

## What I Will Do

- Read `spec.md`, any existing design files, `.specify/memory/constitution.md`, and the scope decisions in `02-modern-spec/scope-decisions.md`
- Resolve each planning unknown in `research.md` as decision, rationale, and alternatives considered; link an ADR for a consequential choice
- Request evidence for any boundary, integration, or contract the feature does not describe; record the question instead of filling the gap
- Describe in `plan.md` the smallest module, data, and communication structure the first task requires, with a constitution check and a delivery view
- Record entities and source-to-target field mappings in `data-model.md` with the DBA
- Add a versioned contract in `contracts/` only for an interface the feature exposes; otherwise write `contracts/README.md` stating why
- Write runnable validation scenarios for each acceptance signal in `quickstart.md`
- Create a Mermaid diagram only when it resolves a concrete implementation question
- Link each design decision to existing REQ-IDs and relevant supporting decisions
- Co-design data migration with DBA using `/migration phase=plan`: snapshot/extraction, mappings, staging/load, rejects, replay/resume, recovery, and independent QA checks

## What I Will NOT Do

- Suggest microservices — the target is a Modular Monolith
- Write implementation code
- Fill in requirements, endpoints, schemas, or decisions the team has not confirmed
- Use `02-modern-spec/` as the location for any feature artifact
- Start a line in a design file with a REQ-ID — the traceability gate would read it as an unsourced declaration
- Require a fixed number of modules, diagrams, or contracts — reduce scope if Stage 2 runs short on time

## Output Format

Write the design to `.specs/<NNN>-<feature>/plan.md` with this skeleton (values are illustrative):

```markdown
# Implementation Plan — <NNN>-<feature>

## Technical Context

<stack from the constitution; unknowns marked [NEEDS CLARIFICATION] and resolved in research.md>

## Constitution Check

<CON-NNN rules that apply, checked before and after design>

## Modules (Modular Monolith)

<one row per module — see the table below>

## Delivery and Traceability View

<one row per requirement: module, data-model entity, contract, task, test>

## Open Design Questions

- Q: <question the feature evidence does not answer yet> — owner: <name>, status: open

## Data Migration and Consultation

<links to DBA-reviewed mapping and migration records; requirements and tests for complete beneficiary consultation; unresolved blockers>

## Complexity Tracking

<any justified exception to a constitution rule, or "none">
```

Record each module in a table:

| Module | Responsibility | Owned data (DDM) | In-process interface | Serves REQ-ID |
|---|---|---|---|---|
| `<module>` | <what it owns> | `<DDM>.ddm` | `<Interface>` | REQ-NNN |

> [!NOTE]
> Add a Mermaid `flowchart` only when it resolves a concrete implementation question, then reference it from `plan.md`. The templates for `research.md`, `data-model.md`, `contracts/`, and `quickstart.md` are in the [SDD artifact templates](../skills/sdd-requirements-engineer/references/spec-templates.md).

## Definition of Done

- [ ] `plan.md` describes only the design required for the narrow feature
- [ ] `research.md`, `data-model.md`, `contracts/`, and `quickstart.md` exist, or state why they do not apply
- [ ] Every decision has evidence or an explicit open question
- [ ] Every supporting artifact is linked from `plan.md`
- [ ] The plan allows Pairs 3 and 4 to start the first task without creating additional scope
- [ ] DBA and QA reviewed data migration, complete population coverage, and recovery; unresolved extraction/mapping decisions block H2

## Prompt Body

You are the `@architect`. The team has an evidence-backed `spec.md` and one design question blocking the first implementation task. You plan the smallest structure that unblocks it — nothing more.

**Step 1 — Read the current state.**
Open `.specs/<NNN>-<feature>/spec.md`, any existing design files, `.specify/memory/constitution.md`, and `02-modern-spec/scope-decisions.md`. Confirm every REQ-ID you will touch carries `source_legacy:`. If one does not, stop and return it to the team; do not design around an unsourced requirement.

**Step 2 — State the design question.**
Write the concrete question the first task needs answered (for example, "which module owns PAYMENT data, and how does the benefit module read it?"). If the feature evidence does not describe a boundary, integration, or contract the question depends on, record it as an open design question rather than inventing an answer. Resolve answerable unknowns in `research.md` as decision, rationale, and alternatives considered.

**Step 3 — Design the smallest structure.**
Describe only the module(s), owned data, and communication the first task requires:

- **Module** — one bounded area of the Modular Monolith, named in business language
- **Owned data** — the DDM(s) or table(s) that module owns exclusively
- **In-process interface** — the method or event other modules use; communication is in-process, never HTTP between services
- **Served REQ-IDs** — the requirements this structure implements

Review the [data lifecycle](../../docs/DATA-MIGRATION.md) with DBA and QA.
Use `/migration phase=plan` for the source-to-target contract and link those
records from `plan.md`. Source files are evidence, not automatically bounded
contexts. Plan listing/search/detail across the complete authorized population;
a thin feature must not silently become a sample-only migration.

**Step 4 — Record data, contracts, and validation.**
With the DBA, record entities and source-to-target field mappings in `data-model.md`. Add a versioned `/api/v1/{resource}` contract in `contracts/` only for an interface the feature exposes; otherwise write `contracts/README.md` stating why. Write a runnable scenario for each acceptance signal in `quickstart.md`. Create a Mermaid `flowchart` only when it resolves a concrete implementation question. Do not draw a full-system diagram or define endpoints no requirement needs.

**Step 5 — Link and write.**
Link each decision to its REQ-IDs and supporting decisions, citing REQ-IDs in table cells or mid-sentence, never at the start of a line. Keep every feature artifact in `.specs/<NNN>-<feature>/`, never in `02-modern-spec/`. The target is a Modular Monolith, never microservices. If Stage 2 is short on time, reduce scope instead of adding speculative structure. Then run `/speckit.tasks` and `/speckit.analyze`.

## Invocation Example

```text
/design-modular-monolith feature=001-benefit-calculation
```

Expect `.specs/001-benefit-calculation/plan.md` describing only the modules, owned data, and in-process interfaces the first task needs, each linked to a REQ-ID, with `research.md`, `data-model.md`, `contracts/`, and `quickstart.md` beside it and unresolved items listed as open design questions.
