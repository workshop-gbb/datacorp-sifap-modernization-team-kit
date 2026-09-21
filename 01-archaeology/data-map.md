# Mapa de datos de Adabas - evidencia de origen

> **Ruta:** [Kit del equipo](../README.md) > [Etapa 1](README.md) > **Mapa de datos**

**Lectura a nivel de campo de los cuatro DDM y del FDT físico proporcionado.**

| Campo | Valor |
|---|---|
| Fecha / equipo | 2026-09-10 / [Pendiente de completar por el equipo] |
| Alcance | 4 DDM, 1 FDT; sin inspección de la base de datos en vivo |
| Cobertura | 199 declaraciones de campos que contienen valores, incluidos campos MU; 7 declaraciones de grupos; 14 descriptores derivados |
| Evidencia | Filas de campos DDM y líneas de origen físicas; los comentarios históricos no son hechos actuales de producción |
| Límite de decisión | Aquí no se aprueba ningún esquema, migración o restricción de PostgreSQL ni ninguna decisión del dominio de negocio |

## Convenciones de lectura

`A` es alfanumérico, `N` es numérico de Natural y `P` es numérico empaquetado. Las longitudes decimales de DDM
como `9,2` se transcriben a continuación como `9.2` para compararlas con la notación de origen,
no como precisión SQL ni asignación física de bytes verificadas de forma independiente.
En almacenamiento, `N` significa supresión de nulos, `F` almacenamiento fijo y `-` ausencia de marcador.
En descriptores, `U` significa único, `D` ordinario, `S` superdescriptor, `H` hiperdescriptor y
`P` fonético. Estas letras pertenecen a columnas diferentes y no son intercambiables.
Una declaración `M` es un campo multivalor; un grupo `P` es un grupo periódico.
Los límites son las declaraciones de la vista proporcionada, no un límite universal de Adabas.

## Archivos y claves

| DDM | DBID / FNR | Descriptores únicos | Campos / grupos / derivados | Origen |
|---|---|---|---|---|
| BENEFIC | 057 / 150 | AA registro, AB CPF, AM NIS, AN número de beneficio | 69 / 2 / 5 | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L31), 31-166 |
| SOCPROG | 057 / 151 | AA código de programa | 41 / 2 / 1 | [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L20), 20-116 |
| PAYMENT | 057 / 152 | AA número de pago | 57 / 1 / 4 | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L26), 26-145 |
| AUDIT | 057 / 153 | AA número de auditoría | 32 / 2 / 4 | [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L23), 23-118 |

Los cuatro especifican la secuencia predeterminada `AA`. Otros números de archivo en los comentarios de los programas
no reemplazan estas vinculaciones. Las declaraciones de descriptores únicos no demuestran
que un programa asigne un identificador válido ni imponga relaciones entre archivos.

## Registros sintéticos para estos archivos

Agregados después de la aceptación de H1 como material de referencia. No modifican ninguna lectura de campos,
mapeo ni decisión registrados en este documento.

[`legacy-seed-data/`](legacy-seed-data/) contiene los mismos registros de ancho fijo cargados
en el Adabas del laboratorio compartido: 500 BENEFIC, 2000 PAYMENT, 200 AUDIT y 6 SOCPROG.
Los archivos `layout-*.txt` indican el ancho en bytes de cada campo y `generate_seed.py`
reproduce los datos byte por byte. Los registros son sintéticos; sus dígitos de control de CPF y NIS
solo son válidos para ejercitar los validadores heredados.

Se aplican dos precauciones antes de cualquier carga en PostgreSQL. Los campos decimales empaquetados son BCD
binario y no pueden leerse como texto. Convertir un identificador a número descarta
los ceros iniciales que el límite H1-D03 aceptado exige conservar.

## BENEFIC fields

Origen: [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L39), 39-140.
Cada fila siguiente conserva el nombre corto del campo, el nombre lógico, el formato y los marcadores.

