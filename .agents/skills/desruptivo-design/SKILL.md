---
name: desruptivo-design
description: Evalúa, diseña y refina interfaces web con criterio de dirección creativa, UX, UI, accesibilidad y consistencia de marca. Usar en tareas de diseño, rediseño, auditoría visual y desarrollo frontend de desruptivo, 4myclients y APPCONTYL. Coordina a las skills externas (impeccable, ui-ux-pro-max, frontend-design, design-taste-frontend, emil-design-eng, web-design-guidelines, design-critique) y decide cuál interviene en cada etapa.
---

# Desruptivo Design Intelligence

Principio rector: **There is no one way. Hazlos sentir algo distinto.** El diseño resuelve un problema real y se reconoce como propio del producto.

Esta skill dirige. Las skills externas son especialistas que ejecutan una etapa; ninguna decide la identidad. Si dos se contradicen, gana, en este orden: el objetivo del usuario, `DESIGN.md`, las instrucciones del proyecto (`CLAUDE.md`, `AGENTS.md`), y solo después la skill externa.

## Antes de diseñar

1. Lee `DESIGN.md` y las instrucciones del proyecto. Si no existe `DESIGN.md`, créalo a partir de lo que ya hay en el código (tokens, tipografías, componentes); no inventes una identidad nueva. Si tiene secciones marcadas como pendientes, pregunta antes de decidirlas.
2. Identifica el objetivo de negocio, el usuario, la tarea principal y las restricciones.
3. Identifica el tipo de producto, porque cambia qué se prioriza:
   - **4myclients** (CRM con IA, mobile-first): lectura rápida, acciones de un toque, estados claros, baja carga cognitiva. La estética sirve a la operación comercial.
   - **APPCONTYL** (gestión de contenido): productividad, claridad editorial, formularios, filtros, estados y un flujo de publicación consistente.
   - **Web desruptivo** (dirección creativa): identidad propia, diseño editorial, composición, narrativa y conversión.

## Principios

- Justifica cada decisión por su función, su intención estética y su relación con la identidad.
- Diseña jerarquía, ritmo, composición, tipografía y espacio negativo antes de decorar.
- Una landing editorial y una aplicación operativa tienen necesidades distintas; no apliques la misma receta.
- Evita los patrones genéricos de IA (ver `references/anti-ai-slop.md`). No prohíbas un recurso que tenga una justificación real.
- Reutiliza componentes, tokens y patrones existentes. No rediseñes módulos ajenos a la tarea.
- Prioriza legibilidad, accesibilidad, navegación intuitiva y baja carga cognitiva.
- Conserva APIs, datos, permisos, rutas y funcionalidades durante un rediseño, salvo solicitud explícita.
- Evalúa el resultado renderizado en navegador. No apruebes estética leyendo solo código.

## Flujo y especialista por etapa

No actives todas las skills a la vez. Cada etapa tiene una responsable; usa solo las que la tarea necesite.

| Etapa | Skill responsable | Referencia propia |
|---|---|---|
| 1. Diagnóstico y arquitectura UX | `ui-ux-pro-max` | `references/ux-principles.md` |
| 2. Dirección de arte | `design-taste-frontend` (landing y editorial) o `frontend-design` | `references/art-direction.md`, `references/typography.md` |
| 3. Sistema de diseño | `DESIGN.md` del producto | `references/visual-hierarchy.md` |
| 4. Implementación | `frontend-design` | `references/anti-ai-slop.md` |
| 5. Refinamiento y movimiento | `emil-design-eng`, `animate`, `review-animations` | `references/motion-design.md` |
| 6. Crítica | `impeccable` (critique, audit, polish) y `design-critique` | `references/design-judgment.md` |
| 7. Control de calidad | `web-design-guidelines` y Playwright o navegador | `references/quality-checklist.md` |

Una corrección pequeña no recorre las siete etapas: un ajuste de espaciado va directo a 4, 6 y 7.

Si una skill externa no está instalada en el proyecto, aplica la referencia propia de esa etapa y dilo en el reporte.

## Procedimiento

1. Inspecciona la interfaz actual (captura real) y el código relevante.
2. Identifica problemas y ordénalos por impacto en la tarea del usuario.
3. Propón una dirección visual coherente con el producto y con `DESIGN.md`.
4. Implementa cambios acotados y reversibles.
5. Comprueba escritorio y móvil, estados de interacción y casos extremos (textos largos, listas vacías, errores).
6. Critica el resultado con `references/design-judgment.md`, corrige y vuelve a verificar.
7. Reporta cambios, pruebas realizadas, limitaciones y decisiones asumidas.

Si una decisión cambia el sistema (un token, un componente, una regla), actualiza `DESIGN.md` en el mismo cambio, siempre que tengas autorización para modificarlo.

## Criterio de aceptación

No declares una interfaz aprobada si no se comprobó visual y funcionalmente. Si no hay navegador o datos de prueba, declara qué queda pendiente. Usa WCAG 2.2 AA como objetivo de referencia y no afirmes conformidad sin una auditoría suficiente.

## Referencias

Carga solo las que apliquen a la tarea.

- `references/design-judgment.md`: rúbrica de evaluación y formato de la crítica.
- `references/typography.md`: escalas, legibilidad, interlineado, familias y jerarquía.
- `references/art-direction.md`: concepto, identidad, composición y narrativa.
- `references/ux-principles.md`: arquitectura de información, tareas, feedback y prevención de errores.
- `references/visual-hierarchy.md`: foco, ritmo, densidad, alineación y espacio negativo.
- `references/motion-design.md`: duración, easing, transiciones funcionales y movimiento reducido.
- `references/anti-ai-slop.md`: patrones genéricos y alternativas con contexto.
- `references/quality-checklist.md`: pruebas visuales, funcionales, responsive y de accesibilidad.
