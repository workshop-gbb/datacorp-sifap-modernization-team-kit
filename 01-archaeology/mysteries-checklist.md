# Lista de verificación de preguntas abiertas: Etapa 1

> **Ruta:** [Kit del equipo](../README.md) › [Etapa 1](README.md) › **Lista de verificación de preguntas abiertas**

**Traza las incertidumbres antes de la Etapa 2.** Esta lista de verificación garantiza que cada pregunta abierta se registre con evidencia, una hipótesis marcada como no confirmada y un responsable identificado.

| Campo | Valor |
|---|---|
| **Público objetivo** | Todas las parejas; completar durante la Etapa 1 |
| **Prerrequisitos** | Leer los programas asignados |
| **Etapa** | Etapa 1: Arqueología |
| **Resultado esperado** | Una lista de preguntas sin respuesta, con trazabilidad y responsable |

> [!IMPORTANT]
> **Puerta de trazabilidad.** Una pregunta permanece abierta hasta recibir una validación humana explícita respaldada por evidencia. No puede convertirse en respuesta, regla o requisito sin esa validación.

---

## El denominador es 20

SIFAP, el Sistema de Fiscalización y Administración de Pagos, contiene **20 preguntas abiertas canónicas**: reglas de negocio, contradicciones y decisiones que nunca se documentaron y solo existen en el código. Hay **cuatro por pareja**, siguiendo la progresión de **dos Obvias + una Media + una Difícil**.

| Regla | Valor |
|---|---|
| Total de preguntas abiertas canónicas del grupo | **20** (`SIFAP-M-01` … `SIFAP-M-20`) |
| Por pareja | **4** |
| Pareja completa | 4 de 4 |
| Grupo completo | **≥16 de 20**, sin ninguna pareja por debajo de 2 |

> [!NOTE]
> **Por qué usar un número fijo.** Sin un denominador, cada pareja informó una cantidad diferente después de leer exactamente el mismo material, con una variación de más de 30 elementos según la granularidad de la agregación y la cantidad de artefactos que abrió cada persona. El denominador **no cambia**: los hallazgos fuera de la lista son **adicionales** reconocidos en la retrospectiva, pero no sustituyen una pregunta abierta canónica faltante, y los facilitadores no crean identificadores canónicos durante la inmersión.

Ocho de las 20 tienen **dos caras**: solo cuentan con ambas piezas de evidencia (código **y** DDM, o código **y** documento heredado). Es obligatorio comparar las fuentes.

### Dónde buscar por pareja

Las etiquetas indican el **área** de la pregunta abierta, nunca el hallazgo.

| Pareja | Dominio | Identificadores | Programas |
|---|---|---|---|
| 1 | Registro | `M-01` … `M-04` | `CADBENEF`, `CADDEPEN`, `CADPROG` |
| 2 | Procesamiento por lotes | `M-05` … `M-08` | `BATCHPGT`, `BATCHREL`, `BATCHCON` |
| 3 | Cálculo | `M-09` … `M-12` | `CALCBENF`, `CALCCORR`, `CALCDSCT`\* |
| 4 | Validación | `M-13` … `M-16` | `VALBENEF`, `VALDOCS`, `VALELEG` |
| 5 | Consultas e informes | `M-17` … `M-20` | `CONSBENF`, `RELPGT`, `RELAUDIT` |

\* `CALCDSCT.NSP` es una lectura de apoyo para la Pareja 3. No contiene ninguna pregunta abierta canónica, pero vale la pena preguntar por qué existe.

> [!TIP]
> **Si llevas más de 40 minutos atascado, pide una pista al facilitador.** Una pista no cuesta puntos; seguir atascado te deja fuera del ejercicio.

---

## Para cada pregunta abierta

- [ ] La pregunta está registrada sin respuesta ni conclusión.
- [ ] La evidencia contiene `path:line`.
- [ ] El impacto está registrado.
- [ ] La hipótesis está marcada explícitamente como **no confirmada**.
- [ ] Se identifica una persona o área responsable.
- [ ] El estado está registrado.

---

## Estructura del registro

| Pregunta abierta | Evidencia (`path:line`) | Impacto | Hipótesis (no confirmada) | Persona/área responsable | Estado |
|---|---|---|---|---|---|
| <!-- completar --> | <!-- completar: path:line --> | <!-- completar --> | <!-- completar: no confirmada --> | <!-- completar --> | <!-- completar: open / awaiting human validation / closed after human validation --> |

---

## Tabla de puntuación de la pareja

Completa esta tabla con los identificadores de tu pareja (por ejemplo, la Pareja 2 completa de `M-05` a `M-08`).

| Identificador canónico | Encontrado | Registrado en `mysteries-found.md` |
|---|---|---|
| `SIFAP-M-__` | [ ] | [ ] |
| `SIFAP-M-__` | [ ] | [ ] |
| `SIFAP-M-__` | [ ] | [ ] |
| `SIFAP-M-__` | [ ] | [ ] |

**Hallazgos adicionales:** <!-- enumerar aquí; no cambian el denominador -->

---

## Métodos para encontrar preguntas abiertas

Ninguno de estos consejos revela un hallazgo. Todos son técnicas reutilizables para leer código heredado.

1. **Lee los comentarios antes que el código.** En un código de 29 años, un comentario suele ser el único lugar donde alguien intentó explicar el *porqué*. Un comentario con nombre y fecha es especialmente valioso.
2. **Lee la cabecera del programa.** Líneas como `* CHANGED: yyyy-mm-dd - NAME - reason` cuentan la historia del sistema en orden cronológico.
3. **Compara el código con la documentación.** Cuando `legacy-docs/` y el código no coinciden, has encontrado algo.
4. **Compara el código con el DDM.** El tipo, el tamaño y el dominio de valores deben coincidir entre el programa y `adabas-ddms/`, pero no siempre es así.
5. **Busca literales numéricos.** Cada número sin explicar en un cálculo plantea preguntas: ¿de dónde vino, quién lo decidió y qué se rompe si cambia?
6. **Pregunta: «¿Quién escribe en este campo?».** Elige un campo DDM y encuentra todos los programas que escriben en él. A veces la respuesta es ninguno.
7. **Lee el código comentado.** Los bloques deshabilitados revelan qué hacía antes el sistema y por qué dejó de hacerlo.
8. **Cuestiona `ESCAPE`, un `IF` sin `ELSE` y una asignación incondicional.** Las salidas anticipadas y las reglas que siempre se aplican ocultan decisiones que nadie registró.
9. **Contrasta los tres programas de la pareja.** Varias preguntas abiertas solo aparecen al comparar dos archivos.

---

### Continúa leyendo

| Anterior | Siguiente |
|---|---|
| [Guía de la Etapa 1](GUIDE.md)<br/><sub>Cronograma paso a paso.</sub> | [Registro de preguntas abiertas](mysteries-found.md)<br/><sub>Registro detallado con evidencia y responsable.</sub> |

<sub>[Volver al índice del Kit del Equipo](../README.md)</sub>
