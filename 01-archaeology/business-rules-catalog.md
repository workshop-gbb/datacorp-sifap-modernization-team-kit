# Candidatos a reglas de negocio: legado de SIFAP

> **Ruta:** [Kit del equipo](../README.md) > [Etapa 1](README.md) > **Candidatos a reglas de negocio**

**Un registro de lectura de fuentes para revisión del equipo, no una especificación aprobada.**

| Campo | Valor |
|---|---|
| Aceptación | Aceptación H1 del usuario solicitante registrada el 2026-09-10; consulte el informe de descubrimiento |
| Fecha | 2026-09-10 |
| Alcance | Los 24 archivos de la biblioteca y los 4 DDM más el listado FDT |
| Progreso | Se leyeron los 24 archivos de la biblioteca y los 5 artefactos de Adabas; H1 fue aceptado para CPF/NIS aislados, no como aprobación general del significado de las reglas |
| Método | Leer declaraciones y cuerpos ejecutables; distinguir código, comentarios, documentación y decisiones humanas |

> [!IMPORTANT]
> `Inferido` significa que el comportamiento se observa en la fuente, pero su significado
> de negocio previsto no está aprobado. `Misterio` significa que una pregunta permanece abierta. La
> corroboración documental no cierra un misterio ni sustituye la validación humana.
> Las entradas de EARS siguientes son solo patrones candidatos: no hay requisitos formales de EARS;
> Aquí no se crean REQ-IDs, criterios de aceptación ni una aprobación de la Etapa 2.
> La evidencia utiliza números de línea físicos del código fuente. A cada línea inicial vinculada le
> sigue el intervalo revisado completo. Las fuentes permanecen sin cambios.

Inventario de declaración completo: [program-data-dictionary.md](program-data-dictionary.md).
Cobertura por archivo y por bloque: [reading-coverage.md](reading-coverage.md).
Preguntas y propietarios humanos propuestos: [mysteries-found.md](mysteries-found.md).

Las decisiones de selección de fuente H1 y la aceptación del usuario solicitante están en
[discovery-report.md](discovery-report.md#4-alcance-aprobado). La primera funcionalidad aceptada
utiliza solo SC-01..03, CV-01..02, SN-01..03 y el contrato PDAVALID.
Estas clasificaciones de lectura se conservan: elegir esa línea de base no
resolver comportamientos incompatibles del llamante o aprobar las hipótesis restantes.

## BATCHPGT.NSP

Leer desde la declaración hasta el `END` final. Las declaraciones están en
[BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L27), líneas 27-156.
La entrada es `#PERIOD (N6)`; Los registros de salida son `#REC-EXTRACT (A240)` y
`#LOG-ERR (A120)`. Las vistas son `BENEFIC`, `PAYMENT`, `SOCPROG` y `AUDIT`.
Las cantidades utilizan decimales empaquetados excepto el intermedio `#AMT-TEMP (N11)`;
Las tablas de factores utilizan `N3.4`. Las áreas importadas son `PDAVALID`, `PDACALC`, `LDASIFAP`.

| ID | Comportamiento condicional observado | Patrón EARS candidato | Origen e intervalo | Clasificación/nota de revisión |
|---|---|---|---|---|
| BP-01 | Cuando el período ingresado es cero, use el año/mes actual; de lo contrario, divida el período suministrado en año y mes. Aquí no se realiza ninguna verificación de rango mensual. | Event-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L158), 158-176 | Inferido |
| BP-02 | Lea los beneficiarios en orden CPF. Omita los CPF adyacentes repetidos y cualquier estado que no sea `A`; el CPF anterior se asigna antes de la verificación de estado. | State-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L249), 249-266 | Inferido; no es prueba de la unicidad de la base de datos |
| BP-03 | Llame a `SUBVALCP`; una devolución distinta de cero escribe un rechazo, incrementa los contadores de errores/rechazos y omite al beneficiario. | Unwanted behavior | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L273), 273-288 | Inferido |
| BP-04 | Si algún pago coincide con el superdescriptor del período CPF, omita la generación, sin filtrar el estado de pago existente. | Unwanted behavior | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L292), 292-298 | Inferido |
| BP-05 | Los datos faltantes del programa crean un rechazo y un marcador `X`; ese marcador se salta el registro. Un estado de programa distinto de `A` se ignora y se omite. | Unwanted behavior | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L301), 301-325 | Inferido |
| BP-06 | Un año de nacimiento inferior a 100 se expande usando `#L-CENTURY-WINDOW`: debajo de la ventana se agrega 2000; de lo contrario, 1900. La edad es el año del período menos el año de nacimiento, no el cumpleaños. | State-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L328), 328-348 | Inferido; constante importada requiere verificación cruzada |
| BP-07 | Una devolución `VALELEG` distinta de cero omite el registro. Luego se llama a `CALCBENF`, pero los siguientes cálculos utilizan variables de cantidad locales; su código de retorno no se verifica aquí. | Event-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L356), 356-435 | Misterio <!-- mystery: ¿Qué ruta de cálculo está destinada a controlar las cantidades generadas? --> |
| BP-08 | Las regiones 1 a 25 seleccionan la tabla de factores local; todos los demás valores seleccionan 1.0000, aunque la tabla tiene 27 entradas. | State-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L192), 192-219; [rama](legacy-sifap/natural-programs/BATCHPGT.NSP#L390), 390-394 | Inferido |
| BP-09 | El factor familiar es 1 para cero dependientes; hasta 2 es `1 + count * .05`; a 4, `1.10 + (count-2)*.03`; en caso contrario `1.16 + (count-4)*.02`. | State-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L397), 397-409 | Inferido |
| BP-10 | El primer límite de ingresos igualado selecciona los factores 1/.85/.70/.55/.40 en 300/600/1000/1500/9999.99. El función auxiliar no tiene ninguna misión cuando se superan todos los límites máximos. | State-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L222), 222-231; [función auxiliar](legacy-sifap/natural-programs/BATCHPGT.NSP#L585), 585-592 | Misterio <!-- mystery: ¿Qué factor se pretende cuando ninguna banda de ingresos coincide? --> |
| BP-11 | Los factores de edad son 1.15 de 65; 1.10 de 60; 1.05 por debajo de 18; en caso contrario 1. | State-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L415), 415-427 | Inferido |
| BP-12 | Multiplica los factores base, región, familia, ingresos y edad, luego `1 + adjustment`; pase cantidades a través del intermedio entero en los pasos mostrados. | Ubiquitous | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L430), 430-439 | Inferido; el comportamiento exacto de la asignación numérica necesita caracterización en tiempo de ejecución |
| BP-13 | En diciembre, configure el tipo `D`, agregue el producto de la base, el factor de región y el factor de edad; para el tipo de programa `A`, agregue también una bonificación del 15% del beneficio calculado. Los demás meses conservan tipo `N` y bonificación cero. | Event-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L437), 437-454 | Inferido |
| BP-14 | Deduzca el 3% solo cuando el bruto sea estrictamente superior a 500. En este cuerpo no aparece ninguna llamada `CALCDSCT`. | State-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L457), 457-462 | Inferido; una referencia de encabezado no es un borde de llamada |
| BP-15 | Neto es bruto menos deducciones; El neto negativo se reemplaza por cero antes del paso entero intermedio. | Unwanted behavior | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L465), 465-470 | Inferido |
| BP-16 | Incrementar el número máximo de pago existente y la secuencia de lotes; almacene el estado `G` y confirme cada pago antes de escribir el registro de trabajo bancario de 240 caracteres. | Event-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L240), 240-242; [almacenamiento](legacy-sifap/natural-programs/BATCHPGT.NSP#L472), 472-502 | Misterio <!-- mystery: ¿Cómo se concilian los pagos comprometidos con una escritura posterior fallida del archivo de trabajo? --> |
| BP-17 | Cada 1000 registros generados, escribe el progreso incluyendo el último CPF. Las rutas de rechazo y error también imprimen valores CPF. | Event-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L509), 509-516; [rechazo](legacy-sifap/natural-programs/BATCHPGT.NSP#L279), 279-288 | Inferido; Se necesita una revisión de resultados sensibles, no se reproducen valores aquí |
| BP-18 | Después del ciclo, solicite una auditoría `BT` para `PGTO` y confirme, luego cierre ambos archivos de trabajo. | Event-driven | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L539), 539-549 | Inferido; cuerpo de auditoría suministrado por `CCAUDIT` |
| BP-19 | Devuelve 8 si no se generó ningún pago; de lo contrario, devuelve 4 si se produjo algún rechazo; de lo contrario, 0. La verificación generada por cero precede a la verificación de rechazo. | Unwanted behavior | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L558), 558-566 | Inferido; El RC 8 por sí solo no demuestra que la tramitación previa haya tenido éxito |
| BP-20 | En caso de error de Natural, registre el contexto, retire la transacción actual, cierre los archivos de trabajo y devuelva 12. Los pagos comprometidos anteriormente están fuera de esa transacción actual. | Unwanted behavior | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L572), 572-582 | Inferido; comportamiento en tiempo de ejecución no ejecutado |