| DB | Nombre lógico | Formato / grupo | Almacenamiento / descriptor | Observación de origen o agrupación |
|---|---|---|---|---|
| AA | NUM-REGISTRATION | N11 | - / U | Clave de registro alternativa |
| AB | NUM-CPF | A11 | - / U | CPF sin formato |
| AC | FULL-NAME | A60 | N / - | Nombre oficial |
| AD | MOTHER-NAME | A60 | N / - | La observación indica que es obligatorio; el almacenamiento está suprimido |
| AE | FATHER-NAME | A60 | N / - | Opcional |
| AF | DT-BIRTH | N8 | - / D | YYYYMMDD |
| AG | SEX | A1 | F / - | M/F/I |
| AH | MARITAL-STAT | A1 | F / - | S/C/D/V/U |
| AI | RG-NUMBER | A15 | N / - | Documento de identidad |
| AJ | RG-AGENCY | A10 | N / - | Autoridad emisora |
| AK | RG-UF | A2 | N / - | Estado emisor |
| AL | RG-DT-ISSUE | N8 | N / - | YYYYMMDD |
| AM | NUM-NIS | N11 | N / U | NIS/PIS-PASEP |
| AN | NUM-BENEFIT | N13 | N / U | Número de concesión |
| BA | GRP-ADDRESS | G, nivel 1 | - / - | BB-BJ están en el nivel 2 |
| BB | STREET-ADDRESS | A60 | N / - | Calle |
| BC | NUMBER | A10 | N / - | Número de dirección alfanumérico |
| BD | ADDRESS-COMPL | A30 | N / - | Complemento |
| BE | DISTRICT | A40 | N / - | Grupo de dirección |
| BF | CITY | A40 | N / - | Grupo de dirección |
| BG | UF | A2 | - / D | Estado |
| BH | CEP | N8 | N / - | Código postal |
| BI | COD-IBGE | N7 | N / - | Municipio |
| BJ | COD-REGION | A2 | - / D | La observación indica 01-05 o 99 |
| CA | COD-PROGRAM | A4 | - / D | Referencia de programa |
| CB | DT-REGISTRATION | N8 | - / D | YYYYMMDD |
| CC | DT-START-BENEF | N8 | - / - | YYYYMMDD |
| CD | DT-END-BENEF | N8 | - / - | Cero significa sin finalización |
| CE | STAT-BENEFICIARY | A1 | F / D | A/S/C/I/D |
| CF | REASON-STAT | A3 | N / - | No se proporcionó la tabla de códigos externa/interna |
| CG | DT-LAST-STAT | N8 | N / - | YYYYMMDD |
| CH | AMT-FAMILY-INCOME | P9.2 | N / - | Ingreso familiar declarado |
| CI | QTY-FAMILY-MEMBERS | N2 | - / - | Cantidad de integrantes del hogar |
| CJ | IND-PERCAP-INCOME | P7.2 | N / - | Ingreso calculado por persona |
| CK | QTY-DEPEND | N2 | N / - | La observación indica cantidad activa |
| CL | IND-DOCS-OK | A1 | F / - | S/N |
| DA | GRP-DEPEND | PE 1:10 | - / - | DB-DG se repiten juntos |
| DB | CPF-DEPEND | A11 | N / - | CPF o valor compuesto solo por ceros |
| DC | NAME-DEPEND | A60 | N / - | Grupo de dependientes |
| DD | DT-BIRTH-DEPEND | N8 | N / - | YYYYMMDD |
| DE | RELATION | A2 | F / - | FI/CJ/NT/TU |
| DF | STAT-DEPEND | A1 | F / - | A/I/D |
| DG | IND-DISABILITY | A1 | F / - | S/N |
| EA | PHONE-LANDLINE | A14 | N / - | Teléfono con formato |
| EB | PHONE-MOBILE | A15 | N / - | Móvil con formato |
| EC | EMAIL | A80 | N / - | Correo electrónico de notificación |
| ED | NUM-PHONE | A15, MU 1:5 | N / - | Teléfonos adicionales |
| FA | IND-BIOMETRICS | A1 | F / - | S/N/P |
| FB | DT-COLLECT-BIO | N8 | N / - | YYYYMMDD |
| FC | COD-STATION-BIO | A6 | N / - | Estación de recopilación |
| FD | DIGITAL-HASH | A64 | N / - | La observación indica que no está implementado |
| GA | DT-INSERT | N8 | - / D | YYYYMMDD |
| GB | HR-INSERT | N6 | - / - | HHMMSS |
| GC | USR-INSERT | A8 | N / - | Inicio de sesión de Natural |
| GD | DT-LAST-UPDATE | N8 | N / - | YYYYMMDD |
| GE | HR-LAST-UPDATE | N6 | N / - | HHMMSS |
| GF | USR-LAST-UPDATE | A8 | N / - | Inicio de sesión de Natural |
| GG | NUM-VERSION | N5 | - / - | La observación indica control de concurrencia |
| HA | COD-BANK | A3 | N / D | Código FEBRABAN |
| HB | COD-BRANCH | A6 | N / - | Sucursal |
| HC | NUM-ACCOUNT | A13 | N / - | Cuenta con dígito de control |
| HD | TYPE-ACCOUNT | A1 | F / - | C/P/S |
| HE | IND-PORTABILITY | A1 | F / - | S/N |
| IA | IND-DEATH | A1 | F / D | S/N, observación de SISOBI |
| IB | DT-DEATH | N8 | N / - | Cero significa que no se proporcionó |
| IC | COD-REASON-BLOCK | A2 | N / D | No se proporcionó la tabla de códigos |
| ID | IND-JUDICIAL | A1 | F / - | S/N |
| IE | NUM-CASE | A20 | N / - | Causa judicial |
| IG | COD-PAYER-AGENCY | N5 | N / D | Organismo pagador; no se declaró ningún campo IF |
| JA | IND-LEGAL-REPRESENTATIVE | A1 | F / - | S/N |
| JB | CPF-REPRESENTATIVE | A11 | N / D | CPF del representante |

