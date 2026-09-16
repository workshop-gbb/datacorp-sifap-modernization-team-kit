---
name: "flaky-test-triage"
description: "Use when a test is intermittent, CI is unstable, or you need to quarantine a flaky test. Triggers include \"flaky test\", \"quarantine\", \"intermittent failure\", \"CI instability\", and \"flaky dashboard\"."
---
# Flaky test triage

## When to invoke

- CI fails and the rerun passes.
- "This test is flaky - help me fix it."
- "Build a flaky-test quarantine process."

## Diagnostic workflow

1. **Reproduce** with the existing test runner and an explicit bounded run budget. Record observed failures, seed/order and environment; a passing sample does not identify the cause.
2. **Categorize** the root cause of the flake:

- **Async/timing** - missing await, race condition, hard-coded sleep
- **Order dependency** - shared state, database not cleaned, global singleton
- **External dependency** - network, clock, filesystem
- **Non-determinism** - iteration over an unordered map, random seed
- **Resource contention** - port, file lock, parallel worker collision

3. **Fix the root cause**: replace sleeps with explicit waits, isolate state, set random seeds, and use test-scoped ports.
4. **Consider quarantine only under an approved policy**: record an owner, tracking issue, review date and replacement verification. Do not silently remove acceptance-critical behavior from the gate.

## Quarantine policy

- Keep required checks blocking unless an accountable owner approves an explicit temporary exception with replacement verification.
- Do not automatically delete tests or quarantine them using an invented deadline or percentage.
- Track failures over actual runs, with environment and sample-size limits; review disposition with QA.

## Anti-patterns

- `sleep(1000)` - always wrong.
- Repeating the assertion in a loop - hides timing bugs.
- `@Retry(3)` - masks flakes and rewards poor tests.

## Output template

Record each investigated flake and its disposition:

```markdown
## Flaky triage - <test id>

| Field | Value |
|---|---|
| Test | <suite::test name> |
| Flake rate | <N>% over <M> runs |
| Root cause | Async-timing / Order dependency / External dependency / Non-determinism / Resource contention |
| Fix or quarantine | <PR link, or `flaky/` tag + tracking issue> |
| Review policy | <approved owner, date, exception and replacement verification> |

### Evidence
- <command used to reproduce, e.g. pytest --count=50 path::test>
- <observed failure output or race condition>
```

## Quality gate

- [ ] The observed runs and evidence are recorded; unconfirmed causes remain hypotheses.
- [ ] The fix addresses the root cause - no added `sleep`, retry, or assertion loop.
- [ ] Any quarantine follows an explicit reviewed policy, not an automatic one-day/30-day deadline.
- [ ] Required behavior remains gated or has approved replacement verification; no test is silently deleted.

## References

- [Google - Flaky Tests at Google](https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html)
- [Microsoft Research - Empirical Study of Flaky Tests](https://www.microsoft.com/en-us/research/publication/an-empirical-analysis-of-flaky-tests/)
