# Workshop SDLC Flow and Handoffs

> **Path:** [Team Kit](../README.md) › [Docs](README.md) › **SDLC Flow**

**Guide to the contracts between pairs** — summarizes artifact handoffs without changing schedules or expanding deliverables.

| Field | Value |
|---|---|
| **Target audience** | The entire team |
| **Prerequisites** | Read [`00-TEAM-FLOW.md`](../00-TEAM-FLOW.md) |
| **Expected outcome** | Understand what each pair delivers and what the next pair receives |

---

## Flow overview

```mermaid
%%{init: {'theme':'neutral','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','primaryColor':'#F5F5F5','primaryTextColor':'#171717','primaryBorderColor':'#171717','lineColor':'#525252','secondaryColor':'#FFFFFF','tertiaryColor':'#FAFAFA','background':'#FFFFFF'}}}%%
flowchart LR
    classDef step fill:#F5F5F5,stroke:#171717,color:#171717
    classDef hand fill:#FFFFFF,stroke:#525252,color:#171717
    classDef result fill:#FFFFFF,stroke:#171717,color:#171717,stroke-width:2px

    E1["Stage 1<br/>11:00–12:00<br/>13:30–14:00"]:::step
    H1["Handoff H1<br/>14:00"]:::hand
    E2["Stage 2<br/>Modern Specification<br/>14:00–15:00"]:::step
    H2["Handoff H2<br/>15:00"]:::hand
    E3["Stage 3<br/>Implementation<br/>15:00–16:10"]:::step
    H3["Handoff H3<br/>16:10"]:::hand
    E4["Stage 4<br/>Evolution<br/>16:10–16:50"]:::step
    ACCEPT["Integrated validation<br/>17:00–17:30"]:::result

    E1 --> H1 --> E2 --> H2 --> E3 --> H3 --> E4 --> ACCEPT
```

---

## Official schedule

| Time | Stage | Agent | Expected outcome |
|---|---|---|---|
| 11:00–12:00 and 13:30–14:00 | 1 — Archaeology | `@archaeologist` | Legacy evidence and one thin feature defined |
| 14:00–15:00 | 2 — Modern Specification | `@architect` | `spec.md`, `plan.md`, and `tasks.md` |
| 15:00–16:10 | 3 — Implementation | `@builder` | First tested feature increment |
| 16:10–16:50 | 4 — Evolution | `@evolution` | One Agent delegation or a reviewable backlog |

---

## Formal artifact structure

Formal Spec-Kit artifacts for a feature live in:

```text
.specs/<NNN>-<feature>/
├── spec.md          # EARS requirements and source traceability
├── research.md      # decisions, rationale, alternatives, risks
├── plan.md          # Modular Monolith design and delivery view
├── data-model.md    # source-to-target entities and fields
├── contracts/       # /api/v1 contracts, or a README stating why none
├── quickstart.md    # runnable validation scenarios
├── tasks.md         # ordered tasks, tests, verification ledger
└── checklists/      # requirement-quality gates
```

`02-modern-spec/` stores only supporting material and scope decisions. Do not create parallel formal artifacts outside the feature folder.

---

## Handoff checklist

| Handoff | When | From → To | Minimum delivery | Confirmation question |
|---|---|---|---|---|
| **H1** | 14:00 | Pair 1 + DBA/QA → Pair 2 | Scope, source evidence, measured population, extraction readiness, and open questions | "Do we have evidence for both behavior and source data?" |
| **H2** | 15:00 | Pair 2 + DBA → Pairs 3 and 4 | `spec.md`, `plan.md`, `tasks.md`, migration design, and QA reconciliation tests | "Can we migrate and validate the complete authorized population?" |
| **H3** | 16:10 | Pairs 3 and 4 → Pair 5 | Working increment, populated PostgreSQL, reconciliation, query and recovery evidence | "Is data acceptance complete, and what remains blocked?" |

Each handoff is a five-minute synchronous conversation. A gap does not authorize inventing requirements, legacy sources, or architecture — reduce the scope or record the pending item.

DBA leads the [data lifecycle](DATA-MIGRATION.md) from source readiness before
Stage 1. Feature scope may be narrow; beneficiary population coverage must not
be silently reduced. Unavailable extraction or unresolved data differences block
migration acceptance, even when the build passes.

---

## Traceability

Before EARS, read the assigned sources and verify the selected behavior.
Every `REQ-NNN` needs an unbulleted `source_legacy:` within the next 20 lines,
using an actual supported Natural/JCL/DDM/FDT path or justified `[GREENFIELD]`.
CI checks this syntax and file existence, not human reading or behavioral truth.

---

## Branches

Create `spec/<NNN>-<feature>` from `develop` and integrate it into `develop`. Then create `impl/<NNN>-<feature>`, also from `develop`. The flow is `spec/<NNN>-<feature>` → `develop` → `main`. There is no `stage` branch.

---

### Continue reading

| Previous | Next |
|---|---|
| [Persona-Agent Matrix](persona-agent-matrix.md)<br/><sub>Who leads at each stage.</sub> | [Four Agents Explained](4-agents-explained.md)<br/><sub>Why there are four agents.</sub> |

<sub>[Back to the kit index](../README.md)</sub>
