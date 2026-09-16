# Agents and Personas — The Two Context Layers

> **Path:** [Team Kit](../README.md) › [Concepts](00-README.md) › **Agents and Personas**

**Copilot Chat operates with two context layers at the same time: the persona, which defines each participant's individual role, and the stage agent, which defines the team's shared framing. Knowing how to combine them is essential for relevant answers during the workshop.**

![Concept 02](https://img.shields.io/badge/Concept-02-171717?style=flat-square) ![Used in All Stages](https://img.shields.io/badge/Used-All%20stages-737373?style=flat-square) ![Duration 20 min](https://img.shields.io/badge/Duration-20%20min-A3A3A3?style=flat-square)

| Field | Value |
|---|---|
| **Target audience** | All personas |
| **Prerequisites** | None—read before Stage 1 |
| **Estimated time** | 20 minutes |
| **Stage** | All stages |
| **Expected outcome** | Know how to select an agent and persona and use them together in Copilot Chat |

---

## Concept

The workshop uses **two primitives that compose**, not two agents that compete:

- **Role skill** — the responsibility you personally carry. It lives in `.github/skills/` and loads **automatically** when your request matches its description. You never select it.
- **Stage agent** — the phase the whole team is in. You select it with `@name` once per stage, and it stays selected.

The layers coexist by design. You keep the stage agent selected all day, and your
role skill composes into it whenever the work calls for that role.

> [!IMPORTANT]
> There are **five agents**, not fifteen: the four stage agents plus `@dba`. Every
> other team role is a skill, because a role travels across all four stages while
> an agent marks one. The data lifecycle is the exception that proves the rule —
> it spans every stage, so it cannot live inside one. See
> [ADR-0002](../docs/adr/0002-team-roles-as-skills-not-agents.md).

---

## Why it matters

Without a stage agent, each team member receives answers framed differently and
consistency is impossible. Without the role knowledge, Copilot answers as a
generic assistant that does not know your responsibility or its boundaries.

With both layers active, Copilot simultaneously knows:

- **Who is asking** (role boundary, procedure, and quality gate)
- **What context the team is in** (Stage 1: archaeology; Stage 2: specification; and so on)

The reason roles are skills is that a person does not change role between stages.
A design that forced you to re-select your role in every conversation — and then
re-select the stage agent to get stage context back — made the two layers fight
over one selector. Skills remove the selection entirely.

---

## How they combine

```mermaid
%%{init: {'theme':'neutral','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','primaryColor':'#F5F5F5','primaryTextColor':'#171717','primaryBorderColor':'#171717','lineColor':'#525252','secondaryColor':'#FFFFFF','tertiaryColor':'#FAFAFA','background':'#FFFFFF'}}}%%
flowchart LR
    classDef step fill:#F5F5F5,stroke:#171717,color:#171717
    classDef result fill:#FFFFFF,stroke:#171717,color:#171717,stroke-width:2px
    classDef muted fill:#FAFAFA,stroke:#A3A3A3,color:#404040

    P["Role skill<br/><sub>.github/skills/persona-*/<br/>loads automatically by description</sub>"]:::step
    A["Stage agent<br/><sub>@archaeologist | @architect<br/>@builder | @evolution | @dba</sub>"]:::step
    C["Copilot Chat<br/><sub>Response framed by both<br/>the role AND the current stage</sub>"]:::result

    P --> C
    A --> C
```

---

## Layer 1 — Roles (loaded automatically)

Each participant covers **two roles** and keeps both throughout the workshop. The
reference profile for each is in [`05-personas/`](../05-personas/); the operational
knowledge is the matching skill under `.github/skills/`.

| Persona | Workshop role | Most active stage |
|---|---|---|
| **Product Owner** | Defines scope and validates requirements with the business | Stages 1 and 2 |
| **Requirements Engineer** | Reads the legacy system and converts rules into EARS | Stages 1 and 2 |
| **Enterprise Architect** | Provides the system-wide view (C4 L1 and L2) | Stage 2 |
| **Software Architect** | Defines bounded contexts and API contracts | Stage 2 |
| **Technical Lead** | Leads PR reviews and implementation decisions | Stages 3 and 4 |
| **Developer** | Implements Java and Next.js code | Stage 3 |
| **DBA** | Leads source readiness, discovery, mapping, population and recovery | Preparation and Stages 1-4 |
| **QA Engineer** | Defines independent evidence checks, tests, reconciliation and consultation acceptance | Stages 1-4 |
| **DevOps Engineer** | Configures CI/CD, Terraform, and Actions | Stage 4 |
| **Tech Writer** | Documents APIs, ADRs, and runbooks | Stages 2 and 4 |

### What each role includes

| Artifact | Location | Purpose |
|---|---|---|
| `PERSONA.md` | `05-personas/0X-name/` | Role profile: responsibilities, deliverables, and slash commands |
| `SKILL.md` | `.github/skills/persona-*/` | The role's boundary, procedure, and quality gate — loaded automatically |
| `*.prompt.md` | `.github/prompts/` | Role-specific slash commands, bound to the stage agent that owns their moment |
| `*.instructions.md` | `.github/instructions/` | Rules applied automatically to matching file paths |

> [!IMPORTANT]
> Read both of your `PERSONA.md` files before starting any stage. You do not
> select your role skill: describe the work and it loads. Slash commands work
> only when the repository context is loaded in Copilot Chat.

---

## Layer 2 — Stage agents (shared kit)

At the start of each work block, the entire team selects the same stage agent in Copilot Chat. This ensures that everyone receives answers with the same framing.

| Stage | Agent | Thematic framing | Lead roles |
|---|---|---|---|
| Stage 1 — Archaeology | [`@archaeologist`](../06-stage-agents/01-archaeologist/) | Reading and interpreting legacy Natural/Adabas code | Requirements Engineer, Tech Writer |
| Stage 2 — Specification | [`@architect`](../06-stage-agents/02-architect/) | EARS specifications, ADRs, and the C4 model | Enterprise Architect, Software Architect |
| Stage 3 — Implementation | [`@builder`](../06-stage-agents/03-builder/) | Java 21, JPA, Testcontainers, and Next.js 15 code | Developer, DBA, QA Engineer |
| Stage 4 — Evolution | [`@evolution`](../06-stage-agents/04-evolution/) | Delegation to Agent mode, IaC, and CI/CD | DevOps Engineer, Tech Writer |

### Practical difference

| Without a selected stage agent | With a selected stage agent |
|---|---|
| Copilot responds in the repository's general context | Copilot adopts the current stage's framing |
| Each person receives answers with different emphases | The team receives mutually consistent answers |
| It may suggest actions inappropriate for the moment (for example, code in Stage 1) | It remains within the current stage's scope |

---

## How to select them

### Role skill

You do not select it. Describe the work in your own words and the matching skill
loads from its `description`. Asking `@builder` "where are our coverage gaps?"
loads the QA role without any selection.

To force a specific role, name it: "use the `persona-qa-engineer` skill".

### Stage agent

1. At the start of each stage, the facilitator announces which agent the team will use.
2. Each participant selects that agent in Copilot Chat and leaves it selected.
3. Selecting another agent **replaces** the active one; agents do not stack. The
   role skills continue to load into whichever agent is active.
4. A prompt may select its own agent through `agent:`; preserve the current
   stage's read/write boundaries.

### The cross-stage exception

`@dba` is an agent, not a skill, because the data lifecycle runs through all four
stages and owns tool-scoped prompts. Select it when the work is data migration,
reconciliation, or query auditing, then return to the stage agent.

---

## SIFAP example

**Scenario:** You are the Requirements Engineer in Stage 2. The team has just completed Stage 1.

```
1. The facilitator announces: "Select @architect in chat."

2. You select @architect.
   Result: Copilot Chat now frames responses
   in the specification and architecture context.

3. You use Ask mode for guidance:
   "@architect, what is the recommended order for specifying
   the rules in business-rules-catalog.md?"

4. Use the appropriate stage/persona prompt with a reviewed rule:
   /write-ears-spec feature=<NNN>-<feature>
   Cite the actual source interval the team read.
   Do not supply a completed rule or a guessed program name.

5. The EARS requirement includes a REQ-ID and source_legacy.
   CI validates traceability in the PR.
```

---

## Common mistakes and how to avoid them

| Symptom | Cause | Correction |
|---|---|---|
| Copilot suggests code during Stage 1 | Wrong or missing stage agent | Select `@archaeologist` and confirm with the team |
| Slash command is not recognized | Copilot window opened outside the repository root | Reopen VS Code at the repository root |
| Inconsistent answers across team members | Each person selected a different agent | Confirm the active agent at the start of each stage |
| The role knowledge never appears | The request was too vague to match a skill description | Name the work, or name the skill: "use the `persona-qa-engineer` skill" |
| Looking for `@product-owner` in the picker | Roles became skills; only stages and `@dba` are agents | Keep the stage agent and describe the role's work |

---

## Activation checklist

- [ ] **Read both `PERSONA.md` files assigned to you.** Find them in `05-personas/`.
- [ ] **Test a role slash command** in Copilot Chat to confirm the repository context is loaded.
- [ ] **At the start of each stage, select the correct agent** with the rest of the team.
- [ ] **Confirm the active agent before asking critical technical questions.**

---

## References

- [Complete persona list](../05-personas/OVERVIEW.md)
- [Stage agents](../06-stage-agents/)
- [Copilot's 3 Modes cheat sheet](../09-cheat-sheets/copilot-3-modes.md)

---

### Continue reading

| Previous | Next |
|---|---|
| [Spec-Driven Development](01-spec-driven-development.md)<br/><sub>Why to specify before coding and the Spec-Kit cycle.</sub> | [Visual Glossary](03-visual-glossary.md)<br/><sub>30+ terms with a definition, SIFAP example, and reference.</sub> |

<sub>[Back to the kit index](../README.md)</sub>
