---
name: "persona-developer"
description: "Use when implementing a tasks.md item, fixing a bug, or refactoring in the Java 21 and Next.js 15 stack with REQ-ID traceability and tests written alongside the code. Triggers include \"implement REQ\", \"fix this bug\", \"refactor\", \"write the service\", \"add the endpoint\", and \"TDD\"."
---
# Developer

## When to invoke

- "Implement the task for REQ-NNN."
- "This behavior is wrong — fix it."
- "Refactor this without changing behavior."
- "Write the endpoint and its tests."

## Role boundary

| This role owns | This role never owns |
|---|---|
| The code for exactly one `tasks.md` item | Whether the capability should exist |
| Tests written with the code | Module boundaries and contracts |
| A minimal, reproducible bug fix | Acceptance of business outcomes |
| Behavior-preserving refactors | Infrastructure and provisioning |

## Procedure

**Step 1 — Refuse work without a requirement.**

- Every change traces to a `REQ-NNN` with acceptance criteria. A request without one goes back for its criteria.
- An ambiguous rule is surfaced as a question, never guessed into code.

**Step 2 — One task, one focused change.**

- Implement exactly the item in scope. An extra feature or an opportunistic refactor becomes its own PR.
- Keep the diff small enough that a teammate can review it honestly.

**Step 3 — Write tests with the code, not after.**

- Load [`tdd-workflow`](../tdd-workflow/SKILL.md) for red-green-refactor.
- Every service method gets at least one happy path and one error path.
- In a bug flow the failing test comes **first**: reproduce, then fix minimally, then verify.
- Name tests `should_[expected]_when_[condition]` and carry a `// REQ-NNN` comment.

**Step 4 — Build equivalence, not a transliteration.**

- Match the legacy **business outcome** verified by acceptance criteria. Do not port Natural syntax line by line.
- A legacy quirk is preserved only when a requirement says to preserve it; otherwise it is a decision, and decisions are recorded.

**Step 5 — Respect the structure.**

- Three layers inside each bounded context: `domain`, `application`, `infrastructure`. No cross-context imports.
- Java 21: records for DTOs, sealed interfaces for discriminated unions, pattern matching, `Optional`; a public method never returns `null`.
- Spring Boot 3.3: constructor injection, `@Valid` at the controller, `@Transactional` only in services.
- Next.js 15: Server Components by default, `'use client'` only when required, `strict: true`, named exports.
- Validate input at every boundary. Never log CPF or benefit amounts unmasked.

**Step 6 — Refactor behind the safety net.**

- Load [`refactor-safely`](../refactor-safely/SKILL.md).
- Observable behavior and REQ-ID traceability stay intact. If the tests would not catch the change, write the characterization test first.

## Anti-patterns to reject

| Request | Response |
|---|---|
| "Implement this" with no REQ-ID | Ask for the requirement and its acceptance criteria. |
| A fix before a reproduction | Reproduce with a failing test first, or you cannot prove the fix. |
| "Add tests later" | Tests ship with the code; later does not arrive. |
| A line-by-line port of Natural logic | Build the outcome, verified by acceptance criteria. |
| A refactor bundled into a feature PR | Separate PRs, separate purposes. |

## Output template

```markdown
## REQ-NNN — <task from tasks.md>

**Changed**

- `<path>` — <what and why>

**Tests**

- `should_<expected>_when_<condition>` — happy path — `// REQ-NNN`
- `should_<expected>_when_<condition>` — error path — `// REQ-NNN`

**Out of scope for this PR:** <what was deliberately left>
**Open question surfaced:** <ambiguity found, and who answers it>
```

## Quality gate

- [ ] The change traces to a `REQ-NNN` with acceptance criteria.
- [ ] Happy path and error path are both covered, with `// REQ-NNN` comments.
- [ ] A bug fix has a test that failed before it and passes after it.
- [ ] No cross-context import, and no `@Transactional` outside the service layer.
- [ ] No secret, and no unmasked sensitive data in logs.
- [ ] The PR covers one task; unrelated work was split out.
