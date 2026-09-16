# ADR-0002: los roles de equipo son habilidades; solo las etapas y el ciclo de vida de los datos son agentes

> **Ruta:** [Kit del equipo](../../README.md) › [Documentación](../README.md) › [ADR](README.md) › **ADR-0002**

| Campo | Valor |
|---|---|
| **Estado** | accepted |
| **Fecha** | 2026-09-15 |
| **Autores** | Mantenedores del kit |
| **Sustituye a** | N/A |

---

## Contexto

El kit incluía **17 agentes**: 4 agentes de etapa, 10 agentes de persona y 3
especialistas de profundidad. Dos de esos grupos hacían trabajos distintos bajo una
misma primitiva.

Una **etapa** es una fase en la que todo el equipo entra y de la que sale junto. Tiene
un inicio, una definición de terminado y un traspaso a la etapa siguiente.
Seleccionarla deliberadamente es precisamente la clave: la selección *es* el ritual.

Un **rol** es una responsabilidad que una persona arrastra por todas las etapas. El
Responsable de Producto no deja de ser Responsable de Producto cuando empieza la
Etapa 3. Y, sin embargo, el diseño basado en agentes de persona obligaba a esa
persona a volver a seleccionar `@product-owner` en cada conversación, y a volver a
seleccionar después el agente de etapa para recuperar el contexto de la etapa. Las
dos capas competían por un único selector en lugar de componerse.

De ahí se derivaban tres costes concretos:

1. **Carga del selector.** Diecisiete entradas para una inmersión de cinco personas y ocho horas.
2. **Carga didáctica.** Existían tres documentos distintos para explicar por qué dos capas «no son duplicados», señal fiable de que lo equivocado era la abstracción, no la documentación.
3. **Peso muerto.** Los tres agentes especialistas eran dueños de **cero** prompts. Ya eran conocimiento puro, vestido con el frontmatter de un agente.

Las habilidades resuelven directamente la mitad del rol: se cargan a partir de su
`description` mediante coincidencia semántica, de modo que el conocimiento llega sin
un paso de selección y se compone con el agente que esté activo.

Hay un rol que no encaja en la regla. El **DBA** es dueño del ciclo de vida de los
datos, que la matriz de personas marca como `Responsable de datos` en las **cuatro**
etapas y que posee prompts delimitados por herramienta (`persona-dba-migration`,
`persona-dba-query-audit`, `postgresql-code-review`, `postgresql-optimization`). Es
transversal por definición, así que no puede plegarse dentro de un agente de etapa, y
sus prompts necesitan un destino de vinculación que solo un agente proporciona.

## Decisión

Mantener **cinco agentes**: los cuatro agentes de etapa (`archaeologist`, `architect`,
`builder`, `evolution`) más `dba`.

Convertir en habilidades, dentro de `.github/skills/`, los nueve agentes de persona
restantes y los tres especialistas. Revincular cada prompt huérfano al agente de etapa
que es dueño del momento en que se usa ese prompt, y abrir el cuerpo de cada prompt
revinculado cargando la habilidad de rol que aporta su ámbito, su procedimiento y su
puerta de calidad.

La regla que rige las primitivas futuras: **una fase nueva es un agente; un rol nuevo
es una habilidad.**

## Alternativas consideradas

| Alternativa | Por qué se rechazó |
|---|---|
| Mantener los 17 agentes | Conserva todos los costes anteriores y mantiene dos primitivas compitiendo por un único selector. |
| Ocultar las personas con `user-invocable: false` | Es barato y reversible, y sí descongestiona el selector, pero el conocimiento sigue sin componerse con el agente activo, que es el defecto real. Útil como prueba, no como destino. |
| Convertir también el DBA y eliminar su agente | El ciclo de vida de los datos abarca las cuatro etapas y posee cuatro prompts delimitados por herramienta. Plegarlo dentro de una sola etapa tergiversaría cuándo ocurre el trabajo. |
| Fundir los prompts de persona dentro del cuerpo de los agentes de etapa | Destruye los comandos de barra, que son la parte que los participantes realmente usan. |

## Consecuencias

- **Más fácil:** cinco entradas en el selector; el conocimiento de rol llega sin pedirlo; el modelo de dos capas necesita una tabla en lugar de tres documentos; doce primitivas menos que mantener sincronizadas.
- **Más difícil:** quien quiera el contexto completo de un rol bajo demanda debe nombrarlo (`persona-qa-engineer`) en lugar de mencionarlo con `@`. La coincidencia de habilidades es semántica, así que una `description` que se desalinee en silencio degrada la carga: ahora las descripciones pesan más y se revisan en consecuencia.
- **Riesgos:** 37 prompts cambiaron su vínculo `agent:` en un solo commit. Una aplicación parcial haría fallar el gate `copilot-primitives`, que es la red de seguridad prevista.
- **Mitigaciones:** el gate valida la integridad `prompt -> agent` y la igualdad entre el `name` de la habilidad y su directorio en cada PR; [`.github/agents/README.md`](../../.github/agents/README.md) recoge la correspondencia entre antiguos agentes y habilidades, de modo que una referencia obsoleta es rastreable.

## Relaciones

- REQ-ID: N/A
- ADR: [ADR-0001](0001-agent-instructions-single-source-of-truth.md)
- Archivos de instrucciones: [`.github/PRIMITIVE-STANDARD.md`](../../.github/PRIMITIVE-STANDARD.md), [`.github/instructions/agent-skills.instructions.md`](../../.github/instructions/agent-skills.instructions.md)

## Referencias

- Documentación de GitHub — Acerca de la personalización de respuestas de GitHub Copilot: <https://docs.github.com/en/copilot/concepts/response-customization>
- Documentación de GitHub — Compatibilidad con distintos tipos de instrucciones personalizadas: <https://docs.github.com/en/copilot/reference/custom-instructions-support>

---

### Sigue leyendo

| Anterior | Siguiente |
|---|---|
| [ADR-0001](0001-agent-instructions-single-source-of-truth.md)<br/><sub>Fuente única de verdad para las instrucciones de agentes.</sub> | [ADR — Índice](README.md)<br/><sub>Índice de decisiones registradas.</sub> |

<sub>[Volver al índice del kit](../../README.md)</sub>
