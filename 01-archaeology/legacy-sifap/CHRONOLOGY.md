# Cronología de SIFAP — Evidencia canónica de origen

> **Ruta:** [Kit del equipo](../../README.md) › [Etapa 1](../README.md) › [SIFAP heredado](README.md) › **Cronología**

**Este archivo es la fuente única de verdad para cada fecha, autor y afirmación de versión que el kit sostiene sobre SIFAP.** Cada entrada siguiente está transcrita de una línea de cabecera situada dentro de una fuente heredada de solo lectura. Nada de lo que aquí figura se infiere, se redondea ni se narra.

| Campo | Valor |
|---|---|
| **Público** | Cualquiera que escriba o revise un documento del kit que cite una fecha de SIFAP |
| **Prerrequisitos** | Ninguno |
| **Tiempo estimado** | 5 min de consulta; léelo una vez antes de citar cualquier fecha |
| **Etapa** | Etapa 1 — Arqueología (se consulta en todas las etapas) |
| **Resultado esperado** | Citas una fecha que coincide con su fuente, o registras una discrepancia |

---

## 1. Por qué existe este archivo

El corpus contiene dos tipos de documento, y confundirlos es el fallo más habitual
en un ejercicio de modernización.

| Capa | ¿Puede discrepar del código? | Archivos |
|---|---|---|
| **Evidencia** — las propias fuentes | Es la referencia. Las cabeceras son la verdad de base. | `natural-programs/*`, `adabas-ddms/*` |
| **Narrativa** — documentos de época escritos *acerca* del sistema | **Sí, deliberadamente.** La desalineación documental es el ejercicio. Cada divergencia conocida está registrada en la [divergencia declarada](DECLARED-DRIFT.md). | `legacy-docs/*`, [`README.md`](README.md) |
| **Verdad del kit** — las guías que orientan tu trabajo | **Nunca.** Una guía que atribuye mal un programa rompe el ejercicio en lugar de enseñarlo. | Este archivo, [`natural-programs/README.md`](natural-programs/README.md), las guías de etapa |

Un documento de época que contradice la cabecera de una fuente es un hallazgo que
registrar, no un error que reportar. Una guía del kit que contradice la cabecera
de una fuente es un defecto.

---

## 2. Año de referencia y aritmética

| Referencia | Valor | Qué establece |
|---|---|---|
| Fuente fechada más antigua | `BENEFIC.ddm`, 12/05/1997 | El corpus comienza en 1997 |
| Fuente fechada más reciente | `CONSBENF.NSP`, `RELAUDIT.NSP`, `RELPGT.NSP`, 30/05/2018 | El último mantenimiento registrado |
| Año de referencia de la inmersión | 2026 | El año en que el equipo realiza el ejercicio |
| Lapso transcurrido | De 1997 a 2026 = **29 años naturales** | «Aproximadamente 30 años» es lenguaje redondeado del escenario |

> [!IMPORTANT]
> Escribe «aproximadamente 30 años» o «aproximadamente tres décadas» en la prosa,
> y **29 años** allí donde se enuncie una cifra como medición. Nunca desplaces la
> fecha de una fuente para que la aritmética resulte más redonda. Consulta la
> [política de cronología](../../README.md).

---

## 3. Cronología canónica de miembros

Transcrita de las líneas `* AUTHOR:` y `* DATE:` de la cabecera de cada miembro. La
columna «Último cambio registrado» es la última línea `* CHANGED:` de esa misma
cabecera.

### 3.1. Los 15 miembros asignados

