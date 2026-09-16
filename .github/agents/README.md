# Índice de agentes

Este directorio contiene los agentes personalizados de GitHub Copilot del taller: **5** en total, cada uno en su propio `<name>.agent.md`.

> [!NOTE]
> Copilot descubre los archivos `*.agent.md` en `.github/agents/`. Invoca un agente por su `name` con `@<name>` (por ejemplo, `@archaeologist`). El `name` también vincula los prompts: un archivo `*.prompt.md` selecciona su agente mediante la clave `agent:` del frontmatter, así que el identificador de un agente es un contrato, no una etiqueta.

## El modelo de dos capas

El kit separa **cuándo** trabajas de **qué papel** desempeñas.

| Capa | Primitiva | Cómo se carga | Qué responde |
|---|---|---|---|
| **Etapa**: la fase en la que está todo el equipo | Agente, invocado con `@name` | Lo seleccionas de forma deliberada, una vez por etapa | Una etapa es un ritual compartido, con inicio, definición de terminado y traspaso |
| **Papel**: la responsabilidad que llevas tú | Habilidad, en [`../skills/`](../skills/) | Se carga sola a partir de su `description` | Llevas tu papel a todas las etapas; nadie debería tener que acordarse de volver a seleccionarlo |

Una excepción sigue siendo agente: el **`dba`**. El ciclo de vida de los datos
atraviesa las cuatro etapas en lugar de vivir dentro de una sola, así que no puede
ser un agente de etapa, y posee prompts con alcance de herramientas que una
habilidad no puede vincular. Todos los demás papeles del equipo son habilidades.

> [!TIP]
> Mantén seleccionado el agente de la etapa durante todo el día y deja que la
> habilidad de tu papel se componga con él. Seleccionar `@builder` y pedir huecos
> de cobertura carga el papel de QA por sí solo.

## Agentes de etapa

Cuatro agentes secuenciales, uno por etapa del taller. Se encadenan mediante la clave `handoffs:` del frontmatter: `archaeologist -> architect -> builder` traspasan al siguiente; el agente terminal de la etapa 4 (`evolution`) no tiene sucesor.

| Etapa | Agente | Invocación | Prompts vinculados | Descripción |
| --- | --- | --- | --- | --- |
| Etapa 1 | [`archaeologist`](archaeologist.agent.md) | `@archaeologist` | 5 | Lee código heredado Natural/Adabas, extrae reglas de negocio, mapea dependencias y registra preguntas pendientes |
| Etapa 2 | [`architect`](architect.agent.md) | `@architect` | 16 | Define contextos delimitados, escribe especificaciones EARS, genera ADR y diseña una arquitectura de monolito modular |
| Etapa 3 | [`builder`](builder.agent.md) | `@builder` | 19 | Traduce Natural a Java, genera JPA a partir de FDT, escribe pruebas de equivalencia y construye REST + Next.js |
| Etapa 4 | [`evolution`](evolution.agent.md) | `@evolution` | 16 | Escribe incidencias de GitHub para el agente de codificación, revisa PR generadas por IA, cierra el arco con una capacidad greenfield y valida CI/IaC |

## Agente transversal

| Agente | Invocación | Prompts vinculados | Descripción |
| --- | --- | --- | --- |
| [`dba`](dba.agent.md) | `@dba` | 4 | Descubrimiento de datos en Adabas, preparación del origen, migración y conciliación a PostgreSQL, evolución segura del esquema y auditoría de consultas basada en evidencia |

## Habilidades que sustituyeron a los agentes de persona

Nueve agentes de persona y tres especialistas se convirtieron en habilidades. Los
comandos de barra no cambiaron; solo cambió el agente que los aloja.

| Agente anterior | Ahora esta habilidad | Los prompts pasaron a |
| --- | --- | --- |
| `product-owner` | [`persona-product-owner`](../skills/persona-product-owner/SKILL.md) | `@architect`, y `@evolution` para la aceptación |
| `requirements-engineer` | [`persona-requirements-engineer`](../skills/persona-requirements-engineer/SKILL.md) | `@architect` |
| `enterprise-architect` | [`persona-enterprise-architect`](../skills/persona-enterprise-architect/SKILL.md) | `@architect` |
| `software-architect` | [`persona-software-architect`](../skills/persona-software-architect/SKILL.md) | `@architect` |
| `tech-lead` | [`persona-technical-lead`](../skills/persona-technical-lead/SKILL.md) | `@builder` |
| `implementer` | [`persona-developer`](../skills/persona-developer/SKILL.md) | `@builder` |
| `qa-engineer` | [`persona-qa-engineer`](../skills/persona-qa-engineer/SKILL.md) | `@builder` |
| `devops-engineer` | [`persona-devops-engineer`](../skills/persona-devops-engineer/SKILL.md) | `@evolution` |
| `tech-writer` | [`persona-tech-writer`](../skills/persona-tech-writer/SKILL.md) | `@evolution` |
| `se-ux-ui-designer` | [`ux-research-design`](../skills/ux-research-design/SKILL.md) | no tenía prompts |
| `expert-react-frontend-engineer` | [`react-nextjs-frontend`](../skills/react-nextjs-frontend/SKILL.md) | no tenía prompts |
| `java-mcp-expert` | [`java-mcp-server-generator`](../skills/java-mcp-server-generator/SKILL.md) | no tenía prompts |

La justificación y los compromisos asumidos están registrados en el [ADR-0002](../../docs/adr/0002-team-roles-as-skills-not-agents.md).

## Propiedad de los prompts

Los 60 prompts de [`../prompts/`](../prompts/) se vinculan a un agente mediante su clave `agent:`:

- Los **60** apuntan a uno de los **5** agentes anteriores; ningún prompt se quedó en el agente integrado genérico `agent: "agent"`. Los recuentos por agente están en las columnas **Prompts vinculados**.
- Un prompt cuyo trabajo pertenece a un papel del equipo abre su cuerpo cargando la habilidad de ese papel, de modo que el conocimiento del papel viaja junto con la tarea.

Recalcula los recuentos con `grep -h '^agent:' ../prompts/*.prompt.md | sort | uniq -c`.

## Regla de mantenimiento

- Renombrar un agente rompe en silencio **todos** los prompts vinculados a él mediante `agent:`; renombra el agente y todas sus vinculaciones a la vez y vuelve a ejecutar el validador.
- `description` es la única clave del frontmatter que la puerta exige estrictamente; `handoffs` es exclusiva de los agentes de etapa y solo cuando existe una etapa siguiente.
- Añadir un agente nuevo exige un motivo que el modelo de dos capas no cubra ya. Un **papel** nuevo es una habilidad; una **fase** nueva es un agente.
- Las secciones obligatorias del cuerpo y el esquema completo están definidos en [`../PRIMITIVE-STANDARD.md`](../PRIMITIVE-STANDARD.md) y los verifica [`../scripts/validate-copilot-primitives.py`](../scripts/validate-copilot-primitives.py).
- Cuando añadas un agente, incluye su fila en la capa correcta y, si un prompt debe invocarlo, define el `agent:` de ese prompt con este `name`.