## VALELEG.NSN

Declaraciones: [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L15),
15-66. El área de 16 campos `PDACALC` es la interfaz; `BENEFIC` y `SOCPROG`
son leídos. La matriz de motivos locales es `A60/1:10`; sólo se devuelve su primer motivo.

| identificación | Comportamiento condicional observado | Candidato al patrón EARS | Origen e intervalo | Nota de clasificación/revisión |
|---|---|---|---|---|
| VE-01 | Un beneficiario inexistente devuelve 2001; un programa inexistente devuelve 2003; un programa inactivo devuelve 2004, todos con retorno anticipado. | Unwanted behavior | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L84), 84-118 | Inferido |
| VE-02 | La búsqueda de beneficiarios sobrescribe la edad, los ingresos, los dependientes, la región y el estado proporcionados. La edad utiliza el año calendario actual, a diferencia del cálculo por lotes basado en períodos. | Event-driven | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L68), 68-97 | Misterio <!-- mystery: ¿Qué fecha de referencia y convención de siglo debería usarse la elegibilidad durante el reprocesamiento? --> |
| VE-03 | La Región 99 arroja éxito después de la verificación del estado del programa, pero antes de las verificaciones del estado del beneficiario, la edad, los ingresos y la documentación. | State-driven | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L114), 114-128 | Misterio <!-- mystery: ¿Qué autoriza la ruta de éxito temprano de la región 99 y para qué controles? --> |
| VE-04 | El estado `S`, `C`/`D` o `I` agrega un motivo de rechazo. La rama externa que no es `A` no tiene un rechazo final por un estado no reconocido. | Unwanted behavior | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L133), 133-151 | Inferido; estado desconocido necesita un ejemplo de límites |
| VE-05 | Las edades mínimas/máximas positivas activan un rechazo estricto por debajo/por encima; cero desactiva ese límite respectivo. | State-driven | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L156), 156-169 | Inferido |
| VE-06 | Un `MAX-PERCAP-INCOME` positivo se compara directamente con el ingreso familiar; excederlo añade un motivo de rechazo. Aquí no se produce ninguna división por persona. | State-driven | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L174), 174-180 | Misterio <!-- mystery: ¿El techo configurado es por familia o por persona? --> |
| VE-07 | El tipo `A` rechaza ingresos superiores a 600 sin dependientes y rechaza de forma independiente documentación distinta de `S`; `P` rechaza edad menor de 60 años; `T` rechaza edades fuera de los 16-65 años; otros tipos rechazan. | State-driven | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L185), 185-219 | Inferido |
| VE-08 | Un código de elegibilidad que no esté en blanco invoca un asistente: el primer carácter `R` requiere NIS distinto de cero; El segundo carácter `D` requiere al menos un dependiente. No llama validación de documentos. | Optional | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L224), 224-226; [función auxiliar](legacy-sifap/natural-programs/VALELEG.NSN#L249), 249-267 | Misterio <!-- mystery: ¿Cuál es la gramática del código de elegibilidad admitida? ¿Es válida la referencia del campo de vista fuera de FIND en el tiempo de ejecución previsto? --> |
| VE-09 | Elegible devuelve 0 y un mensaje en blanco; de lo contrario, devuelve 2010 y el primer motivo acumulado, no la lista completa de motivos. | Event-driven | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L231), 231-237 | Inferido |
| VE-10 | Los errores de Natural establecen 9999 con contexto de error/línea/programa y regresan a la persona que llama. | Unwanted behavior | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L240), 240-246 | Inferido |

## CALCBENF.NSN

Declaraciones: [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L16),
16-93. `PDACALC` suministra la interfaz; El CPF local es numérico `N11`, convertido
Regrese a `A11` para realizar la búsqueda. Los factores son `N3.4`, dinero `P9.2`, intermedio `N11`.

| identificación | Comportamiento condicional observado | Candidato al patrón EARS | Origen e intervalo | Nota de clasificación/revisión |
|---|---|---|---|---|
| CB-01 | Restablece los importes, el código y el mensaje devueltos; un mes no válido devuelve 2020. La ausencia del beneficiario o del programa devuelve 2001/2003, y un estado de beneficiario distinto de `A` devuelve 2002. | Unwanted behavior | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L148), 148-197 | Inferido; el campo de estado del programa se declara pero no se comprueba aquí |
| CB-02 | El beneficiario almacenado proporciona el programa, la fecha de nacimiento, los dependientes, la región y los ingresos, en lugar de depender de todos los campos de contexto proporcionados. | Event-driven | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L165), 165-197 | Inferido |
| CB-03 | Las regiones 1 a 25 utilizan la tabla local; otros valores utilizan 1. Las ramas de factor familiar coinciden con BP-09, incluida una rama de recuento de dependientes final sin límites. | State-driven | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L99), 99-125; [ramas](legacy-sifap/natural-programs/CALCBENF.NSN#L200), 200-219 | Inferido |
| CB-04 | Seleccione el primer límite de ingresos 300/600/1000/1500/9999.99 con factores 1/.85/.70/.55/.40. La no coincidencia no tiene una asignación alternativa explícita. | State-driven | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L128), 128-137; [función auxiliar](legacy-sifap/natural-programs/CALCBENF.NSN#L347), 347-354 | Misterio <!-- mystery: ¿Qué resultado se pretende obtener por encima del límite de ingresos final? --> |
| CB-05 | La edad es el año del período menos el año de nacimiento almacenado; los factores son 1.15 de 65, 1.10 de 60, 1.05 por debajo de 18, en caso contrario 1. El ejemplo de la ventana de siglo inmediatamente anterior está comentado. | State-driven | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L225), 225-252 | Inferido; no trate las declaraciones IF comentadas como ejecutadas |
| CB-06 | Multiplique la base por región/familia/ingresos/edad y `1 + adjustment`, luego use el intermedio `N11`. En diciembre sumar el producto de base, factor región y factor edad, más 15% de beneficio para el tipo `A`; otros tipos establecen la bonificación en cero. | Event-driven | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L258), 258-293 | Misterio <!-- mystery: El comentario del decimotercer pago menciona meses activos, pero la fórmula ejecutable usa el factor de edad; ¿Qué intención es válida? --> |
| CB-07 | El `CALC-DISC` interno deduce el 3% solo por encima de 500, no el algoritmo de deducción independiente completo. Net está en cero. | State-driven | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L296), 296-306; [función auxiliar](legacy-sifap/natural-programs/CALCBENF.NSN#L358), 358-366 | Inferido; `PERFORM CALC-DISC` no es `CALLNAT CALCDSCT` |
| CB-08 | Almacene y confirme un registro `PAYMENT` antes de devolver valores calculados. El bloque de asignación mostrado no asigna `NUM-PAYMENT`, aunque existe en la vista. | Event-driven | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L309), 309-328 | Misterio <!-- mystery: ¿Cómo se manejan los identificadores, las escrituras duplicadas y la propiedad de las transacciones cuando BATCHPGT también almacena un pago? --> |
| CB-09 | En caso de error de Natural, imprima el contexto del error, retroceda la transacción actual y finalice 12 en lugar de devolver un error de PDA. | Unwanted behavior | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L370), 370-376 | Inferido; comparar con VE-10 antes de asumir un contrato de error común |

## CALCDSCT.NSP

Declaraciones: [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L12),
12-57. Este es un programa interactivo, no un destinatario de la llamada `PDACALC`. el pago
la vista incluye `GRP-DISC (1:8)`; un tipo de tres caracteres se mueve al `A1` local.

