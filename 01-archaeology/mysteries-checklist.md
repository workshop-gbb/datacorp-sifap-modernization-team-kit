# Open questions checklist: evidence and difficulty

> **Track:** [Team Kit](../README.md) › [Stage 1](README.md) › **Open Questions Checklist**

**Traceability of uncertainties before Stage 2.** Ensures every open question is recorded with evidence, a hypothesis marked as unconfirmed, and an identified owner.

| Field | Value |
|---|---|
| **Target audience** | All pairs—complete during Stage 1 |
| **Prerequisites** | Read the assigned programs |
| **Stage** | Stage 1 — Archaeology |
| **Expected outcome** | List of questions without conclusions, with traceability and an owner |

> [!IMPORTANT]
> **Traceability gate.** A question remains open until it receives explicit evidence-based human validation. It must not become an answer, rule, or requirement without that validation.

---

## The denominator is 20

The workshop assigns **20 canonical investigation IDs**, four to each role
pair. They coordinate the exercise, not a claim that a real system contains
exactly 20 defects or that every uncertainty has a known correct answer.
Participants discover and describe the questions from actual evidence.

| Rule | Value |
|---|---|
| Investigation slots for one five-person team | **20** (`SIFAP-M-01` … `SIFAP-M-20`) |
| Target per role pair | **4** distinct evidence-backed questions |
| Full discovery target | 20 of 20; four from each pair |
| Minimum practice target | At least 16 of 20, with at least two from every pair |
| H1 acceptance | Evidence and scope gates, not a mystery score or number of solved questions |

> [!NOTE]
> **Why use a fixed denominator.** It makes effort and coverage comparable.
> Assign an unused ID in your pair's range after finding a distinct question;
> the ID does not encode an answer or a preselected line. Record missing
> discoveries honestly. Do not split one question into several rows to meet a
> target. Additional distinct findings use `BONUS` and do not change the denominator.

### Difficulty ladder

Aim for two source-local questions, one cross-source question, and one
end-to-end question per pair. These are task-design levels, not measured
completion times or a guarantee of difficulty for every participant.

| Level | Work required | Evidence for a credible question |
|---|---|---|
| Source-local (two) | Read a declaration, decision, or error path in context | Source interval, observed behavior, and what its meaning or consequence does not establish |
| Cross-source (one) | Compare code with another member, DDM/FDT, or dated document | Both independent source intervals, their dates/scopes, and the precise unresolved difference |
| End-to-end (one) | Follow a call/data/lifecycle boundary and consider failure or data preservation | The chain actually followed, missing evidence or runtime dependency, and its potential impact |

A claim that two sources disagree needs both sources. A `.docx` and its Markdown
conversion are one historical source, not independent corroboration. A generated
summary is also not a new source. Do not assume a fixed number of two-sided
findings or label unfamiliar syntax alone as a business defect.

### Where to look—by pair

Labels indicate the mystery's **area**, never the finding.

| Pair | Domain | IDs | Programs |
|---|---|---|---|
| 1 | Registration | `M-01` … `M-04` | `CADBENEF`, `CADDEPEN`, `CADPROG` |
| 2 | Batch | `M-05` … `M-08` | `BATCHPGT`, `BATCHREL`, `BATCHCON` |
| 3 | Calculation | `M-09` … `M-12` | `CALCBENF`, `CALCCORR`, `CALCDSCT` |
| 4 | Validation | `M-13` … `M-16` | `VALBENEF`, `VALDOCS`, `VALELEG` |
| 5 | Queries and reports | `M-17` … `M-20` | `CONSBENF`, `RELPGT`, `RELAUDIT` |

Inspect all assigned programs and the supporting artifacts needed by the
selected path. No file is declared "free of mysteries" in advance.

