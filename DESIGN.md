# DESIGN.md

Fuente de verdad visual del sitio web de YUC'ATÅLOVE. Los valores de marca se tomaron de `desruptivomx-sketch/APPCONTYL` y del `DESIGN.md` de los correos (`mailingycl`). Lo marcado como *Pendiente* no debe inventarse.

## 1. Producto

- **Qué es:** el sitio de YUC'ATÅLOVE, que planea bodas de destino en haciendas de Yucatán.
- **Para quién:** parejas, en su mayoría de Estados Unidos y Canadá. El sitio se escribe en inglés; hay blogs en español.
- **Tarea del visitante:** entender quién planea, ver bodas reales y lugares, y escribir para empezar.
- **Qué debe sentirse:** cálido, sereno, editorial. Una revista de bodas hecha por gente del lugar, no un catálogo.
- **Qué lo hace propio:** arena y terracota, la tipografía The Seasons en grande, fotografía real de haciendas como protagonista y el índice de haciendas con el número de historias de cada una.

## 2. Color

| Token | Valor | Uso |
|---|---|---|
| `arena` | `#FAF4EE` | Fondo general; texto sobre foto y sobre chocolate |
| `terracota` | `#AB391B` | Botón principal, sobretítulos, enlaces dentro de un blog |
| `chocolate` | `#674E4A` | Titulares, texto secundario, pie y franja de cierre |
| `gris` | `#303030` | Texto de lectura |
| `linea` | `#E6DAD3` | Separadores y bordes |
| `rosa` | `#C3ACA9` | Solo decorativo |

El terracota se reserva para la acción y para un acento tipográfico por bloque.

## 3. Tipografía

| Rol | Familia | Respaldo |
|---|---|---|
| Titulares | The Seasons | Georgia |
| Texto | Gotham Rounded Light | Fuentes del sistema |
| Rótulos (menú, botones, etiquetas, fechas, pies de foto, filtros) | Behavior, siempre en mayúsculas y con espaciado amplio | Gotham Rounded |
| Títulos pequeños y entradillas (tarjetas de blog, pasos del hilo, resumen de cada blog, subtítulos dentro del texto) | Browie | The Seasons |

- Sobretítulo: mayúsculas pequeñas con espaciado amplio, en terracota.
- Behavior solo tiene mayúsculas y le faltan los signos · — – → ¿ ¡ (caen a Gotham Rounded): no usarla en frases ni preguntas. A Browie le faltan · — – →.
- Licencia web de Behavior y Browie: *Pendiente* de confirmar (el repositorio es público).
- Solo hay un peso de Gotham Rounded. El énfasis dentro de un blog se marca con color, no con negrita.
- Los tamaños exactos viven en `src/css/sitio.css`.
- *Pendiente:* confirmar la licencia web de ambas familias antes del lanzamiento.

## 4. Espaciado y retícula

- Ancho máximo amplio con margen lateral fluido.
- Columna de lectura angosta en los blogs.
- Composiciones asimétricas de dos columnas en escritorio, una columna por debajo de 900 px.

## 5. Forma

- Botones en píldora.
- Fotos y bloques con esquinas rectas. Sin sombras.
- Separadores de 1 px en `linea`.

## 6. Componentes

