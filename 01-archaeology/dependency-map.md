# Mapa de dependencias - SIFAP heredado

> **Ruta:** [Kit del equipo](../README.md) > [Etapa 1](README.md) > **Dependencias**

**Dependencias estáticas encontradas en los 24 archivos de la biblioteca, separadas por mecanismo y efecto secundario.**

| Campo | Valor |
|---|---|
| Fecha / equipo | 2026-09-10 / [Por completar por el equipo] |
| Corpus | 12 NSP, 5 NSN, 2 NSC, 2 NSA, 1 NSL, 2 JCL |
| Dependencias de código fuente | 9 CALLNAT + 9 INCLUDE + 23 USING = 41 |
| Dependencias de invocación JCL | 3, separadas de las 41 dependencias de código fuente |
| Límite de verificación | Inspección del código fuente, no cobertura de llamadas compilada ni observada en tiempo de ejecución |

Los comentarios, el código deshabilitado y las declaraciones por sí solos no
demuestran llamadas ejecutables ni operaciones de base de datos. Las rutinas
internas `PERFORM` se documentan en el [catálogo de reglas](business-rules-catalog.md)
y no se cuentan como dependencias CALLNAT.

## Llamadas y puntos de entrada de trabajos

```mermaid
%%{init: {'theme':'neutral','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','primaryColor':'#F5F5F5','primaryTextColor':'#171717','primaryBorderColor':'#171717','lineColor':'#525252','secondaryColor':'#FFFFFF','tertiaryColor':'#FAFAFA','background':'#FFFFFF'}}}%%
flowchart TD
    classDef step fill:#F5F5F5,stroke:#171717,color:#171717
    classDef alt fill:#FFFFFF,stroke:#525252,color:#171717
    J01["SIFAPJ01"]:::alt -->|"CMSYNIN STEP010"| BP["BATCHPGT"]:::step
    J02["SIFAPJ02"]:::alt -->|"CMSYNIN STEP010"| BL["BATCHREL"]:::step
    J02 -->|"CMSYNIN STEP020"| RP["RELPGT"]:::step
    BP -->|"CALLNAT"| SC["SUBVALCP"]:::step
    BP -->|"CALLNAT"| VE["VALELEG"]:::step
    BP -->|"CALLNAT; includes STORE"| CB["CALCBENF"]:::step
    CA["CADBENEF"]:::step -->|"CALLNAT"| SC
    CA -->|"CALLNAT"| SN["SUBVALNI"]:::step
    CA -->|"CALLNAT"| VB["VALBENEF"]:::step
    CR["CALCCORR"]:::step -->|"CALLNAT"| SC
    CQ["CONSBENF"]:::step -->|"CALLNAT"| SC
    VD["VALDOCS"]:::step -->|"CALLNAT"| SN
```

Este diagrama excluye deliberadamente las importaciones de áreas de datos y el
acceso a la base de datos; las tablas siguientes cubren esos mecanismos. No
afirma que exista una planificación entre J01 y J02: esa dependencia solo
aparece en comentarios JCL dentro de este corpus.

| Llamador | Llamado | Evidencia del punto de llamada |
|---|---|---|
| BATCHPGT | SUBVALCP | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L276), 276-278 |
| BATCHPGT | VALELEG | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L369), 369-375 |
| BATCHPGT | CALCBENF | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L381), 381-387 |
| CADBENEF | SUBVALCP | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L161), 161-163 |
| CADBENEF | SUBVALNI | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L196), 196-198 |
| CADBENEF | VALBENEF | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L263), 263-265 |
| CALCCORR | SUBVALCP | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L160), 160-162 |
| CONSBENF | SUBVALCP | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L136), 136-138 |
| VALDOCS | SUBVALNI | [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L109), 109-111 |

SUBVALCP tiene cuatro llamadores en el código fuente; SUBVALNI tiene dos. En
estos archivos no aparece ningún `CALLNAT CALCDSCT`, `CALLNAT CALCCORR` ni
`FETCH` activo. Esto no demuestra que los miembros interactivos no se utilicen
en un despliegue más amplio.

## Dependencias de copycode

`INCLUDE` inserta código durante la compilación; no es una llamada independiente
en tiempo de ejecución.

| Miembro que incluye | Copycode | Evidencia |
|---|---|---|
| BATCHCON | CCAUDIT | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L345) |
| BATCHPGT | CCAUDIT | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L594) |
| CADBENEF | CCAUDIT | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L418) |
| CADDEPEN | CCAUDIT | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L235) |
| CADPROG | CCAUDIT | [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L176) |
| CALCCORR | CCAUDIT | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L243) |
| CONSBENF | CCAUDIT | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L314) |
| CADDEPEN | CCVALCPF | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L230) |
| SUBVALCP | CCVALCPF | [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L94) |

