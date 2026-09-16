# Etapa 4 — Evolución con agentes (40 min)

> **Ruta:** [Kit del equipo](../README.md) › [Etapa 4](README.md) › **GUÍA**

**Esta guía conduce a la Pareja 5 en la experimentación con el modo Agent de GitHub Copilot: escribir una Issue bien estructurada, delegarla al agente, revisar la PR resultante y registrar evidencia honesta de lo que funcionó.**

![Etapa 4](https://img.shields.io/badge/Stage-4%20%C2%B7%20Evolution-171717?style=flat-square) ![Duración: 40 min](https://img.shields.io/badge/Duration-40%20min-737373?style=flat-square) ![Horario: 16:10–16:50](https://img.shields.io/badge/Time-16%3A10--16%3A50-A3A3A3?style=flat-square)

| Campo | Valor |
|---|---|
| **Público objetivo** | La Pareja 5 (DevOps + Redactor Técnico) lidera; la Pareja 3 colidera la revisión técnica |
| **Prerrequisitos** | Transición H3 recibida; prototipo funcional de la Etapa 3; comando de build conocido |
| **Tiempo estimado** | 40 min |
| **Etapa** | Etapa 4 — Evolución |
| **Resultado esperado** | Issue creada, delegación registrada e informe de experiencia completado |

> [!NOTE]
> Horario oficial: 16:10–16:50 en [`00-TEAM-FLOW.md`](../00-TEAM-FLOW.md). La Pareja 5 lidera y la Pareja 3 colidera la revisión técnica.

---

## Concepto: modo Agent de GitHub Copilot

El modo Agent de GitHub Copilot permite delegar trabajo de forma autónoma. Proporcionas una Issue con suficiente contexto y el agente lee el repositorio, escribe código, crea pruebas y abre una pull request.

**Por qué importa:** el agente no inventa requisitos. Lee lo que escribiste en la Issue y en `spec.md`. Si la Issue es vaga, la PR será vaga. Si la Issue es precisa, la PR tiene posibilidades de aprobarse sin cambios importantes.

**Diferencias entre los modos de Copilot:**

| Modo | Cuándo usarlo | Control humano |
|---|---|---|
| **Ask** | Preguntas, explicaciones y consultas específicas | Total |
| **Plan** | Planificar un cambio antes de ejecutarlo | Alto |
| **Agent** | Delegar una tarea bien definida con autonomía | Revisión posterior a la ejecución |

**Ciclo Issue → Agente → PR → Revisión:**

```mermaid
%%{init: {'theme':'neutral','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','primaryColor':'#F5F5F5','primaryTextColor':'#171717','primaryBorderColor':'#171717','lineColor':'#525252','secondaryColor':'#FFFFFF','tertiaryColor':'#FAFAFA','background':'#FFFFFF'}}}%%
flowchart LR
    classDef step fill:#F5F5F5,stroke:#171717,color:#171717
    classDef result fill:#FFFFFF,stroke:#171717,color:#171717,stroke-width:2px
    classDef muted fill:#FAFAFA,stroke:#A3A3A3,color:#404040

    A["Issue bien estructurada<br/>(REQ-ID + criterios)"]:::step --> B["Copilot Agent<br/>lee el repositorio"]:::step
    B --> C["PR abierta<br/>por el agente"]:::step
    C --> D["Revisión humana<br/>(Pareja 3 + Pareja 5)"]:::step
    D --> E["Integrar en develop<br/>o definir el siguiente paso"]:::result
    D --> F["Cambios manuales<br/>si son necesarios"]:::muted
    F --> D
```

---

## Concepto: IaC con Terraform y CI/CD con GitHub Actions

**Terraform** es la herramienta de infraestructura como código (IaC) usada en esta inmersión. Describe recursos de Azure (App Service, PostgreSQL y Key Vault) en archivos `.tf` y los crea de forma repetible y auditable.

> [!CAUTION]
> Nunca ejecutes `terraform apply` durante la inmersión. Valida con `terraform plan` y documenta el resultado. El aprovisionamiento real de infraestructura queda fuera del alcance de la inmersión.

**GitHub Actions** es el motor de CI/CD. Un pipeline bien configurado valida automáticamente cada PR: compila, ejecuta pruebas, verifica la trazabilidad (la presencia de `source_legacy:`) y, opcionalmente, despliega.

---

## Objetivo

Experimenta con una delegación pequeña y deja evidencia honesta del resultado. Esta etapa no promete que un agente abra una PR, que se cree Terraform ni que se realice una integración antes de la demo.

---

## Concepto: cerrar el arco con algo que el legado no podía hacer

Las Etapas 1 a 3 demuestran que el sistema moderno se comporta como el antiguo.
Eso es necesario y no es el objetivo. Una migración que solo reproduce el
comportamiento de 1997 ha empleado un día en llegar adonde la organización ya
estaba.

La Etapa 4 añade la mitad que falta del argumento: **una capacidad que el sistema
heredado no podía ofrecer**, entregada con evidencia, en el tiempo restante.

| Etapa | Pregunta que responde | Qué demuestra |
|---|---|---|
| 1 — Arqueología | ¿Qué hace realmente el sistema? | El equipo lee evidencia en lugar de suponer |
| 2 — Especificación | ¿Qué preservamos y qué cambiamos deliberadamente? | El comportamiento es trazable hasta una fuente |
| 3 — Implementación | ¿El sistema nuevo se comporta como el antiguo? | Equivalencia sobre los datos migrados |
| **4 — Evolución** | **¿Qué es posible ahora que antes no lo era?** | **La modernización compró algo** |

La regla que mantiene esto honesto: una capacidad es greenfield solo cuando el
equipo puede **señalar qué la impedía**. Una pantalla fija de 24x80, una ruta de
salida exclusivamente batch, un patrón de acceso por una sola clave, el ancho de
un campo: una restricción que alguien leyó realmente en el corpus. «Los
mainframes son antiguos» no es evidencia, y el agente lo rechaza.

La puerta de trazabilidad ya contempla esto. Un requisito sin equivalente en el
legado se escribe como `source_legacy: [GREENFIELD]` **más una justificación
escrita**; sin la justificación, la CI rechaza la PR igual que si faltara la
fuente. La vía de escape es estrecha a propósito.

> [!WARNING]
> Una capacidad, deliberadamente pequeña. Este paso nunca debilita un requisito
> respaldado por el legado para caber en el reloj. Una capacidad delimitada,
> escrita como requisito y explícitamente aplazada es un resultado válido y
> honesto.

---

## Cronograma

| Horario | Actividad | Resultado |
|---|---|---|
| 16:10–16:15 | Recibir la transición H3, confirmar el build y elegir el elemento de la Etapa 4: una capacidad que el sistema heredado no podía ofrecer o un pendiente pequeño cuando ningún candidato tenga una restricción citable. | Alcance seguro para delegar o registrar en el backlog. |
| 16:15–16:25 | Delimitar el elemento con [`/greenfield-feature`](../.github/prompts/stage-evolution-greenfield-feature.prompt.md) cuando sea comportamiento nuevo y, después, escribir la Issue con contexto, REQ-ID, ruta de la funcionalidad, criterios verificables, elementos fuera del alcance y método de prueba. | Requisito escrito; Issue creada o borrador listo para crearla. |
| 16:25–16:35 | Delegar a Copilot Agent, si está disponible, y observar el estado inicial. | Delegación registrada sin esperar la implementación completa. |
| 16:35–16:45 | Si existe una PR, realizar una revisión humana. De lo contrario, registrar el estado y preparar una revisión posterior a la inmersión. | Comentarios de revisión o un siguiente paso explícito. |
| 16:45–16:50 | Actualizar el informe de experiencia e informar al equipo para la demo. | Relato basado en hechos de lo que funcionó, falló o sigue pendiente. |

Usa [`../.github/prompts/stage-evolution-write-github-issue.prompt.md`](../.github/prompts/stage-evolution-write-github-issue.prompt.md) como lista de verificación para redactar. No pidas al agente que invente requisitos, arquitectura, fuentes del legado ni criterios de aceptación faltantes.

---

## Paso a paso

- [ ] **Recibe la transición H3.** Confirma el estado del build e identifica un pendiente pequeño y bien delimitado.
- [ ] **Elige el elemento de la Etapa 4.** Prefiere una capacidad que el sistema heredado no podía ofrecer y cuya restricción bloqueante el equipo pueda citar en el corpus. Recurre a un pendiente cuando ningún candidato cumpla.
- [ ] **Delimita primero un elemento greenfield.** Ejecuta `/greenfield-feature` para reducirlo y escribe un `REQ-NNN` con `source_legacy: [GREENFIELD]` más su justificación, que la puerta de trazabilidad exige.
- [ ] **Escribe la Issue.** Usa la lista de verificación de `.github/prompts/stage-evolution-write-github-issue.prompt.md`.
- [ ] **Verifica que la Issue incluya:** REQ-ID con entradas `source_legacy:` existentes en `spec.md`, criterios de aceptación verificables, alcance limitado y un método de prueba.
- [ ] **Delega a Copilot Agent.** Registra la hora de inicio y observa el estado inicial.
- [ ] **Revisa la PR**, si está disponible, siguiendo los criterios de abajo.
- [ ] **Registra lo ocurrido** en el informe de experiencia, independientemente del resultado.
- [ ] **Informa al equipo** del estado para la demo.

---

## Límites de alcance

> [!IMPORTANT]
> Estos límites garantizan que la inmersión termine con evidencia real, no con promesas.

- La Issue referencia `specs/<NNN>-<feature>/spec.md`, `plan.md` y `tasks.md` cuando el pendiente proviene de una funcionalidad especificada.
- **Como máximo una** capacidad greenfield, deliberadamente pequeña, con una restricción del legado citable y un requisito `[GREENFIELD]` justificado. Una segunda es una issue del backlog.
- Un elemento greenfield nunca debilita un requisito respaldado por el legado para caber en el reloj.
- Cada rama `impl/<NNN>-<feature>` parte de `develop` y abre una PR hacia `develop`; no existe una rama `stage`.
- Revisa cada PR del agente como una PR humana. No la integres automáticamente.
- CI/CD y Terraform son opcionales durante este intervalo. Valida o documenta lo que ya exista. No crees infraestructura solo para cumplir una meta.

> [!CAUTION]
> Nunca ejecutes `terraform apply` durante la inmersión.

---

## Revisión rápida de PR

Antes de aprobar una PR generada por el agente, confirma:

- [ ] El alcance sigue limitado a la Issue y los REQ-ID referenciados.
- [ ] Los requisitos y las entradas `source_legacy:` referenciados ya existen en `spec.md`.
- [ ] Se atendieron las pruebas, la validación de entradas y la documentación cuando correspondía.
- [ ] No hay secretos, dependencias sin una decisión ni cambios fuera del alcance.
- [ ] La PR tiene como destino `develop` y recibió una revisión por pares.

---

## Criterios de finalización

- [ ] Se creó una Issue pequeña o se dejó como borrador revisable.
- [ ] Si el elemento fue una capacidad greenfield, su `REQ-NNN` lleva `source_legacy: [GREENFIELD]` con una justificación que nombra una restricción del legado citable; si se aplazó, se registró el motivo.
- [ ] Se registró el resultado de la delegación (PR, ejecución en curso, fallo o falta de disponibilidad) sin promesas.
- [ ] Una PR disponible recibió revisión humana; si no existe una PR, se registró un siguiente paso.
- [ ] Se completó el informe de experiencia.
- [ ] Se comunicó el estado de CI/IaC para la demo sin ejecutar `terraform apply`.

---

## Referencias

- [Informe de experiencia del equipo](agent-experience-report.md)
- [Plantilla del informe](templates/agent-experience-report.template.md)
- [Agente de etapa @evolution](../06-stage-agents/04-evolution/README.md)
- [Ficha: 3 modos de Copilot](../09-cheat-sheets/copilot-3-modes.md)

---

### Sigue leyendo

| Anterior | Siguiente |
|---|---|
| [Etapa 3 — Implementación](../03-implementation/GUIDE.md)<br/><sub>15:00–16:10 · Java 21 + Spring Boot + Next.js, con pruebas.</sub> | [Informe de experiencia](agent-experience-report.md)<br/><sub>Complétalo al final de la etapa.</sub> |

<sub>[Volver al índice del kit](../README.md)</sub>
