# Architecture Decision Records (ADRs)

> **Path:** [Team Kit](../../README.md) › [Docs](../README.md) › **ADRs**

**Index of the team's architecture decision records** — one decision per file, numbered sequentially.

| Field | Value |
|---|---|
| **Target audience** | The entire team, especially the Software Architect and Technical Lead |
| **When to create** | For every decision that is difficult to revisit later (more than one hour to reverse) |
| **Expected outcome** | Auditable history of decisions made under time pressure |

---

## Why write ADRs

An ADR preserves the context and trade-offs of a decision for later review.
Its value depends on evidence and clarity; this kit does not claim a measured
writing-time or rework-saving ratio.

## When to write an ADR

Write one when:

- A decision will be difficult to revisit later (more than one hour to reverse).
- Two or more team members would naturally make different choices.
- A decision affects more than one bounded context or persona.

Do not write an ADR for variable names, formatting configuration, or minor library versions.

---

## Index

| ADR | Title | Status | Date |
|---|---|---|---|
| 0000 | [Template](0000-template.md) | template | 2026-04-29 |
| 0001 | [Agent instructions single source of truth](0001-agent-instructions-single-source-of-truth.md) | accepted | 2026-08-17 |
| 0002 | [Team roles as skills, not agents](0002-team-roles-as-skills-not-agents.md) | accepted | 2026-09-15 |

> [!NOTE]
> Add new ADRs to this table as they are created, first with status `proposed` and then `accepted` after team agreement.
> ADRs 0001 and 0002 govern maintenance of the kit's Copilot primitives. They are
> not completed SIFAP exercise decisions or approval of a team's architecture.

---

## How to add an ADR

- [ ] **Open an issue** using the [ADR issue template](../../.github/ISSUE_TEMPLATE/adr.yml).
- [ ] **Copy the template** — `0000-template.md` → `NNNN-your-title.md` (next sequential number).
- [ ] **Complete every section** — context, decision, alternatives, consequences, and status.
- [ ] **Open a pull request** — require at least one review from an architecture persona.
- [ ] **Record the actual review state** in this index. A proposed ADR may remain a draft; acceptance needs the accountable decision owner's review.

---

### Continue reading

| Previous | Next |
|---|---|
| [Cross-cutting Documentation](../README.md)<br/><sub>Glossary, SDLC flow, persona-agent matrix, and runbook.</sub> | [Stage 2 — Modern Specification](../../02-modern-spec/GUIDE.md)<br/><sub>14:00–15:00 — Write EARS, ADRs, and C4 diagrams.</sub> |

<sub>[Back to the kit index](../../README.md)</sub>