| identificación | Comportamiento condicional observado | Candidato al patrón EARS | Origen e intervalo | Nota de clasificación/revisión |
|---|---|---|---|---|
| DS-01 | Ingrese el CPF y el número de pago; aceptar un pago encontrado sólo si su CPF coincide. El pago faltante o no coincidente o el beneficiario ausente pone fin a la rutina. | Unwanted behavior | [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L71), 71-99 | Inferido |
| DS-02 | La contribución inicial utiliza el primer límite bruto 500/1000/2000/9999.99 con tasas .03/.05/.07/.09. Ningún techo adecuado aporta nada a través de este función auxiliar. | State-driven | [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L61), 61-69; [función auxiliar](legacy-sifap/natural-programs/CALCDSCT.NSP#L197), 197-205 | Inferido |
| DS-03 | Recorrer las ocurrencias de deducciones existentes. Omita si una fecha de finalización distinta de cero es anterior a hoy o la fecha de inicio es posterior a hoy; los puntos finales son inclusivos. | State-driven | [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L113), 113-125 | Inferido; utiliza hoy, no período de pago |
| DS-04 | Los tipos `J`, `P`, `A` utilizan un importe fijo positivo; de lo contrario, porcentaje bruto */100. El tipo `I` siempre utiliza un porcentaje; `S` utiliza el 1%; `NONE` no añade nada. | State-driven | [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L127), 127-167 | Inferido; todas las ramas de DECIDE retenidas |
| DS-05 | Después de cada ocurrencia que no sea `J`, limite el total acumulado al 30% del bruto si excede esa cantidad. `J` omite esta verificación solo en su propia iteración. | State-driven | [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L106), 106-110; [tapa](legacy-sifap/natural-programs/CALCDSCT.NSP#L169), 169-174 | Misterio <!-- mystery: ¿Las deducciones extrajudiciales posteriores deberían limitar los montos judiciales anteriores, haciendo que el resultado dependa de la orden? --> |
| DS-06 | Convierta el total a través del entero intermedio, actualice solo `AMT-DISC-TOTAL` y confirme. Este bloque no vuelve a calcular la auditoría neta ni de escritura. | Event-driven | [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L179), 179-194 | Inferido; conciliación de totales necesita revisión |
| DS-07 | El error de Natural imprime el contexto, retrocede la transacción actual y finaliza 12. | Unwanted behavior | [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L209), 209-215 | Inferido |

## CALCCORR.NSP

Declaraciones: [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L12),
12-82. Las entradas son CPF `N11` y períodos de inicio/fin `N6`; la tabla de índice tiene
Franjas de 10 años por 12 meses (`N3.6`), con acumulador `N5.6`.

| identificación | Comportamiento condicional observado | Candidato al patrón EARS | Origen e intervalo | Nota de clasificación/revisión |
|---|---|---|---|---|
| CR-01 | Rechazar el período de inicio mayor que el final; valide el CPF a través de `SUBVALCP` y deténgase en un retorno distinto de cero. No se produce ninguna validación de rango de meses por separado. | Unwanted behavior | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L145), 145-168 | Inferido |
| CR-02 | Leer por CPF, detenerse cuando cambia CPF, omitir períodos debajo del inicio, detenerse arriba del final y omitir registros ya corregidos (`S`). | State-driven | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L174), 174-188 | Misterio <!-- mystery: ¿Ordenar por CPF justifica detenerse en el primer período por encima del final solicitado? --> |
| CR-03 | Índices de carga para 2010-2012. Para cada pago, comience en el factor 1 y aplique el índice para el año/mes de ese pago una vez; no hay ningún bucle que avance a través del período de finalización solicitado. | Event-driven | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L86), 86-128; [función auxiliar](legacy-sifap/natural-programs/CALCCORR.NSP#L229), 229-239 | Misterio <!-- mystery: ¿Se pretende un factor de un solo mes y lo que cubre años ausentes de la tabla? --> |
| CR-04 | Sólo un monto positivo corregido menos el original activa la actualización del monto/fecha/indicador de corrección; bruto y neto no cambian. Las diferencias no positivas dejan el registro sin marcar. | State-driven | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L190), 190-219 | Inferido |
| CR-05 | Confirme los cambios de pago antes de llamar a `WRITE-AUDIT`; no hay ninguna confirmación explícita después de esa llamada de auditoría en la misma iteración del bucle o después del bucle. | Event-driven | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L204), 204-226 | Misterio <!-- mystery: ¿Qué compromete el registro final de auditoría y garantiza la atomicidad con la corrección? --> |
| CR-06 | Los bloques IF de ajuste de moneda históricos son solo comentarios. El error de Natural deshace la transacción actual y finaliza 12. | Unwanted behavior | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L130), 130-143; [error](legacy-sifap/natural-programs/CALCCORR.NSP#L247), 247-253 | Inferido; las fórmulas comentadas no son reglas activas |

## BATCHCON.NSP

Declaraciones: [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L20),
20-103. La entrada es un registro de trabajo de 240 caracteres; El número de documento se lee como `A10`.
y convertido a `N15`. Los centavos devueltos utilizan `N15`, montos/diferencia `P9.2`.

| identificación | Comportamiento condicional observado | Candidato al patrón EARS | Origen e intervalo | Nota de clasificación/revisión |
|---|---|---|---|---|
| BC-01 | Periodo de entrada/etiqueta de archivo; lea el archivo de trabajo 1 y procese solo el tipo de registro `3`. Extracto CPF al 44/11, monto al 120/15, fecha al 140/8, declaración al 231/2 y documento al 74/10; convertir la cantidad de centavos. | Event-driven | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L120), 120-166 | Inferido; la etiqueta del archivo se imprime, no se utiliza para vincular el archivo de trabajo |
| BC-02 | Busque por número de pago y luego exija que coincidan tanto el CPF como el período; de lo contrario, cuente como no encontrado, registre el caso y omítalo. | Unwanted behavior | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L169), 169-185 | Inferido |
| BC-03 | Haga que la diferencia de cantidad sea absoluta. Los valores estrictamente superiores a .01 son discrepancias y reciben una auditoría de divergencia; las diferencias hasta .01 siguen el camino conciliado. | State-driven | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L188), 188-203 | Inferido |
| BC-04 | El retorno `00` establece el estado `P`, la fecha de crédito, el banco literal 1 y el retorno bancario; `01` establece `D`; `02` establece `E`. Cada rama reconocida actualiza y confirma. | Event-driven | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L204), 204-227 | Misterio <!-- mystery: ¿Por qué se ignora la identidad bancaria analizada en favor de un valor bancario fijo? --> |
| BC-05 | Un código bancario desconocido sólo se registra después de que se incrementó el contador conciliado; Aún sigue la auditoría de conciliación. | Unwanted behavior | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L201), 201-235 | Misterio <!-- mystery: ¿Los códigos de retorno desconocidos deberían contar como conciliados y permitir RC 0? --> |
| BC-06 | La auditoría de conciliación almacena la acción `CO`; La auditoría de divergencia almacena `DV` y los importes antes/después. Ambos utilizan asignaciones de vista directa y se comprometen independientemente de las actualizaciones de pago. | Event-driven | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L311), 311-343 | Misterio <!-- mystery: ¿Cómo se alinean los registros de auditoría directa con los campos CCAUDIT y el significado de la acción CO? --> |
| BC-07 | Una auditoría final `BT` hereda la secuencia de auditoría directa y luego se confirma. Devuelve 4 sólo si existen discrepancias o registros no encontrados; en caso contrario, 0. | Event-driven | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L275), 275-294 | Inferido |
| BC-08 | El error de Natural registra el contexto, retrocede la transacción actual, cierra el archivo de trabajo 1 y finaliza el 12. La alternativa de Banco Real está comentada. | Unwanted behavior | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L239), 239-257; [error](legacy-sifap/natural-programs/BATCHCON.NSP#L299), 299-308 | Inferido; no se ha establecido ninguna vía activa para el segundo banco |

## BATCHREL.NSP

Declaraciones: [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L22),
22-78. Las matrices de región/estado tienen cinco ranuras; los totales brutos utilizan `P13.2` y
`P15.2`, el intermedio de redondeo utiliza `N15`, filas de archivo `A132`.

| identificación | Comportamiento condicional observado | Candidato al patrón EARS | Origen e intervalo | Nota de clasificación/revisión |
|---|---|---|---|---|
| BL-01 | El período cero termina en 12. Lectura por período comenzando en el valor solicitado y deteniéndose cuando cambia. | Unwanted behavior | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L118), 118-138 | Inferido |
| BL-02 | El período `AT BREAK OF` y `AT END OF DATA` emiten mensajes de recuento continuo; son ganchos de informes, no predicados de selección adicionales. | Event-driven | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L128), 128-134 | Inferido |
| BL-03 | Resuelva la región del beneficiario, con cero como valor predeterminado antes de la búsqueda. Los códigos 1-5/6-10/11-15/16-20 se asignan a los grupos 1/2/3/4; cualquier otro valor se asigna al grupo 5. | State-driven | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L141), 141-163 | Misterio <!-- mystery: ¿Deberían incluirse los beneficiarios ausentes y la región 99 en los totales del Centro-Oeste? --> |
| BL-04 | Los totales brutos generales/de región utilizan un `gross + .005` asignado intermedio y luego la conversión de números enteros; los totales de estado utilizan el bruto almacenado directamente. Las deducciones/neto se suman directamente. | Ubiquitous | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L165), 165-198 | Misterio <!-- mystery: ¿Qué totales se concilian después de la asignación intermedia de dos decimales y qué redondeo se pretende? --> |
| BL-05 | El estado `G/P/C/D/E` se asigna a los cinco grupos de informes; Mapas `NONE` a generados. | State-driven | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L177), 177-192 | Inferido; los valores desconocidos no son un grupo separado |
| BL-06 | Si no se selecciona ningún pago, devuelve 4. De lo contrario, imprime resúmenes por región, estado y total general, escribe los registros de trabajo `REG`, `STS`, `TOT`, cierra el archivo y devuelve 0. | Event-driven | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L203), 203-253 | Inferido; el encabezado se imprime una vez mediante la llamada explícita a la función auxiliar |
| BL-07 | El error de Natural registra, retrocede la transacción actual, cierra el archivo de salida y devuelve 12. El programa no contiene ninguna mutación de la base de datos. | Unwanted behavior | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L258), 258-280 | Inferido |

