# Stage 2 — Specification

> **Path:** [Team Kit](../README.md) › **Stage 2 — Specification**

**In this stage, the participant using `@architect` transforms legacy discoveries into traceable requirements, a technical plan, and implementable tasks using GitHub Spec-Kit.**

![Stage 2](https://img.shields.io/badge/Stage-2%20%C2%B7%20Specification-171717?style=flat-square) ![Led by the participant using `@architect`](https://img.shields.io/badge/Lead-Pair%202%20%28EA%2BSA%29-404040?style=flat-square) ![Deliverable Spec-Kit](https://img.shields.io/badge/Deliverable-Spec--Kit-737373?style=flat-square)

| Field | Value |
|---|---|
| **Target audience** | the participant using `@architect` (Enterprise Architect + Software Architect) and the entire participant |
| **Prerequisites** | Stage 1 completed; C1 checkpoint accepted by the PO |
| **Estimated time** | 40 min (14:50–15:30) |
| **Stage** | Stage 2 — Specification |
| **Expected outcome** | Traceable `spec.md`, `plan.md`, and `tasks.md`, including DBA-owned data migration and consultation acceptance |

> [!IMPORTANT]
> Formal requirements, plans, and tasks live in `.spec/<NNN>-<feature>/spec.md`, `plan.md`, and `tasks.md`.
> This folder contains only Stage 2 supporting material, templates and scope decisions, and does not replace the Spec-Kit artifacts.

---

## Where this fits in the day's flow

![Day timeline: pre-event, 4 stages, and integrated validation, with the three C1, C2, and C3 checkpoints](../assets/timeline-stages.svg)

## Who works here

![Persona distribution by pair: vision, architecture, implementation, quality, and operations](../assets/personas-participant.svg)

## Contents of this folder

DBA co-designs the source-to-target mappings, snapshot, load, and recovery plan
with Architecture. Vision approves beneficiary coverage and QA defines
reconciliation and query checks before implementation. Use the
[data migration guide](../docs/DATA-MIGRATION.md) as the C2 checklist.

| File | Purpose |
|---|---|
| [`GUIDE.md`](GUIDE.md) | Timed guide and artifact location rule |
| [`scope-decisions.md`](scope-decisions.md) | Record of scope selection, deferrals, and open questions |
| [`ADR-TEMPLATE.md`](ADR-TEMPLATE.md) | Support for an architectural decision that blocks the plan |
| [`templates/ADR.template.md`](templates/ADR.template.md) | ADR template for use through `/generate-adr` |
| [`templates/bounded-contexts.template.md`](templates/bounded-contexts.template.md) | Bounded context map template |

---

### Continue reading

| Previous | Next |
|---|---|
| [Stage 1 — Archaeology](../01-archaeology/README.md)<br/><sub>Archaeology summary and links to the detailed GUIDE.</sub> | [Stage 2 — GUIDE](GUIDE.md)<br/><sub>14:50–15:30 · Create spec.md, plan.md, and tasks.md for a thin feature.</sub> |

<sub>[Back to the kit index](../README.md)</sub>
