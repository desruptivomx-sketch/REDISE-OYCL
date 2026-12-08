# Rediseño del sitio de YUC'ATÅLOVE

Sitio web nuevo de YUC'ATÅLOVE Wedding Planners. El diseño vive aquí como HTML y CSS; los blogs se siguen escribiendo en WordPress y un programa los convierte en páginas con el diseño nuevo.

**Estado: prototipo.** La copia de prueba no reemplaza al sitio actual y le pide a Google que no la indexe.

## Cómo funciona

1. El equipo escribe y publica los blogs en WordPress, como hoy.
2. `construir.py` lee los blogs por la API pública de WordPress, limpia su contenido y genera una página por blog en `_sitio/`.
3. GitHub publica `_sitio/` en una dirección de prueba cada vez que se sube un cambio, y cada seis horas para recoger blogs nuevos.

Cada blog conserva su dirección: `www.yucatanlove.com/titulo-del-blog/`. Así se conserva el posicionamiento en Google cuando el dominio apunte al sitio nuevo.

## Carpetas

| Ruta | Qué hay |
|---|---|
| `src/plantillas/` | HTML de cada tipo de página: portada, blog, listado, 404 y piezas comunes |
| `src/css/sitio.css` | Todos los estilos |
| `src/js/sitio.js` | Menú en móvil y detalles de comportamiento |
| `src/recursos/` | Tipografías, logotipos y fotos de la portada |
| `datos/sitio.json` | Datos del negocio: dominio, teléfono, dirección, redes |
| `datos/enlaces-rotos.txt` | Destinos internos que ya no existen; el generador quita esos enlaces |
| `construir.py` | El generador |
| `AGENTS.md`, `.agents/skills/` | Reglas para agentes y skills de diseño (dirección, crítica, movimiento, control de calidad) |
| `DESIGN.md` | Sistema de diseño: colores, tipografía, componentes y decisiones |

## Generar el sitio en una computadora

Solo necesita Python 3.

```bash
python3 construir.py --base /REDISE-OYCL/ --prueba --cache .cache
```

- `--base` es la carpeta desde la que se sirve. En producción no se pone.
- `--prueba` añade la marca para que Google no indexe la copia.
- `--cache` guarda las respuestas de WordPress para no descargarlas cada vez.

Al terminar, `_sitio/informe.json` resume cuántos blogs se generaron y qué enlaces rotos se quitaron.

## Qué hace el generador con cada blog

- Quita las cajas y estilos de Elementor; deja texto, títulos, listas, fotos, enlaces y videos.
- Reescribe los enlaces a otros blogs y categorías para que apunten al sitio nuevo.
- Quita los enlaces cuyo destino ya no existe y conserva el texto.
- Toma el título y la descripción para Google que el equipo escribió en Yoast.
- Añade tres blogs relacionados al final, para que ninguno quede aislado.

## Qué falta

- Páginas de haciendas, servicios, equipo y contacto. Por ahora esos enlaces llevan al sitio actual.
- Formulario de contacto propio.
- Decidir qué pasa con la tienda de WordPress.
- Confirmar la licencia web de las tipografías The Seasons y Gotham Rounded.
- Lista de redirecciones para las páginas que no se rediseñen.
- Para el lanzamiento: mover WordPress a un subdominio, cambiar `wordpress` en `datos/sitio.json` y apuntar el dominio al sitio nuevo.
