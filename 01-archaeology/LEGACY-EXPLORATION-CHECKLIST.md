# Legacy exploration checklist

> **Path:** [Team Kit](../README.md) › [Stage 1](README.md) › **Exploration checklist**

**Required gate before Stage 2.** This checklist ensures that each pair has read its assigned programs and that candidate rules are traceable to the legacy code.

| Field | Value |
|---|---|
| **Target audience** | All pairs, complete during Stage 1 |
| **Prerequisites** | Access to `legacy-sifap/natural-programs/` and `adabas-ddms/` |
| **Estimated time** | Completed throughout the 90-minute stage |
| **Stage** | Stage 1: Archaeology |
| **Expected outcome** | Complete reading matrix by pair and verified completion criteria |

> [!IMPORTANT]
> **Required gate before Stage 2.** No EARS requirement is accepted without a reference to a Natural program or DDM file. Greenfield requirements (with no legacy equivalent) must be marked `[GREENFIELD]` and justified in writing in the specification.

> [!WARNING]
> In the previous workshop edition, several teams skipped legacy exploration and wrote specifications based only on the modernization brief. The resulting specifications did not preserve the actual business rules from SIFAP's 29-year history as the Payment Inspection and Administration System. This gate is required.

---

## 1. The traceability rule

Every `REQ-ID` in `.specs/<NNN>-<feature>/spec.md` needs a `source_legacy:` line that points to one of these options:

- a Natural member, such as an `.NSP` or `.NSN` file, in `01-archaeology/legacy-sifap/natural-programs/` (preferably with a line range);
- a specific `.ddm` file in `01-archaeology/legacy-sifap/adabas-ddms/`;
- `[GREENFIELD]` with a one-line justification.

CI rejects PRs to `develop` when any `REQ-ID` lacks a `source_legacy:` line. Facilitators perform spot checks during the H2 handoff at 15:00.

---

## 2. The 15 Natural programs: who reads what

Each pair receives three programs. Every program must have a reader.

| Pair | Programs to read | Open questions | Why |
|---|---|---|---|
| **1 · Vision** (PO + RE) | `CADBENEF.NSP`, `CADDEPEN.NSP`, `CADPROG.NSP` | `SIFAP-M-01` … `M-04` | Registration logic, the central entities that become EARS subjects. |
| **2 · Architecture** (EA + SA) | `BATCHPGT.NSP`, `BATCHREL.NSP`, `BATCHCON.NSP` | `SIFAP-M-05` … `M-08` | Batch flows reveal module boundaries (bounded contexts). |
| **3 · Implementation** (TL + Dev) | `CALCBENF.NSN`, `CALCCORR.NSP`, `CALCDSCT.NSP`\* | `SIFAP-M-09` … `M-12` | The calculations are where the modern code will live, so the team must reproduce them. |
| **4 · Quality** (DBA + QA) | `VALBENEF.NSN`, `VALDOCS.NSP`, `VALELEG.NSN` | `SIFAP-M-13` … `M-16` | Validations become tests, and the DBA also maps DDM fields. |
| **5 · Operations** (DevOps + TW) | `CONSBENF.NSP`, `RELPGT.NSP`, `RELAUDIT.NSP` | `SIFAP-M-17` … `M-20` | Read paths feed the glossary and runbook. |

\* `CALCDSCT.NSP` is **supporting reading** for Pair 3: it contains no canonical open question. It is still worth asking why it exists and who calls it.

> [!IMPORTANT]
> **There are 20 canonical open questions, four per pair.** This is the only numeric target in Stage 1. The IDs and areas are in [`mysteries-checklist.md`](mysteries-checklist.md); record them in [`mysteries-found.md`](mysteries-found.md). Findings outside the list count as bonuses and **do not** change the denominator.

### Checklist for each program

For each program assigned to your pair, record enough reading notes to confirm that you examined it:

- [ ] **Identify the program.** Record its name, author, and year of last modification.
- [ ] **Map the inputs.** Record which DDMs it reads.
- [ ] **Map the outputs.** Record which DDMs it writes.
- [ ] **Record the calls.** Record other programs called through `CALLNAT`.
- [ ] **Catalog candidate rules.** When the program contains a rule relevant to the scope, record it in `business-rules-catalog.md` with `Programa de origem` and a line range.

