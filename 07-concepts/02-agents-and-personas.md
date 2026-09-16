# Agentes y personas — Las dos capas de contexto

> **Ruta:** [Kit del equipo](../README.md) › [Conceptos](00-README.md) › **Agentes y personas**

**Copilot Chat opera con dos capas de contexto al mismo tiempo: la persona, que define el rol individual de cada participante, y el agente de etapa, que define el enfoque compartido del equipo. Saber combinarlas es esencial para obtener respuestas pertinentes durante la inmersión.**

![Concepto 02](https://img.shields.io/badge/Concept-02-171717?style=flat-square) ![Se usa en todas las etapas](https://img.shields.io/badge/Used-All%20stages-737373?style=flat-square) ![Duración: 20 min](https://img.shields.io/badge/Duration-20%20min-A3A3A3?style=flat-square)

| Campo | Valor |
|---|---|
| **Público objetivo** | Todas las personas |
| **Prerrequisitos** | Ninguno: leer antes de la Etapa 1 |
| **Tiempo estimado** | 20 minutos |
| **Etapa** | Todas las etapas |
| **Resultado esperado** | Saber seleccionar un agente y una persona, y usarlos juntos en Copilot Chat |

---

## Concepto

La inmersión usa **dos primitivas que se combinan**, no dos agentes que compiten:

- **Habilidad de rol** — la responsabilidad que asumes personalmente. Vive en `.github/skills/` y se carga **automáticamente** cuando tu petición coincide con su descripción. Nunca la seleccionas.
- **Agente de etapa** — la fase en la que está todo el equipo. Lo seleccionas con `@name` una vez por etapa y permanece seleccionado.

Las capas coexisten por diseño. Mantienes el agente de etapa seleccionado todo el día y tu habilidad de rol se combina con él siempre que el trabajo requiera ese rol.

> [!IMPORTANT]
> Hay **cinco agentes**, no quince: los cuatro agentes de etapa más `@dba`. Cualquier otro rol del equipo es una habilidad, porque un rol recorre las cuatro etapas mientras que un agente marca una sola. El ciclo de vida de los datos es la excepción que confirma la regla: abarca todas las etapas, así que no puede vivir dentro de una. Consulta [ADR-0002](../docs/adr/0002-team-roles-as-skills-not-agents.md).

---

## Por qué importa

Sin un agente de etapa, cada integrante del equipo recibe respuestas con un enfoque diferente y la coherencia es imposible. Sin el conocimiento del rol, Copilot responde como un asistente genérico que no conoce tu responsabilidad ni sus límites.

Con ambas capas activas, Copilot sabe al mismo tiempo:

- **Quién pregunta** (límites del rol, procedimiento y puerta de calidad)
- **En qué contexto está el equipo** (Etapa 1: arqueología; Etapa 2: especificación; y así sucesivamente)

Los roles son habilidades porque una persona no cambia de rol entre etapas. Un diseño que te obligaba a volver a seleccionar tu rol en cada conversación —y después a volver a seleccionar el agente de etapa para recuperar el contexto de la fase— hacía que las dos capas pelearan por un mismo selector. Las habilidades eliminan por completo esa selección.

---

## Cómo se combinan

```mermaid
%%{init: {'theme':'neutral','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','primaryColor':'#F5F5F5','primaryTextColor':'#171717','primaryBorderColor':'#171717','lineColor':'#525252','secondaryColor':'#FFFFFF','tertiaryColor':'#FAFAFA','background':'#FFFFFF'}}}%%
flowchart LR
    classDef step fill:#F5F5F5,stroke:#171717,color:#171717
    classDef result fill:#FFFFFF,stroke:#171717,color:#171717,stroke-width:2px
    classDef muted fill:#FAFAFA,stroke:#A3A3A3,color:#404040

    P["Habilidad de rol<br/><sub>.github/skills/persona-*/<br/>se carga automáticamente por su descripción</sub>"]:::step
    A["Agente de etapa<br/><sub>@archaeologist | @architect<br/>@builder | @evolution | @dba</sub>"]:::step
    C["Copilot Chat<br/><sub>Respuesta orientada tanto por<br/>el rol COMO por la etapa actual</sub>"]:::result

    P --> C
    A --> C
```

---

## Capa 1 — Roles (se cargan automáticamente)

Cada participante cubre **dos roles** y mantiene ambos durante toda la inmersión. El perfil de referencia de cada uno está en [`05-personas/`](../05-personas/); el conocimiento operativo es la habilidad correspondiente en `.github/skills/`.

| Persona | Rol en la inmersión | Etapa de mayor actividad |
|---|---|---|
| **Responsable de Producto** | Define el alcance y valida los requisitos con el negocio | Etapas 1 y 2 |
| **Especialista en Requisitos** | Lee el sistema heredado y convierte las reglas a EARS | Etapas 1 y 2 |
| **Arquitecto Empresarial** | Proporciona la visión de todo el sistema (C4 L1 y L2) | Etapa 2 |
| **Arquitecto de Software** | Define contextos delimitados y contratos de API | Etapa 2 |
| **Líder Técnico** | Lidera las revisiones de PR y las decisiones de implementación | Etapas 3 y 4 |
| **Desarrollador** | Implementa código Java y Next.js | Etapa 3 |
| **DBA** | Modela datos, escribe migraciones y optimiza consultas | Etapa 3 |
| **Ingeniero de Calidad** | Escribe y valida pruebas de equivalencia | Etapa 3 |
| **Ingeniero DevOps** | Configura CI/CD, Terraform y Actions | Etapa 4 |
| **Redactor Técnico** | Documenta API, ADR y runbooks | Etapas 2 y 4 |

### Qué incluye cada rol

| Artefacto | Ubicación | Propósito |
|---|---|---|
| `PERSONA.md` | `05-personas/0X-name/` | Perfil del rol: responsabilidades, entregables y comandos de barra |
| `SKILL.md` | `.github/skills/persona-*/` | Los límites, el procedimiento y la puerta de calidad del rol; se carga automáticamente |
| `*.prompt.md` | `.github/prompts/` | Comandos de barra específicos del rol, vinculados al agente de etapa que gobierna su momento |
| `*.instructions.md` | `.github/instructions/` | Reglas aplicadas automáticamente a las rutas de archivo que coinciden |

> [!IMPORTANT]
> Lee tus dos archivos `PERSONA.md` antes de iniciar cualquier etapa. No seleccionas tu habilidad de rol: describe el trabajo y se carga. Los comandos de barra funcionan solo cuando el contexto del repositorio está cargado en Copilot Chat.

---

## Capa 2 — Agentes de etapa (kit compartido)

Al inicio de cada bloque de trabajo, todo el equipo selecciona el mismo agente de etapa en Copilot Chat. Esto garantiza que todos reciban respuestas con el mismo enfoque.

| Etapa | Agente | Enfoque temático | Roles líderes |
|---|---|---|---|
| Etapa 1 — Arqueología | [`@archaeologist`](../06-stage-agents/01-archaeologist/) | Lectura e interpretación de código Natural/Adabas heredado | Especialista en Requisitos, Redactor Técnico |
| Etapa 2 — Especificación | [`@architect`](../06-stage-agents/02-architect/) | Especificaciones EARS, ADR y modelo C4 | Arquitecto Empresarial, Arquitecto de Software |
| Etapa 3 — Implementación | [`@builder`](../06-stage-agents/03-builder/) | Código Java 21, JPA, Testcontainers y Next.js 15 | Desarrollador, DBA, Ingeniero de Calidad |
| Etapa 4 — Evolución | [`@evolution`](../06-stage-agents/04-evolution/) | Delegación al modo Agent, IaC y CI/CD | Ingeniero DevOps, Redactor Técnico |

### Diferencia práctica

| Sin un agente de etapa seleccionado | Con un agente de etapa seleccionado |
|---|---|
| Copilot responde en el contexto general del repositorio | Copilot adopta el enfoque de la etapa actual |
| Cada persona recibe respuestas con énfasis diferentes | El equipo recibe respuestas coherentes entre sí |
| Puede sugerir acciones inadecuadas para el momento (por ejemplo, código en la Etapa 1) | Se mantiene dentro del alcance de la etapa actual |

---

## Cómo seleccionarlos

### Habilidad de rol

No la seleccionas. Describe el trabajo con tus propias palabras y la habilidad que corresponda se carga a partir de su `description`. Preguntarle a `@builder` "¿dónde están nuestros huecos de cobertura?" carga el rol de QA sin ninguna selección.

Para forzar un rol concreto, nómbralo: "usa la habilidad `persona-qa-engineer`".

### Agente de etapa

1. Al inicio de cada etapa, la persona facilitadora anuncia qué agente usará el equipo.
2. Cada participante selecciona ese agente en Copilot Chat y lo deja seleccionado.
3. Seleccionar otro agente **sustituye** al activo; los agentes no se acumulan. Las habilidades de rol siguen cargándose en el agente que esté activo.
4. Un prompt puede seleccionar su propio agente mediante `agent:`; conserva los límites de lectura y escritura de la etapa actual.

### La excepción transversal

`@dba` es un agente, no una habilidad, porque el ciclo de vida de los datos recorre las cuatro etapas y tiene prompts con alcance de herramientas. Selecciónalo cuando el trabajo sea migración de datos, conciliación o auditoría de consultas, y después vuelve al agente de etapa.

---

## Ejemplo de SIFAP

**Escenario:** eres el Especialista en Requisitos en la Etapa 2. El equipo acaba de completar la Etapa 1.

```
1. La persona facilitadora anuncia: "Seleccionen @architect en el chat."

2. Seleccionas @architect.
   Resultado: Copilot Chat ahora orienta las respuestas
   al contexto de especificación y arquitectura.

3. Usas el modo Ask para pedir orientación:
   "@architect, ¿cuál es el orden recomendado para especificar
   las reglas de business-rules-catalog.md?"

4. A partir de la respuesta, ejecutas el comando de barra de tu rol:
   /ears-convert BR-042: <regla de cálculo del beneficio>
   Usa CALCPGTO.NSN#L120-L198 como source_legacy.

5. El requisito EARS incluye un REQ-ID y source_legacy.
   La CI valida la trazabilidad en la PR.
```

---

## Errores comunes y cómo evitarlos

| Síntoma | Causa | Corrección |
|---|---|---|
| Copilot sugiere código durante la Etapa 1 | Agente de etapa incorrecto o ausente | Selecciona `@archaeologist` y confírmalo con el equipo |
| El comando de barra no se reconoce | La ventana de Copilot se abrió fuera de la raíz del repositorio | Vuelve a abrir VS Code en la raíz del repositorio |
| Respuestas incoherentes entre integrantes del equipo | Cada persona seleccionó un agente diferente | Confirma el agente activo al inicio de cada etapa |
| El conocimiento del rol nunca aparece | La petición era demasiado vaga para coincidir con la descripción de una habilidad | Describe el trabajo o nombra la habilidad: "usa la habilidad `persona-qa-engineer`" |
| Buscas `@product-owner` en el selector | Los roles pasaron a ser habilidades; solo las etapas y `@dba` son agentes | Mantén el agente de etapa seleccionado y describe el trabajo del rol |

---

## Lista de verificación de activación

- [ ] **Lee los dos archivos `PERSONA.md` que tienes asignados.** Encuéntralos en `05-personas/`.
- [ ] **Prueba un comando de barra de persona** en Copilot Chat para confirmar que está activa.
- [ ] **Al inicio de cada etapa, selecciona el agente correcto** junto con el resto del equipo.
- [ ] **Confirma el agente activo antes de plantear preguntas técnicas críticas.**

---

## Referencias

- [Lista completa de personas](../05-personas/OVERVIEW.md)
- [Agentes de etapa](../06-stage-agents/)
- [Ficha de los 3 modos de Copilot](../09-cheat-sheets/copilot-3-modes.md)

---

### Sigue leyendo

| Anterior | Siguiente |
|---|---|
| [Desarrollo guiado por especificaciones](01-spec-driven-development.md)<br/><sub>Por qué especificar antes de programar y el ciclo de Spec-Kit.</sub> | [Glosario visual](03-visual-glossary.md)<br/><sub>Más de 30 términos con definición, ejemplo de SIFAP y referencia.</sub> |

<sub>[Volver al índice del kit](../README.md)</sub>