## CADBENEF.NSP

Declaraciones: [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L13),
13-104. La pantalla acepta CPF/programa/región numéricos y luego formatea las teclas alfabéticas.
La dirección es local `A80` pero la calle vista es `A60`; Los mensajes de validación son `A60/1:10`.

| identificación | Comportamiento condicional observado | Candidato al patrón EARS | Origen e intervalo | Nota de clasificación/revisión |
|---|---|---|---|---|
| CA-01 | Acepte únicamente las operaciones `I` y `A`; rechazar CPF cero, nombre en blanco, fecha de nacimiento cero y sexo distinto de `M/F`. Las fallas generan un error y abandonan el bucle externo; el mensaje se imprime después. | Unwanted behavior | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L139), 139-186; [salida](legacy-sifap/natural-programs/CADBENEF.NSP#L337), 337-339 | Inferido; no aparece ninguna operación de eliminación en el ejecutable DECIDE |
| CA-02 | Ejecute la validación CPF interna y `SUBVALCP`, pero guarde la puerta en `#CPF-VALID` interno, no en el código de retorno corporativo. | Unwanted behavior | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L152), 152-168 | Misterio <!-- mystery: ¿Qué implementación del CPF tiene autoridad cuando sus resultados difieren? --> |
| CA-03 | El retorno `SUBVALNI` distinto de cero produce una advertencia sin establecer el indicador de bloqueo de guardado. | Unwanted behavior | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L193), 193-201 | Inferido |
| CA-04 | Busque CPF formateado; agregar un beneficiario existente o actualizar uno ausente genera un error y sale. | Unwanted behavior | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L205), 205-223 | Inferido |
| CA-05 | Calcule la edad restando el año de nacimiento del año actual. Para inserción, inicialice el estado `A`; para edades estrictamente superiores a 75 años, asigne `S`. El texto de la ventana del siglo está comentado. | State-driven | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L225), 225-256 | Misterio <!-- mystery: ¿Qué valida la suspensión automática y el estado escrito en las actualizaciones a los 75 años o menos? --> |
| CA-06 | Llame a `VALBENEF`; El resultado `I` solo escribe una advertencia. No bloquea el almacenamiento. | Unwanted behavior | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L263), 263-268 | Inferido |
| CA-07 | Inserte identidad, contacto, programa, ingresos, recuento de dependientes, fechas, región y NIS; copie la dirección local más amplia en el campo de la calle; agregue una auditoría `IN` y comprométase juntos. | Event-driven | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L271), 271-304 | Misterio <!-- mystery: ¿Qué información de dirección se puede perder en el límite de la A80 a la A60? --> |
| CA-08 | Actualizar nombre, calle/ciudad/UF/CEP, teléfono, RG, estatus, ingresos, conteo de dependientes y fecha de actualización. La fecha de nacimiento, el sexo, el programa, la región y el NIS proporcionados en pantalla no se asignan en esta rama de actualización. Agregue la auditoría `AL` y confirme. | Event-driven | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L305), 305-331 | Inferido; DECIDE por defecto imprime operación no válida |
| CA-09 | La rutina interna CPF asigna los caracteres `0`-`9`, rechaza `NONE`, calcula dos dígitos de control con sumas ponderadas y una expresión de resto aritmético; las discrepancias establecidas no son válidas. En este cuerpo no existe un rechazo de igual dígito. | Unwanted behavior | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L344), 344-413 | Misterio <!-- mystery: ¿El resto aritmético y el MOVE de numérico a alfa son equivalentes al validador compartido en las entradas de límites? --> |
| CA-10 | El error de Natural imprime el contexto, retrocede la transacción actual y finaliza 12. | Unwanted behavior | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L423), 423-428 | Inferido |

## CADDEPEN.NSP

Declaraciones: [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L12),
12-82. La vista de beneficiario tiene diez ocurrencias dependientes, mientras que la suma
El guardia usa un límite diferente. La pantalla también acepta campos de documento y sexo.

| identificación | Comportamiento condicional observado | Candidato al patrón EARS | Origen e intervalo | Nota de clasificación/revisión |
|---|---|---|---|---|
| DP-01 | La ausencia del titular detiene el proceso; el estado `C` o `D` del titular detiene las adiciones. Esta condición no bloquea otros estados. | Unwanted behavior | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L95), 95-113 | Inferido |
| DP-02 | Antes de cada suma, deténgase cuando el conteo actual sea mayor que 5; incrementar más tarde antes de elegir la ocurrencia objetivo. Una cuenta actual de 5 pasa esa guardia. | State-driven | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L117), 117-120; [incremento](legacy-sifap/natural-programs/CADDEPEN.NSP#L191), 191-194 | Misterio <!-- mystery: ¿El límite comercial previsto es cinco, seis o diez ocurrencias declaradas? --> |
| DP-03 | El nombre en blanco o la relación fuera de `FI/CO/IR/OU` genera un error y repite la entrada. Aquí no aparece ninguna validación ejecutable de fecha de nacimiento o sexo. | Unwanted behavior | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L145), 145-160 | Inferido |
| DP-04 | La falla del CPF compartido asigna solo un mensaje; no establece `#ERR` ni imprime ese mensaje en este momento. | Unwanted behavior | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L167), 167-171 | Inferido; comentario dice modo de advertencia, el efecto ejecutable se registra por separado |
| DP-05 | Un CPF dependiente distinto de cero coincidente entre el recuento almacenado establece un error y repite la entrada; CPF cero pasa por alto este predicado duplicado. | Unwanted behavior | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L174), 174-188 | Inferido |
| DP-06 | Escriba nombre, fecha de nacimiento, parentesco, CPF y recuento; no se asignan el documento, sexo, estado ni discapacidad del dependiente en el bloque de almacenamiento activo. Agregue la auditoría `AL` y confirme. | Event-driven | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L191), 191-213 | Misterio <!-- mystery: ¿Qué atributos dependientes capturados o declarados se espera que persistan y se inicialicen? --> |
| DP-07 | Continúe solo cuando la respuesta sea exactamente `S`; cualquier otro valor provoca la salida. | Event-driven | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L215), 215-225 | Inferido |
| DP-08 | Incluye `CCVALCPF` y `CCAUDIT`; en caso de error, retroceda la transacción actual y finalice 12. | Unwanted behavior | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L230), 230-247 | Inferido |

## CADPROG.NSP

Declaraciones: [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L12),
12-72. La entrada numérica del programa `N4` se formatea como `A4`; la base y el ingreso
máximo locales son `P9.2`, y los campos almacenados de la vista son `P7.2`; el factor K es `N5.6`.

