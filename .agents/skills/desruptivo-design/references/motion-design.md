# Movimiento

El movimiento se añade solo cuando aporta feedback, continuidad o comprensión. Para el detalle técnico usa `emil-design-eng`, `animate` y `review-animations`; este documento fija el criterio de la casa.

## Cuándo animar

Anima si responde a una de estas preguntas:

- **Feedback:** ¿confirma que la acción se recibió? (botón presionado, guardado)
- **Continuidad:** ¿explica de dónde viene o a dónde va un elemento? (abrir un panel, pasar de lista a detalle)
- **Atención:** ¿señala un cambio que de otro modo pasaría desapercibido?

No animes:

- Acciones que se repiten cientos de veces al día o que se lanzan con teclado.
- Datos funcionales que la persona necesita leer de inmediato.
- Por decorar: entradas escalonadas en cada sección, fondos en movimiento, efectos al pasar el cursor sin función.

## Duración

| Caso | Duración |
|---|---|
| Estados de presión, hover, conmutadores | 100 a 160 ms |
| Menús, tooltips, popovers | 150 a 250 ms |
| Paneles, diálogos, hojas | 200 a 350 ms |
| Transiciones de página o grandes superficies | 300 a 500 ms |

La interfaz no debe hacer esperar: la salida es más rápida que la entrada, y nada que bloquee la interacción supera los 300 ms.

## Easing

- Entradas y respuestas a una acción: `ease-out` (rápido al inicio).
- Elementos que se mueven dentro de la pantalla: `ease-in-out`.
- `linear` solo para progreso continuo. Evita `ease-in` en interfaz: se siente lento.
- Usa curvas propias definidas en `DESIGN.md` en lugar de las genéricas del navegador.
- Rebote y resortes solo en gestos directos (arrastrar, soltar), con moderación.

## Implementación

- Anima `transform` y `opacity`; evita animar tamaño, posición o sombras que fuercen layout.
- Las animaciones deben poder interrumpirse: si la persona actúa a mitad, responde.
- Un elemento sale hacia donde entró.
- No dependas del movimiento para comunicar algo esencial.

## Movimiento reducido

Respeta siempre `prefers-reduced-motion: reduce`: sustituye desplazamientos y escalas por un fundido corto o por el cambio inmediato. Quita parallax, reproducción automática y movimientos continuos. El estado final debe ser el mismo.

## Por producto

- **4myclients y APPCONTYL:** movimiento mínimo y rápido, al servicio del feedback.
- **Web desruptivo:** se permite más expresión (entradas, transiciones entre secciones) siempre que no retrase la lectura ni el contacto.
