# Informe de descubrimiento - Etapa 1

> **Ruta:** [Kit del equipo](../README.md) > [Etapa 1](README.md) > **Informe de descubrimiento**

**Paquete de evidencias H1 aceptado para la funcionalidad aislada de validación de CPF/NIS.**

| Campo | Valor |
| --- | --- |
| Fecha / edición | 2026-09-10 / documentación en inglés en develop |
| Fuente de la aceptación | Usuario solicitante en esta conversación de Copilot; no se proporcionaron nombres individuales de asistentes |
| Alcance de la lectura | Los 24 archivos de la biblioteca, los cuatro DDM y el listado FDT |
| Funcionalidad seleccionada | Validación aislada de CPF/NIS mediante el contrato existente del validador compartido |
| Commit de referencia | 5801b1cb712f3c2a909a63060cfa3d55bbea72c3 |
| Estado de H1 | Aceptado para la especificación de la Etapa 2 de la funcionalidad seleccionada; aceptación comunicada por el usuario solicitante el 2026-09-10 |

## 1. Resumen ejecutivo

Los 24 miembros de biblioteca suministrados y los cinco artefactos de Adabas se
leyeron desde la cabecera hasta el final, cubriendo los flujos de registro,
validación, cálculo, procesamiento por lotes, consulta e informes del corpus de
SIFAP. El catálogo resultante conserva las condiciones y los efectos secundarios
del código fuente, en lugar de dar por sentado que los nombres de los programas
o las descripciones históricas son exactos. El mapa de datos registra cada campo
DDM y contrasta las definiciones lógicas con el FDT físico y el código que las
consume. Los documentos históricos corroboran algunas afirmaciones, pero también
contienen vacíos y contradicciones explícitos; por ello, ninguna hipótesis sin
resolver se ha promovido a regla aprobada. No se modificaron el código heredado,
el laboratorio compartido ni la infraestructura desplegada.

## 2. Cobertura de evidencias

| Superficie | Cobertura medida | Artefacto de evidencia |
| --- | --- | --- |
| Biblioteca | 24/24 archivos; 17 cuerpos de programas/subprogramas, 5 auxiliares de código fuente/datos, 2 JCL | [reading-coverage.md](reading-coverage.md) |
| Flujo de control | 219 IF, 15 DECIDE, 8 puntos de enlace de informes; comentarios excluidos | [reading-coverage.md](reading-coverage.md) |
| Datos | 4/4 DDM + 1/1 FDT; 199 campos con valores, 7 grupos, 14 descriptores derivados | [data-map.md](data-map.md) |
| Dependencias | 9 CALLNAT, 9 INCLUDE, 23 USING, además de 3 invocaciones JCL | [dependency-map.md](dependency-map.md) |
| Declaraciones | Variables locales, interfaces, matrices importadas, subconjuntos de vistas y campos requeridos por copycode | [program-data-dictionary.md](program-data-dictionary.md) |

La columna EARS del catálogo solo contiene patrones candidatos. Los requisitos
formales, los REQ-IDs, los criterios de aceptación y la arquitectura moderna
corresponden a la Etapa 2, después de H1.

## 3. Preguntas para el traspaso

Las evidencias completas, las hipótesis sin confirmar y los estados originales
de las preguntas se encuentran en [mysteries-found.md](mysteries-found.md). Su
tabla de disposiciones H1 abarca las 41 preguntas: una decisión acotada de
selección de fuentes y 40 aplazamientos aceptados, cada uno con un rol responsable
y un criterio de reapertura. Ninguna se ha cerrado falsamente como una cuestión
histórica de negocio. Estos dominios quedan fuera de la primera funcionalidad:

| Decisión necesaria | Referencias a preguntas locales | Impacto potencial |
| --- | --- | --- |
| Responsabilidad del cálculo/almacenamiento y comportamiento de reinicio | Q13-Q21 | Identificadores de pagos, escrituras duplicadas, salida transmitida y coherencia de auditoría |
| Reglas previstas de registro/documentación/elegibilidad | Q01-Q12, Q30-Q32 | Diferencias de aceptación, cambios de estado, excepciones y pérdida de datos |
| Vocabularios bancarios, de pagos y de auditoría | Q22-Q24, Q35, Q39 | Interpretación incorrecta del ciclo de vida y resultados operativos |
| Ordenación, máscaras y poblaciones de informes | Q25-Q29, Q33-Q34 | Totales o historiales engañosos, o divulgación incoherente de datos |
| Modelo físico y de propiedad de datos completo | Q36-Q38, Q40-Q41 | Campos o particiones sin mapear, comportamiento derivado y representación numérica |

