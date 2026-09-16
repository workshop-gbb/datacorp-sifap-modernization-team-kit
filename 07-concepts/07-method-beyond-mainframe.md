# 07 — El método más allá del mainframe

> **Ruta:** [Kit del equipo](../README.md) › [Conceptos](00-README.md) › **Más allá del mainframe**

**Las cuatro etapas son un método para cualquier sistema que ya nadie comprende del todo, y SIFAP es solo el corpus que este kit incluye.** Después de leer esto podrás ejecutar la misma jornada contra COBOL, Delphi, VB6, PL/SQL o un monolito Java o .NET sin documentar.

| Campo | Valor |
|---|---|
| **Público objetivo** | Cualquiera que vaya a aplicar el método fuera de esta inmersión |
| **Prerrequisitos** | [Desarrollo guiado por especificaciones](01-spec-driven-development.md), [Los 3 modos de Copilot](04-3-copilot-modes.md) |
| **Tiempo estimado** | 12 min |
| **Etapa** | Todas — léelo tras la Etapa 1, aplícalo después de la inmersión |
| **Resultado esperado** | Sabes trasladar la técnica de cada etapa a tu propia pila heredada |

![Concepto 07](https://img.shields.io/badge/Concept-07%20Beyond%20Mainframe-171717?style=flat-square) ![Público: todos](https://img.shields.io/badge/Audience-Everyone-737373?style=flat-square)

---

## Concepto: qué se enseña en realidad

Natural y Adabas son accesorios. Lo que hace difícil a SIFAP no es su sintaxis, sino
cuatro condiciones que nada tienen que ver con el mainframe:

| Condición | Por qué derrota a una reescritura | Dónde aparece también |
|---|---|---|
| El comportamiento vive solo en el código | No sobrevivió ninguna especificación, así que «qué debería hacer» no tiene responsable | Cualquier sistema sin documentar, de cualquier edad |
| Los autores ya no están | La intención no se puede preguntar, solo inferir | Cualquier sistema más antiguo que su equipo |
| La documentación se desalineó | Leer el manual produce respuestas equivocadas con aire de certeza | Todo sistema que tiene un manual |
| Los datos sobrevivieron al código | El esquema, los valores y las reglas discrepan entre sí | Toda base de datos de larga vida |

Un sistema que cumple estas cuatro condiciones es un sistema heredado, tanto si se
escribió en 1997 en Natural como en 2016 en Spring Boot. El método responde a esas
condiciones, no al lenguaje.

> [!IMPORTANT]
> Lo inverso también se cumple. Un sistema COBOL con una especificación vigente, su
> equipo original y datos conciliados no es un problema de modernización: es una
> refactorización ordinaria. No apliques este método donde no hace falta.

---

## Cómo se traducen las cuatro etapas

Cada etapa tiene una técnica. Entre pilas solo cambian las *extensiones de archivo*.

```mermaid
%%{init: {'theme':'neutral','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','primaryColor':'#F5F5F5','primaryTextColor':'#171717','primaryBorderColor':'#171717','lineColor':'#525252','secondaryColor':'#FFFFFF','tertiaryColor':'#FAFAFA','background':'#FFFFFF'}}}%%
flowchart LR
    classDef step fill:#F5F5F5,stroke:#171717,color:#171717
    classDef muted fill:#FAFAFA,stroke:#A3A3A3,color:#404040
    classDef result fill:#FFFFFF,stroke:#171717,color:#171717,stroke-width:2px

    A["Etapa 1<br/>Inventariar + leer<br/><sub>evidencia con citas de línea</sub>"]:::step
    B["Etapa 2<br/>Especificar qué preservar<br/><sub>requisitos trazables</sub>"]:::step
    C["Etapa 3<br/>Demostrar equivalencia<br/><sub>pruebas + datos migrados</sub>"]:::step
    D["Etapa 4<br/>Delegar y ampliar<br/><sub>una capacidad que estaba bloqueada</sub>"]:::step
    L["Cualquier pila heredada"]:::muted
    R["Un sistema que el equipo<br/>ya puede cambiar"]:::result

    L --> A --> B --> C --> D --> R
```

### Etapa 1 — Inventariar y leer

| Técnica | Natural/Adabas | COBOL/CICS/DB2 | Delphi / VB6 | PL/SQL / Oracle Forms | Monolito Java o .NET |
|---|---|---|---|---|---|
| Enumerar unidades | Miembros de biblioteca `.NSP`, `.NSN` | Programas + libros `COPY` | `.pas`, `.dfm`, `.frm` | Paquetes, procedimientos | Clases por paquete |
| Localizar los puntos de entrada | `CMSYNIN` del JCL | `EXEC PGM=` del JCL | Manejadores de eventos de formulario | Planificaciones de jobs, disparadores | Controladores, `main`, jobs |
| Trazar el grafo de llamadas | `CALLNAT`, `INCLUDE`, `USING` | `CALL`, `COPY`, `EXEC CICS LINK` | `uses`, llamadas directas | Dependencias entre paquetes | Grafo de importaciones, cableado de inyección de dependencias |
| Leer el contrato de datos | DDM + FDT | Copybook + DCLGEN | Tipos embebidos en la interfaz | Vistas del diccionario de datos | Entidades ORM, DDL |
| Citar evidencia | `CALCBENF.NSN#L40-L58` | `PGM.cbl#L40-L58` | `Unit.pas#L40-L58` | `pkg_calc.sql#L40-L58` | `BenefitService.java#L40-L58` |

La salida es idéntica en todas las columnas: un catálogo de reglas donde cada fila
cita un archivo y un rango de líneas, más un registro de preguntas que nadie puede
responder todavía.

### Etapa 2 — Especificar qué preservar

La pregunta de la etapa 2 nunca cambia: **¿qué comportamiento observado es una regla
de negocio y cuál es un accidente de la plataforma?** Los accidentes difieren según
la pila.

| Pila | Accidente típico que no debe preservarse |
|---|---|
| Natural/Adabas | Anchos de campo impuestos por la geometría 3270; una ventana de siglo añadida por el efecto 2000 |
| COBOL | Cláusulas `PIC` dimensionadas para registros en cinta; indicadores de nivel `88` que suplen a las enumeraciones |
| Delphi / VB6 | Validación alojada en un evento de formulario porque no había otro sitio donde ponerla |
| PL/SQL | Lógica de negocio en un disparador porque la aplicación no podía redesplegarse |
| Monolito Java o .NET | Un rodeo para sortear una versión de framework que nadie puede actualizar |

Todo comportamiento preservado recibe un requisito con una cita de origen. Todo
cambio deliberado recibe un registro de decisión que declara qué se abandona y por qué.

### Etapa 3 — Demostrar equivalencia

La equivalencia se afirma con pruebas que hacen pasar las mismas entradas por ambas
descripciones del comportamiento, y con la conciliación de datos de origen a destino.
Ninguna de las dos depende del lenguaje de origen. Lo que cambia es cómo obtienes una
línea base:

| Origen de la línea base | Cuándo usarla |
|---|---|
| Entradas y salidas de producción registradas | Disponible y autorizada: la línea base más sólida |
| Casos de prueba derivados del código leído | El caso habitual; más débil, y hay que declararlo |
| Ejecución en paralelo contra el sistema heredado | Posible solo si el sistema heredado sigue en marcha y está autorizado |
| Sin línea base | Registra la laguna; no afirmes equivalencia |

### Etapa 4 — Delegar y ampliar

La disciplina de delegación es independiente de la pila: una incidencia acotada, una
ejecución autorizada y una revisión humana del diff. También lo es el movimiento de
cierre: una capacidad que el sistema heredado no podía ofrecer, justificada por una
restricción que el equipo puede citar.

| Pila | Una restricción que suele bloquear capacidades |
|---|---|
| Natural/Adabas | Geometría de pantalla fija; rutas de salida solo por batch |
| COBOL | Archivos orientados a registro sin una superficie de consulta |
| Delphi / VB6 | Despliegue solo de escritorio; sin ruta de acceso remoto |
| PL/SQL | Sin frontera de API: todo consumidor es un cliente de base de datos |
| Monolito Java o .NET | Un único desplegable que no puede escalarse ni publicarse de forma independiente |

---

## Aplica el método a tu sistema

Responde a esto antes de adoptar el método en cualquier sitio. Los espacios en blanco
son hallazgos, no fracasos.

- [ ] **¿Cuáles de las cuatro condiciones se cumplen?** Nómbralas para tu sistema, con evidencia.
- [ ] **¿Cuál es la unidad mínima de enumeración?** Un miembro, un programa, un formulario, un paquete, una clase.
- [ ] **¿Qué cuatro tipos de arista construyen tu grafo de llamadas?** Nombra tus equivalentes de `CALLNAT`, `INCLUDE`, `USING` y la planificación de jobs.
- [ ] **¿Dónde se declara el contrato de datos y sigue coincidiendo con los datos?** Nunca des por hecho que sí.
- [ ] **¿Cuál es tu formato de cita de evidencia?** Acuérdalo antes de que nadie lea código.
- [ ] **¿Qué línea base puedes obtener legítimamente?** Decídelo antes de prometer equivalencia.
- [ ] **¿Qué capacidad está hoy bloqueada y por qué?** Si no puedes nombrar la restricción, todavía no tienes el Acto V.

---

## Casos de uso

**Usa el método cuando** el comportamiento del sistema no esté documentado, el equipo
original no esté disponible y los datos deban sobrevivir intactos a la migración.

**No lo uses cuando** exista una especificación vigente y fiable, cuando el sistema sea
lo bastante pequeño como para leerlo en una tarde, o cuando la decisión sea retirar el
sistema en lugar de migrarlo. La arqueología sobre un sistema que vas a apagar es
esfuerzo desperdiciado.

---

## Errores habituales y cómo evitarlos

| Síntoma | Causa | Corrección |
|---|---|---|
| El equipo reescribe en lugar de leer | La pila resulta familiar, así que se descartan las cuatro condiciones sin comprobarlas | Ejecuta igualmente el gate de la Etapa 1; la familiaridad no es documentación |
| Los requisitos no tienen origen | Se trasladó la técnica, pero se descartó la regla de trazabilidad | Mantén la exigencia de cita; es la parte que se traslada |
| Se afirma equivalencia sin línea base | No había comportamiento de producción registrado y nadie lo dijo | Registra la solidez de la línea base junto a la afirmación |
| «Heredado» se usa como sinónimo de «antiguo» | Nunca se comprobaron las cuatro condiciones | Un sistema califica por sus condiciones, no por su edad ni por su lenguaje |
| La nueva capacidad no tiene justificación | El Acto V se trató como un hueco para una funcionalidad | Exige una restricción citable, o retira la afirmación |

---

## Referencias

- [Desarrollo guiado por especificaciones](01-spec-driven-development.md) — el ciclo de especificación que alimenta este método
- [Los 3 modos de Copilot](04-3-copilot-modes.md) — qué modo sostiene cada acto
- [Notación EARS](05-ears-notation.md) — el formato de requisito y su campo de trazabilidad
- [Etapa 1 — Arqueología](../01-archaeology/GUIDE.md) — la técnica en su forma Natural/Adabas
- [Etapa 4 — Evolución](../04-evolution/GUIDE.md) — la delegación y la capacidad de cierre

---

### Sigue leyendo

| Anterior | Siguiente |
|---|---|
| [06 — Registros de decisiones de arquitectura](06-architecture-decision-records.md)<br/><sub>Cómo registrar decisiones para el equipo del futuro.</sub> | [Etapa 1 — Arqueología](../01-archaeology/GUIDE.md)<br/><sub>Ejecuta el método sobre el corpus de este kit.</sub> |

<sub>[Volver al índice del kit](../README.md)</sub>
