# Glosario del sistema heredado SIFAP

> **Ruta:** [Kit del equipo](../README.md) > [Etapa 1](README.md) > **Glosario**

**Vocabulario respaldado por fuentes para analizar el corpus sin presuponer un único significado de negocio.**

Fecha: 2026-09-10. Equipo: [A completar por el equipo].
`CONFIRMED` significa que en la fuente citada existe una definición técnica
literal o una etiqueta de campo, no que se haya aprobado una regla de negocio.
`HYPOTHESIS` significa que los significados en conflicto o la intención requieren
revisión humana. Los revisores propuestos son roles, no un registro de la
aprobación de una persona.

## Registro y cálculo

| Término | Significado o uso según la fuente | Evidencia | Estado / revisor propuesto |
| --- | --- | --- | --- |
| BENEFIC | Vista lógica de beneficiarios vinculada a DB 057/archivo 150 | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L31) | CONFIRMED |
| NUM-CPF | Identificador de beneficiario de once caracteres; descriptor único en BENEFIC | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L40) | CONFIRMED |
| NUM-NIS | Campo NIS/PIS-PASEP de once dígitos; el validador recibe una representación alfanumérica | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L52); [PDAVALID.NSA](legacy-sifap/natural-programs/PDAVALID.NSA#L49) | CONFIRMED |
| SOCPROG | Vista de parámetros de programas sociales, archivo 151 | [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L20) | CONFIRMED |
| COD-PROGRAM | Clave de programa de cuatro caracteres que vincula el contexto almacenado del beneficiario con la búsqueda del programa | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L302) | CONFIRMED |
| GRP-DEPEND | Ocurrencias de dependientes integradas en el registro del titular | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L87) | CONFIRMED |
| QTY-DEPEND | El DDM lo denomina recuento activo; el registro lo incrementa sin inicializar todos los campos de estado de los dependientes | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L81); [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L191) | HYPOTHESIS / responsable de beneficios |
| RELATION | Código de parentesco con diferentes conjuntos de valores en el DDM y en el registro | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L91); [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L152) | HYPOTHESIS / responsable de beneficios |
| AMT-FAMILY-INCOME | Ingreso familiar declarado que se utiliza en el cálculo y la elegibilidad | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L78); [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L92) | CONFIRMED |
| MAX-PERCAP-INCOME | Límite por persona del DDM, comparado con el ingreso familiar en VALELEG | [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L56); [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L174) | HYPOTHESIS / responsable del programa |
| IND-DOCS-OK | Indicador S/N de documentación que consulta la elegibilidad; no se ha establecido qué proceso lo escribe en el flujo de validación proporcionado | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L83); [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L96) | HYPOTHESIS / responsable del registro |
| COD-ELIGIBILITY | Código de elegibilidad de cinco caracteres; la rutina auxiliar comprueba `R` en la primera posición y `D` en la segunda | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L249) | HYPOTHESIS / responsable del programa |
| COD-REGION | Código de región cuyas interpretaciones difieren entre el DDM y la tabla de cálculo | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L66); [LDASIFAP.NSL](legacy-sifap/natural-programs/LDASIFAP.NSL#L34) | HYPOTHESIS / responsable de beneficios |
| Región 99 | Valor que provoca un resultado favorable anticipado de elegibilidad, aunque la autorización sigue siendo desconocida | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L123) | HYPOTHESIS / responsables de beneficios y control |
| AMT-BASE-INDIVIDUAL | Importe base individual del programa | [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L41) | CONFIRMED |
| FACTOR-K | El campo almacenado y el factor local calculado por separado no representan necesariamente el mismo parámetro de negocio | [SOCPROG.ddm](legacy-sifap/adabas-ddms/SOCPROG.ddm#L47); [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L124) | HYPOTHESIS / responsable del programa |
| FACTOR-ADJUST | Factor utilizado en el registro del programa y nuevamente en el cálculo del beneficio | [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L124); [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L262) | HYPOTHESIS / responsable del cálculo |
| AMT-GROSS | Importe bruto almacenado; la definición de los componentes de diciembre incluidos se encuentra en el cuerpo del cálculo | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L43); [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L275) | CONFIRMED |
| AMT-DISC-TOTAL | Total de deducciones almacenado, distinto de los importes de deducción desglosados que se repiten | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L45) | CONFIRMED |
| AMT-NET | Importe bruto calculado menos las deducciones, con un mínimo de cero en el cálculo | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L299) | CONFIRMED |
| AMT-BONUS | Bonificación almacenada; la ruta de tipo A de diciembre añade el 15 % del beneficio | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L284) | CONFIRMED |
| Decimotercer pago | Componente de diciembre cuyo comentario no coincide con la fórmula ejecutada | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L271) | HYPOTHESIS / responsable de beneficios |
| IPCA-YEAR | Matriz de índices mensuales codificada de forma fija; las asignaciones proporcionadas abarcan 2010-2012 | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L86) | CONFIRMED |
| IND-CORR | Campo S/N utilizado para omitir pagos ya corregidos | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L186) | CONFIRMED |

