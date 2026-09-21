# Etapa 1: Arqueología digital (90 min)

> **Ruta:** [Kit del equipo](../README.md) › [Etapa 1](README.md) › **GUÍA**

**Un cronograma de 90 minutos para leer los programas Natural asignados, registrar evidencia trazable y definir el alcance del prototipo.**

| Campo | Valor |
|---|---|
| **Público objetivo** | Las cinco parejas |
| **Prerrequisitos** | Leer [`README.md`](README.md) y acceder al directorio `legacy-sifap/` |
| **Tiempo estimado** | 90 min (11:00–12:00 + 13:30–14:00) |
| **Etapa** | Etapa 1: Arqueología |
| **Resultado esperado** | Catálogo de reglas candidatas, informe de descubrimiento y traspaso H1 completado |

> [!IMPORTANT]
> **Puerta obligatoria.** Antes de escribir requisitos EARS en la Etapa 2, cada pareja debe leer los programas Natural asignados y disponer de evidencia para cada comportamiento seleccionado. Cada requisito formal posterior necesita un `source_legacy:` válido o un marcador `[GREENFIELD]` justificado. La puerta no es un objetivo cuantitativo.

---

## Objetivo

Leer los programas Natural asignados, registrar evidencia trazable y elegir un alcance pequeño que pueda convertirse en una funcionalidad. El objetivo no es explicar todo el Sistema de Fiscalización y Administración de Pagos (SIFAP), producir documentación enciclopédica ni resolver preguntas abiertas.

---

## Cronograma

| Hora | Actividad | Resultado mínimo |
|---|---|---|
| 11:00–11:10 | Abrir los tres programas asignados a la pareja y acordar quién lee cada uno. | Cobertura de los programas y nombre de cada lector. |
| 11:10–11:40 | Lectura guiada: entradas, salidas, llamadas y decisiones del dominio. | Notas con rutas y rangos de líneas. |
| 11:40–12:00 | Registrar reglas candidatas y preguntas sin inferir comportamientos ausentes. | Evidencia en el catálogo y elementos abiertos explícitos. |
| 13:30–13:45 | Consolidar únicamente la evidencia que respalda el alcance del prototipo. | Catálogo e informe de descubrimiento actualizados. |
| 13:45–13:55 | El PO prioriza **una funcionalidad acotada**; el equipo descarta o aplaza el resto. | Decisión de alcance para la Etapa 2. |
| 13:55–14:00 | Realizar el traspaso H1 con la Pareja 2. | Fuentes, alcance y preguntas transferidos en directo. |

---

## Quién lee qué

Cada pareja lee los tres programas indicados a continuación. La lectura puede centrarse en las decisiones del dominio. No intentes traducir cada comando Natural en esta etapa.

| Pareja | Programas |
|---|---|
| 1 · Visión | `CADBENEF.NSP`, `CADDEPEN.NSP`, `CADPROG.NSP` |
| 2 · Arquitectura | `BATCHPGT.NSP`, `BATCHREL.NSP`, `BATCHCON.NSP` |
| 3 · Implementación | `CALCBENF.NSN`, `CALCCORR.NSP`, `CALCDSCT.NSP` |
| 4 · Calidad | `VALBENEF.NSN`, `VALDOCS.NSP`, `VALELEG.NSN` |
| 5 · Operaciones | `CONSBENF.NSP`, `RELPGT.NSP`, `RELAUDIT.NSP` |

La Pareja 4 también revisa los DDM necesarios para la funcionalidad seleccionada. En esta etapa no es necesario mapear todos los campos ni proponer el esquema completo.

---

## Qué registrar

Usa las [plantillas](templates/) como apoyo. Para cada regla candidata dentro del alcance, registra al menos:

- una descripción breve del comportamiento observado;
- la ruta del archivo `.NSN` o `.ddm` y, cuando sea posible, el rango de líneas;
- la pregunta que aún impide llegar a una conclusión, sin convertirla en un requisito;
- el impacto de la regla en la funcionalidad priorizada.

El archivo `business-rules-catalog.md` es la entrada para la especificación formal. Usa la [plantilla del catálogo](templates/business-rules-catalog.template.md) si el archivo aún no existe. Puedes enriquecer el glosario, el mapa de dependencias y el registro de preguntas abiertas cuando ayuden a definir el alcance, pero los objetivos numéricos no bloquean el traspaso.

> [!IMPORTANT]
> **Excepción: las preguntas abiertas tienen un denominador fijo.** SIFAP contiene **20 preguntas abiertas canónicas**, **cuatro por pareja**. Este es el único objetivo numérico de la Etapa 1 porque, sin él, cada pareja informó una cantidad diferente después de leer el mismo material. Busca los identificadores de tu pareja en [`mysteries-checklist.md`](mysteries-checklist.md) y regístralos en [`mysteries-found.md`](mysteries-found.md). Los hallazgos fuera de la lista son adicionales y no cambian el denominador.

---

## Traspaso H1

En cinco minutos, la Pareja 1 entrega lo siguiente a la Pareja 2:

1. la funcionalidad acotada seleccionada y lo que queda fuera del alcance;
2. las reglas que pueden convertirse en requisitos, con rutas del legado;
3. las preguntas abiertas que **no pueden** convertirse en requisitos EARS;
4. referencias a DDM y dependencias solo cuando afectan a la funcionalidad.

La Pareja 2 confirma que recibió evidencia suficiente para iniciar `specs/<NNN>-<feature>/spec.md`. Si no es así, el equipo reduce el alcance en lugar de inventar una fuente.

---

## Definición de terminado

- [ ] Cada pareja ha leído sus tres programas asignados.
- [ ] El comportamiento seleccionado tiene evidencia en un archivo `.NSN` o `.ddm`, o está separado explícitamente como propuesta greenfield.
- [ ] El catálogo identifica la fuente de cada regla candidata.
- [ ] El informe de descubrimiento registra el alcance y las preguntas pertinentes.
- [ ] El traspaso H1 tuvo lugar antes de las 14:00.

---

## Referencias

- [Lista de verificación de exploración del legado](LEGACY-EXPLORATION-CHECKLIST.md): verificación de la puerta y criterios por pareja.
- [Guía de la Etapa 2](../02-modern-spec/GUIDE.md): el siguiente paso después del traspaso H1.
- [Cómo leer Natural](legacy-sifap/HOW-TO-READ-NATURAL.md): tutorial de sintaxis para personas no desarrolladoras.

---

### Continúa leyendo

| Anterior | Siguiente |
|---|---|
| [README de la Etapa 1](README.md)<br/><sub>Descripción general de la etapa.</sub> | [Lista de verificación de exploración del legado](LEGACY-EXPLORATION-CHECKLIST.md)<br/><sub>Puerta obligatoria antes de la Etapa 2.</sub> |

<sub>[Volver al índice del Kit del Equipo](../README.md)</sub>