| Miembro | Tipo | Autor en la cabecera | Creado | Último cambio registrado |
|---|---|---|---|---|
| `CADBENEF.NSP` | Programa | CARLOS ROBERTO DA SILVA | 15/03/1997 | 12/09/2012 |
| `CALCBENF.NSN` | Subprograma | CARLOS ROBERTO DA SILVA | 18/04/1997 | 14/06/2016 |
| `BATCHPGT.NSP` | Programa | CARLOS ROBERTO DA SILVA | 22/06/1997 | 18/03/2016 |
| `CADPROG.NSP` | Programa | MARCOS ANTONIO RIBEIRO | 10/09/1997 | 18/11/2012 |
| `VALBENEF.NSN` | Subprograma | MARCIA HELENA OLIVEIRA | 08/01/1998 | 18/08/2011 |
| `VALDOCS.NSP` | Programa | ANA LUCIA PEREIRA | 14/05/1998 | 18/08/2011 |
| `CADDEPEN.NSP` | Programa | ANA LUCIA PEREIRA | 20/06/1998 | 12/09/2012 |
| `CONSBENF.NSP` | Programa | MARCIA HELENA OLIVEIRA | 28/09/1998 | 30/05/2018 |
| `VALELEG.NSN` | Subprograma | JOSE FERREIRA DOS SANTOS | 03/02/1999 | 05/04/2013 |
| `CALCDSCT.NSP` | Programa | ROBERTO MENDES JUNIOR | 25/08/1999 | 14/06/2016 |
| `BATCHREL.NSP` | Programa | PATRICIA GOMES DE SOUZA | 10/11/1999 | 05/06/2014 |
| `RELPGT.NSP` | Programa | ANA LUCIA PEREIRA | 17/12/1999 | 30/05/2018 |
| `BATCHCON.NSP` | Programa | MARCOS ANTONIO RIBEIRO | 05/03/2000 | 11/05/2017 |
| `CALCCORR.NSP` | Programa | PATRICIA GOMES DE SOUZA | 12/07/2001 | 14/06/2016 |
| `RELAUDIT.NSP` | Programa | ROBERTO MENDES JUNIOR | 20/08/2002 | 30/05/2018 |

### 3.2. Los 9 miembros de apoyo

| Miembro | Tipo | Autor en la cabecera | Creado | Último cambio registrado |
|---|---|---|---|---|
| `CCVALCPF.NSC` | Copycode | CARLOS ROBERTO DA SILVA | 15/03/1997 | 07/06/2011 |
| `PDACALC.NSA` | PDA | CARLOS ROBERTO DA SILVA | 22/06/1997 | 30/09/2015 |
| `SIFAPJ01.jcl` | JCL | CARLOS ROBERTO DA SILVA | 22/06/1997 | 10/07/2015 |
| `LDASIFAP.NSL` | LDA | CARLOS ROBERTO DA SILVA | 10/09/1997 | 30/09/2015 |
| `PDAVALID.NSA` | PDA | MARCIA HELENA OLIVEIRA | 12/03/1998 | 07/06/2011 |
| `SUBVALCP.NSN` | Subprograma | MARCIA HELENA OLIVEIRA | 12/03/1998 | 07/06/2011 |
| `SIFAPJ02.jcl` | JCL | PATRICIA GOMES DE SOUZA | 10/11/1999 | 14/02/2013 |
| `CCAUDIT.NSC` | Copycode | ADILSON BATISTA | 15/04/2005 | 10/07/2015 |
| `SUBVALNI.NSN` | Subprograma | ROBERTO MENDES JUNIOR | 07/06/2011 | 30/09/2015 |

---

## 4. Cronología canónica de la capa de datos

| Artefacto | Archivo Adabas | Autor en la cabecera | Creado | Último cambio registrado |
|---|---|---|---|---|
| `BENEFIC.ddm` | FNR 150 | ROBERTO CARLOS FERREIRA — ADABAS DBA | 12/05/1997 | ver la cabecera |
| `SOCPROG.ddm` | FNR 151 | ROBERTO CARLOS FERREIRA — ADABAS DBA | 12/05/1997 | ver la cabecera |
| `PAYMENT.ddm` | FNR 152 | ROBERTO CARLOS FERREIRA — ADABAS DBA | 15/05/1997 | ver la cabecera |
| `AUDIT.ddm` | FNR 153 | ROBERTO CARLOS FERREIRA — ADABAS DBA | 20/05/1997 | ver la cabecera |

`FDT-150-BENEFICIARY.txt` es un listado de ADAREP, no una definición. Declara tres
fechas distintas, y confundirlas entre sí es una trampa documentada:

| Fecha en el listado | Qué significa |
|---|---|
| `ADACMP FDT AS LOADED 1997-05-12` | Cuándo se cargó por primera vez la tabla de definición de campos |
| `LAST FDT CHANGE 2015-11-19` | El último cambio estructural de la tabla |
| `RUN DATE 2018-03-14` | Cuándo alguien imprimió este informe |

> [!WARNING]
> La fecha de ejecución indica cuándo se produjo el informe. No es una medición de
> la base de datos actual, y no autoriza ninguna afirmación sobre recuentos de
> registros en 2026. El DBA mide la población real durante las comprobaciones de
> preparación del origen.

---

## 5. Cronología canónica de versiones

Derivada estrictamente de la sección 3. Cada fila cita la evidencia que la fecha.

| Año | Qué muestran las fuentes | Evidencia |
|---|---|---|
| 1997 | Se definen cuatro DDM (mayo); se crean los primeros miembros de registro, cálculo y batch (mar–sep) | `BENEFIC.ddm`, `CADBENEF.NSP`, `CALCBENF.NSN`, `BATCHPGT.NSP`, `CADPROG.NSP` |
| 1998 | Se crean los miembros de validación y consulta; se introduce la ventana de siglo del efecto 2000 el 12/08/1998 | `VALBENEF.NSN`, `VALDOCS.NSP`, `CADDEPEN.NSP`, `CONSBENF.NSP`, línea de cambio de `BATCHPGT.NSP` |
| 1999 | Miembros de elegibilidad, deducciones e informes, y el job de informes | `VALELEG.NSN`, `CALCDSCT.NSP`, `BATCHREL.NSP`, `RELPGT.NSP`, `SIFAPJ02.jcl` |
| 2000 | Se crea la conciliación de retornos bancarios | `BATCHCON.NSP` |
| 2001 | Se crea la corrección retroactiva; cambio del decimotercer salario en el cálculo del beneficio | `CALCCORR.NSP`, línea de cambio de `CALCBENF.NSN` |
| 2002 | Se crea el informe de trazas de auditoría | `RELAUDIT.NSP` |
| 2005 | Se crea el copycode de auditoría compartido; se ajusta la validación de CPF en varios miembros | `CCAUDIT.NSC`, líneas de cambio de `CCVALCPF.NSC` y `VALBENEF.NSN` |
| 2011 | Refactorización con `CALLNAT`: validación y cálculo se convierten en subprogramas; se crea el subprograma de NIS | Líneas de cambio del ticket 6210, `SUBVALNI.NSN` |
| 2016 | Ticket 7210: estandarización de DDM en toda la familia de cálculo | Líneas de cambio de `CALCBENF.NSN`, `CALCCORR.NSP`, `CALCDSCT.NSP` |
| 2018 | Último mantenimiento registrado: las vistas se alinean con los DDM el 30/05/2018 | Líneas de cambio de `CONSBENF.NSP`, `RELAUDIT.NSP`, `RELPGT.NSP` |

> [!NOTE]
> Una fecha de creación no es una fecha de puesta en producción, y una línea de
> cambio no es un registro de despliegue. El corpus no contiene evidencia de
> despliegue. Cualquier afirmación sobre cuándo un cambio llegó a producción es
> una hipótesis que el equipo debe marcar como tal.

---

## 6. Índice canónico de nombres

Las líneas `* AUTHOR:` de la cabecera usan nombres completos; las líneas
`* CHANGED:` usan formas cortas. La misma persona aparece, por tanto, con dos
grafías, y dos personas distintas pueden compartir el nombre de pila. Resuelve
aquí un nombre antes de atribuir una regla a alguien.

