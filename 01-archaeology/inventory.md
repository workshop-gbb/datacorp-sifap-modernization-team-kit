# Inventario del legado - [Nombre del equipo]

> **Ruta:** [Kit del equipo](../README.md) > [Etapa 1](README.md) > **Inventario**

**Primer artefacto de la Etapa 1: orientación estructural, no análisis de programas.**

| Campo | Valor |
|---|---|
| Público | Pareja responsable del inventario inicial |
| Fecha | 2026-09-10 (UTC) |
| Pareja responsable | [A completar por el equipo] |
| Etapa | Etapa 1 - Arqueología, paso 1 |
| Directorio inspeccionado | [01-archaeology/legacy-sifap/](legacy-sifap/) |
| Evidencia | Nombres de archivos y directorios, extensiones, ubicación y tamaños de archivo en bytes |
| Estado de la medición | Verificada nuevamente con los metadatos del sistema de archivos el 2026-09-10 (UTC) |
| Prerrequisito | Se presupuso, a partir del prompt, que no se leyó ningún archivo individual antes del inicio; en esta ejecución no se obtuvo la confirmación explícita del equipo |

> [!NOTE]
> Este es el primer análisis y se revisará durante la lectura posterior de los archivos.
> Durante este inicio no se abrió el contenido de ningún archivo del legado, incluida la
> documentación, los programas, los DDM o el JCL. No se modificó ningún archivo del legado.
> Por lo tanto, la evidencia cita rutas y metadatos, no líneas de código fuente. Los propósitos
> probables y las prioridades de lectura son hipótesis, no comportamientos ni dependencias confirmados.

## Estructura de directorios

