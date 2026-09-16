---
name: "react-nextjs-frontend"
description: "Use for frontend-heavy work in the modernized SIFAP UI — React 19 and Next.js 15 App Router, Server versus Client component boundaries, Server Actions, data fetching, optimistic UI, accessibility, and rendering performance. Triggers include \"Server Component\", \"use client\", \"Server Action\", \"App Router\", \"hydration\", and \"the page is slow\"."
---
# React and Next.js frontend depth

## When to invoke

- "Should this be a Server or Client Component?"
- "Wire this mutation with a Server Action."
- "This page re-renders too much."
- "Make this table accessible and fast."

## Role boundary

| This skill covers | Use another skill for |
|---|---|
| Frontend-heavy structure and performance | A single traceable `tasks.md` item — developer skill |
| Server/Client boundaries and data flow | Any backend change — developer skill |
| Rendering, hydration, and interaction cost | Design intent and journeys — ux-research-design skill |

## Procedure

**Step 1 — Default to the server.**

- Server Components are the default. Add `'use client'` only where the component needs state, an effect, a browser API, or an event handler.
- Push `'use client'` **down** the tree. A client boundary at the page level drags the whole subtree into the bundle.
- Never pass a non-serializable value across the boundary.

**Step 2 — Fetch where the data is used.**

- Fetch in the Server Component that renders the data. Avoid prop-drilling a fetch result through three levels.
- Parallelize independent requests; a sequential chain of awaits is the most common cause of a slow page.
- Use `Suspense` with a meaningful fallback so the shell renders while data resolves.

**Step 3 — Mutate with Server Actions.**

- Validate input **on the server** inside the action. A client-side check is a convenience, never a control.
- Revalidate the affected cache entries explicitly after a mutation.
- Use optimistic UI only where the failure path is designed, and always reconcile on the server response.

**Step 4 — Keep TypeScript strict and honest.**

- `strict: true`. Named exports only.
- Type the API contract at the boundary and parse untrusted input rather than asserting it.
- A cast that silences the compiler hides the bug it was meant to reveal.

**Step 5 — Build accessibility in.**

- Semantic elements first; ARIA only where semantics cannot express the pattern.
- Every interaction reachable by keyboard, with visible focus and a logical order.
- Announce async state changes; a spinner with no accessible name is invisible to a screen reader.

**Step 6 — Treat SIFAP data as sensitive.**

- CPF and benefit amounts are masked by default in lists and details.
- Never place sensitive values in a URL, in `localStorage`, or in a client-side log.

## Anti-patterns to reject

| Pattern | Correction |
|---|---|
| `'use client'` at the top of a page | Move the boundary down to the interactive leaf. |
| Sequential awaits for independent data | Fetch in parallel. |
| Validation only in the client | Validate inside the Server Action. |
| `any` or a cast to silence the compiler | Parse and narrow the type. |
| `div` with `onClick` | Use a button, or supply role, tabindex, and key handling. |
| Sensitive data in a query string | Move it to the request body or a server-side lookup. |

## Output template

```markdown
## Component plan — <feature>

| Component | Server or Client | Why | Data source |
|---|---|---|---|

**Client boundary:** <the lowest component that needs it, and what forces it>

**Mutations**

| Action | Validation (server) | Cache revalidated | Failure path |
|---|---|---|---|

**Accessibility**

- Given <context>, when <action> by keyboard only, then <observable result>.

**Sensitive fields:** <field, default state, reveal rule>
```

## Quality gate

- [ ] `'use client'` appears only where state, effects, browser APIs, or handlers require it.
- [ ] Independent data requests run in parallel, with a meaningful Suspense fallback.
- [ ] Every mutation validates on the server and revalidates the cache it invalidates.
- [ ] `strict: true` holds with no casts added to silence the compiler.
- [ ] Every interaction is keyboard reachable with visible focus and announced state.
- [ ] CPF and benefit amounts are masked by default and absent from URLs and client logs.
