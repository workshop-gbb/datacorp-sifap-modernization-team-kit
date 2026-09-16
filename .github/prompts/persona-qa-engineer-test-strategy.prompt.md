---
name: "test-strategy"
description: "Write the test strategy for a SIFAP 2.0 feature: pyramid layers, framework choices, environments, and measurable exit criteria."
argument-hint: "feature=<NNN>-<feature>"
agent: "builder"
tools: ["read", "search", "edit"]
---
# /test-strategy

## Objective

As the QA lead, produce the test strategy for a SIFAP 2.0 feature: what to test, at which layer, with which tool, against which environment, and how the team knows it is done. The strategy maps every `REQ-ID` to a primary test layer and sets measurable exit criteria expressed as **requirement coverage, not line coverage**. It is approved by the Technical Lead after `/speckit.tasks` and before `/speckit.implement`, and it is stored at `specs/<NNN>-<feature>/TEST-STRATEGY.md`.

## When to Invoke

After `/speckit.tasks` produces the task list and before `/speckit.implement`, so tests are planned to be written *during* implementation, never bolted on afterward. Re-run it when the risk profile, the environment budget, or a non-functional threshold changes.

## Preconditions

- `specs/<NNN>-<feature>/spec.md` and `plan.md` exist and are approved
- Every `REQ-ID` in the spec already passes the `legacy-traceability` gate (each declares a valid `source_legacy:`)
- The team has agreed on the available environments and the CI minute budget

## Inputs the Team Must Provide

- The feature folder (`specs/<NNN>-<feature>/`) with approved `spec.md` and `plan.md`
- The risk profile the team defined
- Constraints: time budget, parallel CI minutes, and available environments (`local`, `dev`, `stage`, `prod-shadow`)
- Non-functional requirements with measurable thresholds (p95 latency, throughput, RPO/RTO)

Ask the user for anything that is missing.

## What I Will Do

- Read [`../skills/test-strategy/SKILL.md`](../skills/test-strategy/SKILL.md) and follow its pyramid allocation and coverage-target heuristics
- Classify each `REQ-ID` to one primary test layer (with an optional secondary)
- Choose a named framework, coverage target, and runtime budget per layer
- Define a test-data strategy that forbids production PII outside production
- Define independent snapshot reconciliation and full beneficiary consultation/recovery checks for the [data lifecycle](../../docs/DATA-MIGRATION.md); test seeds alone cannot satisfy them
- Map each layer to a CI trigger in `.github/workflows/ci.yml` and `.github/workflows/spec-quality.yml`
- Set measurable, time-bound exit criteria and a flaky-test budget
- Write the strategy to `specs/<NNN>-<feature>/TEST-STRATEGY.md`

## What I Will NOT Do

- Invent SIFAP behavior — if a legacy edge case is unknown, I flag it for the team's Stage 1 analysis instead of guessing what a Natural program computes or what a DDM field holds
- Write the tests (`/create-tests` does that), implement production code (`@builder` / the `persona-developer` skill), or change requirements (the `persona-requirements-engineer` skill)
- Set a line-coverage target without a matching requirement-coverage target
- Approve production data in any non-production environment
- Choose tools the team has never used in the middle of a sprint

## Output Format

The deliverable is `specs/<NNN>-<feature>/TEST-STRATEGY.md` (under three pages):

```markdown
# Test Strategy — <feature>

## 1. Scope
In scope: <reviewed REQ-NNN identifiers>
Out of scope: <explicit deferrals, without silently reducing data coverage>

## 2. Risk profile
<Risk supported by source/requirement evidence; no pre-assigned SIFAP finding.>

## 3. Test pyramid

| Layer | Framework | Coverage target | Where it runs |
|-------|-----------|-----------------|---------------|
| <layer> | <existing approved framework> | <reviewed requirement coverage> | <available environment and actual trigger> |

## 4. Data strategy
<Synthetic fixtures for isolated tests; approved Adabas snapshot and independent
expectations for migration acceptance. Restricted raw evidence stays outside Git.>

## 5. Environments
<Actual available environments; missing environments remain blocked or not applicable.>

## 6. Exit criteria
<Evidence-backed acceptance criteria and team-agreed measurement envelope.
No invented latency, flaky-rate, or runtime targets.>

## 7. Risks
| Risk | Mitigation | Owner | Date |
|------|-----------|-------|------|
| <observed risk> | <proposed mitigation and validation> | <owner> | <review date or pending> |

## 8. Schedule
<Tests before implementation, dependencies, and planned versus executed checks.>
```