```text
01-archaeology/legacy-sifap/
|-- adabas-ddms/
|-- legacy-docs/
`-- natural-programs/
```

**Cantidad de directorios: 4 incluido el directorio raíz, o 3 subdirectorios.**
No hay directorios más profundos ni enlaces simbólicos en el árbol inspeccionado.

| Directorio | Archivos regulares directos |
|---|---:|
| [legacy-sifap/](legacy-sifap/) | 2 |
| [adabas-ddms/](legacy-sifap/adabas-ddms/) | 6 |
| [legacy-docs/](legacy-sifap/legacy-docs/) | 7 |
| [natural-programs/](legacy-sifap/natural-programs/) | 25 |
| **Total** | **40** |

Las 40 entradas contadas a continuación son archivos regulares. Dos están directamente
bajo el directorio raíz; 38 tienen exactamente un directorio intermedio. La profundidad
no permite distinguir un caso atípico único.

## Cantidad de archivos por tipo

Se conservan la grafía y el uso de mayúsculas y minúsculas de las extensiones. Los
propósitos probables que se indican a continuación solo reflejan convenciones generales
de formatos de archivo; no se verificó el contenido.

| Extensión | Cantidad | Propósito probable |
|---|---:|---|
| `.NSA` | 2 | Área de datos de parámetros (PDA) de Natural |
| `.NSC` | 2 | Copycode de Natural |
| `.NSL` | 1 | Área de datos local (LDA) de Natural |
| `.NSN` | 5 | Código fuente de subprograma Natural |
| `.NSP` | 12 | Código fuente de programa Natural; la extensión por sí sola no distingue entre batch y en línea |
| `.ddm` | 4 | Data Definition Module que describe una vista de Adabas |
| `.docx` | 3 | Documentación en formato Word |
| `.jcl` | 2 | Job Control Language, utilizado habitualmente para la ejecución batch |
| `.md` | 8 | Documentación Markdown |
| `.txt` | 1 | Archivo de texto sin formato; no se verificó su formato específico |
| **Total** | **40** | **10 extensiones distintas** |

No se encontraron archivos `.cpy`, `.map`, `.NSM` ni `.NSD`. Estas cantidades de cero
solo describen nombres de archivo, no si existen las capacidades correspondientes en el sistema.

Los 25 archivos de `natural-programs/` comprenden **22 miembros de código fuente,
datos o copycode de Natural, 2 archivos JCL y 1 archivo Markdown**. Por lo tanto,
los 24 archivos que no son documentación no deben describirse todos como programas Natural.

## Patrones de nombres

Regla de agrupación: para cada archivo regular de todo el árbol, se toma su nombre base,
se elimina la extensión final, se corta en el primer `-`, `_` o dígito y se conservan
los tres primeros caracteres del segmento inicial restante. Por ejemplo,
`BATCHCON.NSP` se convierte en `BAT` y `BUSINESS-RULES-2012.docx` se convierte en `BUS`.
No se utiliza el contenido y cada archivo pertenece exactamente a un grupo.

Los siguientes son **los 12 grupos con al menos dos archivos**:

| Prefijo | Cantidad | Hipótesis |
|---|---:|---|
| `BAT` | 3 | Todos los nombres comienzan por `BATCH`; posibles programas de entrada batch, no puntos de entrada confirmados |
| `BUS` | 2 | El mismo nombre base `BUSINESS-RULES-2012` en `.md` y `.docx`; equivalencia y autoridad sin verificar |
| `CAD` | 3 | Desconocido: investigar en la etapa siguiente |
| `CAL` | 3 | Desconocido: investigar en la etapa siguiente |
| `ORI` | 2 | El mismo nombre base `ORIGINAL-ARCHITECTURE-1997` en `.md` y `.docx`; equivalencia y autoridad sin verificar |
| `PDA` | 2 | Prefijo convencional de área de datos de parámetros, coherente con ambas extensiones `.NSA` |
| `REA` | 4 | Los nombres `README.md` repetidos sugieren puntos de entrada a la documentación en distintos niveles de directorio |
| `REL` | 2 | Desconocido: investigar en la etapa siguiente |
| `SIF` | 2 | Desconocido: investigar en la etapa siguiente; ambos archivos tienen la extensión `.jcl` |
| `SUB` | 2 | Prefijo convencional de subprograma, coherente con ambas extensiones `.NSN`; se desconocen los llamadores |
| `TEC` | 2 | El mismo nombre base `TECHNICAL-MANUAL-SIFAP-2008` en `.md` y `.docx`; equivalencia y autoridad sin verificar |
| `VAL` | 3 | Desconocido: investigar en la etapa siguiente |

Estos grupos representan 30 archivos. Los diez prefijos únicos son `AUD`, `BEN`,
`CCA`, `CCV`, `CON`, `FDT`, `HOW`, `LDA`, `PAY` y `SOC`, con un archivo cada uno.
Esto concilia los 40 archivos sin grupos superpuestos.

Ningún nombre utiliza los prefijos literales `BN-`, `PG-` o `PS-`. Su ausencia no
permite establecer si existen funciones batch, en línea o de subprograma. Del mismo
modo, los prefijos opacos como `CAD`, `CAL`, `REL` y `VAL` no deben desarrollarse
como propósitos de negocio sin leer posteriormente los archivos.

## Elementos inusuales (los tres principales)

Estos son candidatos para una investigación estructural, no defectos ni misterios
de negocio confirmados. La selección utiliza el tamaño máximo global de archivo,
la longitud máxima global del nombre de archivo y una extensión única en el directorio de datos.

| # | Ruta del archivo, relativa al directorio raíz inspeccionado | Distinción observada | Investigación sugerida para una sesión de lectura posterior |
|---|---|---|---|
| 1 | [legacy-docs/ORIGINAL-ARCHITECTURE-1997.md](legacy-sifap/legacy-docs/ORIGINAL-ARCHITECTURE-1997.md) | El archivo más grande de todo el árbol: **30,041 bytes**. Tiene un archivo `.docx` equivalente con el mismo nombre base. | Comprobar si los dos formatos describen el mismo material y establecer su procedencia y autoridad; no presuponer que ninguno de ellos esté vigente. |
| 2 | [legacy-docs/TECHNICAL-MANUAL-SIFAP-2008.docx](legacy-sifap/legacy-docs/TECHNICAL-MANUAL-SIFAP-2008.docx) | El nombre de archivo más largo: **32 caracteres incluida la extensión**; **27,362 bytes**. | Investigar la convención de nombres y versiones con fecha y compararlo con el archivo Markdown que tiene el mismo nombre base. Se trata de un documento, por lo que no se aplican los límites de nombres de miembros de Natural. |
| 3 | [adabas-ddms/FDT-150-BENEFICIARY.txt](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt) | El único archivo `.txt`: **6,961 bytes**, junto a cuatro archivos `.ddm`. | Establecer el formato de texto real y si guarda relación con algún DDM. `FDT` sugiere un listado de definiciones de campos, pero el número y el nombre no demuestran una asignación de número de archivo. |

## Orden de lectura propuesto

Este es un orden provisional para una lectura **futura**. Ningún paso de los que
se indican a continuación se realizó como parte de este inicio.

1. **Identificar los posibles puntos de entrada batch.** Comenzar por
  [SIFAPJ01.jcl](legacy-sifap/natural-programs/SIFAPJ01.jcl) y
  [SIFAPJ02.jcl](legacy-sifap/natural-programs/SIFAPJ02.jcl) para establecer a qué
  miembros hacen referencia realmente. Los nombres
   [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP),
  [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP) y
  [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP) los convierten en candidatos,
  no en destinos demostrados de ninguno de los jobs. La numeración de los jobs no demuestra
  el orden de ejecución. Posponer la lógica detallada de los programas hasta la revisión de datos posterior.
2. **Leer las definiciones de datos antes que el código detallado.** Revisar los cuatro archivos DDM:
   [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm),
   [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm),
  [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm) y
  [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm). Este listado alfabético
  es un criterio neutral de desempate, no un orden de dependencias. Incluir el inusual
  [archivo de texto](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt) para determinar
  su relación, si existe, con esas definiciones.
3. **Investigar posibles miembros compartidos y relaciones entre nombres.** Las extensiones
  `.NSA`, `.NSL` y `.NSC` sugieren declaraciones o código de apoyo.
  [PDACALC.NSA](legacy-sifap/natural-programs/PDACALC.NSA) comparte `CALC` con
  los nombres de archivo `CALC*`; [PDAVALID.NSA](legacy-sifap/natural-programs/PDAVALID.NSA)
  comparte `VAL` con los nombres `VAL*` y `SUBVAL*`. Tratar estas coincidencias únicamente
  como pistas de navegación. Leer las declaraciones y llamadas reales antes de registrar una arista.
4. **Reordenar los programas mediante dependencias verificadas.** Continuar con los
  miembros batch confirmados y los grupos restantes `CAD*`, `CAL*`, `CONS*`, `REL*`,
  `SUB*` y `VAL*`. Utilizar
   [/map-dependencies](../.github/prompts/stage-archaeologist-map-dependencies.prompt.md)
  para rastrear las referencias reales y después priorizar los miembros conectados.
  **El programa con más conexiones no puede identificarse a partir de nombres de archivo o tamaños.**
  Ninguna coincidencia de nombres de archivo establece aquí una dependencia `CALLNAT`,
  `INCLUDE` o de área de datos.
5. **Leer la documentación como contexto, no como prueba de comportamiento.** Las guías del
  directorio raíz, los README de los directorios y los documentos emparejados en
  [legacy-docs/](legacy-sifap/legacy-docs/) pueden apoyar la lectura posterior.
  Conciliar cualquier afirmación con el comportamiento observado en el código fuente. Utilizar
   [/extract-business-rules](../.github/prompts/stage-archaeologist-extract-business-rules.prompt.md)
  para la investigación posterior programa por programa.

El equipo debe revisar este orden una vez que se hayan rastreado los puntos de entrada
y las dependencias. Este inventario no selecciona límites de modernización ni da por
concluido el descubrimiento de la Etapa 1.

## Reproducción de las mediciones

Ejecutar estos comandos desde el directorio raíz del repositorio con GNU `find`.
Solo enumeran metadatos; ninguno abre el contenido de los archivos del legado.

```bash
# Directory tree and total, including the inspected root.
find 01-archaeology/legacy-sifap -type d -print | LC_ALL=C sort
find 01-archaeology/legacy-sifap -type d -printf '.\n' | wc -l

