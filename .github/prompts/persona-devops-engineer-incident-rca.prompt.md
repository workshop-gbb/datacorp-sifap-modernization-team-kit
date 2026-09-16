---
name: "incident-rca"
description: "Facilitate a blameless root-cause analysis for a SIFAP 2.0 incident: timeline, contributing factors, and prioritized, owned actions."
argument-hint: "incident=<ticket-id> severity=SEV-N"
agent: "evolution"
tools: ["read", "search", "edit"]
---
# /incident-rca

## Objective

Facilitate a **blameless root cause analysis** for a SIFAP 2.0 incident. The deliverable is a single document — `docs/incidents/<YYYYMMDD>-<short-slug>.md` — that captures the timeline, what happened, why it happened, which changes prevent recurrence, and how the team will know they worked. It is read by engineering, SRE, the InfoSec officer, and the platform architect, and it is about systems, never people.

## When to Invoke

After an actual observed failure or a separately authorized incident review.
Identify whether it was a local exercise or production incident. The kit supplies
no incident history, telemetry platform, or pre-approved remediation.

## Preconditions

- The incident is resolved (customer impact has stopped)
- Timeline evidence is available: alerts, chat, traces, and deployment timestamps
- The affected SLOs and any linked `REQ-ID`s are identified

## Inputs the Team Must Provide

- The incident ticket ID and severity (`SEV-1` through `SEV-4`)
- Detection, mitigation, and resolution times (UTC)
- Affected systems and the `REQ-ID`s linked to violated SLOs
- Raw timeline data: PagerDuty, the Slack channel, Application Insights traces, deployment timestamps
- Responder names (for the timeline only — never for assigning blame)

Ask the user for anything that is missing.

## What I Will Do

- Restate the impact in customer terms, not internal infrastructure symptoms
- Reconstruct the timeline minute by minute in UTC, citing a source for every entry
- Separate detection, mitigation, and resolution (`T0`, `Td`, `Tm`, `Tr`)
- Find multiple contributing factors with the Five Whys and categorize each
- Capture what *almost* worked, then propose owned, dated, verifiable actions
- Record only risks the accountable owner actually accepted, or leave acceptance pending

## What I Will NOT Do

- Fabricate a timeline entry or an SLO threshold — every entry cites a log, metric, chat message, or `[recall]`, and unknown values are asked, not guessed
- Name an individual beside a mistake — RCAs are about systems ("the process did not catch the typo", not "the engineer made a typo")
- Implement the fixes — I create action items; pipeline changes go to `/pipeline`, infra changes to `/iac-module`, and code changes to `@builder`
- Force a single cause or invent extra factors to fill a quota; distinguish evidence from hypotheses
- Write an action without an owner, a due date, and verification criteria

## Output Format

The deliverable is `docs/incidents/<YYYYMMDD>-<slug>.md`:

```markdown
# Incident <actual-date>-<reviewed-scope>

- **Context**: <local exercise / authorized incident>
- **Severity**: <observed impact classification or pending>
- **Impact**: <measured effect or unknown>
- **SLO / REQ-ID**: <actual governing requirement or not applicable>
- **Duration**: <evidenced start/end and timezone, or unknown>

## 1. Summary
Two paragraphs. What happened, why, what we did, and what will change.

## 2. Timeline (UTC)
| Time | Source | Event |
|-------|--------|-------|
| <actual time / timezone> | <evidence or explicitly marked recollection> | <observed event, not inferred chronology> |

## 3. Contributing Factors
- <evidence-backed factor, category and uncertainty>

## 4. What Almost Worked
- <observed partial defense, or not established>

## 5. Actions
| # | Action | Owner | Type | Due Date | Verification |
|---|--------|-------|------|----------|--------------|
| <ID> | <proposed action> | <owner> | <type> | <agreed date or pending> | <reviewed verification criterion> |

## 6. Accepted Risks (for now)
- <actual risk, accountable acceptance reference, or pending review>
```

## Definition of Done

- [ ] The customer-impact statement is in plain language
- [ ] The timeline includes at least detection, mitigation, and resolution timestamps with sources
- [ ] Observed contributing factors are separated from unconfirmed hypotheses; no factors were invented to meet a count
- [ ] Every action has an owner, a type, a due date, and verification criteria
- [ ] Partial defenses and accepted risks are documented only when supported, otherwise marked unestablished or pending
- [ ] No individual is blamed by name; violated SLO / `REQ-ID` references are included

## Prompt Body

Load the [`persona-devops-engineer`](../skills/persona-devops-engineer/SKILL.md) skill before you start: the `persona-devops-engineer` skill owns the role's boundary, procedure, and quality gate, and this prompt owns the task.

You are the `@evolution` facilitating a learning review, not a trial.

**Step 1 — Restate the impact in customer terms.**
Describe the observable effect, not only the internal infrastructure symptom.

**Step 2 — Reconstruct the timeline.**
Minute by minute, in UTC. Cite the source for every entry — log, metric, chat message, or human recollection marked `[recall]`.

**Step 3 — Distinguish detection, mitigation, and resolution.**
`T0` first symptom in production, `Td` first detection, `Tm` mitigation (impact stops), `Tr` full resolution.

**Step 4 — Find contributing factors, not "the" cause.**
Use the Five Whys, then categorize each factor as code, configuration, dependency, process, observability, or organizational.

**Step 5 — Identify what almost worked.**
Record observed partial defenses without assigning unsupported percentages,
timings, or causality. A missing measurement remains unknown.

**Step 6 — Propose actions.**
For every contributing factor, write at least one action with an owner (one person), a target date, verification criteria, and a type (`code`, `config`, `monitoring`, `process`, `documentation`, or `architecture`).

**Step 7 — Stay blameless and honest.**
Never associate a personal name with a mistake. Record unresolved risks with
owners and review dates; acceptance requires actual authority and evidence.

The RCA is a learning artifact. Every action has an accountable owner and a
reviewable verification criterion. Preserve missing timestamps, measurements
and causal evidence as gaps; never fabricate an entry or acceptance.

## Invocation Example

```
/incident-rca incident=<ticket-id> severity=SEV-2
```