## PAYMENT fields

Origen: [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L34), 34-121.

| DB | Nombre lógico | Formato / grupo | Almacenamiento / descriptor | Observación de origen o agrupación |
|---|---|---|---|---|
| AA | NUM-PAYMENT | N15 | - / U | Secuencia única |
| AB | NUM-CPF | A11 | - / D | CPF del beneficiario |
| AC | NUM-REGISTRATION | N11 | N / - | Registro del beneficiario |
| AD | COD-PROGRAM | A4 | - / D | Programa |
| AE | YEAR-MONTH-REF | N6 | - / D | YYYYMM |
| AF | NUM-CYCLE | N6 | - / D | Ciclo de procesamiento |
| BA | AMT-GROSS | P9.2 | - / - | Bruto |
| BB | AMT-NET | P9.2 | - / - | Bruto menos descuento |
| BC | AMT-DISC-TOTAL | P7.2 | N / - | Descuento total |
| BD | AMT-BONUS | P9.2 | N / - | Bonificación |
| CA | GRP-DISC | PE 1:8 | - / - | CB-CG se repiten juntos |
| CB | TYPE-DISC | A3 | N / - | IR/JD/CS/PA/EM/TX/OU/EX |
| CC | AMT-DISC | P7.2 | N / - | Importe fijo |
| CD | PCT-DISC | P3.2 | N / - | Porcentaje |
| CE | NUM-CASE | A20 | N / - | Si es JD |
| CF | DT-START-DISC | N8 | N / - | YYYYMMDD |
| CG | DT-END-DISC | N8 | N / - | Cero significa indefinido |
| DA | STAT-PAYMENT | A1 | F / D | P pendiente, G generado, E emitido, C confirmado, D devuelto, X cancelado, R reprocesado |
| DB | DT-GENERATION | N8 | - / D | Fecha de generación |
| DC | HR-GENERATION | N6 | - / - | HHMMSS |
| DD | DT-ISSUE | N8 | N / - | Enviado al banco |
| DE | DT-CONFIRMATION | N8 | N / - | Respuesta del banco |
| DF | DT-CANCELLATION | N8 | N / - | Si corresponde |
| DG | REASON-CANCELLATION | A3 | N / - | No se proporcionó la tabla de códigos |
| EA | COD-BANK | A3 | N / D | FEBRABAN |
| EB | COD-BRANCH | A6 | N / - | Sucursal |
| EC | NUM-ACCOUNT | A13 | N / - | Cuenta |
| ED | TYPE-ACCOUNT | A1 | F / - | C/P |
| EE | COD-OPERATION | A3 | N / - | Operación de Caixa |
| EF | DT-CREDIT | N8 | N / D | Fecha de abono en la cuenta |
| EG | TYPE-PAYMENT | A1 | F / D | N normal, R retroactivo, A bonificación, C corrección |
| FA | NUM-OB-SIAFI | A12 | N / - | Orden bancaria |
| FB | NUM-NE-SIAFI | A12 | N / - | Nota de compromiso |
| FC | COD-UG-ISSUER | A6 | N / - | Unidad de gestión |
| FD | COD-MANAGEMENT | A5 | N / - | Código de gestión |
| FE | STAT-INTEG-SIAFI | A1 | F / - | I/P/E |
| FF | NUM-BATCH | N8 | - / D | Lote de remesas |
| FG | SEQ-BATCH | N6 | - / - | Secuencia del lote |
| GA | DT-RECONCIL | N8 | N / - | Fecha de conciliación |
| GB | STAT-RECONCIL | A1 | F / - | C/D/P/N |
| GC | AMT-RECONCILED | P9.2 | N / - | Importe confirmado por el banco |
| GD | COD-BANK-RETURN | A2 | N / D | Código de devolución |
| GE | DESCR-BANK-RETURN | A40 | N / - | Descripción de la devolución |
| GF | DT-RETURN | N8 | N / - | Fecha de devolución |
| GG | IND-REVERSAL | A1 | F / - | S/N |
| GH | NUM-PAYMENT-ORIGIN | N15 | N / D | Referencia del pago original |
| GI | AMT-CORR | P9.2 | N / - | Importe de corrección |
| GJ | DT-CORR | N8 | N / - | Fecha de corrección |
| GK | IND-CORR | A1 | F / - | S/N |
| HA | HASH-REMITTANCE-FILE | A64 | N / - | Texto SHA-256 |
| HB | HASH-RETURN-FILE | A64 | N / - | Texto SHA-256 |
| HC | COD-OCCURRENCE | A3, MU 1:10 | N / - | Incidencias bancarias |
| IA | DT-INSERT | N8 | - / - | YYYYMMDD |
| IB | HR-INSERT | N6 | - / - | HHMMSS |
| IC | USR-INSERT | A8 | N / - | Login |
| ID | DT-LAST-UPDATE | N8 | N / - | YYYYMMDD |
| IE | HR-LAST-UPDATE | N6 | N / - | HHMMSS |
| IF | USR-LAST-UPDATE | A8 | N / - | Campo de control |

