# Juicio de diseño

Rúbrica para evaluar una interfaz y formato para escribir la crítica. Se aplica sobre capturas reales, no sobre el código.

## Rúbrica

Califica cada criterio de 1 a 4. Un 1 o un 2 en los tres primeros bloquea la aprobación.

| Criterio | 1 | 4 |
|---|---|---|
| Claridad de propósito | No se entiende para qué sirve la pantalla | El objetivo y la acción principal se leen en dos segundos |
| Usabilidad de la tarea | El flujo principal tiene pasos o dudas evitables | La tarea se completa con el esfuerzo mínimo razonable |
| Accesibilidad | Falla contraste, foco o teclado | Contraste, foco, etiquetas y teclado comprobados |
| Jerarquía | Todo pesa lo mismo | Un foco claro y niveles secundarios ordenados |
| Coherencia con `DESIGN.md` | Tokens o componentes improvisados | Usa el sistema y lo extiende solo con justificación |
| Identidad | Podría ser de cualquier producto | Se reconoce como propio de este producto |
| Oficio | Desalineaciones, saltos, estados sin resolver | Detalles resueltos: alineación, estados, bordes, textos largos |
| Movimiento | Decorativo o molesto | Aporta feedback o continuidad y respeta movimiento reducido |

## Cómo criticar

1. Empieza por lo que el usuario intenta hacer, no por lo que se ve.
2. Separa hechos ("el botón principal tiene el mismo peso que el secundario") de opiniones ("se siente plano").
3. Cada problema lleva evidencia (dónde), consecuencia (qué le cuesta al usuario) y una corrección concreta.
4. Ordena por impacto, no por orden de aparición.
5. Nombra también lo que funciona, para que no se pierda al corregir.
6. No pidas cambios por gusto: si no puedes explicar la consecuencia, no es un hallazgo.

## Formato del hallazgo

```text
[Severidad: bloqueante | importante | menor] Pantalla o componente
Qué pasa: …
Por qué importa: …
Corrección: …
```

## Decisiones justificadas

Toda decisión de diseño no trivial debe poder responder tres preguntas:

- **Función:** ¿qué tarea facilita?
- **Intención:** ¿qué debe sentir o entender la persona?
- **Identidad:** ¿de qué parte de `DESIGN.md` sale?

Si una decisión no responde a ninguna, es ornamento: quítala.