# Total regular files and case-sensitive extension counts.
find 01-archaeology/legacy-sifap -type f -printf '.\n' | wc -l
find 01-archaeology/legacy-sifap -type f -printf '%f\n' |
  awk '{n=split($0,a,"."); e=(n>1 ? "." a[n] : "[none]"); c[e]++}
       END {for(e in c) print e, c[e]}' | LC_ALL=C sort

# Direct file counts and depth relative to the inspected root.
find 01-archaeology/legacy-sifap -type f -printf '%h\n' |
  LC_ALL=C sort | uniq -c
find 01-archaeology/legacy-sifap -type f -printf '%P\n' |
  awk -F/ '{c[NF-1]++} END {for(d in c) print d, c[d]}' | sort -n

# All prefix groups, including singletons.
find 01-archaeology/legacy-sifap -type f -printf '%f\n' |
  awk '{sub(/\.[^.]*$/, ""); split($0,a,/[-_0-9]/);
        p=substr(a[1],1,3); c[p]++}
       END {for(p in c) print p, c[p]}' | LC_ALL=C sort

# File sizes and filename lengths, ranked independently.
find 01-archaeology/legacy-sifap -type f -printf '%s\t%P\n' |
  LC_ALL=C sort -k1,1nr
find 01-archaeology/legacy-sifap -type f -printf '%f\t%P\n' |
  awk -F '\t' '{print length($1), $2}' | LC_ALL=C sort -k1,1nr