## Operaciones de pago y auditoría

| Término | Significado o uso según la fuente | Evidencia | Estado / revisor propuesto |
| --- | --- | --- | --- |
| YEAR-MONTH-REF | Período de referencia de seis dígitos YYYYMM | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L38) | CONFIRMED |
| NUM-BATCH / SEQ-BATCH | Identificador del lote de remesas y secuencia dentro del lote | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L89) | CONFIRMED |
| SUPER-CPF-PERIOD | Descriptor compuesto por CPF y período que utiliza la comprobación de existencia durante la generación | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L127); [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L294) | CONFIRMED |
| STAT-PAYMENT | Código de estado del pago; las etiquetas difieren entre el DDM, el proceso de escritura bancaria y los informes | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L60); [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L204) | HYPOTHESIS / responsable de pagos |
| TYPE-PAYMENT | Código de tipo de pago; el uso de N/D/T en el programa difiere de las observaciones N/R/A/C del DDM | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L170); [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L79) | HYPOTHESIS / responsable de pagos |
| CNAB 240 | Nombre utilizado para el registro de longitud fija de devolución bancaria que lee BATCHCON; no se proporciona el contrato externo completo | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L131) | HYPOTHESIS / responsable de la integración bancaria |
| COD-BANK-RETURN | Respuesta bancaria de dos caracteres utilizada por DECIDE durante la conciliación | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L204) | CONFIRMED |
| COD-ACTION | Acción de auditoría cuya interpretación de CO/CN difiere entre los procesos de escritura y el informe | [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L39); [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L163) | HYPOTHESIS / responsable de auditoría |
| COD-PROFILE | Perfil declarado del actor, que el copycode común de auditoría no completa | [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L76); [CCAUDIT.NSC](legacy-sifap/natural-programs/CCAUDIT.NSC#L50) | CONFIRMED |
| ID-CORRELATION | Identificador declarado de una operación compuesta; no se ha establecido ningún productor en este corpus | [AUDIT.ddm](legacy-sifap/adabas-ddms/AUDIT.ddm#L93) | CONFIRMED |
| CMSYNIN | Entrada de comandos Natural en línea dentro de los JCL | [SIFAPJ01.jcl](legacy-sifap/natural-programs/SIFAPJ01.jcl#L65) | CONFIRMED |
| CMWKF01 / CMWKF02 | Nombres DD de archivos de trabajo vinculados al job; sus funciones varían según el job o programa | [SIFAPJ01.jcl](legacy-sifap/natural-programs/SIFAPJ01.jcl#L53) | CONFIRMED |
| CMPRT01 | Nombre lógico de impresora/DD utilizado por los programas de informes | [SIFAPJ02.jcl](legacy-sifap/natural-programs/SIFAPJ02.jcl#L56) | CONFIRMED |
| RC | Código de retorno utilizado por Natural TERMINATE y las condiciones de pasos JCL; una salida sin resultados y un error no son intercambiables | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L558) | CONFIRMED |

## Mecanismos de Natural y Adabas

| Término | Significado o uso según la fuente | Evidencia | Estado |
| --- | --- | --- | --- |
| PDA | Área de datos de parámetros posicionales importada por quien llama y por quien recibe la llamada | [PDACALC.NSA](legacy-sifap/natural-programs/PDACALC.NSA#L18) | CONFIRMED |
| LDA | Declaraciones locales y valores iniciales importados en un miembro | [LDASIFAP.NSL](legacy-sifap/natural-programs/LDASIFAP.NSL#L14) | CONFIRMED |
| DDM | Vista lógica de Natural con nombres de campo largos y descriptores de acceso | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L150) | CONFIRMED |
| FDT | Tabla física de definición de campos identificada mediante nombres de campo cortos | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L8) | CONFIRMED |
| DBID / FNR | Números de base de datos y de archivo en la vinculación de la vista | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L32) | CONFIRMED |
| ISN | Número interno de registro de Adabas; los valores de capacidad y reutilización indicados son históricos, no una clave externa de negocio estable | [PAYMENT.ddm](legacy-sifap/adabas-ddms/PAYMENT.ddm#L149); [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L115) | CONFIRMED |
| MU | Campo multivalor, como los números de teléfono adicionales | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L101) | CONFIRMED |
| PE | Grupo periódico cuyos campos secundarios se repiten juntos, como los dependientes | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L87) | CONFIRMED |
| NU | Opción física de supresión de nulos; los valores vacíos pueden no aparecer en el índice | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L148) | CONFIRMED |
| UQ | Opción física de descriptor único, distinta del formato U | [FDT](legacy-sifap/adabas-ddms/FDT-150-BENEFICIARY.txt#L97) | CONFIRMED |
| HYPEREXIT 03 | Mecanismo personalizado y nombrado de descriptor derivado cuya implementación no se proporciona | [BENEFIC.ddm](legacy-sifap/adabas-ddms/BENEFIC.ddm#L152) | CONFIRMED |
| CALLNAT | Invocación de un subprograma externo de Natural con parámetros posicionales | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L369) | CONFIRMED |
| INCLUDE | Inserción de copycode en tiempo de compilación, no una llamada externa en tiempo de ejecución | [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L94) | CONFIRMED |
| PERFORM | Invocación de una subrutina interna o incluida | [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L72) | CONFIRMED |
| AT BREAK / AT END OF DATA | Puntos de control para informes al cambiar un grupo y al finalizar los datos | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L128) | CONFIRMED |
| HISTOGRAM | Recuentos de ocurrencias de valores de descriptor, utilizados por separado del filtrado detallado | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L260) | CONFIRMED |
| END TRANSACTION | Punto explícito de confirmación de la transacción en la fuente | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L320) | CONFIRMED |
| BACKOUT TRANSACTION | Reversión de la transacción actual, no de confirmaciones anteriores | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L578) | CONFIRMED |
| CENTURY-WINDOW | Pivote inicializado en 50 para expandir años históricos de dos dígitos; los consumidores difieren | [LDASIFAP.NSL](legacy-sifap/natural-programs/LDASIFAP.NSL#L88) | CONFIRMED |

## Lista de comprobación de la revisión

- [x] Se registran más de 30 términos con referencias a las fuentes.
- [x] Las definiciones literales se distinguen de los significados de negocio en disputa.
- [ ] Los revisores humanos validan las entradas de hipótesis antes de elegir nombres de dominio modernos.

Relacionado: [Mapa de datos](data-map.md), [candidatos a reglas](business-rules-catalog.md),
[preguntas abiertas](mysteries-found.md), [informe de descubrimiento](discovery-report.md).