| Componente | Dónde | Función |
|---|---|---|
| Cabecera | Todas | Logotipo y menú. En la portada es transparente sobre la foto hasta bajar |
| Foto principal | Portada | Foto a pantalla completa con titular y acción principal. En móvil la foto va arriba y el texto debajo, sobre arena |
| Presentación | Portada | Declaración en tipografía grande con dos fotos desplazadas |
| Hilo | Portada | Tres compromisos del servicio sobre un hilo que se dibuja solo al entrar en pantalla (2,8 s, no depende del desplazamiento); cada punto lleva un nudo terracota que aparece al llegar el trazo. En móvil el hilo es vertical. Los anillos viven solo en la entrada |
| Relato de portada | Portada | Cada capítulo lleva `data-recorrido` ("fijo": escena fija mientras dura la sección; "entra": al entrar en pantalla) y recibe `--p` de 0 a 1 desde `sitio.js`. Las reglas que dependen de `--p` van bajo `.relato`, clase que solo se añade con JS y sin movimiento reducido. “One day in Yucatán”: cuatro fotos a pantalla completa que se suceden de abajo arriba, con el texto en arena sobre un degradado de la propia foto; sin panel de color |
| Entrada con anillos y ramo | Portada | La foto (o el video) de inicio se recoge en un arco al bajar; caen tres anillos recortados, se dibujan un hilo rosa y el contorno del arco, sube un ramo recortado (`ramo-flores`) con dos trazos terracota y aparece la frase. Video opcional: si existe `src/recursos/video/inicio.mp4` (y `inicio-movil.mp4` para móvil) sustituye a la foto, que queda como póster |
| Pasaje de haciendas | Portada | Dos filas con los nombres reales de las haciendas en The Seasons, una llena y otra hueca con contorno rosa, que se desplazan en sentidos opuestos al bajar (`data-recorrido="cruza"`). Da paso al índice de haciendas |
| Titular por palabras | Portada | Las cabeceras con `data-aparece` y el titular del cierre suben palabra a palabra desde una ranura |
| Foto que se descubre | Portada | La foto de haciendas, las del diario y las de parejas se abren de arriba abajo con un leve acercamiento al entrar en pantalla (clase `.revela`, la añade `sitio.js`) |
| Grano y botones | Todo el sitio | Grano de papel muy suave sobre toda la página (5 %). En escritorio los botones se inclinan unos píxeles hacia el cursor |
| Índice de haciendas | Portada | Lista con el número de historias; cada nombre abre sus bodas y, con cursor, muestra una foto de esa hacienda |
| Tira de parejas | Portada | Fotos de bodas reales |
| Reconocimientos | Portada | Premios en lista tipográfica, sin insignias |
| Tarjeta de blog | Listados, portada, relacionados | Foto, categoría, título, resumen y fecha |
| Prosa | Blog | Estilos del contenido que llega de WordPress |
| Galería | Blog | Dos o más fotos seguidas se agrupan al generar en filas justificadas de dos (tres si el total es impar), más anchas que el texto. Las fotos con enlace (banners) quedan fuera |
| Invitación | Blog | Cierre con la acción de contacto |
| Cierre | Portada | Foto sin oscurecer y, montado sobre su borde inferior izquierdo, un panel arena con la acción de contacto |
| Pie | Todas | Dirección, teléfono, secciones y redes |

Una sola acción principal por pantalla: empezar a planear.

## 7. Movimiento

- Las cabezas de sección aparecen al entrar en pantalla. El contenido de lectura no se anima.
- Todo se desactiva con "reducir movimiento".

## 8. Voz y textos

- En inglés, cálido y directo, en primera persona del plural.
- Sin cifras, premios ni testimonios que no estén confirmados. Los premios de la portada salen del sitio actual.
- Botones que nombran la acción.
- La marca se escribe YUC'ATÅLOVE.

## 9. Responsive

Se comprueba a 390 px y a 1440 px. El menú se pliega por debajo de 760 px.

## 10. Accesibilidad

- Texto alternativo en las fotos de la portada; los blogs conservan el que tengan en WordPress.
- Foco visible y navegación con teclado.
- Objetivo WCAG 2.2 AA, sin declarar conformidad.

## 11. Registro de decisiones

