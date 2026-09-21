# Diccionario de declaraciones Natural

> **Ruta:** [Kit del equipo](../README.md) > [Etapa 1](README.md) > **Declaraciones**

**Nombres de variables, formatos, tamaños y contexto de declaración de cada miembro Natural suministrado.**

Fecha: 2026-09-10. Esta es una ayuda de lectura, no una fuente sustitutiva ni un
esquema propuesto. Cada formato incluye su tamaño/escala declarados; `/1:n`
indica un arreglo. `L` es lógico. Los comentarios originales y el anidamiento
de vistas siguen siendo autoritativos en los intervalos `DEFINE DATA` enlazados.
Cuando no hay un comentario específico, el campo se conserva como campo de
trabajo en lugar de asignarle un significado de negocio inventado.

## Conjuntos de declaraciones repetidas

Estos conjuntos solo acortan este documento: no agregan abstracciones de código
ni implican almacenamiento compartido en tiempo de ejecución. La sección local
de cada miembro nombra los conjuntos que declara.

### Audit work fields

Declarados en BATCHPGT, BATCHCON, CADBENEF, CADDEPEN, CADPROG, CALCCORR y
CONSBENF. Contrato requerido/comentado:
[CCAUDIT.NSC](legacy-sifap/natural-programs/CCAUDIT.NSC#L36), 36-43.

| Variable | Formato | Función declarada |
|---|---|---|
| #AUD-ACTION | A2 | Acción de entrada |
| #AUD-ENTITY | A4 | Tipo de entidad de entrada |
| #AUD-ID | A15 | Clave de entidad de entrada |
| #AUD-CPF | A11 | CPF afectado o en blanco |
| #AUD-DESCR | A80 | Descripción de entrada |
| #AUD-SEQ | N15 | Campo de trabajo de secuencia |
| #AUD-TIMN | N7 | Campo de trabajo de hora |

### Shared CPF work fields

Declarados en CADDEPEN y SUBVALCP, utilizados por el cuerpo CCVALCPF incluido.
Contrato requerido/comentado: [CCVALCPF.NSC](legacy-sifap/natural-programs/CCVALCPF.NSC#L19), 19-30.

```text
A11: #CPF-STR
L: #CPF-OK, #CPF-EQUAL
N1/1:11: #CPF-DIG
N5: #CPF-SUM, #CPF-QUOT
N2: #CPF-REMAIN, #CPF-WEIGHT, #CPF-IDX
N1: #CPF-DV1, #CPF-DV2
```

Los comentarios identifican campos de entrada, salida y trabajo del algoritmo;
no se accede a ningún DDM.

### Inline CPF arithmetic fields

Las declaraciones siguientes aparecen por separado en CADBENEF, VALBENEF y
VALDOCS. No se supone que sus algoritmos sean equivalentes a CCVALCPF.

```text
N1/1:11: #DIG
N5: #SUM
N3: #REMAIN
N1: #DV1, #DV2
N2: #WEIGHT, #I
```

## Áreas de datos importadas

### PDAVALID.NSA

Fuente: [PDAVALID.NSA](legacy-sifap/natural-programs/PDAVALID.NSA#L43), 43-57.
El orden forma parte del contrato de parámetros.

| Variable | Formato | Comentario / dirección |
|---|---|---|
| #PV-TYPE-DOC | A1 | IN, C=CPF, N=NIS/PIS/PASEP |
| #PV-CPF | A11 | IN, CPF sin máscara/rellenado a la izquierda |
| #PV-NIS | A11 | IN, NIS sin máscara |
| #PV-COD-RETURN | N4 | OUT, cero significa válido |
| #PV-MSG | A60 | OUT, en blanco cuando es válido |
| #PV-IND-SPECIAL | A1 | OUT, S=especial, N=común |

### PDACALC.NSA

Fuente: [PDACALC.NSA](legacy-sifap/natural-programs/PDACALC.NSA#L49), 49-79.
El encabezado enumera más retornos posibles de los que cada llamado implementa realmente.

| Variable | Formato | Comentario / dirección |
|---|---|---|
| #PC-CPF | A11 | IN, CPF sin máscara |
| #PC-COD-PROGRAM | A4 | IN, código de programa |
| #PC-PERIOD | N6 | IN, YYYYMM |
| #PC-COD-REGION | A2 | IN, región |
| #PC-FAMILY-INCOME | P9.2 | IN, ingreso declarado |
| #PC-QTY-DEPEND | N2 | IN, cantidad de dependientes activos |
| #PC-AGE | N3 | IN, años cumplidos según el comentario; los consumidores pueden recalcular |
| #PC-STAT-BENEF | A1 | IN, A/S/C/I/D |
| #PC-AMT-BASE | P9.2 | IN, importe base |
| #PC-AMT-GROSS | P9.2 | OUT, bruto |
| #PC-AMT-DISC | P9.2 | OUT, deducciones |
| #PC-AMT-BONUS | P9.2 | OUT, bonificación |
| #PC-AMT-NET | P9.2 | OUT; la fórmula del encabezado debe compararse con el cálculo real |
| #PC-TYPE-PAYMENT | A1 | OUT, N/D/T según el comentario |
| #PC-COD-RETURN | N4 | OUT, cero significa OK |
| #PC-MSG | A60 | OUT, en blanco cuando es OK |

### LDASIFAP.NSL

Fuente: [LDASIFAP.NSL](legacy-sifap/natural-programs/LDASIFAP.NSL#L32), 32-107.
Se conservan los 24 campos declarados, incluidas las variables de trabajo y las importaciones no utilizadas.

| Variables | Formato | Comentario / valor inicializado |
|---|---|---|
| #L-TAB-REGION-FACTOR | N3.4/1:27 | Factores regionales, 27 valores iniciales |
| #L-TAB-REGION-UF | A2/1:27 | Etiquetas de región a UF, incluida ZZ reservada |
| #L-INCOME-BAND | P9.2/1:5 | 300, 600, 1000, 1500, 9999.99 |
| #L-BAND-FACTOR | N3.4/1:5 | 1, .85, .70, .55, .40 |
| #L-CONTRIB-BAND | P9.2/1:4 | 500, 1000, 2000, 9999.99 |
| #L-CONTRIB-RATE | N3.2/1:4 | .03, .05, .07, .09 |
| #L-VALID-UF | A2/1:27 | 27 códigos de estado/DF |
| #L-DAYS-MONTH | N2/1:12 | Duración de los meses; febrero=29 |
| #L-DT-TODAY | N8 | Valor de trabajo YYYYMMDD |
| #L-YEAR, #L-PERIOD-YEAR | N4 | Valores de trabajo de fecha/período |
| #L-MONTH, #L-DAY, #L-PERIOD-MONTH | N2 | Valores de trabajo de fecha/período |
| #L-PERIOD | N6 | YYYYMM |
| #L-AA-SHORT | N2 | Año corto histórico |
| #L-CENTURY-WINDOW | N2 | INIT 50 |
| #L-EXPANDED-YEAR | N4 | Campo de trabajo de año expandido |
| #L-AMT-TEMP | P13.2 | Intermedio monetario según el comentario |
| #L-MSG | A78 | Mensaje estándar |
| #L-COD-RETURN | N4 | Campo de trabajo de retorno |
| #L-I, #L-J, #L-K | N2 | Índices generales de trabajo |

## Declaraciones locales y de parámetros explícitos

Cada variable `#` del intervalo de declaración enlazado se enumera directamente
o en un conjunto repetido/importado nombrado anteriormente. Los campos de vista
se enumeran por separado más adelante.

### BATCHPGT.NSP

Fuente: [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L27), 27-156.
Importa localmente las tres áreas de datos y declara el conjunto de trabajo de
auditoría. Los comentarios agrupan contadores, acumuladores monetarios, campos de
cálculo, tablas regionales/de ingresos, control de lotes y registros de trabajo.

```text
N8: #QTY-PROCESSED, #QTY-ERRS, #QTY-IGNORED, #QTY-GENERATED, #QTY-REJECT, #DT-TODAY, #NUM-BATCH
P13.2: #AMT-TOT-GROSS, #AMT-TOT-DISC, #AMT-TOT-NET, #AMT-TOT-BONUS
N6: #PERIOD, #SEQ-BATCH
A6: #PERIOD-A
N2: #MONTH, #NUM-DEPEND, #COD-REGION, #J
N4: #YEAR, #YEAR-BIRTH, #QTY-REMAIN
P9.2: #AMT-BASE, #AMT-BENF, #AMT-GROSS, #AMT-DISC, #AMT-NET, #AMT-BONUS, #AMT-13, #INCOME
N11: #AMT-TEMP
N3.4: #FACTOR-REGION, #FACTOR-FAMILY, #FACTOR-INCOME, #FACTOR-AGE, #FACTOR-ADJUST
N3: #AGE
A1: #TYPE-PROG, #TYPE-PAYMENT, #STAT-PROG
L: #ERR-CALC
N15: #SEQ-PAYMENT
A120: #MSG-LOG, #LOG-ERR
A11: #CPF-PREV
A17: #KEY-CPF-PERIOD
A15: #SEQ-PAYMENT-A
A9: #AMT-NET-A
N9: #QTY-QUOT
N3.4/1:27: #TAB-REGION
P9.2/1:5: #INCOME-BAND
N3.4/1:5: #BAND-FACTOR
A240: #REC-EXTRACT
```

### BATCHCON.NSP

Fuente: [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L20), 20-103.
Importa LDASIFAP y declara campos de trabajo de auditoría. Los campos CNAB son
segmentos de un registro de 240 caracteres; la entrada del nombre de archivo es
una etiqueta y no un enlace.

```text
A240: #REC-CNAB
A3: #CNAB-BANK
A4: #CNAB-BATCH
A1: #CNAB-TYPE-REC
A11: #CNAB-CPF
A15: #CNAB-AMT, #AMT-STR
A8: #CNAB-DT-PAYMENT
A2: #CNAB-COD-RETURN, #COD-RETURN
A10: #CNAB-NUM-DOC
N6: #PERIOD, #HR-CURRENT
A6: #PERIOD-A
N8: #DT-TODAY, #QTY-READ, #QTY-RECONCILED, #QTY-DIVERGENT, #QTY-NOT-FOUND, #QTY-AUDIT, #DT-PAYMENT-WK
N7: #TIMN-AUX
A60: #FILE-RETURN, #AMT-PREV-STR, #AMT-NEW-STR
N11: #CPF-NUM
P9.2: #AMT-RETURN, #AMT-PAYMENT-SIFAP, #DIFF
N15: #AMT-CENT, #NUM-PAYMENT, #SEQ-AUDIT
L: #FOUND
A80: #MSG
N2: #I
```

### BATCHREL.NSP

Fuente: [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L22), 22-78.
Importa LDASIFAP. Los arreglos de cinco posiciones son totales por región/estado;
los campos locales de paginación coexisten con el formato de impresora. Los
intermedios de redondeo difieren en escala.

```text
N6: #PERIOD
N8: #DT-TODAY, #QTY-OVERALL
P13.2/1:5: #TOT-REGION-GROSS, #TOT-REGION-DISC, #TOT-REGION-NET, #TOT-STS-GROSS
N8/1:5: #QTY-REGION, #QTY-STS
A15/1:5: #NAME-REGION, #NAME-STS
P15.2: #TOT-OVERALL-GROSS, #TOT-OVERALL-DISC, #TOT-OVERALL-NET
N2: #IDX-REGION, #COD-REGION, #IDX-STS, #I, #LINE, #MAX-LINES
A1: #STATUS
L: #FOUND
A132: #LINE-REPORT
N4: #PAGE
P13.2: #AMT-ROUND
N15: #AMT-TEMP
```

### CADBENEF.NSP

Fuente: [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L13), 13-104.
Importa PDAVALID; declara campos de trabajo de auditoría y campos aritméticos CPF
en línea. Los campos de pantalla no son idénticos al conjunto guardado durante
las actualizaciones.

```text
N11: #CPF, #NIS
A60: #NAME, #MSG
N8: #DT-BIRTH, #CEP, #DT-TODAY
A1: #SEX, #STATUS, #OPER, #RESULT
A80: #ADDRESS
A40: #CITY
A2: #UF
A15: #PHONE, #RG
N4: #COD-PROG, #YEAR-CURRENT, #YEAR-BIRTH
P9.2: #FAMILY-INCOME
N2: #NUM-DEPEND, #COD-REGION, #QTY-ERRS
N3: #AGE
L: #ERR, #CPF-VALID, #FOUND
A60/1:10: #MSG-ERR
A11: #CPF-STR
```

### CADDEPEN.NSP

Fuente: [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L12), 12-82.
Importa LDASIFAP y declara conjuntos de trabajo de auditoría/CPF compartido. Las
entradas de documento y sexo se conservan aunque el bloque de persistencia no las guarde.

```text
N11: #CPF-HOLDER, #CPF-DEPEND
A11: #CPF-HOLDER-STR, #CPF-DEPEND-STR
A60: #NAME-DEPEND, #MSG
N8: #DT-BIRTH-DEPEND
A2: #RELATION
A15: #DOC-DEPEND
A1: #SEX-DEPEND, #STAT-BENEF, #COUNT
N2: #NUM-DEPEND, #IDX
L: #FOUND, #ERR
```

### CADPROG.NSP

Fuente: [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L12), 12-72.
Importa LDASIFAP y declara trabajo de auditoría. Los campos monetarios locales son
más amplios que los campos de vista `P7.2` correspondientes; K local es distinto
de DDM FACTOR-K.

```text
N4: #COD-PROG
A4: #COD-PROG-A
A60: #NAME-PROG, #MSG
A1: #TYPE, #STATUS, #OPER
P9.2: #AMT-BASE, #MAX-INCOME, #AMT-CALC
A5: #COD-ELIG
N8: #DT-START, #DT-END
N3: #AGE-MIN, #AGE-MAX
N3.4: #FACTOR-ADJUST
N5.6: #FACTOR-K
L: #FOUND
```

### CALCBENF.NSN

Fuente: [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L16), 16-93.
Importa PDACALC como parámetros y LDASIFAP localmente. Las variables locales
incluyen importes de cálculo separados, conversión numérica de CPF y dos tablas
de factores.

```text
N11: #CPF, #AMT-TEMP
A11: #CPF-STR
N6: #PERIOD
N2: #MONTH, #NUM-DEP, #COD-REGION, #J
N4: #YEAR, #YEAR-BIRTH
N3: #AGE
P9.2: #AMT-BASE, #AMT-BENF, #AMT-GROSS, #AMT-DISC, #AMT-NET, #AMT-BONUS, #AMT-13, #AMT-TOTAL, #INCOME
N3.4: #FACTOR-REGION, #FACTOR-FAMILY, #FACTOR-INCOME, #FACTOR-AGE, #FACTOR-ADJUST
A4: #COD-PROG
A1: #TYPE-PROG, #STATUS-BENEF, #TYPE-PAYMENT
A78: #MSG
L: #ERR
N8: #DT-TODAY, #DT-BIRTH
N3.4/1:27: #TAB-REGION
P9.2/1:5: #INCOME-BAND
N3.4/1:5: #BAND-FACTOR
```

### CALCCORR.NSP

Fuente: [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L12), 12-82.
Importa PDAVALID/LDASIFAP y declara trabajo de auditoría. La tabla bidimensional
año/mes está separada de la tabla IPCA unidimensional declarada.

```text
N11: #CPF, #AMT-TEMP
A11: #CPF-STR
N6: #PERIOD-START, #PERIOD-END, #PERIOD-CURRENT
N8: #DT-TODAY
P9.2: #AMT-ORIG, #AMT-CORR, #AMT-DIFF
P11.2: #AMT-TOTAL-CORRECTION
N5.6: #INDEX-ACCUM
N3.6: #INDEX-MONTH
N2: #MONTH-REF, #K, #MONTH-C
N4: #YEAR-REF, #YEAR-C
N5: #QTY-REC
A60: #MSG
N3.6/1:12: #IPCA-TAB
N4/1:10: #YEAR-TAB
N3.6/1:10,1:12: #IPCA-YEAR
```

### CALCDSCT.NSP

Fuente: [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L12), 12-57.
Importa LDASIFAP. El `#TYPE-DISC (A1)` local recibe la vista más amplia `TYPE-DISC (A3)`.

```text
N11: #CPF, #AMT-TEMP
A11: #CPF-STR
N15: #NUM-PAYMENT
P9.2: #AMT-GROSS, #AMT-TOTAL-DISC, #AMT-DISC-ITEM, #AMT-MAX-DISC
P3.2: #PCT-DISC
A1: #TYPE-DISC
N2: #NUM-DISC, #INDEX, #K
N8: #DT-TODAY
L: #FOUND
N6: #PERIOD
A60: #MSG
P9.2/1:4: #BAND-CONTRIB
N3.2/1:4: #RATE-CONTRIB
```

### VALELEG.NSN

Fuente: [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L15), 15-66.
Importa PDACALC como parámetros y LDASIFAP localmente. Los motivos son un arreglo;
el mensaje devuelto toma solo el primer motivo en caso de rechazo.

```text
A11: #CPF-STR
A4: #COD-PROG
L: #ELIGIBLE, #ELIG-OK
A60/1:10: #REASON
N2: #QTY-REASON, #NUM-DEP, #COD-REGION, #I
N3: #AGE, #AGE-MIN, #AGE-MAX
N4: #YEAR-BIRTH, #YEAR-CURRENT
P9.2: #INCOME
A5: #COD-ELIG
A1: #TYPE-PROG, #STATUS-BENEF, #DOCS-OK, #STAT-PROG
P7.2: #MAX-INCOME
A78: #MSG
```

### VALBENEF.NSN

Fuente: [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L15), 15-71.
Importa LDASIFAP y declara campos aritméticos CPF en línea. Los parámetros
explícitos, en orden, se enumeran por separado de los locales.

| Parámetro | Formato | Dirección / comentario |
|---|---|---|
| #CPF-STR | A11 | IN |
| #NAME | A60 | IN |
| #DT-BIRTH | N8 | IN |
| #SEX | A1 | IN |
| #UF | A2 | IN |
| #CEP | N8 | IN; no se encontró validación en el cuerpo |
| #STATUS | A1 | IN |
| #RESULT | A1 | OUT V/I |
| #QTY-ERRS | N2 | OUT |
| #MSG-ERR | A60/1:10 | OUT |

```text
A11: #CPF
L: #UF-OK, #CPF-VALID, #DT-VALID, #NAME-VALID, #ALL-EQUAL, #HAS-SPACE
N4: #YEAR, #YEAR-CURRENT
N2: #MONTH, #DAY, #POS
N2/1:12: #DAYS-MONTH
A60: #NAME-TEMP
A1: #CHAR
A2/1:27: #UF-TAB
```

### VALDOCS.NSP

Fuente: [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L14), 14-52.
Importa PDAVALID y declara campos aritméticos CPF en línea. CTPS y la credencial
de elector son entradas sin verificaciones en el cuerpo suministrado.

```text
N11: #CPF, #NIS
A15: #RG, #CTPS
A12: #TITLE
A1: #RESULT
A60/1:5: #MSG
N2: #QTY-ERRS, #RG-LEN
L: #CPF-OK, #RG-OK, #DOC-SPECIAL-OK
A3: #PREFIX-CPF
A11: #CPF-STR
A3/1:8: #PREFIX-SPECIAL
```

### SUBVALCP.NSN and SUBVALNI.NSN

SUBVALCP importa PDAVALID como parámetros y declara exactamente el conjunto de
trabajo CPF compartido: [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L28), 28-42.

SUBVALNI también importa PDAVALID; a continuación se muestran todos los locales:
[SUBVALNI.NSN](legacy-sifap/natural-programs/SUBVALNI.NSN#L38), 38-50.

```text
A11: #NIS-STR
N1/1:11: #NIS-DIG
N1/1:10: #NIS-WEIGHT  (INIT 3,2,9,8,7,6,5,4,3,2)
N5: #NIS-SUM, #NIS-QUOT
N2: #NIS-REMAIN, #NIS-IDX
N1: #NIS-DV
```

### CONSBENF.NSP

Fuente: [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L18), 18-104.
Importa PDAVALID/LDASIFAP y declara trabajo de auditoría. La fuente marca MAX-HIST
como obsoleto; los arreglos de historial se conservan en este inventario de declaraciones.

```text
N11: #CPF-SEARCH, #NIS-SEARCH, #CPF-NUM
A1: #TYPE-SEARCH
A11: #CPF-A11, #CPF-STR
A14: #CPF-MASK
A80: #ADDRESS
A60: #MSG
A15: #STATUS-DESCR
N3: #I, #MAX-HIST, #QTY-HIST
N6/1:12: #HIST-PERIOD
P9.2/1:12: #HIST-GROSS, #HIST-NET
A1/1:12: #HIST-STS, #HIST-TYPE
A3: #CPF-P1, #CPF-P2, #CPF-P3
A2: #CPF-P4
```

### RELPGT.NSP

Fuente: [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L17), 17-72.
Importa LDASIFAP. Los comentarios separan filtros, paginación, totales y separadores de impresión.

```text
N6: #PERIOD-START, #PERIOD-END
N4: #COD-PROG-FILTER, #PAGE
A4: #COD-PROG-A4, #PROG-PREV
N8: #DT-TODAY, #QTY-REC, #QTY-SUB
N2: #LINE, #MAX-LINES
P13.2: #TOT-GROSS, #TOT-DISC, #TOT-NET, #TOT-BONUS, #SUB-GROSS, #SUB-NET
A30: #NAME-BENEF
A2: #UF-BENEF
A14: #CPF-MASK
A11: #CPF-STR
A8: #TYPE-DESCR, #STATUS-DESCR
A100: #SEP-100
A80: #SEP-DASH80, #SEP-EQUAL80
```

### RELAUDIT.NSP

Fuente: [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L18), 18-66.
Importa LDASIFAP. Según el comentario, la salida es T=pantalla/I=impresora; los
contadores incluyen etiquetas separadas de consulta y conciliación cuyo
significado de negocio está en discusión.

```text
N8: #DT-START, #DT-END, #DT-TODAY, #QTY-TOTAL, #QTY-DISPLAYED, #QTY-FILTERED, #QTY-DAY, #QTY-INSERT, #QTY-UPDATE, #QTY-QUERY, #QTY-RECONCIL, #QTY-DIVERG, #QTY-OTHERS
A2: #ACTION-FILTER
A8: #USER-FILTER, #HR-FORMAT
A4: #TABLE-FILTER
A1: #TYPE-OUTPUT
N4: #PAGE
N2: #LINE, #MAX-LINES, #I
A20: #ACTION-DESCR
A6: #HR-STR
A100: #SEP-100
A120: #SEP-120
```

## Vistas declaradas

El [mapa de datos Adabas](data-map.md) proporciona el formato DDM exacto, el
tamaño, el marcador de almacenamiento y el comentario de cada campo enumerado.
Los intervalos de fuente siguientes identifican el subconjunto declarado y el
anidamiento del programa; son declaraciones, no relaciones de acceso. Los
formatos normalizados de los campos coinciden con los campos DDM enumerados; los
formatos locales de entrada/trabajo pueden diferir, como se conserva arriba. Esta
comparación no constituye una prueba de compilación.

### BENEFICIARY-V, VIEW OF BENEFIC

| Miembros / evidencia de declaración | Subconjunto de campos declarados | Contexto de grupo |
|---|---|---|
| [BATCHPGT](legacy-sifap/natural-programs/BATCHPGT.NSP#L32), 32-42; [CALCBENF](legacy-sifap/natural-programs/CALCBENF.NSN#L20), 20-30 | NUM-CPF, FULL-NAME, DT-BIRTH, STAT-BENEFICIARY, COD-PROGRAM, AMT-FAMILY-INCOME, QTY-DEPEND, COD-REGION, UF, NUM-NIS | Declaraciones de vista plana |
| [CADBENEF](legacy-sifap/natural-programs/CADBENEF.NSP#L16), 16-36 | NUM-CPF, FULL-NAME, DT-BIRTH, SEX, STREET-ADDRESS, DISTRICT, CITY, UF, CEP, PHONE-MOBILE, RG-NUMBER, STAT-BENEFICIARY, COD-PROGRAM, AMT-FAMILY-INCOME, QTY-DEPEND, DT-REGISTRATION, DT-LAST-UPDATE, COD-REGION, NUM-NIS | GRP-ADDRESS contiene calle/distrito/ciudad/UF/CEP |
| [CADDEPEN](legacy-sifap/natural-programs/CADDEPEN.NSP#L15), 15-26 | NUM-CPF, FULL-NAME, STAT-BENEFICIARY, QTY-DEPEND, NAME-DEPEND, DT-BIRTH-DEPEND, RELATION, CPF-DEPEND, STAT-DEPEND, IND-DISABILITY | GRP-DEPEND 1:10 contiene los últimos seis campos |
| [BATCHREL](legacy-sifap/natural-programs/BATCHREL.NSP#L37), 37-40 | NUM-CPF, COD-REGION, UF | Vista plana |
| [CALCDSCT](legacy-sifap/natural-programs/CALCDSCT.NSP#L30), 30-34 | NUM-CPF, FULL-NAME, STAT-BENEFICIARY, UF | Vista plana |
| [VALELEG](legacy-sifap/natural-programs/VALELEG.NSN#L19), 19-31 | NUM-CPF, FULL-NAME, DT-BIRTH, STAT-BENEFICIARY, COD-PROGRAM, AMT-FAMILY-INCOME, QTY-DEPEND, UF, COD-REGION, NUM-NIS, IND-DOCS-OK | GRP-ADDRESS contiene UF/COD-REGION |
| [VALBENEF](legacy-sifap/natural-programs/VALBENEF.NSN#L30), 30-38 | NUM-CPF, FULL-NAME, DT-BIRTH, SEX, UF, CEP, STAT-BENEFICIARY | GRP-ADDRESS contiene UF/CEP; sin acceso en el cuerpo |
| [VALDOCS](legacy-sifap/natural-programs/VALDOCS.NSP#L18), 18-24 | NUM-CPF, FULL-NAME, RG-NUMBER, UF, IND-DOCS-OK | GRP-ADDRESS contiene UF; sin acceso en el cuerpo |
| [CONSBENF](legacy-sifap/natural-programs/CONSBENF.NSP#L22), 22-40 | NUM-CPF, FULL-NAME, DT-BIRTH, SEX, STREET-ADDRESS, NUMBER, DISTRICT, CITY, UF, CEP, COD-REGION, STAT-BENEFICIARY, COD-PROGRAM, AMT-FAMILY-INCOME, QTY-DEPEND, NUM-NIS, DT-REGISTRATION | GRP-ADDRESS contiene desde la calle hasta la región |
| [RELPGT](legacy-sifap/natural-programs/RELPGT.NSP#L33), 33-37 | NUM-CPF, FULL-NAME, UF | GRP-ADDRESS contiene UF |

### PROGRAM-V, VIEW OF SOCPROG

| Miembros / evidencia de declaración | Subconjunto de campos declarados |
|---|---|
| [BATCHPGT](legacy-sifap/natural-programs/BATCHPGT.NSP#L59), 59-65 | COD-PROGRAM, TYPE-PROGRAM, AMT-BASE-INDIVIDUAL, FACTOR-ADJUST, STAT-PROGRAM, MAX-PERCAP-INCOME |
| [CALCBENF](legacy-sifap/natural-programs/CALCBENF.NSN#L45), 45-50 | COD-PROGRAM, TYPE-PROGRAM, AMT-BASE-INDIVIDUAL, FACTOR-ADJUST, STAT-PROGRAM |
| [VALELEG](legacy-sifap/natural-programs/VALELEG.NSN#L33), 33-42 | COD-PROGRAM, NAME-PROGRAM, TYPE-PROGRAM, AMT-BASE-INDIVIDUAL, COD-ELIGIBILITY, STAT-PROGRAM, MAX-PERCAP-INCOME, AGE-MIN, AGE-MAX |
| [CADPROG](legacy-sifap/natural-programs/CADPROG.NSP#L15), 15-27 | COD-PROGRAM, NAME-PROGRAM, TYPE-PROGRAM, AMT-BASE-INDIVIDUAL, COD-ELIGIBILITY, DT-CREATION, DT-CLOSURE, STAT-PROGRAM, MAX-PERCAP-INCOME, AGE-MIN, AGE-MAX, FACTOR-ADJUST |

### PAYMENT-V, VIEW OF PAYMENT

| Miembros / evidencia de declaración | Subconjunto de campos declarados | Contexto de grupo |
|---|---|---|
| [BATCHPGT](legacy-sifap/natural-programs/BATCHPGT.NSP#L44), 44-57 | NUM-PAYMENT, NUM-CPF, COD-PROGRAM, YEAR-MONTH-REF, AMT-GROSS, AMT-DISC-TOTAL, AMT-NET, DT-GENERATION, STAT-PAYMENT, TYPE-PAYMENT, AMT-BONUS, NUM-BATCH, SEQ-BATCH | Vista plana |
| [CALCBENF](legacy-sifap/natural-programs/CALCBENF.NSN#L32), 32-43; [RELPGT](legacy-sifap/natural-programs/RELPGT.NSP#L20), 20-31 | NUM-PAYMENT, NUM-CPF, COD-PROGRAM, YEAR-MONTH-REF, AMT-GROSS, AMT-DISC-TOTAL, AMT-NET, DT-GENERATION, STAT-PAYMENT, TYPE-PAYMENT, AMT-BONUS | Mismo conjunto de campos, el orden de la fuente difiere |
| [BATCHREL](legacy-sifap/natural-programs/BATCHREL.NSP#L25), 25-35 | NUM-PAYMENT, NUM-CPF, COD-PROGRAM, YEAR-MONTH-REF, AMT-GROSS, AMT-DISC-TOTAL, AMT-NET, STAT-PAYMENT, TYPE-PAYMENT, AMT-BONUS | Sin campo de fecha de generación |
| [BATCHCON](legacy-sifap/natural-programs/BATCHCON.NSP#L23), 23-34 | NUM-PAYMENT, NUM-CPF, COD-PROGRAM, YEAR-MONTH-REF, AMT-GROSS, AMT-NET, STAT-PAYMENT, DT-GENERATION, DT-CREDIT, COD-BANK, COD-BANK-RETURN | Vista plana |
| [CALCCORR](legacy-sifap/natural-programs/CALCCORR.NSP#L16), 16-27 | NUM-PAYMENT, NUM-CPF, YEAR-MONTH-REF, AMT-GROSS, AMT-DISC-TOTAL, AMT-NET, DT-GENERATION, STAT-PAYMENT, AMT-CORR, DT-CORR, IND-CORR | Vista plana |
| [CALCDSCT](legacy-sifap/natural-programs/CALCDSCT.NSP#L15), 15-28 | NUM-PAYMENT, NUM-CPF, AMT-GROSS, AMT-DISC-TOTAL, YEAR-MONTH-REF, TYPE-DISC, AMT-DISC, PCT-DISC, DT-START-DISC, DT-END-DISC, NUM-CASE | GRP-DISC 1:8 contiene los últimos seis campos |
| [CONSBENF](legacy-sifap/natural-programs/CONSBENF.NSP#L42), 42-51 | NUM-PAYMENT, NUM-CPF, YEAR-MONTH-REF, AMT-GROSS, AMT-DISC-TOTAL, AMT-NET, STAT-PAYMENT, TYPE-PAYMENT, DT-GENERATION | Vista plana |

### AUDIT-V, VIEW OF AUDIT

Los siete llamadores del copycode de auditoría declaran este conjunto tipado común:

```text
N15: NUM-AUDIT
N8: DT-EVENT
N6: HR-EVENT
N14: TS-EVENT
A2: COD-ACTION
A8: COD-MODULE, USR-EVENT
A80: DESCR-ACTION
A4: TYPE-ENTITY
A15: ID-ENTITY
A11: NUM-CPF-AFFECTED
A16: NAME-JOB-BATCH
A1: STAT-BATCH
```

Evidencia: [BATCHPGT](legacy-sifap/natural-programs/BATCHPGT.NSP#L68), 68-81;
[BATCHCON](legacy-sifap/natural-programs/BATCHCON.NSP#L36), 36-51;
[CADBENEF](legacy-sifap/natural-programs/CADBENEF.NSP#L39), 39-52;
[CADDEPEN](legacy-sifap/natural-programs/CADDEPEN.NSP#L29), 29-42;
[CADPROG](legacy-sifap/natural-programs/CADPROG.NSP#L30), 30-43;
[CALCCORR](legacy-sifap/natural-programs/CALCCORR.NSP#L30), 30-43;
[CONSBENF](legacy-sifap/natural-programs/CONSBENF.NSP#L54), 54-67.
BATCHCON declara además `AMT-PREV` y `AMT-NEW`, ambos `A60`.

RELAUDIT tiene un subconjunto diferente: `NUM-AUDIT N15`, `DT-EVENT N8`, `HR-EVENT N6`,
`USR-EVENT A8`, `COD-ACTION A2`, `TYPE-ENTITY A4`, `ID-ENTITY A15`,
`AMT-PREV A60`, `AMT-NEW A60`, `DESCR-ACTION A80`:
[RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L21), 21-31.

## Miembros sin DEFINE DATA

CCAUDIT y CCVALCPF utilizan las declaraciones del miembro que los incluye; sus
ejemplos comentados de campos requeridos no son áreas de datos compiladas
independientes. Se leyeron ambos cuerpos y sus condiciones están cubiertas en el catálogo.

Los dos JCL tienen asignaciones DD, parámetros de trabajo y entradas Natural en
línea, no variables Natural. `&SYSUID` aparece en la configuración de notificación JOB:
[SIFAPJ01.jcl](legacy-sifap/natural-programs/SIFAPJ01.jcl#L35), 35-37;
[SIFAPJ02.jcl](legacy-sifap/natural-programs/SIFAPJ02.jcl#L38), 38-40.
Sus tamaños de registro y entradas están documentados en el [mapa de dependencias](dependency-map.md).

## Comprobaciones de revisión

- [x] Se distinguen las declaraciones de parámetros, locales, importadas, de vistas y requeridas por copycode.
- [x] Se conservan los nombres, formatos y dimensiones, incluidos los campos aparentemente no utilizados.
- [x] Los 24 miembros de la biblioteca tienen contexto de declaración o una explicación explícita de no aplicabilidad.
- [ ] Validar la compilación Natural y la representación numérica física antes de la traducción.