> [!TIP]
> Follow the [20-minute escalation rule](../00-TEAM-FLOW.md#6-the-20-minute-rule).
> Ask for a reading method, source location, or missing-access clarification,
> not a solution. Record assistance and remaining uncertainty; never fabricate
> a discovery to make the timebox appear successful.

---

## For every open question

- [ ] The question was recorded without an answer or conclusion.
- [ ] The evidence contains `path:line`.
- [ ] The impact was recorded.
- [ ] The hypothesis is explicitly marked as **unconfirmed**.
- [ ] A responsible person or area was identified.
- [ ] The status was recorded.

---

## Record structure

| ID | Open question | Evidence (`path:line`) | Impact | Hypothesis (unconfirmed) | Responsible person/area | Status |
|---|---|---|---|---|---|---|
| <!-- reader-assigned ID --> | <!-- question, not conclusion --> | <!-- actual source interval(s) --> | <!-- fill in --> | <!-- unconfirmed or not supplied --> | <!-- fill in --> | <!-- actual status --> |

---

## Pair scorecard

Enter your pair's IDs (for example, Pair 2 enters `M-05` through `M-08`).

| Canonical ID | Evidence recorded | Independently reviewed | Difficulty / gaps |
|---|---|---|---|
| `SIFAP-M-__` | [ ] | [ ] | <!-- fill in --> |
| `SIFAP-M-__` | [ ] | [ ] | <!-- fill in --> |
| `SIFAP-M-__` | [ ] | [ ] | <!-- fill in --> |
| `SIFAP-M-__` | [ ] | [ ] | <!-- fill in --> |

**Additional findings (bonus):** <!-- list here; they do not change the denominator -->

---

## Methods for finding mysteries

None of these tips reveals a finding—they are all reusable legacy-code reading techniques.

1. **Compare comments with behavior.** In code with approximately 30 years of history, a name and date provide provenance, not proof that a comment still describes executable behavior.
2. **Read the program header.** Lines such as `* CHANGED: yyyy-mm-dd - NAME - reason` tell the system's story chronologically.
3. **Compare code with documentation.** When `legacy-docs/` and the code disagree, you have found something.
4. **Compare code with the DDM.** Type, size, and value domain must match between the program and `adabas-ddms/`—and they do not always match.
5. **Look for numeric literals.** Every unexplained number in a calculation raises questions: where did it come from, who decided it, and what breaks if it changes?
6. **Ask "who writes this field?"** Choose a DDM field and find every program that writes to it. Sometimes the answer is: none.
7. **Read commented-out code.** Disabled blocks reveal what the system once did—and why it stopped.
8. **Be suspicious of `ESCAPE`, `IF` without `ELSE`, and unconditional assignment.** Early exits and rules that always apply hide decisions nobody recorded.
9. **Cross-reference the pair's three programs.** Several mysteries appear only when comparing two files.

## Realistic outcomes and review

- An uncertainty can remain unresolved because an owner, runtime, physical
  definition, or historical decision is unavailable. Record that limitation.
- Review observable behavior separately from historical intent. A PO decision
  defines target policy; it does not prove what the legacy system actually did.
- A missing source is a legitimate blocker, not permission to invent its contents.
- Defer out-of-scope questions with a reason and owner without marking them solved.
- Validate only the selected behavior before promoting it into a requirement.
  The team can leave unrelated mysteries open while handing off a supported slice.
- For a data/failure path that needs execution, static reading supports a
  hypothesis, not a claim that a live transaction or recovery test passed.

For a shorter session, keep the same IDs and record incomplete coverage.
For experienced participants, deepen source-to-target or failure-path evidence
instead of adding guessed rules. A timed pilot is still needed to establish
how challenging this exercise is for a particular audience.

---

### Continue reading

| Previous | Next |
|---|---|
| [Stage 1 GUIDE](GUIDE.md)<br/><sub>Step-by-step schedule.</sub> | [Open Questions Record](mysteries-found.md)<br/><sub>Detailed record with evidence and owner.</sub> |

<sub>[Back to the kit index](README.md)</sub>
