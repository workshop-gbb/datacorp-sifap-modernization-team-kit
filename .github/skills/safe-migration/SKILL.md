---
name: "safe-migration"
description: "Use when planning an online schema change, a zero-downtime migration, or a rollback for a deployment that changed a table. Triggers include \"migration\", \"ALTER TABLE\", \"zero-downtime\", \"expand-contract\", and \"backfill\"."
---
# Safe schema migration

## When to invoke

- "Plan the migration to add column X."
- "Can we rename this column without downtime?"
- "How do we remove this table safely?"

## Expand / migrate / contract pattern

This skill covers target-schema evolution, not the complete Adabas record
migration. Follow the [data lifecycle](../../../docs/DATA-MIGRATION.md) for
readiness, source discovery, mappings, loading and independent reconciliation.
Do not assume production traffic, replicas, monitoring or a source runtime exists.

Use compatible expand/backfill/contract phases when the change requires them;
plan the actual deployment/recovery boundaries from evidence.

1. **Expand** - add the new shape alongside the old one (new nullable column, new table, new index). No reads or writes use it yet.
2. **Migrate** - dual-write to the old and new shapes, backfill historical rows, and switch reads to the new shape behind a flag.
3. **Contract** - remove the old shape only after the new shape has been authoritative for at least one release cycle.

## Practical rules

- **Additive does not mean automatically safe**: assess locks, defaults, validation, index work and application compatibility.
- **Destructive changes never happen in a single deployment**: drop column, rename column, change type, drop table, add NOT NULL.
- **Backfills use bounded key-based batches**, explicit transaction boundaries and replay safety. Do not assume PostgreSQL supports an `UPDATE ... LIMIT` syntax or rewrite the entire dataset in one unbounded transaction.
- **Index construction**: `CREATE INDEX CONCURRENTLY` (Postgres), `ONLINE=ON` (MySQL 8 / SQL Server). Watch for lock escalation.
- **Renames**: DO NOT rename in place. Add a new column → dual-write → backfill → switch reads → remove the old column.

## Pre-flight checklist

- [ ] The migration has written **forward** and **rollback** plans.
- [ ] Duration/lock impact measured on authorized representative synthetic data, with scale and environment limitations recorded; otherwise measurement remains unavailable.
- [ ] Lock impact assessed (`pg_locks`, `SHOW ENGINE INNODB STATUS`, `sys.dm_tran_locks`).
- [ ] Backfill batch size reflects actual transaction/lock budgets; replication constraints apply only when that topology exists.
- [ ] Relevant monitoring exists or its absence is a documented blocker; do not invent production evidence.
- [ ] Feature flag or dual-read path installed before the migrate stage.

## Red flags - do not ship

- A single `ALTER TABLE` that takes a full lock on a large table.
- A migration coupled to the application deployment that cannot be rolled back independently.
- An irreversible step without a backup.
- A backfill that rewrites every row in one transaction.

## Output template

```markdown
## Migration plan - <change>

| Field | Value |
|---|---|
| Change type | additive / destructive |
| Pattern stage | Expand / Migrate / Contract |
| Migration file | backend/src/main/resources/db/migration/V<N>__<desc>.sql |
| Forward plan | <DDL / backfill> |
| Rollback plan | <how to reverse independently of the app deploy> |
| Lock impact | <authorized measurement, scale limitations, or not measured> |

### Backfill
- Batch size <rows>, pause <ms>, idempotent yes/no
```

## Quality gate

- [ ] Destructive changes are split across expand / migrate / contract deployments.
- [ ] Forward and rollback plans exist and are independent of the app deployment.
- [ ] Index creation and any transient locks fit the reviewed budget; concurrent creation has explicit non-transactional execution and recovery handling when needed.
- [ ] Backfills run in bounded, idempotent batches within the replication-lag budget.
- [ ] Duration and lock impact are measured on the authorized available target or clearly marked unverified; no production-copy access is assumed.
- [ ] Schema history is not presented as source-record migration, complete beneficiary queries, or independent recovery evidence.

## References

- [Braintree - PostgreSQL at Scale: Safe Migrations](https://medium.com/paypal-tech/postgresql-at-scale-database-schema-changes-without-downtime-20d3749ed680)
- [GitHub - gh-ost online schema migration](https://github.com/github/gh-ost)
- [Martin Fowler - Evolutionary Database Design](https://martinfowler.com/articles/evodb.html)
