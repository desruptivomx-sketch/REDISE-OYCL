# Tipografía

Las familias, pesos y tamaños concretos de cada producto viven en su `DESIGN.md`. Aquí están las reglas para usarlos bien.

## Familias

- Usa las familias definidas en `DESIGN.md`. No añadas una nueva sin registrarla ahí.
- Máximo dos familias por producto (una de texto, una de carácter) y, si hace falta, una monoespaciada para datos.
- Evita elegir por defecto la tipografía más común del momento. La familia es parte de la identidad: debe poder justificarse.
- Carga solo los pesos que se usan. Declara `font-display: swap` y reserva el espacio para evitar saltos al cargar.

## Escala

- Define una escala cerrada (por ejemplo 6 a 8 tamaños) y no uses tamaños fuera de ella.
- La jerarquía se construye con tamaño, peso y color, en ese orden. Si necesitas los tres a la vez, falta contraste en la escala.
- Texto de lectura: 16 px como mínimo en móvil. Nunca menos de 12 px para texto que se debe leer.
- En titulares grandes ajusta el tracking (más cerrado) y el interlineado (más apretado). En texto pequeño y en mayúsculas, ábrelo.

## Legibilidad

- Interlineado: alrededor de 1.5 en texto corrido, 1.1 a 1.25 en titulares.
- Ancho de línea: 45 a 75 caracteres en lectura; menos en móvil.
- Contraste mínimo: 4.5:1 para texto normal, 3:1 para texto grande (WCAG 2.2 AA).
- Alinea a la izquierda el texto corrido. Centra solo bloques cortos.
- Usa cifras tabulares (`font-variant-numeric: tabular-nums`) en tablas, contadores y montos.

## Por tipo de producto

- **Aplicaciones (4myclients, APPCONTYL):** escala compacta, pocos tamaños, pesos claros para estados y etiquetas. La tipografía debe permitir escanear, no lucirse.
- **Sitio editorial (desruptivo):** contraste fuerte entre titular y texto, titulares con carácter, ritmo vertical marcado.

## Textos

- Escribe en español de México, directo y amable, salvo que `DESIGN.md` indique otra voz.
- Etiquetas y botones dicen la acción ("Guardar borrador"), no el mecanismo ("Enviar").
- Nada de texto de relleno en una entrega: si falta el contenido real, dilo en el reporte.
- Comprueba textos largos, nombres de dos líneas y traducciones: la interfaz no debe romperse.