| identificación | Comportamiento condicional observado | Candidato al patrón EARS | Origen e intervalo | Nota de clasificación/revisión |
|---|---|---|---|---|
| PR-01 | Acepte `I` o `C`; rechace las demás operaciones. `C` llama a la función auxiliar de consulta y sale antes de solicitar los datos de alta. | Event-driven | [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L79), 79-92 | Inferido |
| PR-02 | La inserción busca el código del programa formateado y rechaza un registro existente; el bloque sin registro borra la bandera encontrada. | Unwanted behavior | [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L110), 110-121 | Inferido |
| PR-03 | Calcule K como `1 + adjustment * .347215`, almacene la base multiplicada por K, conserve el factor de ajuste y asigne el estado `A`. No aparecen más validaciones de tipo, fecha, edad o ingresos antes de almacenar. | Ubiquitous | [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L124), 124-139 | Misterio <!-- mystery: ¿Cuál es la procedencia de .347215 y su relación con el ajuste de cálculo posterior? --> |
| PR-04 | Agregue la auditoría `IN` del programa con el CPF afectado en blanco y confírmela junto con el registro. La consulta muestra los campos o informa que no se encontró el registro mediante `*NUMBER`. | Event-driven | [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L140), 140-171 | Inferido |
| PR-05 | El error de Natural deshace la transacción actual y finaliza 12. | Unwanted behavior | [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L181), 181-186 | Inferido |

## CCVALCPF.NSC

