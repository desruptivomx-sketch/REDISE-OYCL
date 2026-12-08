# Control de calidad

Se comprueba en navegador, con capturas reales. Lo que no se pudo comprobar se declara como pendiente; no se da por bueno.

## Diseño

- [ ] El objetivo de la pantalla es evidente y la acción primaria tiene jerarquía.
- [ ] Tipografía, color, espaciado y componentes respetan `DESIGN.md`.
- [ ] El resultado tiene intención estética y no depende de ornamentación.
- [ ] Los flujos principales requieren el mínimo esfuerzo razonable.

## Responsive

- [ ] Móvil (360 a 430 px), tablet (768 px) y escritorio (1280 px o más), según el proyecto.
- [ ] Sin desbordamiento horizontal ni texto cortado.
- [ ] Áreas táctiles de al menos 44 × 44 px.
- [ ] Contenido real: textos largos, listas vacías y listas largas.

## Estados

- [ ] Carga, vacío, error y éxito.
- [ ] Hover, foco, presionado y deshabilitado.
- [ ] Sin permisos y sin conexión, donde aplique.

## Accesibilidad

Objetivo de referencia: WCAG 2.2 AA. No se declara conformidad sin una auditoría suficiente.

- [ ] Todo se puede operar con teclado y el orden de tabulación es lógico.
- [ ] El foco es visible.
- [ ] Contraste: 4.5:1 en texto, 3:1 en texto grande y en componentes.
- [ ] Imágenes con texto alternativo; controles con nombre accesible.
- [ ] Campos con etiqueta asociada; errores anunciados y junto al campo.
- [ ] Encabezados en orden y regiones semánticas.
- [ ] La información no depende solo del color.
- [ ] Zoom al 200 % sin pérdida de contenido.

## Movimiento

- [ ] Cada animación aporta feedback, continuidad o comprensión.
- [ ] Se respeta `prefers-reduced-motion`.
- [ ] Sin saltos de layout al cargar fuentes, imágenes o datos.

## Regresiones

- [ ] Datos, permisos, rutas, formularios y funcionalidades previas siguen funcionando.
- [ ] Sin errores en la consola.
- [ ] Pruebas existentes del proyecto ejecutadas.

## Herramientas

- `web-design-guidelines`: revisión del código contra las guías de interfaz web.
- `impeccable` (audit, critique): revisión técnica y de diseño.
- Playwright o un navegador: capturas en los tres anchos, navegación por teclado y recorrido del flujo principal.

Ejemplo de capturas con Playwright:

```js
const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch();
  for (const [name, width, height] of [['movil', 390, 844], ['tablet', 768, 1024], ['escritorio', 1440, 900]]) {
    const page = await browser.newPage({ viewport: { width, height } });
    await page.goto(process.argv[2]);
    await page.screenshot({ path: `captura-${name}.png`, fullPage: true });
    await page.close();
  }
  await browser.close();
})();
```

## Reporte

Al terminar, entrega: cambios realizados, pruebas ejecutadas con su resultado, capturas revisadas, limitaciones, decisiones asumidas y pendientes.