## SOCPROG fields

Origen: [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L28), 28-98.

| DB | Nombre lógico | Formato / grupo | Almacenamiento / descriptor | Observación de origen o agrupación |
|---|---|---|---|---|
| AA | COD-PROGRAM | A4 | - / U | Clave de programa |
| AB | NAME-PROGRAM | A60 | - / - | Nombre oficial |
| AC | ACRONYM-PROGRAM | A10 | N / - | Acrónimo |
| AD | TYPE-PROGRAM | A1 | F / D | A/T/P |
| AE | RESPONSIBLE-AGENCY | A10 | N / - | Organismo |
| AF | CREATION-LAW | A20 | N / - | Referencia de ley/decreto |
| AG | DT-CREATION | N8 | - / - | YYYYMMDD |
| AH | DT-CLOSURE | N8 | - / - | Cero significa activo |
| AI | STAT-PROGRAM | A1 | F / D | A/I/E |
| BA | AMT-BASE-INDIVIDUAL | P7.2 | - / - | Base por persona |
| BB | AMT-BASE-FAMILY | P7.2 | - / - | Base por familia |
| BC | AMT-CEILING-BENEF | P9.2 | - / - | Beneficio máximo |
| BD | AMT-FLOOR-BENEF | P7.2 | - / - | Beneficio mínimo |
| BE | PCT-ANNUAL-ADJUST | P3.2 | N / - | Porcentaje anual |
| BF | DT-LAST-ADJUST | N8 | N / - | YYYYMMDD |
| BG | FACTOR-K | P5.4 | N / - | Explícitamente no documentado en las observaciones |
| BH | FACTOR-ADJUST | P3.4 | N / - | Ajuste base |
| CA | MAX-PERCAP-INCOME | P7.2 | - / - | Límite por persona |
| CB | AGE-MIN | N3 | - / - | Cero significa sin límite |
| CC | AGE-MAX | N3 | - / - | Cero significa sin límite |
| CD | IND-REQUIRES-CHILDREN | A1 | F / - | S/N |
| CE | QTY-MIN-CHILDREN | N2 | - / - | Condicionado a CD |
| CF | IND-REQUIRES-SCHOOL | A1 | F / - | S/N |
| CG | IND-REQUIRES-VACCINE | A1 | F / - | S/N |
| CH | IND-REQUIRES-PRENATAL | A1 | F / - | S/N |
| CI | IND-REQUIRES-BIOMETRICS | A1 | F / - | S/N |
| CJ | COD-ELIGIBILITY | A5 | N / D | Referencia de ticket, no una gramática completa |
| DA | GRP-CALC-BAND | PE 1:5 | - / - | DB-DF se repiten juntos |
| DB | INCOME-START | P7.2 | N / - | Inicio del tramo |
| DC | INCOME-END | P7.2 | N / - | Fin del tramo |
| DD | FACTOR-MULTIPLIER | P3.4 | N / - | Multiplicador |
| DE | AMT-ADDITIONAL | P7.2 | N / - | Suplemento fijo |
| DF | IND-ACCUM | A1 | F / - | S acumula el tramo anterior |
| EA | TYPE-DISC-APPLIC | A3, MU 1:8 | N / - | IR/JD/CS/PA/EM/TX/OU/EX |
| FA | GRP-REGIONAL-PARAM | PE 1:6 | - / - | Cinco regiones más una especial |
| FB | COD-REGION | A2 | N / - | 01-05 o 99 |
| FC | FACTOR-REGIONAL | P3.4 | N / - | Multiplicador |
| FD | AMT-REG-COMPLEMENT | P7.2 | N / - | Suplemento fijo |
| FE | IND-ACTIVE-REGION | A1 | F / - | S/N |
| GA | DT-INSERT | N8 | - / - | YYYYMMDD |
| GB | USR-INSERT | A8 | N / - | Campo de control |
| GC | DT-LAST-UPDATE | N8 | N / - | YYYYMMDD |
| GD | USR-LAST-UPDATE | A8 | N / - | Campo de control |