La persona que llama declara los once campos de trabajo requeridos; la lista de campos comentados es
en [CCVALCPF.NSC](legacy-sifap/natural-programs/CCVALCPF.NSC#L19), 19-30.

| identificación | Comportamiento condicional observado | Candidato al patrón EARS | Origen e intervalo | Nota de clasificación/revisión |
|---|---|---|---|---|
| CV-01 | Rechazar un CPF que no cumpla con la máscara de once dígitos o el dígito DECIDE por defecto; rechazar todos los dígitos iguales después del ciclo de comparación. | Unwanted behavior | [CCVALCPF.NSC](legacy-sifap/natural-programs/CCVALCPF.NSC#L39), 39-90 | Inferido; se leyeron todos los valores de dígitos y NONE |
| CV-02 | Calcule el primer y segundo dígito usando los pesos 10..2 y 11..2 con `DIVIDE ... REMAINDER`; un resto inferior a 2 se convierte en cero; de lo contrario, se usa 11 menos el resto. Cualquier discrepancia invalida el CPF. | Unwanted behavior | [CCVALCPF.NSC](legacy-sifap/natural-programs/CCVALCPF.NSC#L92), 92-130 | Inferido; sin acceso a DDM ni transacciones |

## VALBENEF.NSN

Declaraciones: [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L15),
15-71. Diez parámetros explícitos incluyen una matriz de salida de diez mensajes. A `BENEFIC`
la vista se declara pero nunca se accede a ella; El CEP es aceptado pero no validado en el cuerpo.

| identificación | Comportamiento condicional observado | Candidato al patrón EARS | Origen e intervalo | Nota de clasificación/revisión |
|---|---|---|---|---|
| VB-01 | Inicialice el resultado `V` y el recuento de errores sea cero; cada función auxiliar de CPF/fecha/nombre fallido agrega su mensaje y establece el resultado `I`. | Unwanted behavior | [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L116), 116-151 | Inferido |
| VB-02 | Valide UF con la tabla de 27 entradas solo cuando no esté en blanco. Aceptar estado sólo en `A/S/C/I/D`; de lo contrario, agregue un error. | Unwanted behavior | [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L156), 156-179 | Inferido; Esta guardia permite UF en blanco |
| VB-03 | El dígito CPF DECIDE acepta `0`-`9` y rechaza `NONE`. Se rechazan dígitos iguales, excepto la rama de prefijo cero anidada, que devuelve éxito para el caso totalmente de ceros antes del cálculo del dígito de control. | Unwanted behavior | [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L196), 196-245 | Misterio <!-- mystery: ¿Aún está autorizada la excepción de ceros, dado que SUBVALCP rechaza el cero como faltante? --> |
| VB-04 | Dos sumas ponderadas utilizan expresiones de resto aritmético; el resto por debajo de 2 da cero; de lo contrario, 11 menos el resto; cualquiera de los dígitos de control que no coincidan se invalida. | Unwanted behavior | [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L247), 247-281 | Inferido; comparar la semántica numérica con CCVALCPF usando caracterización |
| VB-05 | Rechazar año fuera de 1900... año actual, mes fuera de 1...12 y día fuera de la tabla de meses fijada. Febrero es siempre 29; no hay comparación de años bisiestos ni de fechas futuras completas. | Unwanted behavior | [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L102), 102-114; [función auxiliar de fecha](legacy-sifap/natural-programs/VALBENEF.NSN#L284), 284-313 | Misterio <!-- mystery: ¿Qué reglas de validez de fechas están previstas para febrero no bisiesto y fechas futuras dentro del año en curso? --> |
| VB-06 | Rechazar nombre en blanco; de lo contrario, considérelo válido cuando el primer espacio tenga una posición mayor que 1. El campo de ancho fijo no se recorta antes de esta prueba. | Unwanted behavior | [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L316), 316-331 | Misterio <!-- mystery: ¿El relleno permite que un nombre de una sola palabra satisfaga la prueba de nombre/apellido? --> |
| VB-07 | En error de Natural, agregue el contexto de error, establezca el resultado `I` y regrese a través de los parámetros; no se produce ninguna escritura en la base de datos. | Unwanted behavior | [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L186), 186-193 | Inferido |

## VALDOCS.NSP

Declaraciones: [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L14),
14-52. Las entradas numéricas CPF/NIS son `N11`; RG/CTPS `A15`, identificación de elector `A12`,
mensajes `A60/1:5`, prefijos especiales `A3/1:8`. No se accede a la vista declarada.

| identificación | Comportamiento condicional observado | Candidato al patrón EARS | Origen e intervalo | Nota de clasificación/revisión |
|---|---|---|---|---|
| VD-01 | Las fallas de CPF y RG agregan errores y marcan como no válido; luego ejecute el asistente de documentos especiales antes de la validación de NIS. | Unwanted behavior | [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L78), 78-98 | Inferido |
| VD-02 | El CPF interno rechaza el cero, los caracteres de dígitos no válidos y los dígitos de control que no coinciden. Resto por debajo de 2 mapas a cero; la alternativa se asigna a 11 menos el resto. | Unwanted behavior | [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L137), 137-204 | Inferido; no hay exclusión de dígitos iguales en este función auxiliar |
| VD-03 | Rechazar RG en blanco; longitud es la posición antes del primer espacio, o 15 si no existe ningún espacio; longitud de rechazo inferior a 5. No aparece ninguna validación del estado emisor/dígito de control. | Unwanted behavior | [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L207), 207-223 | Inferido |
| VD-04 | Los prefijos `000/001/002/010/011/099/100/999` marcan como especial, configuran CPF válido/resultado `V` y restablecen el recuento de errores, incluidos los errores RG anteriores. | Optional | [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L58), 58-65; [función auxiliar](legacy-sifap/natural-programs/VALDOCS.NSP#L228), 228-241 | Misterio <!-- mystery: ¿Qué exenciones pueden restablecer errores de documentos anteriores y quién es el propietario de la lista de prefijos? --> |
| VD-05 | La falla `SUBVALNI` agrega un nuevo error después del reinicio y lo establece como no válido. El resultado imprime el recuento final de errores y, opcionalmente, un aviso de documento especial. | Unwanted behavior | [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L106), 106-125 | Inferido; el manejo de prefijos especiales no evita esta verificación posterior de NIS |
| VD-06 | La identificación de votante/CTPS se ingresa pero no se verifica; no persiste ninguna asignación `IND-DOCS-OK`. El error de Natural marca no válido y termina 12. | Event-driven | [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L67), 67-134 | Misterio <!-- mystery: ¿Qué proceso persiste en la aprobación de la documentación y valida los identificadores suplementarios? --> |

## SUBVALCP.NSN

Declaraciones: [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L28),
28-42, más `PDAVALID`. El parámetro NIS no utilizado todavía pertenece al contrato posicional.

| identificación | Comportamiento condicional observado | Candidato al patrón EARS | Origen e intervalo | Nota de clasificación/revisión |
| SC-01 | Restablecer salidas y bandera especial `N`; rechace el tipo que no sea `C` con 1004, el CPF en blanco/todo ceros con 1002 y el CPF no numérico con 1005, en ese orden. | Unwanted behavior | [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L44), 44-66 | Inferido |
| SC-02 | El error compartido `CCVALCPF` devuelve 1001; el éxito devuelve 0/mensaje en blanco. Ninguna rama devuelve el código 1003 independiente del encabezado de la PDA. | Unwanted behavior | [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L71), 71-82; [incluir](legacy-sifap/natural-programs/SUBVALCP.NSN#L94), 94 | Inferido; se deben distinguir el encabezado y la implementación |
| SC-03 | El error de Natural devuelve 9999 y contexto en el mensaje sin entrada, salida de pantalla o acceso a la base de datos. | Unwanted behavior | [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L85), 85-91 | Inferido |

## SUBVALNI.NSN

Declaraciones: [SUBVALNI.NSN](legacy-sifap/natural-programs/SUBVALNI.NSN#L38),
38-50, más `PDAVALID`. Los dígitos son `N1/1:11`; diez pesos son `N1`;
suma/cociente son `N5`, resto/índice `N2`, dígito de control `N1`.

| identificación | Comportamiento condicional observado | Candidato al patrón EARS | Origen e intervalo | Nota de clasificación/revisión |
|---|---|---|---|---|
| SN-01 | Restablecer salidas/bandera especial; rechazar el tipo que no sea `N` con 1004, NIS en blanco/todo ceros con 1010, entrada no numérica con 1012. | Unwanted behavior | [SUBVALNI.NSN](legacy-sifap/natural-programs/SUBVALNI.NSN#L52), 52-74 | Inferido |
| SN-02 | Extraiga dígitos mediante DECIDE `0`-`9` (`NONE` asigna cero después de la protección de máscara anterior). Utilice pesos 3,2,9,8,7,6,5,4,3,2; el resto por debajo de 2 da cero; de lo contrario, 11 menos el resto. | Ubiquitous | [SUBVALNI.NSN](legacy-sifap/natural-programs/SUBVALNI.NSN#L102), 102-150 | Inferido |
| SN-03 | Un undécimo dígito que no coincide devuelve 1011; de lo contrario, devuelve 0 con un mensaje en blanco. El error de Natural devuelve 9999/contexto. | Unwanted behavior | [SUBVALNI.NSN](legacy-sifap/natural-programs/SUBVALNI.NSN#L79), 79-99 | Inferido; sin acceso a la base de datos ni interacción con la pantalla |

## CONSBENF.NSP

Declaraciones: [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L18),
18-104. Los valores de búsqueda son `N11`, CPF almacenado `A11`, máscara `A14`; doce ranuras
Se declaran matrices de historial, pero el bucle de historial se imprime directamente desde la vista.

| identificación | Comportamiento condicional observado | Candidato al patrón EARS | Origen e intervalo | Nota de clasificación/revisión |
|---|---|---|---|---|
| CQ-01 | PF3 sale; El tipo de búsqueda en blanco tiene como valor predeterminado `C`. La búsqueda CPF llama a `SUBVALCP` y utiliza REINPUT en caso de error. | Event-driven | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L113), 113-144 | Inferido |
| CQ-02 | DECIDE `C/N` encuentra por CPF/NIS respectivamente, REINPUT en ausencia; otros tipos de búsqueda REINPUT no son válidos. La búsqueda NIS no llama a `SUBVALNI`. | Unwanted behavior | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L147), 147-166 | Inferido |
| CQ-03 | La visualización se produce dentro del beneficiario FIND, crea una dirección y asigna `A/S/C/I/D` a etiquetas de estado; de lo contrario, `UNKNOWN`. | State-driven | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L199), 199-262 | Inferido; la entrada ejecutable no hace referencia a ningún miembro MAP |
| CQ-04 | Leer pagos por CPF; detenerse al cambiar el CPF o contar por encima de 12. No se especifica ningún orden de período descendente. El historial cero imprime un mensaje de no pago. | State-driven | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L264), 264-290 | Misterio <!-- mystery: ¿Qué establece que estos sean los últimos doce pagos y no los primeros doce devueltos por orden del CPF? --> |
| CQ-05 | El CPF numérico por debajo de 10000000000 expone las tres primeras posiciones y enmascara el resto; de lo contrario, las posiciones 7-11 permanecen visibles. | State-driven | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L298), 298-311 | Misterio <!-- mystery: ¿Qué política de enmascaramiento de CPF está autorizada en consultas e informes? --> |
| CQ-06 | Después de una búsqueda exitosa, escriba una auditoría `CO`/`BENF` y confirme utilizando el CPF asignado por el asistente de visualización. Esta ruta de consulta no es de solo lectura de la base de datos. | Event-driven | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L168), 168-181; [incluir](legacy-sifap/natural-programs/CONSBENF.NSP#L314), 314 | Misterio <!-- mystery: ¿Cómo se concilia esta auditoría de consulta con el comentario CCAUDIT que excluye CO? --> |
| CQ-07 | El error de Natural escribe el contexto y ejecuta `ESCAPE ROUTINE`, sin ninguna reversión o terminación explícita en este controlador. | Unwanted behavior | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L188), 188-193 | Inferido; la semántica de recuperación requiere validación en tiempo de ejecución |

## RELPGT.NSP

Declaraciones: [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L17),
17-72. Los períodos son `N6`; filtro de programa numérico cero significa todo; totales `P13.2`;
el nombre para mostrar `A30` recibe parte del `A60` almacenado; La impresora utiliza 66 líneas por 132 columnas.

| identificación | Comportamiento condicional observado | Candidato al patrón EARS | Origen e intervalo | Nota de clasificación/revisión |
|---|---|---|---|---|
| RP-01 | Leer el intervalo del período de inicio/fin; detenerse por encima del final. El filtro de programa distinto de cero excluye códigos `A4` formateados que no coincidan; cero no filtra. | State-driven | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L96), 96-138 | Inferido; no aparece ninguna protección de validez del intervalo de entrada |
| RP-02 | Cuando el programa cambia y el programa anterior no está en blanco, imprima/restablezca un subtotal. El READ externo ordena por período, no por programa. | Event-driven | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L123), 123-149 | Misterio <!-- mystery: ¿Están completos los subtotales por programa cuando el mismo programa ocurre en registros ordenados por períodos no contiguos? --> |
| RP-03 | El beneficiario faltante deja el nombre para mostrar/UF en blanco. El nombre actual está limitado a 30 caracteres; El enmascaramiento CPF oculta sólo los tres primeros dígitos. | Event-driven | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L152), 152-167 | Inferido; compare la divulgación con CQ-05 |
| RP-04 | Asigne tipos `N/D/T` a normal/decimotercero/tercero; en caso contrario, otro; estados `G/P/C/D/E` a sus etiquetas, en caso contrario, otros. | State-driven | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L170), 170-195 | Inferido |
| RP-05 | En la línea 61 o posterior, emita una nueva página; El gancho de la parte superior de la página imprime columnas. Los datos de inicio restablecen los totales; fin de datos imprime un último subtotal y totales generales que no estén en blanco. | Event-driven | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L115), 115-129; [paginación](legacy-sifap/natural-programs/RELPGT.NSP#L198), 198-230; [funciones auxiliares](legacy-sifap/natural-programs/RELPGT.NSP#L246), 246-271 | Inferido; subtotal suma 3 al contador de líneas manual |
| RP-06 | El error de Natural se imprime en la impresora lógica 1, revierte la transacción actual y finaliza la 12. El cuerpo no tiene ninguna mutación en la base de datos. | Unwanted behavior | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L237), 237-243 | Inferido |

## RELAUDIT.NSP

Declaraciones: [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L18),
18-66. Los límites de fecha son `N8`; Los filtros opcionales son acción `A2`, usuario `A8`,
entidad `A4`; tipo de salida `A1`, texto de tiempo `A8`, contadores `N8`.

