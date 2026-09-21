# Lista de verificación de exploración del legado

> **Ruta:** [Kit del equipo](../README.md) › [Etapa 1](README.md) › **Lista de verificación de exploración**

**Puerta obligatoria antes de la Etapa 2.** Esta lista de verificación garantiza que cada pareja haya leído los programas asignados y que las reglas candidatas sean trazables hasta el código heredado.

| Campo | Valor |
|---|---|
| **Público objetivo** | Todas las parejas; completar durante la Etapa 1 |
| **Prerrequisitos** | Acceso a `legacy-sifap/natural-programs/` y `adabas-ddms/` |
| **Tiempo estimado** | Se completa a lo largo de la etapa de 90 minutos |
| **Etapa** | Etapa 1: Arqueología |
| **Resultado esperado** | Matriz de lectura completa por pareja y criterios de finalización verificados |

> [!IMPORTANT]
> **Puerta obligatoria antes de la Etapa 2.** No se acepta ningún requisito EARS sin una referencia a un programa Natural o archivo DDM. Los requisitos greenfield (sin equivalente heredado) deben marcarse como `[GREENFIELD]` y justificarse por escrito en la especificación.

> [!WARNING]
> En la edición anterior de la inmersión, varios equipos omitieron la exploración del legado y escribieron especificaciones basándose únicamente en el resumen de modernización. Las especificaciones resultantes no preservaron las reglas de negocio reales de los 29 años de historia de SIFAP como Sistema de Fiscalización y Administración de Pagos. Esta puerta es obligatoria.

---

## 1. La regla de trazabilidad

Cada `REQ-ID` de `specs/<NNN>-<feature>/spec.md` necesita una línea `source_legacy:` que apunte a una de estas opciones:

- un miembro Natural, como un archivo `.NSP` o `.NSN`, en `01-archaeology/legacy-sifap/natural-programs/` (preferiblemente con un rango de líneas);
- un archivo `.ddm` específico en `01-archaeology/legacy-sifap/adabas-ddms/`;
- `[GREENFIELD]` con una justificación de una línea.

La CI rechaza los PR dirigidos a `develop` cuando algún `REQ-ID` carece de una línea `source_legacy:`. Los facilitadores realizan comprobaciones puntuales durante el traspaso H2 a las 15:00.

---

## 2. Los 15 programas Natural: quién lee qué

Cada pareja recibe tres programas. Cada programa debe tener un lector.

| Pareja | Programas que debe leer | Preguntas abiertas | Motivo |
|---|---|---|---|
| **1 · Visión** (PO + RE) | `CADBENEF.NSP`, `CADDEPEN.NSP`, `CADPROG.NSP` | `SIFAP-M-01` … `M-04` | Lógica de registro, las entidades centrales que se convierten en sujetos EARS. |
| **2 · Arquitectura** (EA + SA) | `BATCHPGT.NSP`, `BATCHREL.NSP`, `BATCHCON.NSP` | `SIFAP-M-05` … `M-08` | Los flujos por lotes revelan los límites de los módulos (contextos delimitados). |
| **3 · Implementación** (TL + Dev) | `CALCBENF.NSN`, `CALCCORR.NSP`, `CALCDSCT.NSP`\* | `SIFAP-M-09` … `M-12` | Los cálculos son donde residirá el código moderno, por lo que el equipo debe reproducirlos. |
| **4 · Calidad** (DBA + QA) | `VALBENEF.NSN`, `VALDOCS.NSP`, `VALELEG.NSN` | `SIFAP-M-13` … `M-16` | Las validaciones se convierten en pruebas y el DBA también mapea los campos DDM. |
| **5 · Operaciones** (DevOps + TW) | `CONSBENF.NSP`, `RELPGT.NSP`, `RELAUDIT.NSP` | `SIFAP-M-17` … `M-20` | Las rutas de lectura alimentan el glosario y el runbook. |

\* `CALCDSCT.NSP` es una **lectura de apoyo** para la Pareja 3: no contiene ninguna pregunta abierta canónica. Aun así, vale la pena preguntar por qué existe y quién lo llama.

> [!IMPORTANT]
> **Hay 20 preguntas abiertas canónicas, cuatro por pareja.** Este es el único objetivo numérico de la Etapa 1. Los identificadores y las áreas están en [`mysteries-checklist.md`](mysteries-checklist.md); regístralos en [`mysteries-found.md`](mysteries-found.md). Los hallazgos fuera de la lista cuentan como adicionales y **no** cambian el denominador.

### Lista de verificación para cada programa

Para cada programa asignado a tu pareja, registra suficientes notas de lectura para confirmar que lo examinaste:

- [ ] **Identificar el programa.** Registra su nombre, autor y año de la última modificación.
- [ ] **Mapear las entradas.** Registra qué DDM lee.
- [ ] **Mapear las salidas.** Registra en qué DDM escribe.
- [ ] **Registrar las llamadas.** Registra otros programas llamados mediante `CALLNAT`.
- [ ] **Catalogar reglas candidatas.** Cuando el programa contenga una regla pertinente para el alcance, regístrala en `business-rules-catalog.md` con `Programa de origem` y un rango de líneas.

> [!WARNING]
> Una fila sin `Programa de origem` no respalda un requisito EARS.

---

## 3. Los cuatro DDM: mapeo de campos

