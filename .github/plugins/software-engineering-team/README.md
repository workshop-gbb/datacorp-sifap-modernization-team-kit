# software-engineering-team

UX/UI research skill from the software engineering team set.

## What this plugin bundles

| Component | Type | Location |
|-----------|------|----------|
| `ux-research-design` | Skill | [`.github/skills/ux-research-design/`](../../skills/ux-research-design/) |

## Related kit content

The workshop ships four stage agents plus `dba` under
[`.github/agents/`](../../agents/), and carries every other team role as a
skill under [`.github/skills/`](../../skills/) (for example
`persona-software-architect`, `persona-product-owner`, `persona-tech-writer`,
`persona-qa-engineer`). They cover the roles the upstream `se-*` agents
addressed, so those upstream agents are not referenced here as substitutes.

## Upstream references not included

- `se-gitops-ci-specialist`, `se-product-manager-advisor`,
  `se-responsible-ai-code`, `se-security-reviewer`,
  `se-system-architecture-reviewer`, `se-technical-writer` (agents) — not
  present in this kit.

## How it is enabled

Content under `.github/agents/` is discovered natively by Copilot in this
repository, so this agent works here without any plugin install. The plugin
layer packages it as a named bundle in the local `datacorp-mm-team-kit`
marketplace ([`marketplace.json`](../marketplace.json)) and is declared in
[`.github/copilot/settings.json`](../../copilot/settings.json). See the
[plugins index](../README.md) for the mechanism and its limitations.