Cada uno de los siete miembros que incluyen el copycode de auditoría invoca
efectivamente `PERFORM WRITE-AUDIT` en su cuerpo. Esa subrutina lee la semilla
de auditoría y almacena un registro en
[CCAUDIT.NSC](legacy-sifap/natural-programs/CCAUDIT.NSC#L60), 60-100.
Ninguno de los dos copycodes controla una transacción ni tiene su propio bloque
`ON ERROR`.

## Dependencias de áreas de datos

Las filas agrupadas enumeran las 23 importaciones. `LOCAL USING` es una instancia
local de un área de datos; no debe describirse como estado mutable global compartido.

| Miembro | LOCAL USING | PARAMETER USING | Evidencia |
|---|---|---|---|
| BATCHCON | LDASIFAP | - | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L21) |
| BATCHPGT | PDAVALID, PDACALC, LDASIFAP | - | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L28), 28-30 |
| BATCHREL | LDASIFAP | - | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L23) |
| CADBENEF | PDAVALID | - | [CADBENEF.NSP](legacy-sifap/natural-programs/CADBENEF.NSP#L14) |
| CADDEPEN | LDASIFAP | - | [CADDEPEN.NSP](legacy-sifap/natural-programs/CADDEPEN.NSP#L13) |
| CADPROG | LDASIFAP | - | [CADPROG.NSP](legacy-sifap/natural-programs/CADPROG.NSP#L13) |
| CALCBENF | LDASIFAP | PDACALC | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L17), 17-18 |
| CALCCORR | PDAVALID, LDASIFAP | - | [CALCCORR.NSP](legacy-sifap/natural-programs/CALCCORR.NSP#L13), 13-14 |
| CALCDSCT | LDASIFAP | - | [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L13) |
| CONSBENF | PDAVALID, LDASIFAP | - | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L19), 19-20 |
| RELAUDIT | LDASIFAP | - | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L19) |
| RELPGT | LDASIFAP | - | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L18) |
| SUBVALCP | - | PDAVALID | [SUBVALCP.NSN](legacy-sifap/natural-programs/SUBVALCP.NSN#L29) |
| SUBVALNI | - | PDAVALID | [SUBVALNI.NSN](legacy-sifap/natural-programs/SUBVALNI.NSN#L39) |
| VALBENEF | LDASIFAP | Interfaz explícita de 10 campos, no una importación de PDA | [VALBENEF.NSN](legacy-sifap/natural-programs/VALBENEF.NSN#L15), 15-27 |
| VALDOCS | PDAVALID | - | [VALDOCS.NSP](legacy-sifap/natural-programs/VALDOCS.NSP#L15) |
| VALELEG | LDASIFAP | PDACALC | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L16), 16-17 |

LDASIFAP tiene 13 importadores, PDAVALID 7 y PDACALC 3. Los miembros que solo
contienen declaraciones no introducen llamadas ejecutables. Las interfaces
posicionales contienen 6 campos en PDAVALID y 16 en PDACALC; las listas CALLNAT
coinciden con el orden declarado en el código fuente proporcionado. La
compatibilidad exacta de tipos y tamaños en tiempo de ejecución sigue siendo
una tarea de validación del compilador, en particular en los límites entre
campos numéricos y alfanuméricos y en los límites de los arrays.

## Acceso directo a DDM

Las vinculaciones y todos los campos se encuentran en el [mapa de datos](data-map.md).
A continuación se agrupan varias operaciones sobre la misma vista; las referencias
al código fuente identifican las instrucciones reales. El acceso de auditoría
mediante código incluido se registra por separado más arriba y no se presenta
como una instrucción directa en cada llamador.

| Miembro | DDM | Operaciones | Evidencia |
|---|---|---|---|
| BATCHPGT | BENEFIC | READ por CPF | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L250) |
| BATCHPGT | SOCPROG | FIND por programa | [BATCHPGT.NSP](legacy-sifap/natural-programs/BATCHPGT.NSP#L302) |
| BATCHPGT | PAYMENT | READ del número mayor; FIND NUMBER por S1; STORE | [semilla](legacy-sifap/natural-programs/BATCHPGT.NSP#L240); [comprobación](legacy-sifap/natural-programs/BATCHPGT.NSP#L294); [escritura](legacy-sifap/natural-programs/BATCHPGT.NSP#L488) |
| BATCHREL | PAYMENT | READ por período | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L125) |
| BATCHREL | BENEFIC | FIND por CPF | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L142) |
| BATCHCON | PAYMENT | FIND por número de pago; UPDATE para 00/01/02 | [consulta](legacy-sifap/natural-programs/BATCHCON.NSP#L171); [actualizaciones](legacy-sifap/natural-programs/BATCHCON.NSP#L206), 206-227 |
| BATCHCON | AUDIT | READ del número mayor; dos auxiliares STORE directos | [semilla](legacy-sifap/natural-programs/BATCHCON.NSP#L116); [auxiliares](legacy-sifap/natural-programs/BATCHCON.NSP#L311), 311-343 |
| CADBENEF | BENEFIC | FIND por CPF; STORE; UPDATE | [consulta](legacy-sifap/natural-programs/CADBENEF.NSP#L206); [escrituras](legacy-sifap/natural-programs/CADBENEF.NSP#L295), 295-328 |
| CADDEPEN | BENEFIC | FIND del titular; inspección/adición de PE; UPDATE | [titular](legacy-sifap/natural-programs/CADDEPEN.NSP#L96); [duplicado](legacy-sifap/natural-programs/CADDEPEN.NSP#L175); [escritura](legacy-sifap/natural-programs/CADDEPEN.NSP#L191), 191-211 |
| CADPROG | SOCPROG | FIND; STORE; FIND de consulta | [consulta](legacy-sifap/natural-programs/CADPROG.NSP#L111); [almacenamiento](legacy-sifap/natural-programs/CADPROG.NSP#L139); [consulta](legacy-sifap/natural-programs/CADPROG.NSP#L158) |
| CALCBENF | BENEFIC | FIND por CPF | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L166) |
| CALCBENF | SOCPROG | FIND por programa | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L188) |
| CALCBENF | PAYMENT | STORE y commit | [CALCBENF.NSN](legacy-sifap/natural-programs/CALCBENF.NSN#L319), 319-320 |
| CALCCORR | PAYMENT | READ por CPF; UPDATE de corrección | [lectura](legacy-sifap/natural-programs/CALCCORR.NSP#L174); [actualización](legacy-sifap/natural-programs/CALCCORR.NSP#L208) |
| CALCDSCT | PAYMENT | FIND durante la selección, el procesamiento de PE y la actualización; UPDATE del total de deducciones | [selección](legacy-sifap/natural-programs/CALCDSCT.NSP#L79); [PE](legacy-sifap/natural-programs/CALCDSCT.NSP#L113); [actualización](legacy-sifap/natural-programs/CALCDSCT.NSP#L184), 184-188 |
| CALCDSCT | BENEFIC | FIND por CPF | [CALCDSCT.NSP](legacy-sifap/natural-programs/CALCDSCT.NSP#L93) |
| VALELEG | BENEFIC | FIND por CPF | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L84) |
| VALELEG | SOCPROG | FIND por programa | [VALELEG.NSN](legacy-sifap/natural-programs/VALELEG.NSN#L100) |
| CONSBENF | BENEFIC | FIND por CPF o NIS | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L149), 149-163 |
| CONSBENF | PAYMENT | READ por CPF | [CONSBENF.NSP](legacy-sifap/natural-programs/CONSBENF.NSP#L271) |
| RELPGT | PAYMENT | READ por intervalo de períodos | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L123), 123-124 |
| RELPGT | BENEFIC | FIND por CPF | [RELPGT.NSP](legacy-sifap/natural-programs/RELPGT.NSP#L154) |
| RELAUDIT | AUDIT | READ por intervalo de fechas; HISTOGRAM por intervalo de fechas | [lectura](legacy-sifap/natural-programs/RELAUDIT.NSP#L111); [histograma](legacy-sifap/natural-programs/RELAUDIT.NSP#L260) |
| CCAUDIT | AUDIT mediante la vista del llamador | READ del número mayor; STORE | [semilla](legacy-sifap/natural-programs/CCAUDIT.NSC#L66); [almacenamiento](legacy-sifap/natural-programs/CCAUDIT.NSC#L98) |

VALBENEF y VALDOCS declaran vistas BENEFIC, pero no ejecutan ninguna operación
DDM. SUBVALCP, SUBVALNI y CCVALCPF no acceden a la base de datos. No se encontró
ningún DELETE ejecutable. El visor compartido de solo lectura del laboratorio es
externo y no es CONSBENF: CONSBENF invoca una auditoría almacenada mediante CCAUDIT.

## Archivos de trabajo y JCL

| Origen | Destino / entrada | Evidencia y límite |
|---|---|---|
| SIFAPJ01 STEP010 | BATCHPGT, período 202601 | [SIFAPJ01.jcl](legacy-sifap/natural-programs/SIFAPJ01.jcl#L69), 69-74 |
| BATCHPGT | Work 1: extracto A240; work 2: rechazo A120 | [escrituras](legacy-sifap/natural-programs/BATCHPGT.NSP#L284), 284, 309; [extracto](legacy-sifap/natural-programs/BATCHPGT.NSP#L491), 491-502; [DDs](legacy-sifap/natural-programs/SIFAPJ01.jcl#L53), 53-63 |
| SIFAPJ01 STEP020 | Copia del extracto al área de transmisión cuando el RC normal anterior <=4 | [SIFAPJ01.jcl](legacy-sifap/natural-programs/SIFAPJ01.jcl#L80), 80-87 |
| SIFAPJ02 STEP010 | BATCHREL, período 202601 | [SIFAPJ02.jcl](legacy-sifap/natural-programs/SIFAPJ02.jcl#L66), 66-71 |
| BATCHREL | Printer 1, work 1 de archivo A132 | [BATCHREL.NSP](legacy-sifap/natural-programs/BATCHREL.NSP#L208), 208-250; [DDs](legacy-sifap/natural-programs/SIFAPJ02.jcl#L56), 56-64 |
| SIFAPJ02 STEP020 | RELPGT, 202601..202601, todos los programas | [SIFAPJ02.jcl](legacy-sifap/natural-programs/SIFAPJ02.jcl#L77), 77-101 |
| BATCHCON | Lectura de work 1, retorno bancario A240 | [BATCHCON.NSP](legacy-sifap/natural-programs/BATCHCON.NSP#L120), 120-166; ningún JCL proporcionado lo invoca |
| RELAUDIT | Pantalla o printer 1 bajo demanda | [RELAUDIT.NSP](legacy-sifap/natural-programs/RELAUDIT.NSP#L195), 195-210; ningún JCL proporcionado lo invoca |

El extracto de nómina generado y el registro de retorno bancario entrante son
interfaces distintas; que tengan la misma longitud no demuestra que sus diseños
sean idénticos. Los JCL proporcionados no contienen herramientas de transferencia
bancaria, definiciones activas del planificador ni un cliente SIAFI. Los campos
SIAFI de un DDM no constituyen una dependencia de integración ejecutable.

## Límites transaccionales que deben revisarse

| Flujo | Orden en el código fuente | Evidencia |
|---|---|---|
| Registros | Mutación de datos, auxiliar de auditoría, commit | [CADBENEF](legacy-sifap/natural-programs/CADBENEF.NSP#L295), 295-326; [CADDEPEN](legacy-sifap/natural-programs/CADDEPEN.NSP#L203), 203-211; [CADPROG](legacy-sifap/natural-programs/CADPROG.NSP#L139), 139-147 |
| Generación de pagos | CALCBENF realiza STORE/commit; más tarde, el llamador realiza STORE/commit y escribe el archivo de trabajo | [llamado](legacy-sifap/natural-programs/CALCBENF.NSN#L319), 319-320; [llamador](legacy-sifap/natural-programs/BATCHPGT.NSP#L381), 381-502 |
| Correcciones | UPDATE/commit antes de la auditoría, sin un commit final explícito de auditoría | [CALCCORR](legacy-sifap/natural-programs/CALCCORR.NSP#L204), 204-226 |
| Conciliación | Las actualizaciones de pagos y los auxiliares directos de auditoría realizan commits por separado | [BATCHCON](legacy-sifap/natural-programs/BATCHCON.NSP#L204), 204-235, 311-343 |
| Deducciones | UPDATE/commit del total de deducciones sin auditoría ni nuevo cálculo del importe neto | [CALCDSCT](legacy-sifap/natural-programs/CALCDSCT.NSP#L184), 184-188 |
| Consulta | Auxiliar de auditoría y commit después de mostrar los datos correctamente | [CONSBENF](legacy-sifap/natural-programs/CONSBENF.NSP#L168), 168-179 |

Estas son observaciones sobre el orden. Las garantías de reinicio, el comportamiento
de los bloqueos, la generación concurrente de secuencias y la recuperación ante
errores continúan abiertas en el [registro de preguntas](mysteries-found.md).

## Comprobaciones de finalización

- [x] Están representadas las 41 instrucciones de dependencia del código fuente y los 3 puntos de invocación JCL.
- [x] Los mecanismos de inclusión, importación y llamada en tiempo de ejecución están separados.
- [x] Las vistas únicamente declaradas no se cuentan como lecturas de base de datos.
- [x] Cada dependencia directa de base de datos tiene una referencia al código fuente.
- [ ] Validar la compilación, los contratos de llamada en tiempo de ejecución y las rutas de error en un entorno autorizado.

### Continuar leyendo

| Anterior | Siguiente |
|---|---|
| [Reglas de negocio candidatas](business-rules-catalog.md) | [Preguntas abiertas](mysteries-found.md) |