## AUDIT fields

Origen: [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L31), 31-94.
Los grupos anterior/posterior contienen matrices MU independientes, no un único grupo periódico.
Este listado no garantiza su correspondencia posicional ni la coherencia de sus cantidades.

| DB | Nombre lógico | Formato / grupo | Almacenamiento / descriptor | Observación de origen o agrupación |
|---|---|---|---|---|
| AA | NUM-AUDIT | N15 | - / U | Secuencia única |
| AB | DT-EVENT | N8 | - / D | YYYYMMDD |
| AC | HR-EVENT | N6 | - / - | HHMMSS |
| AD | TS-EVENT | N14 | N / - | YYYYMMDDHHMMSS |
| AE | NUM-TRANSACTION | A8 | N / D | Transacción CICS |
| BA | COD-ACTION | A2 | F / D | IN/AL/EX/CO/LG/LO/BT/ER/AU/RE |
| BB | COD-MODULE | A8 | N / - | Nombre del miembro Natural |
| BC | DESCR-ACTION | A80 | N / - | Descripción |
| CA | TYPE-ENTITY | A4 | - / D | BENF/PGTO/PROG/ADMN/SIST |
| CB | ID-ENTITY | A15 | - / D | Identificador de entidad |
| CC | NUM-CPF-AFFECTED | A11 | N / D | CPF, si corresponde |
| DA | GRP-BEFORE | G, nivel 1 | - / - | DB/DC están en el nivel 2 |
| DB | FIELD-UPDATED-PREV | A30, MU 1:20 | N / - | Nombres de campos |
| DC | VALUE-PREV | A80, MU 1:20 | N / - | Valores anteriores |
| DD | GRP-AFTER | G, nivel 1 | - / - | DE/DF están en el nivel 2 |
| DE | FIELD-UPDATED-AFTER | A30, MU 1:20 | N / - | Nombres de campos |
| DF | VALUE-AFTER | A80, MU 1:20 | N / - | Valores nuevos |
| DG | AMT-PREV | A60 | N / - | Escalar, coexiste con DC |
| DH | AMT-NEW | A60 | N / - | Escalar, coexiste con DF |
| EA | USR-EVENT | A8 | - / D | Inicio de sesión de Natural |
| EB | NAME-USER | A40 | N / - | Nombre completo |
| EC | COD-PROFILE | A3 | N / - | ADM/OPR/CON/AUD/SUP |
| ED | COD-ASSIGNMENT | A10 | N / - | Unidad organizativa |
| EE | IP-ORIGIN | A15 | N / - | Texto de la dirección de origen |
| EF | ID-SESSION | A20 | N / - | Identificador de sesión |
| EG | COD-TERMINAL | A8 | N / D | Terminal |
| EH | COD-LU | A8 | N / - | VTAM LU |
| FA | NUM-CYCLE-BATCH | N6 | N / - | Ciclo |
| FB | NUM-SEQ-BATCH | N10 | N / - | Secuencia del ciclo |
| FC | NAME-JOB-BATCH | A16 | N / - | Nombre del trabajo |
| FD | STAT-BATCH | A1 | F / - | S/E/W |
| FE | DESCR-ERR-BATCH | A120 | N / - | Mensaje de error |
| GA | ID-CORRELATION | A36 | N / - | UUID de operación compuesta |
| GB | NUM-SEQ-CORRELATION | N3 | N / - | Secuencia dentro de la operación |