| Nombre completo tal como se firmó | Forma corta en las líneas de cambio | Evidencia más antigua | Evidencia más reciente |
|---|---|---|---|
| CARLOS ROBERTO DA SILVA | `CARLOS SILVA` | 15/03/1997 | 30/11/2001 |
| ROBERTO CARLOS FERREIRA | `ROBERTO C. FERREIRA` | 12/05/1997 | 11/08/2003 |
| MARCOS ANTONIO RIBEIRO | `MARCOS RIBEIRO` | 10/09/1997 | 18/09/2005 |
| MARCIA HELENA OLIVEIRA | `MARCIA HELENA` | 08/01/1998 | 12/04/2007 |
| ANA LUCIA PEREIRA | `ANA LUCIA` | 14/05/1998 | 25/03/2004 |
| (solo en líneas de cambio) | `R.SOUZA` | 12/08/1998 | 12/08/1998 |
| (solo en líneas de cambio) | `MARCIA A. SOUZA` | 10/01/1999 | 08/03/2001 |
| JOSE FERREIRA DOS SANTOS | `JOSE FERREIRA` | 03/02/1999 | 10/01/2011 |
| ROBERTO MENDES JUNIOR | `ROBERTO MENDES` | 25/08/1999 | 09/04/2013 |
| PATRICIA GOMES DE SOUZA | `PATRICIA GOMES` | 10/11/1999 | 30/05/2018 |
| ADILSON BATISTA | `ADILSON BATISTA` | 15/04/2005 | 22/06/2010 |
| (solo en líneas de cambio) | `FERNANDA OLIVEIRA` | 09/02/2012 | 09/02/2012 |
| (solo en líneas de cambio) | `FERNANDA COSTA` | 11/10/2009 | 15/09/2014 |
| (solo en líneas de cambio) | `ANDERSON LIMA` | 30/04/2011 | 22/07/2016 |
| (colectivo) | `SUPDE TEAM`, `SIFAP TEAM` | 09/05/2011 | 11/05/2017 |

> [!TIP]
> Esta tabla ya deja a la vista tres trampas de nombres. `CARLOS ROBERTO DA SILVA`
> y `ROBERTO CARLOS FERREIRA` invierten los mismos dos nombres de pila.
> `MARCIA HELENA OLIVEIRA` y `MARCIA A. SOUZA` son personas distintas.
> `FERNANDA OLIVEIRA` y `FERNANDA COSTA` son personas distintas que tocaron ambas
> código relacionado con la auditoría. Confirma el miembro y la fecha antes de
> atribuir un cambio a una persona.

---

## 7. Cómo citar una fecha

- [ ] **Cita el artefacto, no un resumen.** Cita `CADBENEF.NSP#L5`, nunca «la documentación dice 1997».
- [ ] **Indica qué representación leíste.** Una exportación a Word y otra a Markdown del mismo documento son una sola fuente, no dos.
- [ ] **Separa creación, cambio y observación.** Una fecha de cabecera, una línea de cambio y la fecha de ejecución de un informe responden a tres preguntas distintas.
- [ ] **Registra la discrepancia en lugar de resolverla en silencio.** Añádela a [`mysteries-found.md`](../mysteries-found.md) con evidencia y una persona responsable.
- [ ] **Nunca edites una fuente heredada para corregir una inconsistencia.** El corpus es de solo lectura.

---

## 8. Cómo se aplica este archivo

El job `chronology` de [`spec-quality.yml`](../../.github/workflows/spec-quality.yml)
ejecuta [`validate-chronology.py`](../../.github/scripts/validate-chronology.py), que:

1. Analiza `* AUTHOR:` y `* DATE:` de cada miembro y DDM del corpus.
2. Los compara con las tablas de este archivo y las de [`natural-programs/README.md`](natural-programs/README.md).
3. Falla cuando un documento del kit atribuye un miembro al autor o al año equivocados.
4. Ignora las divergencias registradas en la [divergencia declarada](DECLARED-DRIFT.md), porque esas son el ejercicio.

Añadir una contradicción no declarada a una guía del kit hace fallar la compilación.
Esa es justamente la idea: la coherencia se aplica, no se promete.

---

### Sigue leyendo

| Anterior | Siguiente |
|---|---|
| [SIFAP heredado — descripción general](README.md)<br/><sub>Contexto e historia del sistema.</sub> | [Divergencia declarada](DECLARED-DRIFT.md)<br/><sub>Las contradicciones que son deliberadas.</sub> |

<sub>[Volver al índice del kit](../../README.md)</sub>
