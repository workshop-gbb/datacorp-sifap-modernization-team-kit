# Stage 1 — Archaeology

> **Track:** [Team Kit](../README.md) › **Stage 1 — Archaeology**

**Stage 1 overview.** Read this page before opening the GUIDE; it presents the objective, expected artifacts, and participants.

| Field | Value |
|---|---|
| **Target audience** | All 5 team pairs |
| **Prerequisites** | Local legacy corpus; DBA-led source-data readiness from [setup](../00-SETUP.md#source-data-readiness-dba-leads-before-stage-1) |
| **Estimated time** | 90 min (11:00–12:00 + 13:30–14:00) |
| **Stage** | Stage 1 — Archaeology |
| **Expected outcome** | Rules catalog, dependency map, glossary, discovery report, and measured data baseline |

![Stage 1](https://img.shields.io/badge/Stage-1%20%C2%B7%20Archaeology-171717?style=flat-square) ![Mandatory gate](https://img.shields.io/badge/Gate-Hard%20Gate-404040?style=flat-square) ![All pairs in parallel](https://img.shields.io/badge/Pairs-All%20in%20parallel-737373?style=flat-square)

> [!IMPORTANT]
> **Read first:** [`LEGACY-EXPLORATION-CHECKLIST.md`](LEGACY-EXPLORATION-CHECKLIST.md) — mandatory gate before starting Stage 2. No EARS requirement is accepted without traceability to legacy code.

> [!TIP]
> **Use both source and data evidence.** Natural sources, DDMs, the FDT and historical documents are in [`legacy-sifap/`](legacy-sifap/). Code reading can proceed offline; the data-readiness gate additionally needs an authorized populated Adabas source and a supported extraction route. Offline files do not prove current record counts.

---

## What Stage 1 is

**Software archaeology** is the practice of extracting knowledge from legacy systems by systematically reading source code without modifying it. In this workshop, archaeology has a precise objective: gather enough evidence to write traceable requirements in Stage 2.

The SIFAP scenario spans approximately 30 years; see the
[chronology and evidence policy](../README.md#scenario-chronology-and-evidence).
Code and dated documents can disagree. Investigate both before specifying
behavior. The dates and authors the kit stands behind are transcribed from the
source headers in [`legacy-sifap/CHRONOLOGY.md`](legacy-sifap/CHRONOLOGY.md),
and the divergences period documents carry on purpose are listed in
[declared drift](legacy-sifap/DECLARED-DRIFT.md). CI checks source-reference
structure and file existence; human review must establish whether the cited
evidence actually supports the requirement.

---

## Where this fits in the workshop flow

![Day timeline: pre-event, 4 stages, and integrated validation, with the three H1, H2, and H3 handoffs](../assets/timeline-stages.svg)

---

## Who works here

All 5 pairs work in parallel, each responsible for 3 Natural programs. Pair 1 (Vision) leads the synthesis at the end of the stage. See [`GUIDE.md`](GUIDE.md) for the full assignment.

DBA leads data discovery across all four Adabas files; QA verifies baseline
evidence independently. Vision agrees beneficiary population and consultation
needs, and Architecture receives data-quality and extraction constraints at H1.

---

## Stage 1 artifacts

| File | Purpose |
|---|---|
| [`LEGACY-EXPLORATION-CHECKLIST.md`](LEGACY-EXPLORATION-CHECKLIST.md) | **Mandatory gate.** Program ownership by pair and completion criteria before Stage 2. |
| [`GUIDE.md`](GUIDE.md) | Step-by-step guide with a timed schedule. |
| [`glossary.md`](glossary.md) | Glossary of SIFAP domain terms and abbreviations. |
| [`business-rules-catalog.md`](business-rules-catalog.md) | Catalog of extracted business rules with mandatory `Source Program`. |
| [`dependency-map.md`](dependency-map.md) | Dependency map between programs and DDMs. |
| [`discovery-report.md`](discovery-report.md) | Discovery report consolidating the stage evidence. |
| [`mysteries-checklist.md`](mysteries-checklist.md) | Traceability checklist for open questions. |
| [`mysteries-found.md`](mysteries-found.md) | Detailed record of open questions with evidence and owner. |
| [Data-map template](templates/data-map.md) | `/map-source-data` generates the team's `data-map.md` during source reading. |
| [Declaration dictionary template](templates/program-data-dictionary.md) | `/map-source-data` generates `program-data-dictionary.md` from examined members. |
| [Reading coverage template](templates/reading-coverage.md) | Kickoff initializes the ledger; readers and QA record actual intervals, not copied completion. |
| [H1 review template](templates/LEGACY-EXPLORATION-CHECKLIST.md) | Unfilled handoff evidence and approval record; the stage checklist remains authoritative. |
| [Data migration records](../docs/data-migration/) | Blank records for source readiness, measured population, mapping, and reconciliation. |

The legacy code is in [`legacy-sifap/`](legacy-sifap/) (shared by the kit).

These documents are generated **during archaeology** through guided prompts and
human review. Templates remain unfilled; only the generated team artifacts
receive findings. The kit contains no worked source map, declaration dictionary,
completed reading ledger, or pre-approved H1 report.

These files are read-only exercise inputs. Do not modify them or use them to provision a lab; record findings in the stage artifacts.

---

### Continue reading

| Previous | Next |
|---|---|
| [Team Kit](../README.md)<br/><sub>Main repository hub.</sub> | [Stage 1 GUIDE](GUIDE.md)<br/><sub>90-minute timed schedule for reading the legacy system and cataloging rules.</sub> |

<sub>[Back to the kit index](../README.md)</sub>