| identificación | Comportamiento condicional observado | Candidato al patrón EARS | Origen e intervalo | Nota de clasificación/revisión |
|---|---|---|---|---|
| RA-01 | La salida en blanco tiene como valor predeterminado `T`; La fecha de inicio cero tiene como valor predeterminado 19970101 y el final cero es hoy. READ ordenado por fecha también salta por debajo del inicio y se detiene por encima del final. | State-driven | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L90), 90-123 | Inferido; la salida no reconocida no se rechaza |
| RA-02 | Excluya siempre la acción `EX` antes de los filtros opcionales, incrementando el contador filtrado incluso si la acción solicitada en sí es `EX`. | Unwanted behavior | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L125), 125-141 | Misterio <!-- mystery: ¿Quién autorizó la omisión de eventos de eliminación del informe de auditoría? --> |
| RA-03 | Los filtros de acción, usuario y entidad que no están en blanco requieren igualdad exacta; cada discrepancia aumenta el filtrado y se omite. | Optional | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L136), 136-157 | Inferido |
| RA-04 | Contar/mostrar inserción de `IN`, cambio de `AL`, conciliación de `CO`, consulta de `CN`, discrepancia de `DV` y otros. | State-driven | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L160), 160-182 | Misterio <!-- mystery: ¿Por qué el redactor de la consulta y el informe utilizan diferentes significados de acción para CO/CN? --> |
| RA-05 | En la línea 61 o posterior, imprima un encabezado. `T` escribe detalles de la pantalla sin descripción; todos los demás valores de salida utilizan la impresora con descripción. | State-driven | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L184), 184-211; [encabezado](legacy-sifap/natural-programs/RELAUDIT.NSP#L279), 279-303 | Inferido |
| RA-06 | El inicio de los datos restablece el recuento de días/selección. El descanso del día restablece el recuento de días e imprime un subtotal solo para los que no son `T`; El final de los datos imprime el total seleccionado solo para los que no son `T`. | Event-driven | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L114), 114-116; [ganchos](legacy-sifap/natural-programs/RELAUDIT.NSP#L213), 213-230 | Inferido |
| RA-07 | La salida que no es `T` ejecuta además un HISTOGRAM de rango de fechas sin filtros de acción/usuario/entidad ni exclusión de eliminación. | Optional | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L256), 256-266 | Misterio <!-- mystery: ¿Deben los recuentos de histogramas representar todos los eventos almacenados o la población del informe filtrado? --> |
| RA-08 | El error de Natural imprime el contexto y termina 12. Este informe no realiza ninguna mutación en la base de datos. | Unwanted behavior | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L271), 271-276 | Inferido |

## SIFAPJ01.jcl y SIFAPJ02.jcl

Los JCL no tienen `DEFINE DATA` natural. Sus entradas/salidas son asignaciones de DD,
comandos en flujo y condiciones de paso. Las declaraciones del programador a continuación son comentarios,
No hay evidencia de una configuración Control-M activa.

