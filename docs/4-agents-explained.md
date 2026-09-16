# The Four SDLC Agents — Explained

![Concept Type](https://img.shields.io/badge/Type-Concept-171717?style=flat-square)
![Use Understand agent kits](https://img.shields.io/badge/Use-Understand%20agent--kits-737373?style=flat-square)

> **Path:** [Team Kit](../README.md) › [Docs](README.md) › **Four Agents Explained**

**Explains the reasoning behind the four stage agents** — read this when someone asks: "Why do we have stage agents if each role already has its own skill?"

| Field | Value |
|---|---|
| **Target audience** | The entire team, especially people using Copilot in a team context for the first time |
| **Prerequisites** | Read the `PERSONA.md` for your role |
| **Expected outcome** | Understand why a phase is an agent and a role is a skill, and know which one carries each moment |

---

## Concept

A **role skill** answers: "What is my responsibility?"
A **stage agent** answers: "How is the team working right now, at this stage?"

Both are necessary and complementary, and they sit on different primitives for a
reason. A role travels with you across all four stages, so it loads automatically
from its description and never needs selecting. A stage is a shared phase with a
start, a definition of done, and a handoff, so selecting it deliberately is the
point.

One person may cover the Developer and Technical Lead roles, but in Stage 1 that
person still selects `@archaeologist`, because the entire team is reading the
legacy system at that time. Their two role skills compose into it.

> [!NOTE]
> There are five agents, not fifteen. The four stage agents plus `@dba`, whose
> data lifecycle spans every stage and therefore fits in none of them. See
> [ADR-0002](adr/0002-team-roles-as-skills-not-agents.md).

---

## Why there are four agents

The workshop has four working modes. Each mode requires different Copilot behavior.

| Stage | Working mode | Agent | Primary rule |
|---|---|---|---|
| 1 — Archaeology | Observe and catalog | `@archaeologist` | Do not write code |
| 2 — Modern Specification | Structure and decide | `@architect` | Do not accept a requirement without legacy evidence |
| 3 — Implementation | Build and verify | `@builder` | Do not code without a REQ-ID and corresponding test |
| 4 — Evolution | Delegate and review | `@evolution` | Do not accept an AI-generated pull request without human review |

Stage 1 is read-only **for legacy inputs** but writes the team's discovery
artifacts. Stage 3 writes reviewed implementation and tests. Separating these
bounds makes the workflow clearer; it does not mean Stage 1 cannot generate documentation.

---

## Agent anatomy

![Agent anatomy: five layers (Agent + Instructions + Prompts + Skills + MCP)](../assets/agent-anatomy.svg)

| Layer | Purpose | Example |
|---|---|---|
| Agent | Defines mission, tools, and behavior for a phase | `@builder` knows how to implement and test |
| Skill | Carries a role or technique, loaded automatically by description | `persona-qa-engineer`, TDD, ADR, business-rule extraction |
| Instructions | Rules sensitive to file type | Natural/Adabas, Java, frontend |
| Prompts | Reusable actions bound to the agent that owns their moment | `/translate-natural-to-java`, `/write-ears-spec` |
| MCP | Connects the agent to external systems | GitHub, databases, and Azure when configured |

---

## How to use the agents during the day

- [ ] **Start with the stage, not individual preference.** Check the schedule in [`00-TEAM-FLOW.md`](../00-TEAM-FLOW.md).
- [ ] **Select the stage agent in Copilot Chat.** Example: `@architect` in Stage 2.
- [ ] **Also read your `PERSONA.md`.** It describes what you, as a person, should observe during that stage.
- [ ] **Use the stage prompts.** They turn conversation into a verifiable artifact.
- [ ] **Stop at the gate.** Advance only when the stage's Definition of Done is satisfied.

---

## Interaction flow

During Stage 2, the Requirements Engineer can bring a confirmed finding to the Software Architect, who coordinates the stage with `@architect`.

```text
@architect
We have this rule extracted from the legacy system:
"<confirmed rule>"
Help structure it in EARS with a REQ-ID, acceptance criteria, and source_legacy.
```

The artifact must record only the team's evidence:

```yaml
REQ-XXX:
  pattern: <EARS pattern>
  text: "<requirement>"
  source_legacy: <file:lines or [GREENFIELD] + justification>
  acceptance: "<verifiable scenario>"
```

---

## Rule: no supplied exercise answers

Agents guide reading and record participant-reviewed evidence. They do not use
a worked solution as a substitute for discovery, and they do not answer or
close mysteries without accountable validation. Persona prompts can select the
relevant specialist, such as `@dba`, within the current stage's boundaries.

| If you ask... | The agent responds... |
|---|---|
| "Tell me the bounded contexts" | "Show me the program catalog and data map." |
| "Create requirements for everything" | "Let us start with one rule that has a legacy source." |
| "Implement this feature without a specification" | "The REQ-ID, acceptance criterion, and `source_legacy` are missing." |

---

## How to know you understand

You understand the model when you can explain these three statements to someone else:

1. A role skill defines a responsibility and loads itself; a stage agent defines a phase and is selected.
2. The stage agent changes throughout the day; your two roles remain the same.
3. Every important artifact must survive outside chat in a version-controlled file.

---

## References

- [Agent kits](../06-stage-agents/README.md)
- [Persona-agent matrix](persona-agent-matrix.md)
- [Complete SDLC flow](sdlc-flow-guide.md)
- [Persona kits](../05-personas/README.md)

---

### Continue reading

| Previous | Next |
|---|---|
| [Persona-Agent Matrix](persona-agent-matrix.md)<br/><sub>Intensity by persona and stage.</sub> | [SDLC Flow](sdlc-flow-guide.md)<br/><sub>Contracts between pairs.</sub> |

<sub>[Back to the kit index](../README.md)</sub>
