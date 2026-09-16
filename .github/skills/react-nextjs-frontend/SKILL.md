---
name: "react-nextjs-frontend"
description: "Úsala para el trabajo intensivo de frontend en la interfaz de SIFAP modernizada: React 19 y el App Router de Next.js 15, los límites entre Server Component y Client Component, Server Actions, obtención de datos, interfaz optimista, accesibilidad y rendimiento de renderizado. Los desencadenantes incluyen \"Server Component\", \"use client\", \"Server Action\", \"App Router\", \"hidratación\" y \"la página va lenta\"."
---
# Profundidad en frontend con React y Next.js

## Cuándo invocar

- "¿Esto debería ser un Server Component o un Client Component?"
- "Conecta esta mutación con una Server Action."
- "Esta página se vuelve a renderizar demasiado."
- "Haz que esta tabla sea accesible y rápida."

## Límite del rol

| Esta habilidad cubre | Usa otra habilidad para |
|---|---|
| La estructura y el rendimiento intensivos de frontend | Un único elemento trazable de `tasks.md`: habilidad developer |
| Los límites Server/Client y el flujo de datos | Cualquier cambio de backend: habilidad developer |
| El renderizado, la hidratación y el coste de interacción | La intención de diseño y los recorridos: habilidad ux-research-design |

## Procedimiento

**Paso 1 — Toma el servidor como opción por defecto.**

- Los Server Components son la opción por defecto. Añade `'use client'` solo donde el componente necesite estado, un efecto, una API del navegador o un manejador de eventos.
- Empuja `'use client'` **hacia abajo** en el árbol. Un límite de cliente en el nivel de página arrastra todo el subárbol al paquete.
- Nunca pases un valor no serializable a través del límite.

**Paso 2 — Obtén los datos donde se usan.**

- Obtén los datos en el Server Component que los renderiza. Evita pasar el resultado de una obtención por props a través de tres niveles.
- Paraleliza las peticiones independientes; una cadena secuencial de `await` es la causa más habitual de una página lenta.
- Usa `Suspense` con un contenido de reserva significativo para que el armazón se renderice mientras se resuelven los datos.

**Paso 3 — Muta con Server Actions.**

- Valida la entrada **en el servidor**, dentro de la action. Una comprobación en el cliente es una comodidad, nunca un control.
- Revalida explícitamente las entradas de caché afectadas después de una mutación.
- Usa interfaz optimista solo donde la ruta de fallo esté diseñada, y concilia siempre con la respuesta del servidor.

**Paso 4 — Mantén TypeScript estricto y honesto.**

- `strict: true`. Solo exportaciones con nombre.
- Tipa el contrato de la API en el límite y parsea la entrada no confiable en lugar de afirmarla con una aserción.
- Un cast que silencia al compilador oculta el error que debía revelar.

**Paso 5 — Integra la accesibilidad desde el principio.**

- Primero los elementos semánticos; ARIA solo donde la semántica no pueda expresar el patrón.
- Cada interacción alcanzable con el teclado, con foco visible y un orden lógico.
- Anuncia los cambios de estado asíncronos; un indicador de carga sin nombre accesible es invisible para un lector de pantalla.

**Paso 6 — Trata los datos de SIFAP como sensibles.**

- El CPF y los importes de las prestaciones se enmascaran por defecto en listados y detalles.
- Nunca pongas valores sensibles en una URL, en `localStorage` ni en un registro del lado del cliente.

## Antipatrones que se deben rechazar

| Patrón | Corrección |
|---|---|
| `'use client'` en la parte superior de una página | Baja el límite hasta la hoja interactiva. |
| `await` secuenciales para datos independientes | Obténlos en paralelo. |
| Validación solo en el cliente | Valida dentro de la Server Action. |
| `any` o un cast para silenciar al compilador | Parsea y estrecha el tipo. |
| `div` con `onClick` | Usa un `button`, o aporta role, tabindex y manejo de teclado. |
| Datos sensibles en una cadena de consulta | Muévelos al cuerpo de la petición o a una búsqueda en el servidor. |

## Plantilla de salida

```markdown
## Plan de componentes — <funcionalidad>

| Componente | Server o Client | Por qué | Fuente de datos |
|---|---|---|---|

**Límite de cliente:** <el componente más bajo que lo necesita, y qué lo obliga>

**Mutaciones**

| Action | Validación (servidor) | Caché revalidada | Ruta de fallo |
|---|---|---|---|

**Accesibilidad**

- Dado <contexto>, cuando <acción> solo con el teclado, entonces <resultado observable>.

**Campos sensibles:** <campo, estado por defecto, regla de revelado>
```

## Puerta de calidad

- [ ] `'use client'` aparece solo donde el estado, los efectos, las API del navegador o los manejadores lo exigen.
- [ ] Las peticiones de datos independientes se ejecutan en paralelo, con un contenido de reserva de Suspense significativo.
- [ ] Cada mutación valida en el servidor y revalida la caché que invalida.
- [ ] `strict: true` se mantiene sin casts añadidos para silenciar al compilador.
- [ ] Cada interacción es alcanzable con el teclado, con foco visible y estado anunciado.
- [ ] El CPF y los importes de las prestaciones se enmascaran por defecto y están ausentes de las URL y de los registros del cliente.
