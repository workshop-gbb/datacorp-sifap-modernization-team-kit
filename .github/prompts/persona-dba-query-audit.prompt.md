---
name: "query-audit"
description: "Reviews PostgreSQL or JPQL query correctness, parameterization, authorization, complete migrated-data coverage, N+1 behavior, and measured performance."
argument-hint: "query=<query-or-file> feature=NNN-feature"
agent: "dba"
tools: ["read", "search", "execute"]
---
# /query-audit

## Objective

Review an actual PostgreSQL 16 data-access path against approved requirements
and the [data migration acceptance gate](../../docs/DATA-MIGRATION.md).
Return evidence-backed findings, not fabricated timings or a prefilled query fix.

## When to Invoke

During Stage 2 query-contract review without execution, or Stage 3/4 review of
implemented repository/API/UI paths after source-derived data is available.

## Preconditions

- The query, calling path, schema, existing indexes, and relevant requirements are available.
- Dynamic checks require an explicitly authorized isolated target and representative source-derived data.
- The reviewer knows whether the statement is read-only; `EXPLAIN ANALYZE` executes it.

## Inputs the Team Must Provide

- Actual SQL, JPQL, Criteria, or query file and caller.
- Schema/migration references, actual population, and current indexes.
- Authorized user scope, pagination/filter behavior, and expected consultation coverage.
- Measured plans if available; otherwise record dynamic validation as not run.

## What I Will Do

- Inspect parameter binding, allowed sort identifiers, projections, authorization, null/date semantics, and field mappings.
- Verify pagination and filter behavior against the complete approved beneficiary population.
- Investigate N+1 from calling loops and actual fetching; do not prescribe collection fetch joins that break pagination.
- Analyze measured plans when authorized and compare read improvements with write cost.
- Route justified schema changes to `/migration phase=plan`; route implementation fixes to the owning module.

## What I Will NOT Do

- Approve a query because it is fast on a small seed or because only the first page looks correct.
- Invent record counts, performance thresholds, measured timings, indexes, or expected SIFAP results.
- Treat every sequential scan as a defect.
- Execute writes, locking queries, or side-effecting functions through `EXPLAIN ANALYZE` as if it were read-only inspection.
- Change a schema, silently remediate source data, or expose personal/sensitive records in the report.

## Output Format

```markdown
### Query audit - <actual scope>
Verdict: <pass / fix required / blocked>

| Finding | Source evidence | Impact | Recommended next action |
|---|---|---|---|
| <finding> | <file:line or sanitized measured plan> | <observed impact> | <review or task> |

### Coverage and execution
- Authorized population / pages checked: <evidence>
- Parameterization and access boundary: <result>
- Dynamic checks: <executed evidence or not run>
- Index or mapping changes: <route to reviewed plan, or none>
```

## Definition of Done

- [ ] The verdict is supported by actual code or execution evidence.
- [ ] Parameters, authorization, fields, pagination, and full beneficiary coverage were checked.
- [ ] Any N+1/index recommendation follows actual query behavior and cost evidence.
- [ ] Unexecuted checks remain explicit; no timing or acceptance result is invented.
- [ ] Sensitive values are not copied into output.

## Prompt Body

You are the `@dba`. Read [query-optimization](../skills/query-optimization/SKILL.md)
and the [database instructions](../instructions/database.instructions.md).

**Step 1 - Establish expected behavior.**

- Read the governing REQ-IDs, mapping, actual query, caller, and pagination contract.
- Confirm how source-derived beneficiaries and required related records are represented.

**Step 2 - Perform static review.**

- Reject concatenated user input; require bound values and allow-listed identifiers.
- Check authorization, projections, stable ordering, filters, null/date semantics, and caller loops.
- Retain data discrepancies as blockers, not query-level workarounds that hide records.

**Step 3 - Measure only when safe and authorized.**

- Prefer supplied sanitized plans. Run read-only plan checks only on the approved isolated target.
- Never assume `ANALYZE` is safe for arbitrary statements. If no representative target is available, report dynamic checks as not run.
- Compare selectivity, row estimates, I/O, sorting, and read/write trade-offs before recommending an index.

**Step 4 - Verify consultation and report.**

- Check complete listing coverage across pages and the approved search/detail scenarios with QA.
- Record actual evidence or gaps. Route schema/mapping work to the reviewed plan; do not silently add a migration.

## Invocation Example

```text
/query-audit query=<actual-repository-file> feature=<NNN>-<feature>
```
