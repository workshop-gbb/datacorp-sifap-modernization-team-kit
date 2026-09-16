# software-engineering-team

Agente de diseño UX/UI del conjunto de agentes del equipo de ingeniería de software.

## Qué incluye este complemento

| Componente | Tipo | Ubicación |
|-----------|------|----------|
| `ux-research-design` | Habilidad | [`.github/skills/ux-research-design/`](../../skills/ux-research-design/) |

## Contenido relacionado del kit

La inmersión distribuye cuatro agentes de etapa más el `dba` en
[`.github/agents/`](../../agents/) y lleva todos los demás papeles del equipo
como habilidades en [`.github/skills/`](../../skills/) (por ejemplo,
`persona-software-architect`, `persona-product-owner`, `persona-tech-writer`,
`persona-qa-engineer`). Cubren las funciones que desempeñaban los agentes `se-*`
del proyecto de origen, por lo que dichos agentes no se presentan aquí como
sustitutos.

## Referencias del proyecto de origen no incluidas

- `se-gitops-ci-specialist`, `se-product-manager-advisor`,
  `se-responsible-ai-code`, `se-security-reviewer`,
  `se-system-architecture-reviewer`, `se-technical-writer` (agentes): no
  están presentes en este kit.

## Cómo se habilita

Copilot descubre de forma nativa el contenido de `.github/agents/` en este
repositorio, por lo que este agente funciona aquí sin instalar ningún complemento. La capa
de complementos lo agrupa en un paquete con nombre dentro del catálogo local `datacorp-mm-team-kit`
([`marketplace.json`](../marketplace.json)) y se declara en
[`.github/copilot/settings.json`](../../copilot/settings.json). Consulta el
[índice de complementos](../README.md) para conocer el mecanismo y sus limitaciones.