La Pareja 4 (DBA + QA) lidera. Todas las demás parejas contribuyen con revisiones.

| DDM | Responsable | Artefacto de destino en PostgreSQL |
|---|---|---|
| `BENEFIC.ddm` | Pareja 4 | <!-- definir a partir de la evidencia --> |
| `PAYMENT.ddm` | Pareja 4 | <!-- definir a partir de la evidencia --> |
| `SOCPROG.ddm` | Pareja 4 | <!-- definir a partir de la evidencia --> |
| `AUDIT.ddm` | Pareja 4 | <!-- definir a partir de la evidencia --> |

Revisa los DDM necesarios para la funcionalidad seleccionada. El mapeo completo de PostgreSQL corresponde a la planificación y la implementación; no es un prerrequisito para iniciar la especificación.

---

## 4. Registro de preguntas abiertas

Usa [`mysteries-checklist.md`](mysteries-checklist.md) para registrar preguntas abiertas sin anticipar respuestas. El registro es un catálogo de incertidumbres, no una clave de respuestas ni una fuente de reglas.

Registra en `mysteries-found.md` solo las preguntas que afectan al alcance. Cada entrada debe contener:

| Campo | Descripción |
|---|---|
| Pregunta abierta | El texto de la pregunta, sin una conclusión |
| Evidencia | `path:line` |
| Impacto | Efecto en el alcance |
| Hipótesis | Marcada explícitamente como no confirmada |
| Responsable | Persona o área que puede validarla |
| Estado | `open` / `awaiting human validation` / `closed after human validation` |

Una pregunta solo puede cerrarse o utilizarse como base para una regla después de una validación humana explícita respaldada por la evidencia registrada.

---

## 5. Verificación antes de iniciar la Etapa 2

Aproximadamente a las 13:50, un facilitador comprueba el trabajo de la pareja con esta matriz. Una fila roja bloquea el avance a la Etapa 2.

| Comprobación | Criterio de la puerta |
|---|---|
| Lectura asignada | Cada pareja confirmó que leyó los tres programas recibidos. |
| Catálogo de reglas | Cada regla candidata dentro del alcance tiene `Programa de origem` completado. |
| Alcance | El informe de descubrimiento identifica una funcionalidad pequeña y lo que se aplazó. |
| Preguntas abiertas | Las incertidumbres pertinentes se registraron sin convertirse en requisitos. |

---

## 6. Formato obligatorio de la Etapa 2

Escribe los requisitos EARS únicamente en `specs/<NNN>-<feature>/spec.md`, mediante Spec-Kit. Cada `REQ-ID` necesita un patrón EARS, criterios Given/When/Then y `source_legacy:`. No finalices un requisito hasta que el equipo confirme la fuente o la justificación greenfield.

---

## 7. Registro de cierre de H1 - 2026-09-10

El usuario solicitante autorizó las decisiones de alcance pendientes e informó
"foi feito o aceute de tudo" en la conversación de Copilot. Esta es la procedencia
de la aceptación humana registrada, no una afirmación de que el agente presenciara
el traspaso u obtuviera firmas individuales. El [informe de descubrimiento](discovery-report.md)
es el registro de alcance y aceptación autoritativo para este cierre.

| Puerta | Resultado del cierre | Evidencia |
|---|---|---|
| Lectura | Los 29 artefactos técnicos están cubiertos; la revisión del equipo fue aceptada según lo informado por el usuario solicitante | [Registro de lectura](reading-coverage.md) |
| Orígenes de las reglas | Los comportamientos seleccionados de los validadores tienen referencias a fuentes; ninguna hipótesis sin resolver se promovió a hecho | [Catálogo de reglas](business-rules-catalog.md) |
| Alcance | Se seleccionó la validación aislada de CPF/NIS; se aplazaron la integración con llamadores, el registro, la elegibilidad, los pagos, los informes, la migración y las operaciones | [Alcance aprobado](discovery-report.md#4-alcance-aprobado) |
| Preguntas abiertas | Las 41 tienen una disposición, un rol responsable y una puerta de reapertura; no se afirma que las preguntas históricas estén resueltas | [Registro de disposiciones](mysteries-found.md#h1-dispositions) |
| Verificación | Evidencia estática comprobada mediante validador y pruebas ejecutables; huellas conservadas | [Instantánea de evidencia](validation/evidence.json) |
| Aceptación receptora | Aceptación de H1 informada por el usuario solicitante; la liberación se limita a la especificación de la Etapa 2 de la funcionalidad seleccionada | [Registro de aceptación](discovery-report.md#6-verificación-y-aprobación) |

La conciliación de identificadores canónicos sigue siendo responsabilidad de la Pareja 1 y del facilitador antes de
informar cualquier puntuación canónica. La caracterización en tiempo de ejecución sigue siendo una puerta posterior;
este cierre no certifica falsamente ninguno de estos elementos. Ampliar la funcionalidad aceptada
reactiva la puerta de reapertura de la pregunta afectada.

---

### Continúa leyendo

| Anterior | Siguiente |
|---|---|
| [Guía de la Etapa 1](GUIDE.md)<br/><sub>Cronograma.</sub> | [Plantillas](templates/)<br/><sub>Modelos rellenables para los artefactos de la etapa.</sub> |

<sub>[Volver al índice del Kit del Equipo](../README.md)</sub>