> [!WARNING]
> A row without `Programa de origem` does not support an EARS requirement.

---

## 3. The four DDMs: field mapping

Pair 4 (DBA + QA) leads. All other pairs contribute reviews.

| DDM | Owner | Target artifact in PostgreSQL |
|---|---|---|
| `BENEFIC.ddm` | Pair 4 | <!-- define from evidence --> |
| `PAYMENT.ddm` | Pair 4 | <!-- define from evidence --> |
| `SOCPROG.ddm` | Pair 4 | <!-- define from evidence --> |
| `AUDIT.ddm` | Pair 4 | <!-- define from evidence --> |

Review the DDMs required by the selected feature. The complete PostgreSQL mapping belongs to planning and implementation; it is not a prerequisite for starting the specification.

---

## 4. Open-question register

Use [`mysteries-checklist.md`](mysteries-checklist.md) to record open questions without anticipating answers. The register is a catalog of uncertainties, not an answer key or a source of rules.

Record only questions that affect the scope in `mysteries-found.md`. Each entry must contain:

| Field | Description |
|---|---|
| Open question | The question text, without a conclusion |
| Evidence | `path:line` |
| Impact | Effect on the scope |
| Hypothesis | Explicitly marked as unconfirmed |
| Owner | Person or area that can validate it |
| Status | `open` / `awaiting human validation` / `closed after human validation` |

A question can be closed or used as the basis for a rule only after explicit human validation supported by the recorded evidence.

---

## 5. Verification before starting Stage 2

At approximately 13:50, a facilitator checks the pair's work against this matrix. A red row blocks progression to Stage 2.

| Check | Gate criterion |
|---|---|
| Assigned reading | Each pair confirmed that it read the three programs it received. |
| Rule catalog | Every in-scope candidate rule has `Programa de origem` completed. |
| Scope | The discovery report identifies a small feature and what was deferred. |
| Open questions | Relevant uncertainties were recorded without becoming requirements. |

---

## 6. Required Stage 2 format

Write EARS requirements only in `.specs/<NNN>-<feature>/spec.md`, using Spec-Kit. Every `REQ-ID` needs an EARS pattern, Given/When/Then criteria, and `source_legacy:`. Do not finalize a requirement until the team confirms the source or greenfield justification.

---

## 7. H1 closure record - 2026-09-10

The requesting user authorized the remaining scope decisions and reported
"foi feito o aceute de tudo" in the Copilot conversation. This is the provenance
of the recorded human acceptance, not a claim that the agent witnessed the
handoff or obtained individual signatures. The [discovery report](discovery-report.md)
is the authoritative scope/acceptance record for this closure.

| Gate | Closure result | Evidence |
|---|---|---|
| Reading | All 29 technical artifacts covered; team review accepted as reported by the requesting user | [Reading ledger](reading-coverage.md) |
| Rule origins | Selected validator behaviors have source references; no unresolved hypothesis promoted to a fact | [Rule catalogue](business-rules-catalog.md) |
| Scope | Isolated CPF/NIS validation selected; caller integration, registration, eligibility, payments, reports, migration and operations deferred | [Approved scope](discovery-report.md#4-approved-scope) |
| Open questions | All 41 have a disposition, accountable role and reopening gate; historical questions are not claimed solved | [Disposition register](mysteries-found.md#h1-dispositions) |
| Verification | Static evidence checked by executable validator/tests; fingerprints retained | [Evidence snapshot](validation/evidence.json) |
| Receiving acceptance | H1 acceptance reported by the requesting user; release is only to Stage 2 specification of the selected feature | [Acceptance record](discovery-report.md#6-verification-and-approval) |

Canonical-ID reconciliation remains owned by Pair 1 and the facilitator before
any canonical score is reported. Runtime characterization remains a later gate;
neither item is falsely certified by this closure. Expanding the accepted feature
reactivates the affected question's reopening gate.

---

### Continue reading

| Previous | Next |
|---|---|
| [Stage 1 guide](GUIDE.md)<br/><sub>Timed schedule.</sub> | [Templates](templates/)<br/><sub>Fillable models for the stage artifacts.</sub> |

<sub>[Back to the Team Kit index](../README.md)</sub>
