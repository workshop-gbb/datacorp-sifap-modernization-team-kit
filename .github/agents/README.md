# Agents Index

This directory contains the GitHub Copilot custom agents for the workshop — **5** in total, each in its own `<name>.agent.md`.

> [!NOTE]
> Copilot discovers `*.agent.md` files in `.github/agents/`. Invoke an agent by its `name` with `@<name>` (for example `@archaeologist`). The `name` also binds prompts: a `*.prompt.md` file selects its agent through the `agent:` frontmatter key, so an agent's id is a contract, not a label.

## The two-layer model

The kit separates **when** you are working from **which role** you are covering.

| Layer | Primitive | How it loads | Why |
|---|---|---|---|
| **Stage** — the phase the whole team is in | Agent, invoked with `@name` | You select it deliberately, once per stage | A stage is a shared ritual with a start, a definition of done, and a handoff |
| **Role** — the responsibility you personally own | Skill, in [`../skills/`](../skills/) | Loads automatically from its `description` | You carry your role into every stage; nobody should have to remember to re-select it |

One exception carries a dedicated agent: **`dba`**. The data lifecycle spans all
four stages rather than sitting inside one, so it cannot be a stage agent, and it
owns tool-scoped prompts that a skill cannot bind. Every other team role is a
skill.

> [!TIP]
> Keep the stage agent selected all day and let your role skill compose into it.
> Selecting `@builder` and asking for coverage gaps loads the QA role on its own.

## Stage agents

Four sequential agents, one per workshop stage. They chain through the `handoffs:` frontmatter key — `archaeologist -> architect -> builder` each hand off to the next; the terminal Stage 4 agent (`evolution`) has none.

| Stage | Agent | Invoke | Bound prompts | Description |
| --- | --- | --- | --- | --- |
| Stage 1 | [`archaeologist`](archaeologist.agent.md) | `@archaeologist` | 6 | Guides actual source/data reading, records coverage, dependencies and unanswered questions |
| Stage 2 | [`architect`](architect.agent.md) | `@architect` | 16 | Defines bounded contexts, writes EARS specifications, generates ADRs, and designs a Modular Monolith architecture |
| Stage 3 | [`builder`](builder.agent.md) | `@builder` | 19 | Translates Natural to Java, generates JPA from FDTs, writes equivalence tests, and builds REST + Next.js |
| Stage 4 | [`evolution`](evolution.agent.md) | `@evolution` | 16 | Writes GitHub issues for the coding agent, reviews AI-generated PRs, closes the arc with one greenfield capability, and validates CI/IaC |

## Cross-stage agent

| Agent | Invoke | Bound prompts | Description |
| --- | --- | --- | --- |
| [`dba`](dba.agent.md) | `@dba` | 4 | Adabas data discovery, source readiness, PostgreSQL migration and reconciliation, safe schema evolution, and evidence-based query auditing |

## Role skills that replaced persona agents

Nine persona agents and three specialist agents were converted to skills. The
slash commands did not change; only the agent that hosts them did.

| Former agent | Now this skill | Prompts moved to |
| --- | --- | --- |
| `product-owner` | [`persona-product-owner`](../skills/persona-product-owner/SKILL.md) | `@architect`, and `@evolution` for acceptance |
| `requirements-engineer` | [`persona-requirements-engineer`](../skills/persona-requirements-engineer/SKILL.md) | `@architect` |
| `enterprise-architect` | [`persona-enterprise-architect`](../skills/persona-enterprise-architect/SKILL.md) | `@architect` |
| `software-architect` | [`persona-software-architect`](../skills/persona-software-architect/SKILL.md) | `@architect` |
| `tech-lead` | [`persona-technical-lead`](../skills/persona-technical-lead/SKILL.md) | `@builder` |
| `implementer` | [`persona-developer`](../skills/persona-developer/SKILL.md) | `@builder` |
| `qa-engineer` | [`persona-qa-engineer`](../skills/persona-qa-engineer/SKILL.md) | `@builder` |
| `devops-engineer` | [`persona-devops-engineer`](../skills/persona-devops-engineer/SKILL.md) | `@evolution` |
| `tech-writer` | [`persona-tech-writer`](../skills/persona-tech-writer/SKILL.md) | `@evolution` |
| `se-ux-ui-designer` | [`ux-research-design`](../skills/ux-research-design/SKILL.md) | owned no prompts |
| `expert-react-frontend-engineer` | [`react-nextjs-frontend`](../skills/react-nextjs-frontend/SKILL.md) | owned no prompts |
| `java-mcp-expert` | [`java-mcp-server-generator`](../skills/java-mcp-server-generator/SKILL.md) | owned no prompts |

The rationale and the trade-offs are recorded in [ADR-0002](../../docs/adr/0002-team-roles-as-skills-not-agents.md).

## Prompt ownership

The 61 prompts in [`../prompts/`](../prompts/) bind to an agent through their `agent:` key:

- All **61** bind to one of the **5** agents above — no prompt is left on the generic built-in `agent: "agent"`. The per-agent counts are in the tables' **Bound prompts** columns.
- A prompt whose work belongs to a team role opens its body by loading that role's skill, so the role knowledge travels with the task.

Regenerate the counts with `grep -h '^agent:' ../prompts/*.prompt.md | sort | uniq -c`.

## Maintenance Rule

- Renaming an agent silently breaks **every** prompt bound to it via `agent:`; rename the agent and all its prompt bindings together, then re-run the validator.
- `description` is the only frontmatter key the gate strictly requires; `handoffs` is for Stage agents only and only when a next stage exists.
- Adding a new agent needs a reason the two-layer model does not already cover. A new **role** is a skill; a new **phase** is an agent.
- The required body sections (`Mission`, `Lead Personas`, `Operating Principles`, `What This Agent Knows`, `What This Agent Does NOT Know`, `Available Prompts`, a `Definition of Done` heading, `Anti-Patterns This Agent Rejects`, `Spec-Kit Integration`) and the full schema are defined in [`../PRIMITIVE-STANDARD.md`](../PRIMITIVE-STANDARD.md) and enforced by [`../scripts/validate-copilot-primitives.py`](../scripts/validate-copilot-primitives.py).
- When you add an agent, add its row to the correct layer above and, if a prompt should invoke it, set that prompt's `agent:` to this `name`.
