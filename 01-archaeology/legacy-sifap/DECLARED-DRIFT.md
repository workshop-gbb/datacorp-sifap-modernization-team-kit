# Divergencia declarada — Contradicciones que son deliberadas

> **Ruta:** [Kit del equipo](../../README.md) › [Etapa 1](../README.md) › [SIFAP heredado](README.md) › **Divergencia declarada**

**Un registro de cada punto en el que un documento narrativo sobre SIFAP discrepa a sabiendas de la fuente que describe.** La desalineación documental es la lección central de la Etapa 1, así que estas divergencias se conservan a propósito. Este archivo deja constancia de que son intencionadas; nunca deja constancia de qué parte tiene razón.

| Campo | Valor |
|---|---|
| **Público** | Mantenedores del kit, facilitadores y el gate de cronología de la integración continua |
| **Prerrequisitos** | [Cronología](CHRONOLOGY.md) |
| **Tiempo estimado** | 5 min |
| **Etapa** | Etapa 1 — Arqueología (artefacto de mantenimiento) |
| **Resultado esperado** | Sabes distinguir una divergencia diseñada de un defecto del kit |

> [!IMPORTANT]
> Este registro responde a una sola pregunta: **«¿esta contradicción es a propósito?»**
> No dice qué documento es correcto, qué hace realmente el código ni qué regla de
> negocio aplica. Leerlo no elimina ningún trabajo de descubrimiento, porque cada
> entrada sigue exigiendo que el equipo abra la fuente y decida qué significa la
> diferencia.

---

## 1. Por qué es necesario un registro

Sin él, tres fallos resultan indistinguibles entre sí:

| Situación | Sin el registro | Con el registro |
|---|---|---|
| Un documento de época enuncia mal una fecha | Parece una errata del kit; alguien la «corrige» y elimina el ejercicio | Se conserva y se cita como hallazgo |
| Una guía del kit enuncia mal una fecha | Parece un enigma diseñado; nadie la corrige y el mapa sigue equivocado | Falla de inmediato en la integración continua |
| Un equipo encuentra una inconsistencia real | No hay forma de saber si ya se conocía | Hallazgo no registrado, anotado como descubrimiento |

La regla que se deriva de la tabla:

- La **capa narrativa** (`legacy-docs/`, [`README.md`](README.md)) puede divergir, y toda divergencia conocida figura abajo.
- La **capa de verdad del kit** ([`CHRONOLOGY.md`](CHRONOLOGY.md), [`natural-programs/README.md`](natural-programs/README.md), las guías de etapa) nunca puede divergir.

---

## 2. Registro

`Afirmación` es lo que declara el documento narrativo. `Fuente` es el artefacto que
registra algo distinto. Lee ambos antes de concluir nada.

