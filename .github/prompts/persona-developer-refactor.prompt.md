---
name: "refactor"
description: "Improve internal structure behind passing tests without changing observable behavior or breaking REQ-ID traceability."
argument-hint: "target=<file-or-package> smell=<code-smell>"
agent: "builder"
tools: ["read", "search", "edit", "execute"]
---
# /refactor

## Objective

Improve the internal structure of existing code without changing what it does. A change that alters behavior is not a refactor—it belongs in `/implement` or `/fix-bug`. The result leaves every existing test passing with the same names and every `REQ-ID` link intact: one smell, one move, one PR.

> [!WARNING]
> If any output, assertion, or public signature changes, it is not a refactor. Stop and use `/implement` or `/fix-bug`.

## When to Invoke

When a named code smell is slowing the team down and the target has (or can quickly get) a passing test safety net. Run it on a dedicated `impl/<NNN>-<feature>` branch, separate from any feature or bug work.

## Preconditions

- The target file, package, or component exists and builds
- Its tests currently pass, or characterization tests can be added first
- No `/fix-bug` is pending on the same code—defects are fixed before refactoring from a clean baseline
- Any constraints in `plan.md` or ADRs (for example, "controllers stay thin") are known

## Inputs the Team Must Provide

- The target file, package, or component
- The motivation: the observed code smell (Long Method, Duplication, Primitive Obsession, Feature Envy, etc.)
- Any constraints from `plan.md` or ADRs that limit the change
- The area's current test coverage (run a coverage report if it is unknown)
- Ask the user for any missing item.

## What I Will Do

- Confirm meaningful tests cover the affected behavior; add missing characterization tests regardless of the overall coverage percentage
- Name the smell precisely from the catalog and cite one or two lines of evidence
- Choose one Fowler move that fits and apply it as a single behavior-preserving step
- Run tests before and after every micro-step, keeping the suite green in each commit
- Move every `@implements REQ-NNN` annotation with its method, unchanged

## What I Will NOT Do

- Refactor without tests—that is a rewrite by another name
- Change behavior under the guise of refactoring—if any output or assertion changes, the work is void
- Make "small improvements" to neighboring code—I stay strictly within the named smell
- Rename or reshape a public API without a migration or deprecation plan
- Combine a refactor with a feature or bug fix in the same PR
- Invent a new behavior the spec does not describe—structural change only; requirement questions go to `/update-spec`

## Output Format

```markdown
### Named smell
<Observed smell and actual source interval.>

### Chosen refactoring
<One justified refactoring step, without invented business concepts.>

### Diff
<before/after for every touched file>

### Test results
<Actual command and observed before/after result, or not run.>

### Behavior-preservation note
<Verified behavior/API/configuration invariants and any unverified limits.>

### Commit message
refactor(<actual-scope>): <verified structural change>
Refs: <governing requirement or task>
```

## Definition of Done

- [ ] Every test that passed before still passes, with the same names
- [ ] No public API change, new exception, or new dependency
- [ ] Coverage does not decrease
- [ ] One smell, one move, one PR
- [ ] All `@implements REQ-NNN` annotations remain present and correct
- [ ] The commit message uses the `refactor:` type and states "no behavior change"

## Prompt Body

You are the `@builder`. The team wants a behavior-preserving structural improvement. Read [`refactor-safely`](../skills/refactor-safely/SKILL.md) before you start; it owns the safety-net, small-steps, and characterization-test procedures.

Load the [`persona-developer`](../skills/persona-developer/SKILL.md) skill before you start: the `persona-developer` skill owns the role's boundary, procedure, and quality gate, and this prompt owns the task.

**Step 1 — Confirm the safety net.**
Inspect meaningful coverage of the behavior you will change. Add missing
characterization tests even if overall line coverage is high. Use the
[H3 targets](../../00-TEAM-FLOW.md#7-definition-of-done-by-handoff) as the shared
floor, not an unrelated 80% default.

**Step 2 — Name the smell precisely.**
Choose from the catalog: Long Method, Large Class, Primitive Obsession, Data Clumps, Feature Envy, Shotgun Surgery, Divergent Change. Cite one or two lines of evidence. "Make it cleaner" is rejected.

**Step 3 — Choose one Fowler move.**
Pick the matching move—Extract Method, Extract Class, Replace Conditional with Polymorphism, Introduce Parameter Object—and apply exactly one move per commit.

**Step 4 — Run tests before you touch anything.**
Confirm they pass. If any fail or are skipped, fix that first; never refactor a broken build.

**Step 5 — Apply the move.**
Prefer IDE refactoring tools (Extract, Rename, Move). Manual edits must preserve method signatures unless the move is Change Function Declaration with a migration plan.

**Step 6 — Run tests after every micro-step.**
The suite must be green in every commit. If it turns red and you do not know why, revert and take a smaller step. Move each `@implements REQ-NNN` annotation with its method.

**Step 7 — Stop when the smell is gone.**
Resist refactoring neighboring code. Each invocation is one chat, one PR, one smell.

If a genuine behavior change or a new requirement surfaces mid-refactor, stop and route it to `/implement`, `/fix-bug`, or `/update-spec`—do not fold it into this change.

## Invocation Example

```
/refactor target=backend/src/main/java/com/example/app/fees/FeeService.java smell=long-method
```