| identificación | Comportamiento operativo observado | Candidato al patrón EARS | Origen e intervalo | Nota de clasificación/revisión |
|---|---|---|---|---|
| J1-01 | STEP010 ejecuta `NATBATCH` con DBID 57/FNR 150; Los comandos en flujo inician sesión en `SIFAPPRD`, invocan `BATCHPGT` y proporcionan el período literal 202601. Las salidas de trabajo tienen longitudes 240 y 120. | Event-driven | [SIFAPJ01.jcl](legacy-sifap/natural-programs/SIFAPJ01.jcl#L46), 46-74 | Inferido; no es prueba de vinculación de archivos/bases de datos implementadas |
| J1-02 | STEP020 tiene `COND=(4,LT,STEP010)`, omitiendo la copia cuando 4 es menor que el código de retorno normal anterior. STEP030 utiliza `COND=(5,GT,STEP010)` y `IEFBR14`. | Unwanted behavior | [SIFAPJ01.jcl](legacy-sifap/natural-programs/SIFAPJ01.jcl#L76), 76-93 | Misterio <!-- mystery: ¿Qué envía realmente un aviso de falla y cómo debe manejar el flujo operativo el RC 8? --> |
| J1-03 | Los comentarios describen una ejecución a las 22:00 el primer día hábil, una ventana de cuatro horas, un sucesor solo en RC 0 y un reinicio en el mismo período. | Event-driven | [SIFAPJ01.jcl](legacy-sifap/natural-programs/SIFAPJ01.jcl#L13), 13-33 | Inferido únicamente de comentarios; la seguridad de reinicio permanece abierta dada CB-08/BP-16 |
| J2-01 | STEP010 invoca `BATCHREL` con 202601; STEP020 invoca `RELPGT` con inicio/fin 202601 y filtro 0000, utilizando la misma comparación RC como paso de copia. | Event-driven | [SIFAPJ02.jcl](legacy-sifap/natural-programs/SIFAPJ02.jcl#L49), 49-101 | Inferido; los literales no son una sustitución del programador implementada |
| J2-02 | Asigne registros de impresora con 133 caracteres y filas de trabajo de archivo con 132. Se asigna una segunda impresora DD para el paso de detalle, pero el cuerpo de lectura RELPGT utiliza solo la impresora 1. | Event-driven | [SIFAPJ02.jcl](legacy-sifap/natural-programs/SIFAPJ02.jcl#L56), 56-64; [DD detallados](legacy-sifap/natural-programs/SIFAPJ02.jcl#L84), 84-90 | Inferido; no se infiere ningún informe separado de la impresora-2 |
| J2-03 | Los comentarios describen la ejecución del segundo día hábil a las 06:00 después de `SIFAPJ01` RC 0 y la repetición de solo lectura. Los dos cuerpos del programa corroboran la ausencia de escrituras en la base de datos, no la ausencia de archivos de salida repetidos. | Event-driven | [SIFAPJ02.jcl](legacy-sifap/natural-programs/SIFAPJ02.jcl#L13), 13-36 | Inferido de comentarios y fuente; programación de tiempo de ejecución no inspeccionada |

## Declaraciones compartidas revisadas

| Miembro | Declaración observada | Evidencia | Límite |
|---|---|---|---|
| PDACALC.NSA | Área posicional con 16 campos: CPF, programa, período, región, ingresos, dependientes, edad, estatus, base, bruto, deducciones, bonificación, neto, tipo de pago, código de retorno y mensaje. Las claves son alfa excepto el punto; Los campos de importe son `P9.2`. | [PDACALC.NSA](legacy-sifap/natural-programs/PDACALC.NSA#L49), 49-79 | Las descripciones del código de retorno del encabezado son un contrato declarado, no una evidencia de que cada destinatario implemente cada código. |
| PDAVALID.NSA | Seis campos en orden: escriba `A1`, CPF `A11`, NIS `A11`, devuelva `N4`, mensaje `A60`, indicador especial `A1`. | [PDAVALID.NSA](legacy-sifap/natural-programs/PDAVALID.NSA#L43), 43-57 | `USING` declaraciones de importaciones; la persona que llama aún debe pasar todos los campos en el mismo orden. |
| LDASIFAP.NSL | Factores regionales/UF, tablas de ingresos y aportes, UF válidas, días de mes, campos de fecha/trabajo y un pivote de siglo inicializado a 50. | [LDASIFAP.NSL](legacy-sifap/natural-programs/LDASIFAP.NSL#L32), 32-107 | Sin ramas ejecutables. Febrero se inicializa al 29; importar esta área no prueba que un consumidor utilice sus mesas. |

## CCAUDIT.NSC

Este código de copia no declara ningún `DEFINE DATA` independiente: se proporcionan los campos obligatorios
por cada módulo incluido. Los ejemplos de encabezado en las líneas 20 a 43 no son declaraciones ejecutables.

| identificación | Comportamiento condicional observado | Candidato al patrón EARS | Origen e intervalo | Nota de clasificación/revisión |
|---|---|---|---|---|
| AU-01 | Si la semilla de auditoría es cero, lea el mayor número de auditoría; increméntelo para el nuevo registro. Restablezca la vista y complete la fecha, hora, marca de tiempo compuesta, acción, módulo, entidad y usuario. | Event-driven | [CCAUDIT.NSC](legacy-sifap/natural-programs/CCAUDIT.NSC#L60), 60-90 | Inferido; una semilla max-plus-one no es evidencia de control de concurrencia |
| AU-02 | Sólo la acción `BT` agrega `*INIT-USER` como nombre de lote y estado `S`. Almacenar el registro de auditoría; no se incluye ningún controlador de confirmación o error. | Event-driven | [CCAUDIT.NSC](legacy-sifap/natural-programs/CCAUDIT.NSC#L92), 92-100 | Inferido; la persona que llama es dueña del manejo de transacciones/errores |
| AU-03 | El cuerpo no filtra `CO` ni puebla `COD-PROFILE`; el encabezado describe ambas omisiones. | Optional | [CCAUDIT.NSC](legacy-sifap/natural-programs/CCAUDIT.NSC#L45), 45-58; [cuerpo](legacy-sifap/natural-programs/CCAUDIT.NSC#L60), 60-100 | Misterio <!-- mystery: ¿Qué personas que llaman imponen exclusiones de auditoría y proporcionan el contexto del perfil de actor que falta? --> |

## Verificación cruzada de documentación histórica

El documento de 2012 se etiqueta explícitamente como incompleto y técnicamente no validado:
[BUSINESS-RULES-2012.md](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L26),
26-64. Por lo tanto, las coincidencias a continuación son la corroboración de una declaración o intención,
No promoción automática de un candidato a una regla comercial aprobada.
Todos los candidatos a regla conservan el estado `Inferido` o `Misterio` en esta revisión.
Se utilizaron las contrapartes de Markdown; equivalencia con los tres archivos DOCX fue
No comprobado. Los números históricos de RN no son REQ-ID modernos.

| Sección fuente/regla | Comparación con el corpus leído | Referencias de candidatos |
|---|---|---|
| 2012 sección 1.1, RN-001 | La validación CPF existe, pero la falla del NIS en el registro solo advierte; los nombres históricos de las rutinas no son los miembros proporcionados. | CA-02/03, SC-01/02, SN-01/03; [documento](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L72), 72 |
| 2012 sección 1.1, RN-002 | El documento limita el rechazo de duplicaciones a registros activos; La fuente de registro rechaza cualquier CPF existente. | CA-04; [documento](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L74), 74 |
| 2012 apartado 1.1, RN-003/006/007 | El cuerpo de registro proporcionado no aplica la vinculación al programa activo, la edad mínima de registro 16 y los datos bancarios obligatorios. La ausencia aquí no prueba la ausencia de todo proceso externo. | CA-01/05/07; [documento](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L76), 76-93 |
| 2012 RN-004; 2008 sección 3.2.2 | Los documentos dicen tres dependientes y reconocen un posible cambio; El código prueba el recuento actual `>5`, DDM tiene diez ranuras. No se elige ningún límite como autoritativo. | DP-02, DM-02 en [mapa de datos](data-map.md); [2012](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L78), 78-82; [2008](legacy-sifap/legacy-docs/TECHNICAL-MANUAL-SIFAP-2008.md#L254), 254-270 |
| 2012 RN-005 | Una tabla 01-27 y un 99 especial se corroboran en LDASIFAP, pero entran en conflicto con las descripciones de macrorregiones en los DDM. | BP-08, CB-03, BL-03, VE-03; [documento](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L84), 84-89 |
| 2012 apartado 1.2, RN-010 | El registro emite una auditoría, pero no a través de la rutina histórica nombrada o con datos completos de antes/después a nivel de campo. | CA-07/08, AU-01/03; [documento](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L101), 101 |
| 2012 sección 1.3; 2008 sección 3.2.1 | Los flujos de trabajo de eliminación histórica y cambio de CPF no están presentes en el CADBENEF DECIDE suministrado. No deben inventarse únicamente a partir de la documentación. | CA-01/08; [2012](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L99), 99-107; [2008](legacy-sifap/legacy-docs/TECHNICAL-MANUAL-SIFAP-2008.md#L230), 230-248 |
| 2012 apartado 2.1, RN-013/014 | La fórmula aditiva difiere de los factores multiplicativos de la fuente. Se corrobora la intención de truncamiento, pero el comportamiento de asignación exacta numérica/empaquetada y el redondeo de informes aún no se han ejecutado. | BP-12, CB-06, BL-04; [documento](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L115), 115-136 |
| 2012 apartado 2.2, RN-017/018 | Se corrobora primer techo superior coincidente; diez bandas configuradas y entradas por persona no lo son: el código utiliza cinco bandas codificadas e ingresos familiares. | BP-10, CB-04, VE-06; [documento](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L140), 140-142 |
| 2012 sección 2.3; 2008 sección 3.3.2 | La descripción anual de enero/CALCIDX no coincide con el miembro de corrección interactiva con los índices locales 2010-2012. | CR-01/03; [2012](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L146), 146-148; [2008](legacy-sifap/legacy-docs/TECHNICAL-MANUAL-SIFAP-2008.md#L309), 309-322 |
| 2012 sección 3, RN-021/022/023 | Se corrobora el concepto del 30%, no el comportamiento descrito de rechazar todo, códigos de tipo numérico o prioridad de clasificación. La fuente limita el total acumulado después de ocurrencias que no son J en el orden almacenado. | DS-02/05, DM-09; [documento](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L152), 152-174 |
| 2012 sección 4.2 | El estado activo es una verificación observada, pero la región 99 regresa antes. Las comprobaciones bancarias, de programas múltiples, de antigüedad de 24 meses y de auditoría de bloqueo que se describen aquí no se realizan en el cuerpo VALELEG suministrado. | VE-03/08; [documento](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L186), 186-205 |
| 2012 sección 5.1; 2008 sección 3.5.1 | La llamada CALCBENF y los comentarios del cronograma del primer día hábil coinciden; el orden de nombre, la llamada CALCDSCT y el estado almacenado P no coinciden con el cuerpo (orden CPF, no existe tal llamada, G). | BP-02/07/14/16, J1-03; [2012](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L208), 208-228; [2008](legacy-sifap/legacy-docs/TECHNICAL-MANUAL-SIFAP-2008.md#L330), 330-365 |
| 2012 sección 5.2 | Existen contadores de errores/salida de trabajo, pero no aparece ninguna condición MAX-ERROS=100/ABEND U4038 en BATCHPGT; Las rutas de retorno y terminación difieren según el destinatario. | BP-19/20, CB-09, VE-10; [documento](legacy-sifap/legacy-docs/BUSINESS-RULES-2012.md#L230), 230-237 |
| 2008 sección 3.5.2 | La descripción del informe de 132 columnas coincide con las declaraciones de impresora/archivo de trabajo BATCHREL. Esa sección no proporciona asignaciones detalladas de redondeo y estado. | BL-04/06, J2-02; [documento](legacy-sifap/legacy-docs/TECHNICAL-MANUAL-SIFAP-2008.md#L367), 367-375 |
| 1997 secciones 5.1/5.2 | El diseño propuesto del SIAFI difiere de las compensaciones de rendimiento bancario del BATCHCON; el documento en sí dice que el diseño no se implementó según lo propuesto. | BC-01; [documento](legacy-sifap/legacy-docs/ORIGINAL-ARCHITECTURE-1997.md#L310), 310-353 |
| 1997 sección 6.2 | La intención histórica de la auditoría antes/después difiere de la de los escritores de códigos de copia/escalares parciales; la nota describe un archivo de auditoría separado posterior. | AU-01/03, BC-06; [documento](legacy-sifap/legacy-docs/ORIGINAL-ARCHITECTURE-1997.md#L371), 371-389 |

El [mapa de datos](data-map.md) contiene la comparación DDM/FDT completa, incluidas
12 preguntas entre fuentes. El [mapa de dependencias](dependency-map.md) conserva toda
la evidencia ejecutable de llamadas, importaciones y accesos. Se requiere revisión humana antes de escribir
EARS formales en la Etapa 2.

## Criterios de finalización

- [x] Los 24 archivos de la biblioteca y los 5 artefactos de Adabas tienen una lectura registrada.
- [x] Todos los condicionales del código fuente tienen un candidato o una nota exclusivamente técnica explícita.
- [x] Las declaraciones importadas, los contratos de llamadas y las diferencias DDM se verifican estáticamente.
- [x] Las preguntas abiertas están vinculadas al registro de validación humana.
- [x] La aceptación del paquete de lectura por parte del usuario solicitante y el alcance H1 seleccionado se registra por separado de las clasificaciones de reglas fuente.
- [ ] Resolver otras interpretaciones de negocio solo cuando se cumplan sus criterios de reapertura; la ejecución de herramientas no proporciona esa aprobación.

### Continuar leyendo

| Anterior | Siguiente |
|---|---|
| [Inventario](inventory.md) | [Mapa de dependencia](dependency-map.md) |

<sub>[Volver al índice del kit](../README.md)</sub>