# A blank result confirms that the inspected tree contains no symlinks.
find 01-archaeology/legacy-sifap -type l -print
```

## Lista de comprobación de finalización del inicio

- [x] Se muestran todos los directorios y se declara explícitamente la inclusión del directorio raíz.
- [x] Los totales de archivos y extensiones concilian y pueden reproducirse con `find`.
- [x] Se contabilizan al menos tres patrones de nombres; se enumeran 12 grupos repetidos.
- [x] Exactamente tres elementos inusuales tienen rutas, evidencia medida y acciones de seguimiento.
- [x] El orden de lectura propuesto está justificado y se identifica explícitamente como provisional.
- [x] Durante este inicio no se abrió ni modificó el contenido de ningún archivo del legado.

## Lectura posterior del código fuente

El 2026-09-10, una revisión independiente del código fuente abarcó los 24 archivos
de la biblioteca, los cuatro DDM y el FDT. El inicio basado únicamente en metadatos
que se describe arriba sigue siendo una instantánea inicial, no evidencia del
comportamiento de los programas ni de aprobación humana.

Consultar [reading-coverage.md](reading-coverage.md) para ver el registro completo por archivo,
[business-rules-catalog.md](business-rules-catalog.md) para los candidatos a nivel de bloque,
[program-data-dictionary.md](program-data-dictionary.md) para las declaraciones y
[data-map.md](data-map.md) para los campos de Adabas y las preguntas entre fuentes.
[discovery-report.md](discovery-report.md) consolida el paquete y las decisiones H1 pendientes.

### Continuar leyendo

| Anterior | Siguiente |
|---|---|
| [Guía de la Etapa 1](GUIDE.md)<br/><sub>Cronograma paso a paso.</sub> | [Catálogo de reglas de negocio](business-rules-catalog.md)<br/><sub>Paso 2: extraer reglas después de la lectura.</sub> |

<sub>[Volver al índice del kit](../README.md)</sub>