La lista de comprobación canónica proporciona intervalos de ID por pareja, no
una asignación individual. Las claves locales BONUS-Q no sustituyen los 20
misterios canónicos ni certifican una puntuación. La Pareja 1 es responsable de
la conciliación con el facilitador antes de comunicar cualquier puntuación
canónica. Esta asignación administrativa no sustituye la trazabilidad del código
fuente.

## 4. Alcance aprobado

El usuario solicitante delegó las decisiones de alcance restantes y comunicó su
aceptación. La primera funcionalidad es la **validación aislada de CPF/NIS**, no
la modernización completa del registro, la elegibilidad o los pagos. Cuenta con
un contrato pequeño vinculado al código fuente y no depende de una base de datos
ni de un registro externo.

| Decisión | Límite aceptado | Evidencia / seguimiento |
| --- | --- | --- |
| H1-D01 | Seleccionar SUBVALCP, CCVALCPF, SUBVALNI y PDAVALID como referencia de comportamiento únicamente para esta funcionalidad. | [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L28), [CCVALCPF.NSC](legacy-sifap/natural-programs/CCVALCPF.NSC#L39), [SUBVALNI.NSN](legacy-sifap/natural-programs/SUBVALNI.NSN#L38), [PDAVALID.NSA](legacy-sifap/natural-programs/PDAVALID.NSA#L43). Entradas SC, CV y SN del catálogo. |
| H1-D02 | Conservar la precedencia de errores seleccionada, los identificadores con ceros iniciales, el código de éxito 0 y el indicador especial N. Para CPF, un fallo del validador compartido devuelve 1001, no el código de cabecera 1003 sin utilizar. No añadir a NIS la regla de dígitos iguales de CPF. | [Ramas de CPF](legacy-sifap/natural-programs/SUBVALCP.NSN#L44), [ramas de NIS](legacy-sifap/natural-programs/SUBVALNI.NSN#L52). El tipo incorrecto, el valor ausente, el contenido no numérico y el fallo del dígito de control siguen siendo casos distintos. |
| H1-D03 | Mantener los identificadores como texto y conservar el contrato de parámetros A11. No se aprueba para una interfaz nueva ningún recorte, relleno, eliminación de puntuación o conversión numérica con pérdida que se realice de manera silenciosa. | [PDAVALID.NSA](legacy-sifap/natural-programs/PDAVALID.NSA#L47). La Etapa 2 debe explicitar el tratamiento de límites y longitud, y justificar cualquier comportamiento del adaptador que no esté presente en la fuente seleccionada. |
| H1-D04 | No sustituir los llamadores existentes ni normalizar los comportamientos contradictorios de CADBENEF, VALBENEF y VALDOCS. Los dígitos de control válidos no demuestran la identidad, el registro NIS activo, la aprobación de documentos ni la elegibilidad. | BONUS-Q01, Q10, Q12, Q30 y Q31 en el [registro de disposiciones](mysteries-found.md#h1-dispositions). |
| H1-D05 | Excluir las escrituras o la migración de Adabas, el dinero, las fechas, el registro de dependientes, los archivos bancarios, la persistencia de auditoría, los paneles, el despliegue y las operaciones del laboratorio activo. No registrar CPF/NIS sin enmascarar ni reproducirlos en los diagnósticos. | Todos los elementos aplazados siguen bloqueados antes de ampliar el alcance; continúan vigentes las reglas fijas de privacidad del repositorio. H1 no autoriza ninguna integración nueva en producción. |
| H1-D06 | Exigir, antes de aceptar la implementación, pruebas vinculadas al código fuente sobre el orden de los errores, ambos dígitos de CPF, los pesos y restos de NIS, los dígitos repetidos, los ceros iniciales, la longitud o el tipo incorrectos, las llamadas repetidas y la separación de los errores de ejecución. | La Pareja 4 / QA es responsable de los ejemplos; la Pareja 3 es responsable de la implementación. Las comprobaciones estáticas que siguen no constituyen una referencia de ejecución de Natural. Cualquier cambio de comportamiento previsto vuelve a la Pareja 1 para su aprobación. |

La Pareja 2 / Arquitectura ya puede especificar esta funcionalidad mediante el
flujo de trabajo actual de Spec-Kit del repositorio. La Pareja 1 es responsable
del alcance y de la interpretación de los requisitos, la Pareja 4 de las
evidencias de caracterización y la Pareja 5 del límite documental y operativo.
Estas decisiones no constituyen EARS formales, una selección de arquitectura ni
una aprobación H2.

## 5. Entregables

| Artefacto | Estado |
| --- | --- |
| [inventory.md](inventory.md) | Se conserva el inicio original basado únicamente en metadatos; vinculado a la lectura posterior del código fuente |
| [reading-coverage.md](reading-coverage.md) | Registro completo de fuentes técnicas e intervalos individuales de bloques de control |
| [business-rules-catalog.md](business-rules-catalog.md) | Paquete aceptado de lectura del código fuente; referencia seleccionada identificada; interpretaciones sin resolver preservadas |
| [program-data-dictionary.md](program-data-dictionary.md) | Ayuda completa para leer las declaraciones; sin afirmación de compatibilidad con el compilador |
| [data-map.md](data-map.md) | Todos los campos DDM, descriptores, relaciones y comparaciones con el FDT |
| [dependency-map.md](dependency-map.md) | Llamadas, importaciones y accesos ejecutables, archivos de trabajo y orden de las transacciones |
| [mysteries-found.md](mysteries-found.md) | Las 41 disposiciones H1 aceptadas; las hipótesis originales permanecen abiertas con criterios de reapertura |
| [glossary.md](glossary.md) | Más de 30 términos respaldados por fuentes; significados controvertidos diferenciados |
| [validation/evidence.json](validation/evidence.json) | Resultados reproducibles de comprobaciones estáticas y huellas SHA-256, no un certificado de aprobación de negocio |
| [validation/validator-tests.tap](validation/validator-tests.tap) | Evidencia de ejecución de pruebas y cobertura del validador documental |

## 6. Verificación y aprobación

El 2026-09-10, el usuario solicitante autorizó las decisiones de cierre restantes
y comunicó: "foi feito o aceute de tudo". Esto registra la aceptación comunicada
por el usuario; no inventa firmas individuales, asistencia a reuniones, resultados
de ejecución ni respuestas a preguntas heredadas sin resolver. La lectura y
revisión del equipo, así como la aceptación por parte de los receptores, quedan
registradas mediante ese informe, no mediante firmas recopiladas de forma
independiente. La transición humana requerida no se describe como una reunión
dirigida por un agente. La responsabilidad sigue los roles existentes del equipo;
no se proporcionaron nombres personales.

La ejecución de cierre utiliza el validador existente y sus pruebas negativas.
Comprueba los intervalos de control, los formatos declarados de las variables,
los nombres y formatos de los campos DDM y los enlaces locales, además de las 41
disposiciones H1, sus responsables y sus criterios de reapertura. **17/17 pruebas
se superan**, con **94.84% de cobertura de líneas y 98.43% de cobertura de ramas
del validador**; el lint de Markdown no informa de problemas en los diez
documentos. Las huellas del código fuente identifican las 29 entradas técnicas;
las huellas de los artefactos identifican la instantánea documental del árbol de
trabajo basada en el commit registrado, sin afirmar que las modificaciones de
cierre estén incluidas en un commit. No se realizó ningún commit ni push. Los
comandos y sus limitaciones se encuentran en
[reading-coverage.md](reading-coverage.md#reproducción-de-las-comprobaciones-estáticas).

No se ha realizado ninguna compilación de Natural, prueba de equivalencia en
tiempo de ejecución ni inspección de una base de datos activa. El Markdown de
2012 se leyó por completo; los documentos de 2008 y 1997 se consultaron en las
secciones pertinentes. Esta aceptación no certifica la equivalencia de los DOCX,
la configuración desplegada ni la validez jurídica de las reglas históricas.

- [x] La lectura técnica y la validación documental reproducible están registradas.
- [x] El informe del usuario solicitante sobre la aceptación del equipo y de los receptores está registrado con fecha y procedencia.
- [x] La funcionalidad CPF/NIS seleccionada y todo el alcance aplazado cuentan con una disposición aprobada.
- [x] Cada pregunta tiene un rol responsable y un criterio de reapertura; ninguna se presenta falsamente como resuelta.
- [x] Entregar la funcionalidad seleccionada al arquitecto para la especificación de la Etapa 2.
- [ ] Antes de aceptar la implementación, generar pruebas de caracterización vinculadas al código fuente e identificar cualquier evidencia de ejecución heredada que no esté disponible.

### Continuar leyendo

| Anterior | Siguiente, dentro del alcance aceptado |
| --- | --- |
| [Guía de la Etapa 1](GUIDE.md) | [Guía de la Etapa 2](../02-modern-spec/GUIDE.md) |
