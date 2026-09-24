# Team flow: how five people cover 10 personas

> **Track:** [Team kit](README.md) › **Team flow**

**Keep this document pinned on your screen during the whole workshop.** It answers the four essential questions: which SDLC phase your personas lead, who feeds your work, who receives your handoff, and when to ask for help.

![Flow](https://img.shields.io/badge/Flow-Team-171717?style=flat-square) ![Duration: 10 min read](https://img.shields.io/badge/Duration-10%20min%20read-737373?style=flat-square) ![Use: all the time](https://img.shields.io/badge/Use-All%20the%20time-A3A3A3?style=flat-square)

| Field | Value |
|---|---|
| **Target audience** | Every workshop participant |
| **Prerequisites** | Read this document before the persona cards |
| **Estimated time** | 10 minutes |
| **Expected result** | You know what each pair does, when it does it, and who receives the work next |

---

## Where this fits in the SDLC

![Flow of the four Day 2 stages: archaeology, modern spec, implementation, and evolution with Agent](assets/stage-flow.svg)

The five role pairs work **in parallel inside each stage**, with one participant
covering two personas in each pair. Leadership shifts across the SDLC.
H1 transfers legacy evidence to specification, H2 transfers reviewed design to
implementation, and H3 transfers verified work to operations. Independent review
deliberately rechecks evidence; it is not redundant work.

---

## 1. The five pairs and their SDLC phases

Each person chooses **one role pair** (two personas), not a two-person team.
Switching between your two responsibilities does not create a handoff or an
independent reviewer. Handoffs and peer reviews involve another participant.

| # | Pair | Personas | SDLC phase led |
|---|---|---|---|
| 1 | **Vision** | Product Owner + Requirements Engineer | Discovery + Specification |
| 2 | **Architecture** | Enterprise Architect + Software Architect | Specification + Design |
| 3 | **Implementation** | Technical Lead + Developer | Implementation + Evolution |
| 4 | **Quality** | DBA + QA Engineer | Data lifecycle + independent validation, across all stages |
| 5 | **Operations** | DevOps Engineer + Tech Writer | Cross-cutting + Evolution |

> Role kits live together in [`05-personas/`](05-personas/) as the reference profile. The active artifacts are already consolidated in `.github/`: read your role's `PERSONA.md`, and note that each role is a **skill** that loads automatically — only the four stage agents and `@dba` are selected with `@name`. See [ADR-0002](docs/adr/0002-team-roles-as-skills-not-agents.md).

![Persona distribution by pair: vision, architecture, implementation, quality, and operations](assets/personas-team.svg)

### Suggested split inside each pair

| Pair | Focus of persona A | Focus of persona B |
|---|---|---|
| 1 - Vision | **PO**: scope, value, priorities, acceptance of migrated data | **RE**: EARS requirements, acceptance criteria, REQ-IDs |
| 2 - Architecture | **EA**: external dependencies and scope decisions | **SA**: boundaries and technical slice plan |
| 3 - Implementation | **TL**: standards, PR review, agent orchestration | **Dev**: Java + TypeScript code, unit tests |
| 4 - Quality | **DBA**: Adabas population and extraction evidence, mappings, PostgreSQL load and recovery | **QA**: independent reconciliation, BDD scenarios, coverage gates, contract tests |
| 5 - Operations | **DevOps**: Terraform, GitHub Actions, secrets | **TW**: glossary, ADR clarity review, runbook, README |

Revisit both of your responsibilities about every 45 minutes so one role does
not disappear. If people exchange roles, record the new owner and hand off the evidence.

The **DBA is accountable for the data lifecycle**, not only schema creation.
Before Stage 1, the DBA and DevOps confirm an authorized, populated Adabas source
and a supported extraction route. PO/RE define population and consultation needs;
EA/SA and DBA design the migration; Developer exposes the migrated data; QA
independently verifies it. Follow the [data migration guide](docs/DATA-MIGRATION.md).
Do not replace source records with a freshly generated PostgreSQL seed.

**Independent QA needs another person.** When one participant covers both DBA
and QA, Pair 2 or Pair 3 independently reruns/reviews the data checks. Record
the loader and reviewer separately. A role change or a second agent run by the
same operator is not human independence.

---

## 2. Timeline (8 hours, Day 2, 10:00-18:00)

> [!IMPORTANT]
> Copilot setup, Docker, repository clone, and DBA-led source-data readiness must be done **before 10:00**. On the morning of Day 2, at 10:00, the team confirms access and evidence. It does not install or populate an unknown source from scratch. Without setup ready, the schedule does not fit.

![Timeline for the day: pre-event, four stages, and integrated validation, with the three H1, H2, and H3 handoffs](assets/timeline-stages.svg)

| Time | Block | Lead pairs | Support pairs |
|---|---|---|---|
| **10:00-10:15** | Opening + pair confirmation | Facilitator | Each person confirms their two personas and opens their `PERSONA.md` |
| **10:15-10:45** | Setup validation + persona kits | Pair 3 + Pair 5 | Git, Java/Node, Docker, Spec-Kit `specify version`, Copilot Chat |
| **10:45-11:00** | Quick legacy orientation + source-data check | Pair 1 + Pair 4 | Overview of the 15 Natural programs + four DDMs; confirm populated Adabas and extraction readiness |
| **11:00-12:00** | **Stage 1** - Archaeology (part 1) | All five pairs in parallel | Each pair gets three programs - discovery + extraction |
| **12:00-13:30** | Lunch | - | - |
| **13:30-14:00** | **Stage 1** - Synthesis + **Handoff H1** | **Pair 1** consolidates evidence + scope | Pair 5 clarifies terms; Pair 2 identifies dependencies |
| **14:00-15:00** | **Stage 2** - Modern spec | **Pair 2** (EA + SA) | Pair 1 validates scope · Pair 5 reviews clarity · **Handoff H2** at the end |
| **15:00-16:10** | **Stage 3** - Implementation | **Pair 3** (TL + Dev), **Pair 4** (DBA + QA) | Pair 5 drafts CI scaffold · **Handoff H3** at the end |
| **16:10-16:50** | **Stage 4** - Evolution with agents | **Pair 5** (DevOps + TW) | **Pair 3** writes Issues and reviews Agent PRs |
| **16:50-17:00** | Buffer + acceptance preparation | Everyone | DBA and QA organize reconciliation and query evidence |
| **17:00-17:30** | **Integrated data and application validation** | Whole team | DBA traces source to target · QA verifies · PO accepts or records blockers |
| **17:30-17:50** | Retrospective | Everyone | Keep / Change / Try - by persona |
| **17:50-18:00** | Wrap-up + final feedback | Facilitator | - |

> [!NOTE]
> The eight-hour day includes lunch and shared activities. The four stage
> timeboxes total 260 minutes; they are work budgets, not proof that a complete
> production migration can fit. Preserve unfinished work and its blockers.
> Reduce capability breadth through reviewed scope, never the agreed population
> or verification standard. See §4.

---

## 3. Handoff map

![Handoffs H1, H2, and H3 between the four stages of the day, with transfer rules](assets/handoffs.svg)

Each pair has concrete work in every stage. The critical points are the three handoffs (H1, H2, H3). The rule is always the same: **a five-minute live conversation** between the pair leaving the stage and the pair entering it.

**How to read the handoff diagram:**

- Arrows are blocking dependencies. Without the slice `spec.md`, `plan.md`, and `tasks.md`, Pairs 3 and 4 cannot start correctly.
- Every handoff is a five-minute conversation between pairs. "Just read the document" is not enough. Talk live.

---

## 4. What each pair does in each stage

No pair stays idle. Even when a pair is not leading, it still has explicit support work.

| Pair | Stage 1 (Archaeology) | Stage 2 (Spec) | Stage 3 (Implementation) | Stage 4 (Evolution) |
|---|---|---|---|---|
| **1 - Vision** | **Leads.** Extracts rules; PO prioritizes scope and the authorized data population. | Validates EARS and beneficiary consultation criteria; signs off at H2. | Clarifies requirements and checks real migrated-data flows. | Accepts reconciled results or records explicit blockers. |
| **2 - Architecture** | Maps evidence, data ownership, and dependencies relevant to the slice. | **Leads.** `spec.md`, `plan.md`, and `tasks.md`; designs extraction, target mappings, and recovery with DBA. | Reviews contracts and mapping decisions with DBA. | Validates data recovery and IaC against existing decisions. |
| **3 - Implementation** | Reads its assigned programs and records behavior/dependency evidence; reuses kit conventions without writing a target skeleton. | Comments on feasibility; estimates complexity. | **Leads.** Code, tests, integration. | **Co-leads.** Agent delegation, PR review. |
| **4 - Quality** | DBA profiles populated Adabas and reads DDM/FDT; QA records baseline checks and anomalies. | DBA owns mapping and load plan; QA defines independent reconciliation and BDD scenarios. | **Leads.** Schema, snapshot extraction, staging, PostgreSQL load, reject accounting, and tests. | Reconciles all source records; verifies rerun/recovery and complete beneficiary queries. |
| **5 - Operations** | Builds the glossary and terms that support the slice. | Reviews clarity and scope decisions. | Drafts the CI pipeline structure. | **Leads.** One small delegation; CI/IaC only if relevant. |

---

## 5. First 45 minutes: checklist by pair

Between **10:00 and 10:45**, **every pair** does the same four actions. Specialization starts after that.

- [ ] **Step 1: Read `00-TEAM-FLOW.md` (this file).** (10 min)
- [ ] **Step 2: Read the `PERSONA.md` for both kits in [`05-personas/`](05-personas/).** (15 min)
- [ ] **Step 3: Validate the consolidated `.github/`.** `ls .github/agents .github/prompts .github/instructions .github/skills` - agents, prompts, instructions, and skills already ship ready. (5 min)
- [ ] **Step 4: Open Copilot Chat, run the smoke-test prompt, and validate local tools.** (15 min)

### First action for each pair in archaeology, at 11:00

| Pair | Action at 11:00 |
|---|---|
| **1 - Vision** | PO opens [`00-TEAM-FLOW.md`](00-TEAM-FLOW.md) and the day schedule; RE opens [`01-archaeology/legacy-sifap/natural-programs/`](01-archaeology/legacy-sifap/natural-programs/) and starts the rule catalog. |
| **2 - Architecture** | EA opens [`01-archaeology/legacy-sifap/legacy-docs/`](01-archaeology/legacy-sifap/legacy-docs/) and records dependencies that affect the slice; SA prepares boundary questions. |
| **3 - Implementation** | Read the three assigned calculation members and record their actual source evidence; target implementation begins only after H2. |
| **4 - Quality** | DBA opens [`01-archaeology/legacy-sifap/adabas-ddms/`](01-archaeology/legacy-sifap/adabas-ddms/), compares definitions with the measured source population, and records extraction readiness; QA defines independent baseline checks using the [data migration guide](docs/DATA-MIGRATION.md). |
| **5 - Operations** | DevOps plans the CI/IaC work that the team will create in this repository; TW opens the template at [`01-archaeology/glossary.md`](01-archaeology/glossary.md). |

---

## 6. The 20-minute rule

> [!IMPORTANT]
> **If you, or your pair, stay stuck on the same problem for 20 minutes, stop and ask for help.**

The rule applies to everyone. Asking for help is not weakness. Staying silent and pushing alone puts the team schedule at risk.

### Escalation ladder

| Stuck for | Talk to |
|---|---|
| 5 min | Try Copilot Chat with different framing and consult the relevant guide |
| 10 min | Talk to the pair immediately before or after yours (see §3) |
| 20 min | Involve Pair 3 and the workshop support contact; record the blocker if no evidence-based route is available |

### How to escalate (three-line format)

```text
1. Goal: What I am trying to achieve
2. Tried: What I already tried (and what happened)
3. Blocker: What is stopping me right now
```

Bad: "This is not working."

Good: "Goal: establish a field's validation behavior. Tried: read its caller and
the corresponding DDM declaration. Blocker: the two sources disagree and I need
an accountable review before writing a requirement."

---

## 7. Definition of done by handoff

### Handoff H1: legacy to spec (end of Stage 1, ~14:00)

**Owner:** Pair 1 (Vision)
**Receivers:** Pair 2 (Architecture), Pair 5 (Operations)

**Data owner:** DBA, with QA validating the baseline and PO confirming population coverage.

| Artifact | Path | Done means |
|---|---|---|
| Rule catalog | `01-archaeology/business-rules-catalog.md` | Candidate slice rules cite actual supported Natural/JCL/DDM/FDT evidence and human review |
| Discovery report | `01-archaeology/discovery-report.md` | Thin slice, evidence, and open questions for the chosen feature |
| Supporting evidence | `01-archaeology/` | Actual reading, data map/dictionary, dependencies and mystery records distinguish discovered, reviewed, deferred and unknown items |
| Data discovery and readiness | [Data migration records](docs/data-migration/) | Measured source population, version, DDM/FDT references, anomalies, and supported extraction route; no live-data claims based only on a seed recipe |

### Handoff H2: spec to code (end of Stage 2, ~15:00)

**Owner:** Pair 2 (Architecture)
**Receivers:** Pair 3 (Implementation), Pair 4 (Quality)

| Artifact | Path | Done means |
|---|---|---|
| Formal specification | `.specs/<NNN>-<feature>/spec.md` | Thin feature with REQ-IDs, EARS, and `source_legacy:` in every requirement |
| Formal plan | `.specs/<NNN>-<feature>/plan.md` | Decisions, risks, and approach are sufficient to start implementation |
| Formal tasks | `.specs/<NNN>-<feature>/tasks.md` | Implementation and test order are defined for the feature |
| Scope decision | `02-modern-spec/scope-decisions.md` | The PO confirmed what is in scope and what stays deferred |
| Migration design | Feature `plan.md`, `tasks.md`, and [data migration records](docs/data-migration/) | DBA and architects approve mappings, snapshot consistency, load order, reject handling, rerun/recovery, and QA reconciliation; consultation covers all authorized beneficiaries |

### Handoff H3: code to ops (end of Stage 3, ~16:10)

**Owner:** Pair 3 (Implementation)
**Receivers:** Pair 5 (Operations)

**Data co-owner:** DBA; QA independently verifies migration evidence.

| Artifact | Path | Done means |
|---|---|---|
| Working backend | `backend/` | `mvn test` is green; OpenAPI is documented |
| Working frontend | `frontend/` | `npm test` is green; core flows are usable |
| Schema migrations | `backend/src/main/resources/db/migration/` | Versioned Flyway scripts apply once and leave an auditable schema history (DBA owns this); schema history is not a record-migration log |
| Migrated population | PostgreSQL + [data migration records](docs/data-migration/) | Snapshot records accounted for as loaded or explicitly rejected; source keys, fields, relationships and agreed aggregates reconciled; no unexplained losses |
| Beneficiary consultation | `backend/`, `frontend/`, and acceptance evidence | Authorized listing, search and detail queries cover the complete agreed beneficiary population, not just the first page or a sample |
| Rerun and recovery | Feature tests and restricted execution evidence | Same snapshot can be resumed/reprocessed without duplicates; target recovery is tested without altering the source |
| Coverage report | CI artifact | Backend >= 70%, frontend >= 60% line coverage (Pair 4 verifies) |

Unresolved data differences or unavailable extraction block migration acceptance.
Record the owner and next action; do not label a schema-only build as a completed
migration or quietly shrink the beneficiary population to meet the schedule.

---

## 8. Communication patterns

| Pattern | When | Example |
|---|---|---|
| **Stand-up** | At every stage transition (4x) | Two-minute round, one sentence per pair: "We finished X, we are doing Y, we are blocked by Z" |
| **Role check-in** | Every 30 minutes inside a stage | "Have I covered both responsibilities, and does another participant need my evidence?" |
| **Pair-to-pair sync** | During handoffs | Five-minute conversation, no slides |
| **PR comments** | Async between pairs | Mention the receiving pair explicitly (`@par-3`) |
| **Focus interval** | Before the final five-minute H3 conversation | Minimize interruptions without skipping review or the handoff |

---

## 9. Anti-patterns: do not do this

| Anti-pattern | Do this instead |
|---|---|
| One responsibility in a role pair disappears | Revisit both roles; ask another participant for independent review |
| Skip a handoff | Hold the five-minute pair-to-pair conversation at every transition |
| Pair 4 (Quality) waits until Stage 3 to start | DBA confirms source readiness before Stage 1; QA profiles data in Stage 1 and writes BDD scenarios as soon as REQ-IDs exist |
| Pair 5 (Operations) stays idle until Stage 4 | Pair 5 leads glossary work in Stage 1, ADR clarity in Stage 2, and CI scaffold in Stage 3 |
| Pair 1 (Vision) disappears after Stage 1 | PO validates scope at H2 and accepts migrated-data consultation in Stage 4 |
| Pair 3 merges without review | Every PR gets at least one cross-pair review |

---

## 10. Quick reference

| Question | Where to find it |
|---|---|
| Which pair am I? | §1 (table of the five pairs) |
| What does my pair do in stage N? | §4 (pair x stage matrix) |
| Stuck? | 20-minute rule (§6) |
| Do I need a handoff? | Definition-of-done criteria (§7) |
| Which Copilot mode? | `09-cheat-sheets/copilot-3-modes.md` |
| Which model? | `09-cheat-sheets/model-routing.md` |
| Which Spec-Kit command? | `09-cheat-sheets/spec-kit-workflow.md` |

---

### Continue reading

| Previous | Next |
|---|---|
| [First 15 minutes](00-START-HERE.md)<br/><sub>Opening walkthrough with five numbered steps for anyone to get started.</sub> | [Setup](00-SETUP.md)<br/><sub>Laptop setup: Git, VS Code, Copilot, Spec-Kit, branch protection.</sub> |

<sub>[Back to the kit index](README.md)</sub>
