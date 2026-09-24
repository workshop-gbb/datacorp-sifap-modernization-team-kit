# Stage 1: Digital archaeology (90 min)

> **Path:** [Team Kit](../README.md) › [Stage 1](README.md) › **GUIDE**

**A 90-minute schedule for reading the assigned Natural programs, recording traceable evidence, and defining the prototype scope.**

| Field | Value |
|---|---|
| **Target audience** | All five pairs |
| **Prerequisites** | Read [`README.md`](README.md) and access the `legacy-sifap/` directory |
| **Estimated time** | 90 min (11:00–12:00 + 13:30–14:00) |
| **Stage** | Stage 1: Archaeology |
| **Expected outcome** | Candidate rule catalog, discovery report, and completed H1 handoff |

> [!IMPORTANT]
> **Required gate.** Before writing EARS requirements in Stage 2, each pair must read its assigned Natural programs and have evidence for every selected behavior. Each subsequent formal requirement needs a valid `source_legacy:` or a justified `[GREENFIELD]` marker. The gate is not a quantity target.

---

## Objective

Read the assigned Natural programs, record traceable evidence, and choose a small scope that can become a feature. The objective is not to explain the entire SIFAP Payment Inspection and Administration System, produce encyclopedic documentation, or solve open questions.

---

## Timed schedule

| Time | Activity | Minimum outcome |
|---|---|---|
| 11:00–11:10 | Open the three programs assigned to the pair and agree on who reads each one. | Program coverage and the name of each reader. |
| 11:10–11:40 | Guided reading: inputs, outputs, calls, and domain decisions. | Notes with paths and line ranges. |
| 11:40–12:00 | Record candidate rules and questions without inferring absent behavior. | Evidence in the catalog and explicit open items. |
| 13:30–13:45 | Consolidate only the evidence that supports the prototype scope. | Updated catalog and discovery report. |
| 13:45–13:55 | The PO prioritizes **one thin feature**; the team discards or defers the rest. | Scope decision for Stage 2. |
| 13:55–14:00 | Hold the H1 handoff with Pair 2. | Sources, scope, and questions transferred live. |

---

## Who reads what

Each pair reads the three programs below. The reading can focus on domain decisions. Do not try to translate every Natural command at this stage.

| Pair | Programs |
|---|---|
| 1 · Vision | `CADBENEF.NSP`, `CADDEPEN.NSP`, `CADPROG.NSP` |
| 2 · Architecture | `BATCHPGT.NSP`, `BATCHREL.NSP`, `BATCHCON.NSP` |
| 3 · Implementation | `CALCBENF.NSN`, `CALCCORR.NSP`, `CALCDSCT.NSP` |
| 4 · Quality | `VALBENEF.NSN`, `VALDOCS.NSP`, `VALELEG.NSN` |
| 5 · Operations | `CONSBENF.NSP`, `RELPGT.NSP`, `RELAUDIT.NSP` |

Pair 4 also reviews the DDMs required by the selected feature. Mapping every field or proposing the complete schema is not required at this stage.

---

## What to record

Use the [templates](templates/) for support. For each in-scope candidate rule, record at least:

- a short description of the observed behavior;
- the `.NSN` or `.ddm` path and, when possible, the line range;
- the question that still prevents a conclusion, without turning it into a requirement;
- the rule's impact on the prioritized feature.

The `business-rules-catalog.md` file is the input to the formal specification. Use the [catalog template](templates/business-rules-catalog.template.md) if the file does not exist yet. You can enrich the glossary, dependency map, and open-question register when they help define the scope, but numeric targets do not block the handoff.

> [!IMPORTANT]
> **Exception: open questions have a fixed denominator.** SIFAP contains **20 canonical open questions**, **four per pair**. This is the only numeric target in Stage 1 because, without it, each pair reported a different quantity after reading the same material. Find your pair's IDs in [`mysteries-checklist.md`](mysteries-checklist.md) and record them in [`mysteries-found.md`](mysteries-found.md). Findings outside the list are bonuses and do not change the denominator.

---

## H1 handoff

In five minutes, Pair 1 hands the following to Pair 2:

1. the selected thin feature and what remains out of scope;
2. the rules that can become requirements, with legacy paths;
3. the open questions that **cannot** become EARS requirements;
4. DDM and dependency references only when they affect the feature.

Pair 2 confirms that it received enough evidence to start `.specs/<NNN>-<feature>/spec.md`. If it did not, the team reduces the scope instead of inventing a source.

---

## Definition of Done

- [ ] Each pair has read its three assigned programs.
- [ ] The selected behavior has evidence in an `.NSN` or `.ddm` file, or is explicitly separated as a greenfield proposal.
- [ ] The catalog identifies the source of each candidate rule.
- [ ] The discovery report records the scope and relevant questions.
- [ ] The H1 handoff took place before 14:00.

---

## References

- [Legacy exploration checklist](LEGACY-EXPLORATION-CHECKLIST.md): gate verification and criteria by pair.
- [Stage 2 guide](../02-modern-spec/GUIDE.md): the next step after the H1 handoff.
- [How to read Natural](legacy-sifap/HOW-TO-READ-NATURAL.md): syntax tutorial for non-developers.

---

### Continue reading

| Previous | Next |
|---|---|
| [Stage 1 README](README.md)<br/><sub>Stage overview.</sub> | [Legacy exploration checklist](LEGACY-EXPLORATION-CHECKLIST.md)<br/><sub>Required gate before Stage 2.</sub> |

<sub>[Back to the Team Kit index](../README.md)</sub>