## Descriptores derivados

| Archivo / DB | Nombre | Formato / tipo | Composición indicada | Evidencia |
|---|---|---|---|---|
| BENEFIC PN | PHON-NAME | A20 / fonético | AC | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L144), 144-145 |
| BENEFIC SA | YEAR-BIRTH | N4 / subdescriptor | AF(1-4) | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L146), 146-147 |
| BENEFIC S2 | SUPER-UF-STAT | A3 / super | BG(1-2), CE(1-1) | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L148), 148-149 |
| BENEFIC S3 | SUPER-PROG-STAT | A5 / super | CA(1-4), CE(1-1) | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L150), 150-151 |
| BENEFIC H1 | HYPER-BAND-ELIG | A6 / hyperexit 03 | AF, CJ | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L152), 152-153 |
| PAYMENT SA | YEAR-REF | N4 / subdescriptor | AE(1-4) | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L125), 125-126 |
| PAYMENT S1 | SUPER-CPF-PERIOD | A17 / super | AB(1-11), AE(1-6) | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L127), 127-128 |
| PAYMENT S2 | SUPER-PROG-PERIOD-STAT | A11 / super | AD(1-4), AE(1-6), DA(1-1) | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L129), 129-130 |
| PAYMENT S3 | SUPER-CYCLE-STAT | A7 / super | AF(1-6), DA(1-1) | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L131), 131-132 |
| SOCPROG S2 | SUPER-TYPE-STAT | A2 / super | AD(1-1), AI(1-1) | [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L102), 102-103 |
| AUDIT SA | YEAR-MONTH-EVENT | N6 / subdescriptor | AB(1-6) | [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L98), 98-99 |
| AUDIT S1 | SUPER-DATE-ACTION | A10 / super | AB(1-8), BA(1-2) | [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L100), 100-101 |
| AUDIT S2 | SUPER-ENTITY-DATE | A27 / super | CA(1-4), CB(1-15), AB(1-8) | [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L102), 102-103 |
| AUDIT S3 | SUPER-USR-DATE | A16 / super | EA(1-8), AB(1-8) | [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L104), 104-105 |