| Fecha | Decisión | Motivo |
|---|---|---|
| 2026-12-08 | Sitio estático con los blogs leídos de WordPress | Diseño sin las limitaciones de Elementor y blogs sin migrar |
| 2026-12-08 | Cada blog conserva su dirección | Conservar el posicionamiento en Google |
| 2026-12-08 | Se quitan los enlaces internos rotos al generar | Había 221 en 142 blogs |
| 2026-12-08 | Tres blogs relacionados al final de cada blog | 373 de 424 blogs no recibían enlaces de otros |
| 2026-12-08 | Reconocimientos como texto, sin insignias | Evitar ruido visual |
| 2026-12-08 | Índice de haciendas sin numeración y con foto que cambia al señalar | Los números decoraban; la foto de cada hacienda sí informa |
| 2026-12-08 | En móvil el titular va debajo de la foto, no encima | El texto tapaba a la pareja y el sobretítulo no se leía |
| 2026-12-08 | Cabecera y pie alineados al mismo margen que el contenido | Había dos bordes izquierdos distintos en escritorio |
| 2026-12-09 | Sección de hilo con anillos, a partir de una referencia de Behance con perlas | Dar a la portada un momento propio de boda sin salir de la paleta |
| 2026-12-09 | Sobretítulo solo en la foto principal; se quitó del resto de secciones | Repetido en cada bloque se leía como plantilla |
| 2026-12-09 | Cierre con panel montado sobre la foto, no texto centrado sobre foto oscurecida | Era el patrón más reconocible de plantilla |
| 2026-12-09 | Cuatro fuentes con un papel cada una: The Seasons titulares grandes, Browie títulos pequeños y entradillas, Behavior rótulos, Gotham Rounded lectura | Antes todo lo pequeño iba en la misma fuente y no había jerarquía entre un título de tarjeta y una etiqueta |
| 2026-12-09 | Cabecera de blog alineada a la izquierda, con entradilla y ficha de datos a la derecha | La cabecera centrada con categoría arriba era el patrón genérico de blog |
| 2026-12-09 | El hilo conserva su forma y los anillos dibujados pasan a ser fotos reales recortadas | El hilo gustó; los dibujos no. Se probó una versión con foto fija y se descartó |
| 2026-12-10 | Menos aire entre secciones y sin zonas vacías: la foto de haciendas ocupa el alto de la lista, el diario lleva cuatro notas a la derecha, el panel de cierre queda dentro de la foto | Había franjas en blanco sin contenido junto a columnas más cortas |
| 2026-12-10 | Las fotos seguidas de un blog forman galería en filas, no una columna | Apiladas dejaban márgenes vacíos a ambos lados y páginas de más de 20 000 px |
| 2026-12-10 | Portada como relato que avanza con el scroll: la foto de entrada se recoge en un marco, el prólogo se ilumina palabra a palabra, “One day in Yucatán” fija la pantalla en oscuro y pasa cuatro momentos del día, las parejas avanzan de lado y la foto de cierre se abre a pantalla completa | Se pidió una página inmersiva que cuente una historia y se vea lujosa. Sin JS o con movimiento reducido todo queda estático y legible |
| 2026-12-10 | Inicio preparado para video y secuencia de anillos, ramo y trazos al bajar; el avance del scroll se suaviza con inercia | Se pidió un video de inicio (lo hará el equipo) y que al bajar aparezcan los anillos, un ramo y trazos. El ramo es un recorte de la foto existente, sin la mano |
| 2026-12-10 | El hilo pierde sus anillos y lleva nudos terracota | Los anillos ya aparecen en la entrada; repetidos perdían fuerza |
| 2026-12-10 | “One day in Yucatán” pasa de panel café con foto a la derecha a fotos a pantalla completa con el texto encima | El panel liso cortaba la inmersión |
| 2026-12-10 | Pasaje con los nombres de las haciendas, titulares por palabra, fotos que se descubren, grano y botones magnéticos | Más sensación de lujo y de recorrido sin añadir textos ni datos nuevos |
| 2026-12-10 | Animaciones más rápidas: capítulos fijos más cortos (entrada 270svh, prólogo 190svh, día 330svh), menos inercia al seguir el scroll, apariciones de 0,55–0,85 s, hilo en 1,8 s; grano sin mezcla de capas y capas propias para lo que se mueve. En la portada la cabecera se fija al bajar 40 px | Se sentían lentas y algo trabadas. En la prueba de scroll pasaron de 23 cuadros lentos a ninguno |
