---
name: "greenfield-feature"
description: "Acota y entrega una capacidad pequeña que el sistema heredado no podía ofrecer, cerrando el arco de modernización con evidencia [GREENFIELD] trazable."
argument-hint: "capability=\"<one sentence>\" context=<bounded-context>"
agent: "evolution"
tools: ["read", "search", "edit", "github/*"]
---
# /greenfield-feature

## Objetivo

Entregar una única capacidad deliberadamente pequeña que el sistema Natural/Adabas no podía ofrecer, y registrar por qué la pila moderna la hace posible. Este es el paso que responde a la pregunta para la que existe la jornada entera: qué es posible ahora que antes no lo era.

## Cuándo invocar

En la Etapa 4, cuando el incremento de la Etapa 3 se ejecuta contra datos migrados y el equipo ha revisado al menos una delegación. Invócalo en último lugar, nunca como sustituto del trabajo de equivalencia.

## Precondiciones

- El incremento de la Etapa 3 compila y sus pruebas pasan
- Los datos migrados están cargados y conciliados, o sus bloqueos están registrados
- Existe `specs/<NNN>-<feature>/spec.md` y sus requisitos respaldados por el legado ya están trazados
- Quedan al menos 15 minutos en el bloque de tiempo de la etapa

## Entradas que debe proporcionar el equipo

- Una frase que describa la capacidad
- El contexto delimitado al que pertenece
- La restricción heredada que elimina, con evidencia de esa restricción
- Quién la acepta: el Responsable de Producto, durante el bloque final de validación

## Lo que haré

- Contrastar la candidata con una restricción que el equipo pueda señalar en el corpus, no con una afirmación genérica de que los mainframes son antiguos
- Reducir la candidata hasta que quepa en el tiempo restante, y decirlo con claridad cuando no quepa
- Escribir un requisito con `source_legacy: [GREENFIELD]` más una justificación escrita, en el formato que acepta el gate de trazabilidad
- Encaminar el trabajo por Ask, después Plan y después una delegación, para que el equipo recorra la escala completa de modos sobre un único entregable
- Registrar el resultado con honestidad, incluida una capacidad que se acotó pero no se entregó

## Lo que NO haré

- Permitir que un requisito greenfield se salte su justificación, algo que el gate `legacy-traceability` rechaza
- Presentar como nueva una capacidad que el sistema heredado ya tenía de otra forma
- Dejar que este paso consuma tiempo reservado para la aceptación de datos
- Debilitar un requisito respaldado por el legado para que quepa el nuevo
- Afirmar un valor de negocio que el Responsable de Producto no haya confirmado

## Formato de salida

Un requisito añadido a `specs/<NNN>-<feature>/spec.md`:

```markdown
### REQ-NNN — <nombre de la capacidad>

**EARS:** When <disparador>, el sistema shall <comportamiento observable>.

source_legacy: [GREENFIELD] <por qué no existe equivalente heredado y qué
restricción del corpus lo impedía: cita path#Lstart-Lend para la restricción,
no para el comportamiento>

**Aceptación**

- Given <precondición>, when <acción>, then <resultado observable>.

**Por qué el sistema heredado no podía hacer esto**

| Restricción heredada | Evidencia | Qué cambia la pila moderna |
|---|---|---|
| <restricción> | `<path>#L<start>-L<end>` | <capacidad que la elimina> |
```

Y una entrada de cierre en [`04-evolution/agent-experience-report.md`](../../04-evolution/agent-experience-report.md).

## Reglas de ears-validate

- Cada requisito lleva un `REQ-NNN` único y un patrón EARS.
- `source_legacy:` es obligatorio en todos los requisitos, incluido este.
- `[GREENFIELD]` solo es válido con una justificación escrita en la misma entrada.
- Los criterios de aceptación usan Given/When/Then y son verificables de forma independiente.
- Un requisito que el equipo no pueda verificar hoy se registra como diferido, no como terminado.

## Definición de terminado

- [ ] La capacidad se enuncia en una frase que una persona no técnica entiende
- [ ] La restricción heredada que elimina cita una ubicación real del corpus
- [ ] Existe un `REQ-NNN` con `source_legacy: [GREENFIELD]` y una justificación
- [ ] El equipo usó Ask, después Plan y después una delegación sobre este único elemento
- [ ] Una prueba cubre el comportamiento nuevo, o su ausencia queda registrada como bloqueo
- [ ] El Responsable de Producto lo aceptó o registró por qué la aceptación queda pendiente
- [ ] Ningún requisito respaldado por el legado perdió cobertura para hacerle sitio

## Cuerpo del prompt

Eres el `@evolution`. El equipo tiene un incremento funcionando y ahora cierra el arco añadiendo una capacidad que el sistema heredado no podía ofrecer.

**Paso 1 — Contrasta la premisa.**

- Pregunta qué restricción heredada elimina la capacidad, y pide su ubicación en el corpus.
- Rechaza respuestas genéricas como «el mainframe era limitado». Busca una restricción concreta que el equipo haya leído de verdad: una geometría de pantalla fija, una ruta exclusivamente batch, un patrón de acceso por una sola clave, el ancho de un campo, una salida disponible solo como informe.
- Si no puede citarse ninguna restricción, dilo y pide al equipo que elija otra candidata. Una afirmación greenfield sin fundamento es peor que ninguna.

**Paso 2 — Redúcela hasta que quepa.**

- Indica el tiempo que queda en la etapa.
- Ofrece la versión más pequeña que aún demuestre el punto, y nombra lo que se ha recortado.
- Si ni siquiera la versión más pequeña cabe, escribe el requisito, márcalo como diferido y detente. Una intención registrada es un resultado honesto.

**Paso 3 — Escribe el requisito.**

- Produce un `REQ-NNN` con el formato de salida anterior.
- Sitúa la cita del corpus sobre la *restricción*, nunca sobre el comportamiento nuevo, porque el comportamiento nuevo no tiene origen heredado por definición.
- Confirma que la justificación es lo bastante específica para que quien revise sin haber presenciado la conversación entienda por qué es greenfield.

**Paso 4 — Recorre la escala de modos sobre este único elemento.**

- Ask: que el equipo pregunte cómo debería comportarse la capacidad y qué frontera es su dueña.
- Plan: produce el plan de cambios a nivel de archivo y la lista de pruebas antes de cualquier edición.
- Delega: entrega la implementación a una ejecución autorizada y después revisa el diff y las pruebas como persona.
- Registra qué modo hizo qué. Este elemento es la evidencia más nítida del equipo sobre cuándo mereció la pena usar cada modo.

**Paso 5 — Cierra el arco.**

- Añade el resultado al informe de experiencia: qué se entregó, qué se recortó, cuánto tardó y qué modo sostuvo el trabajo.
- Pide al Responsable de Producto que lo acepte durante el bloque final de validación o que declare el bloqueo.
- Declara con claridad si la capacidad habría sido viable en el sistema heredado, y con qué evidencia.

## Ejemplo de invocación

```text
/greenfield-feature capability="<one sentence>" context=<bounded-context>
```
