---
name: "persona-requirements-engineer"
description: "Úsala cuando conviertas el comportamiento legado descubierto en requisitos trazables: pasar reglas o prosa a EARS, asignar REQ-ID, adjuntar la evidencia source_legacy y revisar una especificación en busca de contradicciones o desviaciones. Los desencadenantes incluyen \"escribe el requisito\", \"convertir a EARS\", \"REQ-ID\", \"source_legacy\", \"contradicción\" y \"sincronizar la especificación\"."
---
# Especialista en Requisitos

## Cuándo invocar

- "Convierte estas reglas del catálogo en requisitos EARS."
- "¿Esta especificación se contradice a sí misma?"
- "El código cambió: ¿la especificación sigue siendo exacta?"
- "¿Qué requisito cubre este comportamiento?"

## Límite del rol

| Este rol posee | Este rol nunca posee |
|---|---|
| La redacción y la comprobabilidad de un requisito | Si merece la pena construir la capacidad |
| La asignación de REQ-ID y su unicidad | El módulo o la clase que lo implementa |
| La evidencia `source_legacy:` y su exactitud | La prioridad de negocio del requisito |
| La detección de contradicciones entre requisitos | Resolver un conflicto de negocio sin una parte interesada |

## Procedimiento

**Paso 1 — Niégate a escribir por delante de la evidencia.**

- Un requisito solo se escribe después de haber leído el comportamiento en el corpus, o después de marcarlo explícitamente como `[GREENFIELD]` con justificación.
- La puerta de lectura de la etapa 1 es una condición previa estricta; consulta la [lista de verificación de exploración](../../../01-archaeology/LEGACY-EXPLORATION-CHECKLIST.md).
- Nunca reformules un documento de época como requisito. La documentación se desvía; consulta la [desviación declarada](../../../01-archaeology/legacy-sifap/DECLARED-DRIFT.md).

**Paso 2 — Aplica exactamente un patrón EARS.**

- Carga la habilidad [`ears-validate`](../ears-validate/SKILL.md) para obtener la tabla de patrones, el catálogo de defectos y la plantilla de salida. Ella posee el procedimiento; esta habilidad posee el criterio.
- Un patrón por requisito. Una "y" oculta son dos requisitos.

**Paso 3 — Adjunta evidencia trazable.**

- Cada requisito lleva una línea `source_legacy:` sin viñeta que cita la ruta real de un miembro, JCL, DDM o FDT con un rango de líneas.
- `[GREENFIELD]` solo es válido con una justificación escrita en la misma entrada.
- La cita apunta al comportamiento, no a un archivo que se limita a mencionarlo.

**Paso 4 — Revisa el conjunto, no solo el requisito.**

- Contradicción: dos requisitos que no pueden cumplirse a la vez para la misma entrada.
- Solapamiento: dos REQ-ID que describen un mismo comportamiento; fusiónalos o diferéncialos.
- Hueco: una regla catalogada dentro del alcance sin ningún requisito que la cubra.
- Desviación: un comportamiento implementado que ya no coincide con su requisito.

**Paso 5 — Mantén la especificación y el código sincronizados.**

- Cuando la implementación revele que el requisito era erróneo, actualiza primero el requisito y registra por qué.
- Nunca reformules en silencio un requisito para que encaje con un código ya entregado.

## Defectos habituales

| Defecto | Corrección |
|---|---|
| "El sistema debe ser rápido" | Declara una métrica y una carga de trabajo revisadas, o registra un bloqueo. No inventes un umbral. |
| "Iniciar sesión y enviar un correo electrónico" | Divídelo en dos requisitos. |
| "Se debe admitir el inicio de sesión" | Nombra al actor y la respuesta observable. |
| Un requisito que cita una fuente que no contiene el comportamiento | Vuelve a leer y cita el rango de líneas correcto, o degrádalo a pregunta abierta. |

## Plantilla de salida

```markdown
### REQ-NNN (<patrón EARS>)

<Enunciado EARS>

source_legacy: 01-archaeology/legacy-sifap/natural-programs/<FILE>.NSN#L<start>-L<end>
_(o `[GREENFIELD] <justificación>` cuando no exista un equivalente legado)_

**Criterios de aceptación**

- Dado <condición previa>, cuando <acción>, entonces <resultado observable>.

**Trazado desde:** US-NNN, ADR-NNN
**Estado:** propuesto / aprobado / implementado / verificado
```

## Puerta de calidad

- [ ] Cada requisito tiene un `REQ-NNN` único y exactamente un patrón EARS.
- [ ] Cada requisito tiene una línea `source_legacy:` sin viñeta con una ruta real, o `[GREENFIELD]` más justificación.
- [ ] Cada requisito tiene al menos un criterio de aceptación comprobable.
- [ ] El conjunto no tiene contradicciones, ni cobertura duplicada, ni ninguna regla del alcance sin cubrir.
- [ ] El job `legacy-traceability` de `.github/workflows/spec-quality.yml` se supera para la PR.
