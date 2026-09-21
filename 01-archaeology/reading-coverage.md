# Cobertura de lectura - corpus suministrado completo

> **Ruta:** [Kit del equipo](../README.md) > [Etapa 1](README.md) > **Cobertura de lectura**

**Un registro auditable de la lectura de fuentes, no una afirmación de cobertura de ejecución ni de aceptación humana.**

| Campo | Valor |
|---|---|
| Fecha / rama / aceptación | 2026-09-10 / develop / aceptación informada por el usuario solicitante |
| Alcance solicitado | Todos los miembros de biblioteca y artefactos de Adabas suministrados |
| Biblioteca leída | 24/24: 12 NSP, 5 NSN, 2 NSC, 2 NSA, 1 NSL, 2 JCL |
| Adabas leído | 5/5: 4 DDM y 1 listado físico de FDT |
| Puntos de control estáticos | 219 IF, incluido IF NO RECORDS FOUND; 15 DECIDE; 8 enlaces de informe |
| Puntos de dependencia de fuentes | 9 CALLNAT, 9 INCLUDE, 23 USING; 3 invocaciones de programas JCL por separado |
| Inventario de DDM | 199 declaraciones con valores, incluidas MU, 7 grupos y 14 descriptores derivados |

Los comentarios se leyeron para determinar la procedencia, pero se excluyeron de
los recuentos de control ejecutable. No se editó ningún archivo legado. El usuario
solicitante informó la finalización de la aceptación humana el 2026-09-10; el
agente no recopiló de manera independiente la firma de cada pareja ni presenció
su lectura. El [registro H1](discovery-report.md) libera el alcance aislado de
CPF/NIS, no todas las interpretaciones de negocio sin resolver.

## Catálogo de programas y registro de lectura

Los intervalos incluyen todas las líneas desde el encabezado del archivo hasta el
END final. El autor y la fecha del último cambio se copiaron de los encabezados de
las fuentes; no se infirieron de tablas README, de la hora de modificación de Git
ni de nombres mencionados en la narrativa histórica. La columna de propósito es
una hipótesis de lectura fundamentada en el cuerpo, no una aprobación de negocio.