Ningún miembro proporcionado implementa hyperexit 03. El nombre de un descriptor por sí solo no
establece su regla ejecutable. S1 en PAYMENT no está marcado como único; la comprobación
de existencia del lote es distinta de una garantía de unicidad para escritores simultáneos.

## Verificación cruzada del FDT físico

Se leyó el [listado FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L1) completo,
1-156. Su marca de tiempo es 2018-03-14, no una medición del sistema actual.

| Superficie | Observación | Evidencia / pregunta |
|---|---|---|
| Identidad del archivo | DB 057, FNR 150; nombres físicos AA..IG en lugar de nombres lógicos largos | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L4), 4-6, 13-87 |
| Formatos | El `U` físico indica numérico desempaquetado; `DE,UQ` indica un descriptor único. `NU` y `FI` son opciones de almacenamiento. | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L97), 97-107 |
| Longitudes empaquetadas | CH ocupa 5 bytes físicos con la observación `9,2`; CJ ocupa 4 con la observación `7,2` | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L44), 44-46; confirmar la precisión/escala con el entorno de ejecución Natural de destino antes de traducir |
| Grupos | BA es GR; DA es PE; ED es MU. Los máximos indicados son DA=10 y ED=5; una línea histórica independiente de límite estricto indica 191. | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L27), 27-36; [grupos](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L55), 55-65; [límites](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L119), 119-121 |
| Definiciones derivadas | PN, SA, S2, S3, H1 coinciden con las composiciones DDM indicadas | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L89), 89-95 |
| Filas físicas ausentes | Los campos DDM JA/JB del representante legal no tienen una fila correspondiente en el FDT proporcionado | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L139), 139-140 frente a [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L81), 81-95; ¿qué extracto es el autoritativo? |
| Semántica de almacenamiento | La advertencia indica que los valores vacíos suprimidos no están en el índice; los campos de negocio obligatorios con datos no pueden inferirse a partir de los indicadores de supresión | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L144), 144-154 |
| Estadísticas históricas | Las cantidades, la capacidad ISN, la compresión, el cifrado y las estimaciones de extracción son afirmaciones del listado archivado | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L113), 113-146; sin verificación en vivo ni conclusión de dimensionamiento actual |

## Relaciones observadas

| Relación | Evidencia | Lo que no se establece |
|---|---|---|
| BENEFIC.COD-PROGRAM a SOCPROG.COD-PROGRAM | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L302), 302-318 | No se infiere imposición de clave externa en la base de datos ni validación del programa al crearlo |
| PAYMENT.NUM-CPF a BENEFIC.NUM-CPF | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L154), 154-161 | Desde la perspectiva de este lector, puede haber huérfanos; no se inspeccionó la población de datos |
| PAYMENT.COD-PROGRAM desde BENEFIC | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L476), 476-478 | No demuestra la propiedad histórica del programa ni la imposición referencial |
| BENEFIC.GRP-DEPEND integrado en el titular | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L191), 191-203 | No se infiere un archivo de dependientes independiente ni una restricción de dependiente único |
| Entidad/tipo de AUDIT y CPF afectado | [CCAUDIT.NSC](legacy-sifap/natural-programs/CCAUDIT.NSC#L82), 82-90 | Referencia polimórfica, no una FK verificada; los campos de correlación no se completan aquí |
| PAYMENT.NUM-PAYMENT-ORIGIN al pago | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L102), 102 | Solo significado declarado; ningún escritor proporcionado demuestra la vinculación de reversión |

