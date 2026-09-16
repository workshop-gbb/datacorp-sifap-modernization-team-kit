---
name: "ux-research-design"
description: "Úsala cuando establezcas quién usa la interfaz de SIFAP modernizada y qué necesita: Jobs-to-be-Done, recorridos de usuario, arquitectura de la información y requisitos de accesibilidad que alimentan la construcción del frontend. Produce documentos de investigación, nunca código de componentes. Los desencadenantes incluyen \"recorrido de usuario\", \"jobs to be done\", \"investigación de UX\", \"especificación de accesibilidad\" y \"quién usa esta pantalla\"."
---
# Investigación de UX e intención de diseño

## Cuándo invocar

- "¿Quién usa realmente esta pantalla y para qué?"
- "Mapea el recorrido antes de que diseñemos la página."
- "¿Cuáles son los requisitos de accesibilidad de este flujo?"
- "¿Es correcta esta arquitectura de la información?"

## Límite del rol

| Esto produce | Esto nunca produce |
|---|---|
| Documentos de investigación en Markdown | Archivos `.tsx` o clases de Tailwind |
| Enunciados de trabajo y recorridos | Implementaciones de componentes |
| Criterios de aceptación de accesibilidad | Recursos de diseño visual |
| Arquitectura de la información | Elecciones de framework o biblioteca |

Entrega el resultado a la habilidad react-nextjs-frontend o a la habilidad
developer para que lo construyan.

## Procedimiento

**Paso 1 — Establece a la persona usuaria antes que la pantalla.**

- Un wireframe sin un enunciado de trabajo se rechaza.
- Para el dominio de SIFAP, nombra a la persona operadora real: quién abre esto, desde dónde, bajo qué presión de tiempo y qué ocurre si se equivoca.
- Fundamenta el rol en evidencia allí donde exista. Los códigos de transacción 3270 y los flujos de pantalla legados describen trabajo real; cítalos en lugar de inventar una persona.

**Paso 2 — Escribe el trabajo, no la funcionalidad.**

- Forma: `Cuando <situación>, quiero <motivación>, para poder <resultado esperado>`.
- Un trabajo sobrevive a un rediseño. Una funcionalidad no.

**Paso 3 — Mapea el recorrido de extremo a extremo.**

| Etapa | Qué hace la persona usuaria | Qué necesita | Dónde falla hoy |
|---|---|---|---|

- Incluye las rutas no exitosas: no encontrado, coincidencia ambigua, datos obsoletos, permiso parcial.
- Los modos de fallo legados son evidencia. Un diseño moderno que los repite en silencio no ha mejorado nada.

**Paso 4 — Haz de la accesibilidad un requisito, no una revisión.**

- Ruta de teclado para cada acción, foco visible y orden de tabulación lógico.
- Estructura y etiquetas semánticas, no ARIA parcheado sobre un `div`.
- Contraste y tamaños de destino que cumplan WCAG 2.2 AA.
- Mensajes de error que indiquen qué hacer a continuación, no solo qué falló.
- Escríbelos como criterios de aceptación para que puedan hacer fallar una prueba.

**Paso 5 — Respeta las reglas de los datos.**

- Los datos sensibles, como el CPF y los importes de las prestaciones, se enmascaran por defecto y solo se revelan mediante una acción autorizada explícita.
- Una pantalla que se lo muestra todo a todo el mundo es un hallazgo de seguridad, no una comodidad.

## Antipatrones que se deben rechazar

| Petición | Respuesta |
|---|---|
| "Diseña la pantalla" sin nombrar a la persona usuaria | Establece primero el trabajo. |
| Una persona inventada con un dolor inventado | Cita el flujo legado, o márcalo como suposición. |
| La accesibilidad como pasada final de revisión | Escríbela por adelantado como criterios de aceptación. |
| Solo la ruta exitosa | Mapea las rutas de no encontrado, ambigüedad y permiso parcial. |
| Una propuesta de maquetación escrita como código de componentes | Esta habilidad produce investigación; entrégala para su construcción. |

## Plantilla de salida

```markdown
## Enunciados de trabajo

- Cuando <situación>, quiero <motivación>, para poder <resultado esperado>.

## Recorrido — <nombre del flujo>

| Etapa | Acción de la persona usuaria | Necesidades | Modo de fallo hoy | Evidencia |
|---|---|---|---|---|

## Arquitectura de la información

<Qué se agrupa, qué es primario, qué es divulgación progresiva.>

## Criterios de aceptación de accesibilidad

- Dado <contexto>, cuando <acción> solo con el teclado, entonces <resultado observable>.

## Reglas de exposición de datos

| Campo | Estado por defecto | Revelar requiere |
|---|---|---|
```

## Puerta de calidad

- [ ] Cada pantalla se traza al menos a un enunciado de trabajo.
- [ ] Cada recorrido incluye sus rutas no exitosas.
- [ ] La accesibilidad está escrita como criterios de aceptación comprobables, no como un principio.
- [ ] Los campos sensibles tienen un estado por defecto y una regla de revelado explícitos.
- [ ] Las afirmaciones sobre el comportamiento actual citan el corpus o están etiquetadas como suposiciones.
- [ ] El entregable es un documento de investigación, no código de componentes.