| ID | Documento narrativo | Afirmación que hace | Fuente que difiere | Por qué se conserva |
|---|---|---|---|---|
| `DRIFT-01` | [`README.md`](README.md) §2.1 | El programa de conciliación llegó con la integración con SIAFI de 2002 | Cabecera de `BATCHCON.NSP` | Una cronología reconstruida a posteriori agrupa un programa con el proyecto que después lo justificó |
| `DRIFT-02` | [`README.md`](README.md) §2.1 | El DDM de auditoría se creó durante la migración de plataforma de 2005 | Cabecera de `AUDIT.ddm` | Un archivo puede definirse años antes que el módulo que finalmente lo usa |
| `DRIFT-03` | [`README.md`](README.md) §2.1 | El informe de auditoría forma parte de la entrega de 2005 | Cabecera de `RELAUDIT.NSP` | Las notas de versión escritas después absorben trabajo anterior |
| `DRIFT-04` | [`README.md`](README.md) §2.1 | El módulo de deducciones es la «última funcionalidad significativa», de 2015 | Cabecera de `CALCDSCT.NSP` y sus líneas de cambio | Un cambio grande en un programa antiguo suele recordarse como un programa nuevo |
| `DRIFT-05` | [`README.md`](README.md) §3 | Nombra una plantilla de equipo original | Líneas `* AUTHOR:` de todo el corpus | La memoria institucional y la autoría del código divergen a lo largo de tres décadas |
| `DRIFT-06` | [`README.md`](README.md) §5 | Atribuye un autor, un año y un año de último cambio por programa | Cabeceras de los miembros | Un inventario compilado durante un esfuerzo documental posterior hereda sus propios errores |
| `DRIFT-07` | [`README.md`](README.md) §5.6 | Enumera por nombre los subprogramas y el copycode compartidos | Los miembros realmente presentes en `natural-programs/` | Un inventario parcial es el tipo de inventario más peligroso |
| `DRIFT-08` | [`README.md`](README.md) §7.3 | Atribuye la revisión de un procedimiento de recuperación a un DBA concreto | Línea `* AUTHOR:` de los cuatro DDM | La memoria operativa rara vez la escribe quien es responsable del artefacto |
| `DRIFT-09` | [`README.md`](README.md) §6 | Declara volúmenes de registros para una fecha de referencia dada | Fecha de ejecución de `FDT-150-BENEFICIARY.txt` | Un informe impreso es una observación histórica, nunca una medición actual |
| `DRIFT-10` | [`legacy-docs/ORIGINAL-ARCHITECTURE-1997.md`](legacy-docs/ORIGINAL-ARCHITECTURE-1997.md) | Incluye anotaciones que describen hechos posteriores a su fecha de emisión | La fecha de su propio encabezado | Los documentos de larga vida acumulan notas al margen posteriores |
| `DRIFT-11` | [`legacy-docs/TECHNICAL-MANUAL-SIFAP-2008.md`](legacy-docs/TECHNICAL-MANUAL-SIFAP-2008.md) | Describe el comportamiento a fecha de su publicación | Líneas de cambio fechadas después | Un manual se congela; el código no |
| `DRIFT-12` | [`legacy-docs/BUSINESS-RULES-2012.md`](legacy-docs/BUSINESS-RULES-2012.md) | Documenta las reglas de negocio a fecha de 2012, de forma incompleta | Líneas de cambio fechadas después | Un esfuerzo de descubrimiento abandonado deja un registro parcial que envejece |

---

## 3. Qué hace un equipo con una divergencia que encuentra

- [ ] **Regístrala como pregunta, no como corrección.** Usa [`mysteries-found.md`](../mysteries-found.md) con evidencia, impacto, responsable y estado.
- [ ] **Cita ambas partes.** `path#Lstart-Lend` para la fuente y la sección para la afirmación narrativa.
- [ ] **Marca la hipótesis como no confirmada.** Solo una validación humana explícita la cierra.
- [ ] **Nunca edites la fuente heredada.** El corpus es de solo lectura, incluidos los documentos equivocados.
- [ ] **Nunca alinees en silencio un documento de época con el código.** Eso elimina evidencia.

---

## 4. Añadir o eliminar una entrada

- [ ] **Añade una entrada** cuando se introduzca a propósito una nueva divergencia en la capa narrativa. Indica el documento, la afirmación y la fuente que difiere; nunca la resolución.
- [ ] **Elimina una entrada** solo cuando el documento narrativo subyacente se retire del corpus.
- [ ] **Nunca añadas una guía del kit a este registro.** La verdad del kit es fija, no declarada.
- [ ] **Vuelve a ejecutar el gate** con `python3 .github/scripts/validate-chronology.py` después de cualquier cambio.

---

### Sigue leyendo

| Anterior | Siguiente |
|---|---|
| [Cronología](CHRONOLOGY.md)<br/><sub>Fechas y autores canónicos, y el índice de nombres.</sub> | [Programas Natural](natural-programs/README.md)<br/><sub>Los 15 miembros asignados y los 9 de apoyo.</sub> |

<sub>[Volver al índice del kit](../../README.md)</sub>
