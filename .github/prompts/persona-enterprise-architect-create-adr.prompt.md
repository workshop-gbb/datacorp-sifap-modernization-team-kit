---
name: "create-adr"
description: "Write an ADR capturing the context, options, decision, and consequences of a SIFAP 2.0 architectural choice."
argument-hint: "feature=NNN-feature-name topic=<decision>"
agent: "architect"
tools: ["read", "search", "edit"]
---
# /create-adr

## Objective

Produce an Architecture Decision Record using the repository's template,
capturing the context, meaningful alternatives, decision, and consequences of
the reviewed choice. Do not invent options to fill a quota. Preserve an accepted
decision's history; a substantive change supersedes it rather than rewriting it.

## When to Invoke

When a decision blocks `plan.md`, is costly to reverse, affects more than one team, or locks in a technology (see the [`adr-draft`](../skills/adr-draft/SKILL.md) skill for the "should this be an ADR?" test).

## Preconditions

- The decision topic is stated
- The target location is known: project-wide -> `docs/adr/` (template `docs/adr/0000-template.md`); feature-scoped -> `specs/<NNN>-<feature>/` (template `02-modern-spec/ADR-TEMPLATE.md`)
- The next ADR number has been checked to avoid a collision
- Linked REQ-IDs and `.specify/memory/constitution.md` are accessible

## Inputs the Team Must Provide

- `topic=<decision in plain language>`
- The location or scope (project or feature)
- The linked REQ-IDs the decision affects
- The stakeholders and approvers to cite
- A draft of the chosen direction, even if vague
- Ask the user for anything that is missing.

## What I Will Do

- Choose the correct template: `docs/adr/0000-template.md` (project) or `02-modern-spec/ADR-TEMPLATE.md` (feature)
- Pick a verb-led decision title and the next non-colliding number
- Set the status correctly: Proposed, Accepted, Superseded by NNNN, or Rejected
- Write honest context (forces, constraints, prior ADRs)
- List meaningful alternatives, including the status quo when relevant, with evidence-backed trade-offs
- State the decision and rationale, and capture positive AND negative consequences
- Link REQ-IDs, prior ADRs, and the constitution rules the decision depends on
- Follow the [`adr-draft`](../skills/adr-draft/SKILL.md) skill for procedure and quality

## What I Will NOT Do

- Present only the chosen option — I always list the rejected alternatives, because half the value is there
- Rewrite an accepted ADR — I create a new one that supersedes it
- Assert what a specific legacy program does — context cites files the team read, or I ask (anti-hallucination guardrail)
- Invent REQ-IDs, approvers, or a decision the team has not made
- Define non-negotiable rules — that is the constitution via `/create-constitution`

## Output Format

A single file following the chosen template. Aligned to `docs/adr/0000-template.md`:

```markdown
# ADR-NNNN: <team-reviewed decision topic>

| Field | Value |
|---|---|
| **Status** | Proposed |
| **Date** | <actual drafting/review date> |
| **Authors** | <actual contributors> |
| **Supersedes** | <existing ADR or not applicable> |

## Context

<Observed problem, constraints, and source evidence. Distinguish current
behavior from a proposed target. Do not assume an API, tool, or approval exists.>

## Decision

<Proposed direction and rationale. Record an accepted decision only after
actual human review; cite that review rather than supplying a completed answer.>

## Alternatives considered

| Alternative | Why it was rejected |
|---|---|
| <real alternative> | <evidence-backed trade-off; pending until reviewed> |

## Consequences

- **Benefits:** <supported outcomes>
- **Costs:** <actual trade-offs>
- **Risks:** <uncertainty and impact>
- **Mitigations:** <owner and verifiable action>

## Related

- REQ-IDs: <existing REQ-NNN identifiers>
- ADRs: <existing references or none>
- Legacy source files: <actual sources read by the team>
- Review evidence: <pending or actual review reference>
```

## Definition of Done

- [ ] The file follows the chosen template and the `NNNN-title-slug` naming, with no number collision
- [ ] The status is Proposed, Accepted, Superseded by NNNN, or Rejected
- [ ] The date and approvers are recorded
- [ ] Meaningful alternatives and their trade-offs are recorded without invented options or costs
- [ ] The decision names the chosen option; consequences include positive effects, negative effects, and risks
- [ ] Linked REQ-IDs, prior ADRs, and the relevant constitution rules are cited
- [ ] The ADR is treated as immutable after acceptance — superseded, never rewritten

## Prompt Body

Load the [`persona-enterprise-architect`](../skills/persona-enterprise-architect/SKILL.md) skill before you start: the `persona-enterprise-architect` skill owns the role's boundary, procedure, and quality gate, and this prompt owns the task.

You are the `@architect` recording a durable answer to "why did we do it this way?"

**Step 1 — Pick the template and location.**
Project-wide decision -> `docs/adr/` with `docs/adr/0000-template.md`; feature-scoped -> `specs/<NNN>-<feature>/` with `02-modern-spec/ADR-TEMPLATE.md`.

**Step 2 — Choose a precise title and number.**
Use a verb-led title for the actual decision and the next unused number.
Do not assume that Adabas exposes a REST adapter or prescribe one without evidence.

**Step 3 — Set the status.**
Proposed (drafted), Accepted (approved with a date), Superseded by NNNN, or Rejected (recorded to prevent rediscussion).

**Step 4 — Write the context honestly.**
Name the forces and constraints (Java 21, PostgreSQL 16, Azure-only, regulatory) and prior ADRs. Cite legacy files the team actually read; never recall their contents.

**Step 5 — Compare meaningful alternatives.**
Include the status quo when it is a real option. Record benefits, costs and
risks that the evidence supports, without invented percentages or measurements.

**Step 6 — State the decision and rationale.**
One paragraph each; refer to the chosen option by name.

**Step 7 — Capture consequences.**
Positive effects, negative effects, new risks, and any decisions now forced or constrained.

**Step 8 — Link and sign.**
Cite REQ-IDs, prior ADRs, and the constitution rules the decision depends on; record the date and approvers.

Always list the rejected options, supersede rather than rewrite, and cite legacy files instead of recalling them. A non-negotiable rule belongs in the constitution, not in an ADR.

## Invocation Example

```
/create-adr feature=<NNN>-<feature> topic="<decision requiring team review>"
```
