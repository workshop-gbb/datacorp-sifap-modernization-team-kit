# Stage 1 - Digital Archaeology (90 min)

> **Path:** [Team Kit](../README.md) > [Stage 1](README.md) > **Guide**

**Read the assigned sources together, generate evidence-backed documentation, and hand off behavior and data discoveries without supplying or copying answers.**

| Field | Value |
|---|---|
| Audience | All five pairs; DBA leads source data, QA reviews evidence |
| Prerequisites | Local read-only corpus and [source readiness](../00-SETUP.md#source-data-readiness-dba-leads-before-stage-1) |
| Time | 90 min: 11:00-12:00 and 13:30-14:00 |
| Outcome | Team-generated discovery artifacts, measured data baseline, and an evidence-backed H1 review |

> [!IMPORTANT]
> Read the assigned Natural sources before Stage 2. Formal EARS requirements
> require `source_legacy:` or a justified `[GREENFIELD]`. Templates, generated
> summaries, and unconfirmed hypotheses do not satisfy the reading gate.

## Objective

Discover a thin feature and the source-data evidence required to modernize it.
The team investigates actual code, DDMs, FDT, and authorized data; the agents
guide, record, and cross-check rather than reveal a completed SIFAP analysis.
Do not approve a target schema or resolve mysteries by assumption.

## Schedule and generation flow

| Time | Team activity | Prompt / output |
|---|---|---|
| 11:00-11:10 | Inventory files, assign readers, confirm source readiness | `/archaeology-kickoff`; DBA uses `/migration phase=readiness` |
| 11:10-11:40 | Shared source reading: behavior, declarations, data access | `/extract-business-rules`, `/map-source-data`, `/map-dependencies` |
| 11:40-12:00 | Record evidence, actual coverage, quality gaps and unanswered questions | Update reading ledger; `/catalog-mysteries` with reader-assigned IDs |
| 13:30-13:45 | Consolidate only the evidence the team established | `/discovery-report`; link source maps and readiness records |
| 13:45-13:55 | PO selects one thin feature and confirms authorized population; DBA/QA review gaps | Record scope and H1 evidence, without pre-approval |
| 13:55-14:00 | Five-minute H1 conversation with Architecture and Operations | Receiver acknowledges evidence or records blockers |

## Who reads what

| Pair | Assigned programs |
|---|---|
| 1 - Vision | `CADBENEF.NSP`, `CADDEPEN.NSP`, `CADPROG.NSP` |
| 2 - Architecture | `BATCHPGT.NSP`, `BATCHREL.NSP`, `BATCHCON.NSP` |
| 3 - Implementation | `CALCBENF.NSN`, `CALCCORR.NSP`, `CALCDSCT.NSP` |
| 4 - Quality | `VALBENEF.NSN`, `VALDOCS.NSP`, `VALELEG.NSN` |
| 5 - Operations | `CONSBENF.NSP`, `RELPGT.NSP`, `RELAUDIT.NSP` |

DBA also leads the four-file data inventory and relevant DDM/FDT reading.
Supporting members are examined when needed to establish the selected behavior
or a declaration/call contract. Record unread scope explicitly. Inventorying all
files is not proof of reading all of them.

## Documentation generated during archaeology

Templates stay unfilled under [templates/](templates/). Prompts populate the
team artifacts outside that folder, preserving any existing findings.

| Generated team artifact | Template / starting record | Owner and prompt |
|---|---|---|
| `inventory.md` | [Inventory template](templates/inventory.template.md) | All pairs: `/archaeology-kickoff` |
| `reading-coverage.md` | [Reading ledger](templates/reading-coverage.md) | Readers + QA; initialized at kickoff, updated after actual reading |
| `business-rules-catalog.md` | [Rule template](templates/business-rules-catalog.template.md) | RE + readers: `/extract-business-rules` |
| `dependency-map.md` | [Team dependency record](dependency-map.md) | Architecture + readers: `/map-dependencies` |
| `data-map.md` | [Source data-map template](templates/data-map.md) | DBA + `@archaeologist`: `/map-source-data` |
| `program-data-dictionary.md` | [Declaration template](templates/program-data-dictionary.md) | DBA + readers: `/map-source-data` |
| `glossary.md` | [Team glossary record](glossary.md) | Tech Writer records terms established during reading |
| `mysteries-found.md` | [Mystery template](templates/mysteries-found.template.md) | Readers: `/catalog-mysteries` |
| `discovery-report.md` | [Report template](templates/discovery-report.template.md), [H1 review](templates/LEGACY-EXPLORATION-CHECKLIST.md) | Pair 1 consolidates; DBA/QA review data; `/discovery-report` |

Generated paths in this table are relative to `01-archaeology/`.
The DBA separately fills `docs/data-migration/source-readiness.md` from the
[readiness template](../docs/data-migration/source-readiness.template.md).
An unfilled shipped record is not a completed deliverable.

## Data discovery versus migration design

- **Stage 1:** record source definitions, keys, actual declarations, relationships, current measured population, and uncertainties.
- **Stage 2:** DBA and architects decide PostgreSQL mappings, snapshot/extraction, load order, reject handling, recovery, and QA acceptance in the formal plan.
- **Stage 3:** implement and execute the approved source-to-target load, reconcile it, and expose real queries.
- **Stage 4:** recheck data and recovery after changes; PO accepts actual results or retains blockers.

Follow the [data lifecycle](../docs/DATA-MIGRATION.md). Source reading can
continue offline, but an empty/unavailable Adabas source or unverified extraction
keeps the data-readiness gate blocked. Seed files and archived FDT counts are not
current database measurements. Keep restricted records outside Git.

## Mysteries: discovery, not answers

Use the [mystery checklist](mysteries-checklist.md) for the 20 canonical IDs,
four per pair. The checklist gives areas and reusable reading methods, not
findings. Readers assign IDs; extra discoveries use `BONUS` and do not change
the denominator.

Record the question, evidence from all relevant sources, impact, unconfirmed
hypothesis, owner, and actual status. `/catalog-mysteries` must not answer,
silently resolve, or promote the question. Human validation and evidence are
required before it can support a requirement; scores do not prove H1 readiness.

## H1 handoff

Pair 1 and the DBA hand Architecture and Operations:

1. The selected feature and explicit deferrals, without silently reducing the authorized beneficiary population.
2. Source-backed candidate rules and the actual reading ledger.
3. Data map, declaration dictionary, source readiness, quality gaps, and extraction evidence.
4. Open questions with unchanged hypotheses/status, plus the accountable reviewers.
5. A discovery report with actual acknowledgment or explicit blockers, never copied signatures.

## Completion criteria

- [ ] Each pair recorded its assigned reading and relevant supporting sources.
- [ ] Rules, declarations, and data observations cite actual evidence.
- [ ] Generated records contain the team's findings; templates contain no answers.
- [ ] Mysteries remain unanswered until evidence-backed human validation.
- [ ] DBA/QA verified populated-source and extraction readiness; missing evidence remains blocking.
- [ ] The H1 conversation records scope, receivers, and real review outcomes.

## References

- [Exploration checklist](LEGACY-EXPLORATION-CHECKLIST.md)
- [Source data mapping prompt](../.github/prompts/stage-archaeologist-map-source-data.prompt.md)
- [Stage 2 guide](../02-modern-spec/GUIDE.md)
- [How to read Natural](legacy-sifap/HOW-TO-READ-NATURAL.md)