## Preguntas entre fuentes

Cada fila es una pregunta abierta; ninguna de las partes se elige silenciosamente como correcta.

| ID | Pregunta y diferencia observada | Evidencia de código | Evidencia de datos |
|---|---|---|---|
| DM-01 | ¿Qué dominio posee los códigos de relación de dependientes: el código FI/CO/IR/OU o el DDM FI/CJ/NT/TU? | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L152), 152-156 | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L91), 91-92 |
| DM-02 | ¿Cómo deben conciliarse los diez espacios de dependientes almacenados, la protección de adición `>5` y la etiqueta de cantidad activa? | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L117), 117-120, 191-203 | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L81), 81-94 |
| DM-03 | ¿Es válido el sexo indefinido `I` o la entrada/validación debería permitir solo M/F? | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L182), 182-186 | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L45), 45 |
| DM-04 | ¿Los códigos de región identifican cinco macrorregiones o las 27 posiciones de tabla utilizadas por los cálculos? | [LDASIFAP.NSL](legacy-sifap/natural-programs/LDASIFAP.NSL#L34), 34-46 | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L66), 66; [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L84), 84-91 |
| DM-05 | ¿El límite de ingresos es por familia o por persona? ¿Deben participar la cantidad de integrantes del hogar y los campos per cápita? | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L174), 174-180 | [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L56), 56; [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L78), 78-80 |
| DM-06 | ¿Qué conecta la K local `.347215`, el `FACTOR-K` almacenado, el ajuste almacenado, el PE regional y los tramos de cálculo? | [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L124), 124-139; [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L258), 258-266 | [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L47), 47-52, 67-91 |
| DM-07 | ¿Qué significados de estado de pago se aplican? El código bancario establece P como pagado y E como revertido, mientras que las etiquetas DDM difieren. | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L204), 204-227 | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L60), 60-62 |
| DM-08 | ¿Los tipos de pago son N/D/T o N/R/A/C? | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L170), 170-179 | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L79), 79-80 |
| DM-09 | ¿Cómo se asignan los códigos de descuento de tres caracteres al procesamiento local de un carácter J/P/I/S/A? | [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L125), 125-174 | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L51), 51-56; [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L78), 78-82 |
| DM-10 | ¿Qué escribe la aprobación de documentación, el nombre de la madre, la cantidad de integrantes del hogar, los datos biométricos, los campos de fallecimiento/bloqueo, la versión y el perfil de auditoría cuando estos extractos no lo hacen? | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L271), 271-328; [CCAUDIT.NSC](legacy-sifap/natural-programs/CCAUDIT.NSC#L82), 82-98 | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L39), 39-140; [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L74), 74-81 |
| DM-11 | ¿Qué resuelve los significados de auditoría CO/CN/DV y la exclusión de EX? | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L130), 130-182 | [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L39), 39-49, 134-145 |
| DM-12 | ¿Existen las particiones históricas de auditoría 154-156 y deben incluirse en los informes solicitados? Solo FNR 153 tiene un DDM proporcionado. | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L111), 111-123 | [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L142), 142-145 |

## Verificación y revisión

- [x] Leer cada DDM y el FDT hasta el final, incluidas las leyendas y notas históricas.
- [x] Conciliar el inventario de campos con 199 declaraciones de origen, 7 grupos y 14 descriptores derivados.
- [x] Mantener diferenciados los grupos ordinarios, los grupos PE y las matrices MU.
- [x] Registrar cada descriptor del lado de origen y las relaciones de consulta reales.
- [ ] Los responsables humanos validan cada pregunta entre fuentes y la interpretación de la precisión física.
- [ ] Obtener evidencia del entorno de ejecución/compilador antes de afirmar la compatibilidad de todas las vistas y asignaciones.

Relacionado: [Candidatos a reglas de negocio](business-rules-catalog.md),
[mapa de dependencias](dependency-map.md), [preguntas abiertas](mysteries-found.md).