| Miembro / intervalo de lectura completo | Intervalo DEFINE DATA | Autor del encabezado / último cambio | Hipótesis de propósito fundamentada en el cuerpo | Entradas del catálogo |
|---|---|---|---|---|
| [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L1), 1-596 | 27-156 | Carlos Roberto da Silva / 2016-03-18 | Filtrar beneficiarios, invocar validadores/cálculo, calcular localmente, almacenar y exportar pagos | BP-01..20 |
| [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L1), 1-280 | 22-78 | Patricia Gomes de Souza / 2014-06-05 | Agregar los pagos del período por región/estado e imprimir/archivar los totales | BL-01..07 |
| [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L1), 1-347 | 20-103 | Marcos Antonio Ribeiro / 2017-05-11 | Comparar los registros de retorno bancario con los pagos, actualizar el estado y auditar | BC-01..08 |
| [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L1), 1-430 | 13-104 | Carlos Roberto da Silva / 2012-09-12 | Insertar/actualizar campos del beneficiario con validación mixta de bloqueo y advertencia | CA-01..10 |
| [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L1), 1-247 | 12-82 | Ana Lucia Pereira / 2012-09-12 | Añadir ocurrencias de dependientes al registro de un titular | DP-01..08 |
| [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L1), 1-188 | 12-72 | Marcos Antonio Ribeiro / 2012-11-18 | Añadir/consultar parámetros del programa y calcular la base ajustada | PR-01..05 |
| [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L1), 1-378 | 16-93 | Carlos Roberto da Silva / 2016-06-14 | Calcular importes, almacenar un pago y devolver valores al invocador | CB-01..09 |
| [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L1), 1-255 | 12-82 | Patricia Gomes de Souza / 2016-06-14 | Aplicar el índice local seleccionado al importe bruto del pago y registrar correcciones positivas | CR-01..06 |
| [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L1), 1-217 | 12-57 | Roberto Mendes Junior / 2016-06-14 | Recalcular el total de deducciones de un pago a partir de la contribución y los elementos PE | DS-01..07 |
| [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L1), 1-333 | 15-71 | Marcia Helena Oliveira / 2011-08-18 | Devolver resultados de validación de CPF/fecha/nombre/UF/estado | VB-01..07 |
| [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L1), 1-243 | 14-52 | Ana Lucia Pereira / 2011-08-18 | Validar el CPF/RG/NIS de entrada con una ruta de restablecimiento del resultado para un prefijo especial | VD-01..06 |
| [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L1), 1-269 | 15-66 | Jose Ferreira dos Santos / 2013-04-05 | Comprobar la elegibilidad almacenada del beneficiario/programa y devolver el primer motivo | VE-01..10 |
| [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L1), 1-316 | 18-104 | Marcia Helena Oliveira / 2018-05-30 | Consultar el beneficiario/historial y escribir una auditoría de acceso | CQ-01..07 |
| [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L1), 1-273 | 17-72 | Ana Lucia Pereira / 2018-05-30 | Imprimir detalles de pagos del período, subtotales por cambio de programa y totales | RP-01..06 |
| [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L1), 1-305 | 18-66 | Roberto Mendes Junior / 2018-05-30 | Filtrar detalles de auditoría y, opcionalmente, imprimir recuentos de ocurrencias por fecha | RA-01..08 |
| [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L1), 1-96 | 28-42 | Marcia Helena Oliveira / 2011-06-07 | Validar el CPF mediante el copycode compartido y devolver códigos PDA | SC-01..03 |
| [SUBVALNI.NSN](legacy-sifap/natural-programs/SUBVALNI.NSN#L1), 1-152 | 38-50 | Roberto Mendes Junior / 2015-09-30 | Validar los dígitos del NIS y devolver códigos PDA | SN-01..03 |

El [catálogo de reglas de negocio](business-rules-catalog.md) describe las
condiciones y acciones por bloque. El [diccionario de declaraciones](program-data-dictionary.md)
enumera todos los campos locales/de parámetros, las áreas importadas y los
subconjuntos de vistas declarados.

## Miembros de apoyo

| Miembro / intervalo de lectura completo | Autor del encabezado / último cambio | Contenido registrado | Ubicación |
|---|---|---|---|
| [CCAUDIT.NSC](legacy-sifap/natural-programs/CCAUDIT.NSC#L1), 1-100 | Adilson Batista / 2015-07-10 | Campos obligatorios, rama de inicialización, marca temporal, rama por lotes y STORE sin commit | AU-01..03; diccionario de declaraciones |
| [CCVALCPF.NSC](legacy-sifap/natural-programs/CCVALCPF.NSC#L1), 1-130 | Carlos Roberto da Silva / 2011-06-07 | Campos obligatorios, comprobaciones de máscara/dígitos iguales y ambos dígitos de control | CV-01..02; diccionario de declaraciones |
| [PDACALC.NSA](legacy-sifap/natural-programs/PDACALC.NSA#L1), 1-79 | Carlos Roberto da Silva / 2015-09-30 | Los 16 campos posicionales y el contrato de retorno declarado | Declaraciones compartidas del catálogo; diccionario |
| [PDAVALID.NSA](legacy-sifap/natural-programs/PDAVALID.NSA#L1), 1-57 | Marcia Helena Oliveira / 2011-06-07 | Los 6 campos posicionales y el contrato de retorno declarado | Declaraciones compartidas del catálogo; diccionario |
| [LDASIFAP.NSL](legacy-sifap/natural-programs/LDASIFAP.NSL#L1), 1-107 | Carlos Roberto da Silva / 2015-09-30 | Los 24 campos, matrices, valores iniciales y pivote de siglo | Declaraciones compartidas del catálogo; diccionario |
| [SIFAPJ01.jcl](legacy-sifap/natural-programs/SIFAPJ01.jcl#L1), 1-101 | Carlos Roberto da Silva / 2015-07-10 | DD, período de entrada, condiciones de copia/aviso y comentarios del planificador/reinicio | J1-01..03; mapa de dependencias |
| [SIFAPJ02.jcl](legacy-sifap/natural-programs/SIFAPJ02.jcl#L1), 1-108 | Patricia Gomes de Souza / 2013-02-14 | Ambos pasos del programa, DD, períodos/filtro y comentarios del planificador/reinicio | J2-01..03; mapa de dependencias |

Las áreas de datos no tienen cuerpos IF/DECIDE ejecutables. Las condiciones de
copycode se cuentan una vez en su propia fuente, sin multiplicarlas por el número
de inclusores. Las condiciones JCL se registran por separado y no se cuentan como
sentencias IF de Natural.

## Control-block intervals

Los números corresponden a líneas físicas del miembro enlazado. Los intervalos IF
anidados se enumeran individualmente; `IF NO RECORDS FOUND` termina en
`END-NOREC`. El catálogo puede agrupar protecciones anidadas en un solo candidato,
por lo que los recuentos de candidatos no deben equipararse con los recuentos de
puntos de control. Se leyeron las acciones ELSE/NONE y las alternativas comentadas.

| Miembro | Intervalos IF | Intervalos DECIDE | Enlaces de informe / controlador de errores |
|---|---|---|---|
| [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L171) | 171-173; 256-259; 263-266; 279-288; 295-298; 303-313; 319-321; 322-325; 339-347; 341-345; 376-379; 390-394; 397-409; 400-408; 403-407; 415-427; 418-426; 421-425; 442-454; 448-453; 458-462; 466-468; 513-516; 558-561; 562-565; 587-590 | Ninguno | ON ERROR 572-582 |
| [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L145) | 145-147; 172-176; 179-185; 189-191; 193-235; 290-293 | 204-232 | ON ERROR 299-308 |
| [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L119) | 119-122; 136-138; 147-163; 150-162; 153-161; 156-160; 203-206 | 177-190 | AT BREAK 128-130; AT END 132-134; ON ERROR 258-266 |
| [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L139) | 139-143; 145-149; 164-168; 170-174; 176-180; 182-186; 199-201; 207-209; 213-217; 219-223; 245-247; 250-252; 254-256; 266-268; 337-339; 385-389; 391-394; 404-408; 410-412 | 271-331; 350-374 | ON ERROR 423-428 |
| [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L97) | 97-99; 105-108; 110-113; 117-120; 147-150; 152-156; 158-160; 169-171; 177-182; 186-188; 216-218 | Ninguno | ON ERROR 240-245 |
| [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L84) | 84-87; 89-92; 112-114; 118-121; 168-170 | Ninguno | ON ERROR 181-186 |
| [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L158) | 158-162; 167-171; 180-185; 189-193; 200-204; 207-219; 210-218; 213-217; 240-252; 243-251; 246-250; 275-293; 284-292; 300-302; 349-352; 361-365 | Ninguno | ON ERROR 370-376 |
| [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L151) | 151-154; 163-167; 175-177; 179-181; 182-184; 186-188; 204-219; 234-237 | Ninguno | ON ERROR 247-253 |
| [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L80) | 80-84; 87-90; 96-99; 117-120; 121-123; 130-135; 140-145; 158-163; 170-174; 171-173; 199-203 | 127-167 | ON ERROR 209-215 |
| [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L85) | 85-89; 101-105; 114-118; 123-128; 133-151; 134-150; 139-149; 144-148; 156-162; 157-161; 163-169; 164-168; 174-180; 175-179; 188-195; 189-194; 196-200; 203-207; 210-214; 224-226; 231-237; 251-258; 253-257; 259-266; 261-265 | 185-219 | ON ERROR 240-246 |
| [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L127) | 127-131; 137-141; 147-151; 156-169; 159-162; 164-168; 174-179; 232-235; 237-245; 239-242; 255-259; 260-263; 273-277; 278-280; 302-305; 306-309; 310-312; 318-321; 325-327; 328-330 | 202-226 | ON ERROR 186-193 |
| [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L79) | 79-83; 89-93; 112-116; 123-125; 139-142; 179-183; 184-187; 196-200; 201-203; 209-212; 215-219; 220-222; 233-239 | 145-169 | ON ERROR 128-134 |
| [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L50) | 50-54; 56-60; 62-66; 74-78 | Ninguno | ON ERROR 85-91 |
| [SUBVALNI.NSN](legacy-sifap/natural-programs/SUBVALNI.NSN#L58) | 58-62; 64-68; 70-74; 82-86; 144-148 | 108-131 | ON ERROR 93-99 |
| [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L119) | 119-121; 123-125; 132-144; 139-142; 150-153; 158-161; 272-274; 276-278; 286-288; 299-310 | 147-166; 228-241 | ON ERROR 188-193 |
| [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L131) | 131-133; 135-138; 142-148; 155-157; 198-200; 226-228 | 170-179; 182-195 | AT TOP 115-120; AT START 126-129; AT END 225-230; ON ERROR 237-243 |
| [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L99) | 99-101; 103-105; 106-108; 118-120; 121-123; 130-133; 136-141; 137-140; 144-149; 145-148; 152-157; 153-156; 190-192; 195-210; 216-220; 226-229; 256-266; 281-301 | 163-182 | AT START 114-116; AT BREAK 215-222; AT END 225-230; ON ERROR 271-276 |
| [CCVALCPF.NSC](legacy-sifap/natural-programs/CCVALCPF.NSC#L45) | 45-48; 82-85; 87-90; 101-105; 106-109; 121-125; 126-128 | 52-76 | Usa el controlador de errores del invocador |
| [CCAUDIT.NSC](legacy-sifap/natural-programs/CCAUDIT.NSC#L65) | 65-70; 93-96 | Ninguno | Usa el controlador de errores del invocador |

Se leyeron los cuerpos completos, no solo estos marcadores: la inicialización,
los bucles, las asignaciones, las llamadas, los valores numéricos intermedios,
los bloques READ/FIND, la salida de trabajo y el orden de las transacciones están
incluidos en el catálogo/diccionario/mapa de dependencias.

## Cobertura de Adabas y documentos

| Artefacto | Cobertura de lectura | Resultado registrado |
|---|---|---|
| [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L1) | Completa, 1-179 | 69 campos, 2 grupos, 5 derivados; tipos, observaciones, identidades y notas históricas |
| [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L1) | Completa, 1-165 | 57 campos, 1 PE, 4 derivados; comparaciones de estado/tipo y código de deducción |
| [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L1) | Completa, 1-126 | 41 campos, 2 PE, 1 derivado; factores, elegibilidad y superficies de parámetros no utilizados |
| [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L1) | Completa, 1-147 | 32 campos, 2 grupos, 4 derivados; matrices MU, significados de acciones y nota de partición |
| [FDT-150-BENEFICIARY.txt](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L1) | Completa, 1-156 | Nombres/opciones físicos, definiciones derivadas, límites PE/MU y comparación ausente de JA/JB |
| [BUSINESS-RULES-2012.md](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L1) | Lectura completa de Markdown | RN-001..023 comparadas, incluidas las exenciones de responsabilidad sobre integridad/aprobación |
| [TECHNICAL-MANUAL-SIFAP-2008.md](legacy-sifap/legacy-docs/TECHNICAL-MANUAL-SIFAP-2008.md#L230) | Secciones específicas 3.2-3.5, 230-388; encabezados buscados | Comparación de registro, cálculo y proceso por lotes; no es una revisión del documento completo |
| [ORIGINAL-ARCHITECTURE-1997.md](legacy-sifap/legacy-docs/ORIGINAL-ARCHITECTURE-1997.md#L310) | Secciones específicas 5-6, 310-389; encabezados buscados | Integración/auditoría propuesta frente a la fuente; no es una aprobación de la arquitectura actual |

Las contrapartes DOCX no se convirtieron ni se comprobaron para determinar su
equivalencia. La cobertura de fuentes técnicas es 29/29; ese denominador no
incluye todos los README, todos los formatos de documentos históricos ni un
sistema activo. El inicio original limitado a metadatos se conserva en
[inventory.md](inventory.md) como una actividad anterior independiente.

## Navegación de preguntas abiertas

Los números Q locales que aparecen a continuación se refieren a `BONUS-Qnn` en el
[registro de preguntas](mysteries-found.md), no a IDs canónicos. La asignación
sirve únicamente para navegar durante la revisión.

| Grupo de lectura | Preguntas locales que requieren revisión |
|---|---|
| Registro y CPF compartido | Q01-Q07, Q31-Q32, Q36-Q37 |
| Elegibilidad y fechas | Q08-Q12, Q30-Q32, Q34 |
| Cálculo, descuentos y correcciones | Q07-Q08, Q13-Q21, Q33, Q35, Q41 |
| Procesamiento por lotes e interfaz bancaria | Q13-Q15, Q22-Q24, Q33-Q35, Q39 |
| Consultas e informes | Q24-Q29, Q33-Q35, Q38 |
| Datos/definiciones físicas | Q04-Q07, Q11-Q12, Q18, Q34-Q38, Q40-Q41 |

## Reproducción de las comprobaciones estáticas

El cierre utiliza el [validador de evidencias](scripts/validate-evidence.mjs)
existente y sus [pruebas](scripts/validate-evidence.test.mjs). Ejecute desde la
raíz del repositorio:

```bash
node --test --experimental-test-coverage --test-coverage-include='**/validate-evidence.mjs' --test-coverage-lines=80 --test-coverage-branches=70 --test-reporter=spec --test-reporter=tap --test-reporter-destination=stdout --test-reporter-destination=01-archaeology/validation/validator-tests.tap 01-archaeology/scripts/validate-evidence.test.mjs
node 01-archaeology/scripts/validate-evidence.mjs --write-report
npx markdownlint-cli2 01-archaeology/{inventory,business-rules-catalog,dependency-map,data-map,program-data-dictionary,reading-coverage,mysteries-found,glossary,discovery-report,LEGACY-EXPLORATION-CHECKLIST}.md
```

El [informe de evidencias](validation/evidence.json) generado contiene la hora de
ejecución, el commit de referencia, los totales estáticos, el SHA-256 de las 29
fuentes técnicas, las huellas de los diez documentos (incluida la lista de
comprobación de cierre) y las huellas del validador y del código fuente de las
pruebas. `source_commit` identifica la referencia del repositorio; no afirma que
las ediciones de cierre se hayan confirmado mediante commit. Los hashes capturan
la instantánea del árbol de trabajo, que queda obsoleta después de una edición
posterior hasta que se regenera. Estos comandos no realizan ningún commit ni push.

El conjunto de cierre superó **17/17 pruebas**, incluidas seis comprobaciones
específicas de H1; la cobertura del validador fue del **94.84% de las líneas y del
98.43% de las ramas**, por encima de los umbrales configurados de 80%/70%. El
[registro de ejecución TAP](validation/validator-tests.tap) conserva ese resultado.
El validador también exige exactamente una disposición por pregunta, la propiedad
por rol, los puntos de reapertura y la conservación de los estados originales sin
resolver. El lint de Markdown (CLI 0.23.2) se superó para los diez documentos.

Estas comprobaciones no calculan el hash del propio informe de evidencias ni
certifican la aceptación humana, la equivalencia de ejecución de Natural, la
precisión física, todas las interpretaciones en prosa o la equivalencia de los
DOCX históricos. La cobertura de pruebas aquí mide el validador documental, no la
cobertura de la lógica de negocio de SIFAP.

Las siguientes búsquedas opcionales reproducen el inventario inicial de
marcadores. Excluyen las líneas de comentarios de Natural y cuentan texto fuente,
no ramas ejecutadas.

```bash
rg -n '^\s*IF\b' 01-archaeology/legacy-sifap/natural-programs -g '*.NSP' -g '*.NSN' -g '*.NSC'
rg -n '^\s*DECIDE\b' 01-archaeology/legacy-sifap/natural-programs -g '*.NSP' -g '*.NSN' -g '*.NSC'
rg -n '^\s*AT (BREAK|END OF DATA|START OF DATA|TOP OF PAGE)' 01-archaeology/legacy-sifap/natural-programs -g '*.NSP'
rg -n '^\s*(CALLNAT|INCLUDE|LOCAL USING|PARAMETER USING|FETCH)\b' 01-archaeology/legacy-sifap/natural-programs
rg -n '^\s*(M\s+)?[12]\s+[A-Z][A-Z0-9]\s+\S+\s+[ANP]\s+' 01-archaeology/legacy-sifap/adabas-ddms -g '*.ddm'
```

## Cierre H1 y controles posteriores

- [x] Todos los artefactos técnicos suministrados tienen un registro de lectura completo.
- [x] Las condiciones y declaraciones de las fuentes se rastrean hasta los artefactos escritos.
- [x] Las diferencias entre DDM/código y los documentos históricos permanecen explícitas.
- [x] Registrar el informe del usuario solicitante sobre la lectura/revisión del equipo y la aceptación H1, sin inventar firmas individuales.
- [x] Seleccionar la validación aislada de CPF/NIS y asignar las disposiciones y los puntos de reapertura de las 41 preguntas.
- [x] Liberar a la Etapa 2 el alcance seleccionado vinculado a las fuentes; los dominios más amplios permanecen excluidos.
- [ ] La Pareja 1 concilia los IDs canónicos con el facilitador antes de afirmar una puntuación canónica de finalización.
- [ ] Compilar/ejecutar o documentar la evidencia de ejecución no disponible antes de afirmar equivalencia de comportamiento en la aceptación de la implementación.