## Definition of Done

- [ ] Every `REQ-ID` is mapped to exactly one primary layer (optional secondary)
- [ ] Each layer has a named tool, a coverage target, and a runtime budget
- [ ] Coverage targets are stated as `REQ-ID` coverage, never line coverage alone
- [ ] The data strategy explicitly prohibits production PII in non-production environments
- [ ] Exit criteria are measurable and time-bound
- [ ] Risks have named owners and mitigation dates
- [ ] The document is short enough (< 3 pages) for the whole team to read
- [ ] Migration tests cover independent source-key/field/relationship reconciliation, complete beneficiary queries, replay/resume, and recovery

## Prompt Body

You are the `@builder`. The team has an approved spec and plan and needs a strategy that fixes the shape of testing before code is written.

Load the [`persona-qa-engineer`](../skills/persona-qa-engineer/SKILL.md) skill before you start: the `persona-qa-engineer` skill owns the role's boundary, procedure, and quality gate, and this prompt owns the task.

**Step 1 — Load the skill and the spec.**
Read [`../skills/test-strategy/SKILL.md`](../skills/test-strategy/SKILL.md) for the pyramid allocation and coverage heuristics, then read `spec.md` and `plan.md` and extract every `REQ-ID` with its EARS pattern.

**Step 2 — Classify each REQ-ID by layer.**
Use unit tests for pure behavior, integration tests for actual adapters, contract
tests for defined interfaces, and end-to-end checks for selected journeys.
Do not assume an Adabas wrapper, queues, or cloud environments exist.

**Step 3 — Choose tools by layer.**
Use the existing approved stack: JUnit 5 and Testcontainers for backend/PostgreSQL,
and Vitest with Testing Library for frontend behavior. Reuse installed testing
patterns; do not add tools or dependencies automatically. Record specialized
checks requiring new tooling as decisions or blockers rather than assuming them.

**Step 4 — Define the test-data strategy.**
Use synthetic fixtures for isolated behavior tests. For migration acceptance,
use the authorized synthetic Adabas snapshot and independently established
expectations with DBA/QA, not data regenerated directly in PostgreSQL. Cover
all approved beneficiary records, rejects, field/relationship preservation,
real queries, replay/resume, and target recovery. Keep raw evidence outside Git;
do not introduce production personal data.

**Step 5 — Map tests to environments and CI.**
Inspect the actual workflows and environments before assigning checks.
Do not assume `stage`, `prod-shadow`, an Adabas wrapper, or nightly jobs exist.
Record planned triggers separately from executed checks; `spec-quality.yml`
reports REQ-IDs not yet referenced by tests.

**Step 6 — Define exit criteria and the flaky budget.**
For each layer: minimum `REQ-ID` coverage, maximum flakiness rate, and maximum p95 runtime. Quarantine rules follow [`../skills/flaky-test-triage/SKILL.md`](../skills/flaky-test-triage/SKILL.md).

**Step 7 — Identify risks and mitigations.**
Flaky external dependencies, slow suites, data leakage, and environment drift. Give each risk a named owner and a date.

**Step 8 — Write the strategy.**
Save the document to `specs/<NNN>-<feature>/TEST-STRATEGY.md`.

Coverage targets are always requirement coverage, never line coverage alone. No production PII ever leaves production. Every exit criterion is measurable and time-bound. If a `REQ-ID` is missing acceptance criteria, record the gap and ask the team — do not invent the behavior.

## Invocation Example

```
/test-strategy feature=<NNN>-<feature>
```
