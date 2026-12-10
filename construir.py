#!/usr/bin/env python3
"""Genera el sitio estático de YUC'ATÅLOVE en la carpeta _sitio/.

  python3 construir.py                       # sitio de producción (base "/")
  python3 construir.py --base /REDISE-OYCL/ --prueba   # copia de prueba en GitHub Pages

El diseño vive en src/ (plantillas, css, js, recursos). Los blogs se leen de WordPress
por su API pública y se limpian: cada uno conserva su dirección (/titulo-del-blog/).
Solo usa la biblioteca estándar de Python.
"""
import argparse, hashlib, html, json, pathlib, re, shutil, subprocess, sys, time
from html.parser import HTMLParser
from urllib.parse import urlparse

RAIZ = pathlib.Path(__file__).resolve().parent
SRC = RAIZ / "src"
CONF = json.loads((RAIZ / "datos" / "sitio.json").read_text(encoding="utf-8"))
WP = CONF["wordpress"].rstrip("/")            # de dónde se leen los blogs
PUBLICO = CONF["sitio_publico"].rstrip("/")   # dominio que ve la gente (para canónicas)
DOMINIOS = set(CONF["dominios_propios"])
POR_PAGINA = 18


# ---------- WordPress ----------
def pedir(ruta, cache):
    """Pide una ruta de la API. Con --cache guarda la respuesta para no repetir descargas."""
    archivo = cache / (re.sub(r"[^a-z0-9]+", "_", ruta.lower())[:40] + "_" + hashlib.sha1(ruta.encode()).hexdigest()[:12] + ".json") if cache else None
    if archivo and archivo.exists():
        return json.loads(archivo.read_text(encoding="utf-8"))
    url = f"{WP}/wp-json/wp/v2/{ruta}"
    for intento in range(4):
        r = subprocess.run(["curl", "-sS", "-f", "-m", "120", "-A", "Mozilla/5.0 (compatible; sitio-yucatalove)", url],
                           capture_output=True, text=True)
        if r.returncode == 0:
            datos = json.loads(r.stdout)
            if archivo:
                archivo.write_text(r.stdout, encoding="utf-8")
            return datos
        time.sleep(3 * (intento + 1))
    sys.exit(f"No se pudo leer {url}: {r.stderr.strip()}")


def todo(ruta, cache):
    """Recorre todas las páginas de un listado."""
    fuera, pagina = [], 1
    while True:
        lote = pedir(f"{ruta}{'&' if '?' in ruta else '?'}per_page=100&page={pagina}", cache)
        fuera += lote
        if len(lote) < 100 or pagina >= 50:
            return fuera
        pagina += 1


def camino(url):
    p = urlparse(url)
    return p.netloc.lower().removeprefix("www."), (p.path.rstrip("/") or "/")


# ---------- Limpieza del contenido de cada blog ----------
BLOQUE = {"p", "h2", "h3", "h4", "ul", "ol", "li", "blockquote", "figure", "figcaption", "table", "thead", "tbody", "tr", "td", "th"}
LINEA = {"a", "strong", "em", "br", "hr", "img", "iframe", "sup", "sub"}
CAMBIA = {"h1": "h2", "h5": "h4", "h6": "h4", "b": "strong", "i": "em"}
FUERA = {"script", "style", "form", "noscript", "svg", "button", "input", "select", "textarea", "nav", "template", "video", "audio"}
VACIAS = {"br", "hr", "img"}
VIDEO = re.compile(r"^https://(www\.)?(youtube\.com/embed/|youtube-nocookie\.com/embed/|player\.vimeo\.com/video/|www\.google\.com/maps/embed)")
FOTO = re.compile(r"\.(jpe?g|png|webp|gif|avif)$", re.I)


class Limpia(HTMLParser):
    """Deja solo texto, títulos, listas, enlaces, fotos y videos. Quita las cajas y estilos de Elementor."""

    def __init__(self, enlace):
        super().__init__(convert_charrefs=True)
        self.s, self.pila, self.salta, self.enlace, self.fotos = [], [], 0, enlace, 0

    def handle_starttag(self, t, attrs):
        a = dict(attrs)
        if self.salta or t in FUERA:
            if t not in VACIAS and t not in ("input", "meta", "link", "source"):
                self.salta += 1
            return
        t = CAMBIA.get(t, t)
        if t not in BLOQUE and t not in LINEA:
            return self.pila.append(None) if t not in VACIAS and t not in ("source", "meta", "link", "wbr") else None
        if t == "img":
            src = next((a[k] for k in ("data-src", "data-lazy-src", "src") if a.get(k) and not a[k].startswith("data:")), None)
            if not src:
                return
            self.fotos += 1
            extra = "".join(f' {k}="{html.escape(a[k])}"' for k in ("width", "height") if (a.get(k) or "").isdigit())
            juego = a.get("data-srcset") or a.get("srcset")
            if juego and "data:" not in juego:
                extra += f' srcset="{html.escape(juego)}" sizes="(min-width: 800px) 760px, 100vw"'
            self.s.append(f'<img src="{html.escape(src)}" alt="{html.escape(a.get("alt") or "")}"{extra} loading="lazy" decoding="async">')
            return
        if t == "iframe":
            src = a.get("src") or a.get("data-src") or ""
            if VIDEO.match(src):
                self.s.append(f'<div class="video"><iframe src="{html.escape(src)}" title="{html.escape(a.get("title") or "Video")}" loading="lazy" allowfullscreen></iframe></div>')
            return self.pila.append(None)
        if t == "a":
            destino = self.enlace(a.get("href") or "")
            if not destino:
                return self.pila.append(None)
            self.s.append(f'<a href="{html.escape(destino[0])}"{destino[1]}>')
            return self.pila.append("a")
        if t in ("br", "hr"):
            return self.s.append(f"<{t}>")
        self.s.append(f"<{t}>")
        self.pila.append(t)

    def handle_endtag(self, t):
        if self.salta:
            if t not in VACIAS:
                self.salta -= 1
            return
        if t in VACIAS or t in ("source", "meta", "link", "wbr") or not self.pila:
            return
        abierta = self.pila.pop()
        if abierta:
            self.s.append(f"</{abierta}>")

    def handle_data(self, d):
        if not self.salta:
            self.s.append(html.escape(d, quote=False))


def limpiar(crudo, enlace):
    p = Limpia(enlace)
    p.feed(crudo)
    p.close()
    h = "".join(p.s) + "".join(f"</{t}>" for t in reversed(p.pila) if t)
    for _ in range(3):  # quita envolturas vacías que dejan los constructores visuales
        h = re.sub(r"<(p|h2|h3|h4|li|ul|ol|figure|figcaption|strong|em|blockquote|a)(?: [^>]*)?>(?:\s|&nbsp;| |<br>)*</\1>", "", h)
    h = re.sub(r"(?:<br>\s*){3,}", "<br><br>", h)
    h = re.sub(r"\n\s*\n+", "\n", h).strip()
    # Dos o más fotos seguidas se agrupan en filas justificadas (misma altura por fila, sin huecos).
    # Las fotos con enlace suelen ser banners y se quedan fuera.
    una = r"(?:<p>\s*<img [^>]*>\s*</p>|<figure(?: [^>]*)?>\s*<img [^>]*>\s*</figure>)"
    def galeria(m):
        fotos = re.findall(r"<img [^>]*>", m.group(0))
        def razon(f):
            a, b = re.search(r'width="(\d+)"', f), re.search(r'height="(\d+)"', f)
            return round(int(a.group(1)) / int(b.group(1)), 3) if a and b and int(b.group(1)) else 0.667
        filas, resto = [], fotos
        if len(resto) % 2:              # impares: la primera fila lleva tres
            filas.append(resto[:3]); resto = resto[3:]
        filas += [resto[k:k + 2] for k in range(0, len(resto), 2)]
        return '<div class="galeria">' + "".join(
            '<div class="galeria-fila">' + "".join(f'<span style="--r:{razon(f)}">{f}</span>' for f in fila) + "</div>"
            for fila in filas) + "</div>"
    h = re.sub(rf"{una}(?:\s*{una})+", galeria, h)
    return h, p.fotos


def texto(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def idioma(t):
    t = " " + t.lower() + " "
    es = sum(t.count(w) for w in (" el ", " la ", " de ", " que ", " y ", " en ", " los ", " para "))
    en = sum(t.count(w) for w in (" the ", " and ", " of ", " to ", " in ", " for ", " your ", " is "))
    return "es" if es > en else "en"


# ---------- Plantillas ----------
def plantilla(nombre):
    return (SRC / "plantillas" / nombre).read_text(encoding="utf-8")


def llenar(t, **v):
    """Sustituye {{ clave }}. Una clave sin valor es un error: mejor fallar que publicar un hueco."""
    def uno(m):
        if m.group(1) not in v:
            sys.exit(f"Falta el valor «{m.group(1)}» en una plantilla")
        return str(v[m.group(1)])
    return re.sub(r"\{\{\s*([a-z_]+)\s*\}\}", uno, t)


def fecha(iso, lang="en"):
    a, m, d = int(iso[:4]), int(iso[5:7]), int(iso[8:10])
    if lang == "es":
        return f"{d} de {['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'][m-1]} de {a}"
    return f"{['January','February','March','April','May','June','July','August','September','October','November','December'][m-1]} {d}, {a}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="/", help="carpeta desde la que se sirve el sitio, p. ej. /REDISE-OYCL/")
    ap.add_argument("--prueba", action="store_true", help="copia de prueba: se le pide a Google que no la indexe")
    ap.add_argument("--cache", help="carpeta para guardar las respuestas de WordPress entre corridas")
    ap.add_argument("--salida", default=str(RAIZ / "_sitio"))
    arg = ap.parse_args()
    base = "/" + arg.base.strip("/") + "/" if arg.base.strip("/") else "/"
    cache = pathlib.Path(arg.cache) if arg.cache else None
    if cache:
        cache.mkdir(parents=True, exist_ok=True)
    sal = pathlib.Path(arg.salida)
    if sal.exists():
        shutil.rmtree(sal)
    sal.mkdir(parents=True)

    # --- datos ---
    campos = "id,slug,link,date,modified,title,excerpt,content,categories,featured_media,yoast_head_json.title,yoast_head_json.description,yoast_head_json.og_image"
    crudos = todo(f"posts?_fields={campos}", cache)
    cats = {c["id"]: c for c in todo("categories?_fields=id,slug,name,count,link,parent,description", cache)}
    paginas_wp = {camino(p["link"])[1] for p in todo("pages?_fields=link", cache)}
    medios = {}
    ids = sorted({p["featured_media"] for p in crudos if p.get("featured_media")})
    for i in range(0, len(ids), 50):
        for m in pedir("media?per_page=50&_fields=id,alt_text,source_url,media_details&include=" + ",".join(map(str, ids[i:i + 50])), cache):
            medios[m["id"]] = m
    rotos = {l.strip() for l in (RAIZ / "datos" / "enlaces-rotos.txt").read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")}
    de_post = {camino(p["link"])[1]: p["slug"] for p in crudos}
    cat_ruta = {camino(c["link"])[1]: c for c in cats.values()}
    cat_slug = {"/c/" + c["slug"]: c for c in cats.values()}
    quitados = []

    def url_cat(c):
        return f"{base}c/{c['slug']}/"

    def enlace_de(origen):
        def enlace(href):
            href = html.unescape(href).strip()
            if not href or href.startswith(("javascript:", "#elementor")):
                return None
            if href.startswith(("#", "mailto:", "tel:")):
                return href, ""
            if href.startswith("//"):
                href = "https:" + href
            if href.startswith("/"):
                href = PUBLICO + href
            dom, ruta = camino(href)
            if dom not in DOMINIOS:
                return (href, ' rel="noopener"') if href.startswith("http") else None
            if FOTO.search(ruta):
                return None                      # enlace a la misma foto ampliada
            if ruta in de_post:
                return f"{base}{de_post[ruta]}/", ""
            c = cat_ruta.get(ruta) or cat_slug.get(ruta)
            if c and c["count"]:
                return url_cat(c), ""
            if ruta in rotos:
                quitados.append((origen, ruta))
                return None                      # destino que ya no existe: queda solo el texto
            if ruta == "/":
                return base, ""
            return PUBLICO + ruta + ("/" if ruta in paginas_wp else ""), ""   # páginas que aún viven en WordPress
        return enlace

    def foto(p, ancho):
        """Devuelve (url, alt, w, h) de la foto destacada en el tamaño más cercano a «ancho»."""
        m = medios.get(p.get("featured_media"))
        if not m:
            og = ((p.get("yoast_head_json") or {}).get("og_image") or [None])[0]
            return (og["url"], "", og.get("width"), og.get("height")) if og else None
        d = m.get("media_details") or {}
        ops = [(s.get("width") or 0, s.get("height") or 0, s.get("source_url")) for s in (d.get("sizes") or {}).values() if s.get("source_url")]
        ops = [o for o in ops if o[0] and abs(o[0] / max(o[1], 1) - (d.get("width", 1) / max(d.get("height", 1), 1))) < 0.08] or ops
        ops.append((d.get("width") or 9999, d.get("height") or 0, m["source_url"]))
        ops.sort()
        w, h, u = next((o for o in ops if o[0] >= ancho), ops[-1])
        return u, m.get("alt_text") or "", w, h

    posts = []
    for p in crudos:
        cuerpo, n = limpiar(p["content"]["rendered"], enlace_de(p["slug"]))
        y = p.get("yoast_head_json") or {}
        titulo = texto(p["title"]["rendered"])
        llano = texto(cuerpo)
        cs = [cats[c] for c in p.get("categories", []) if c in cats]
        posts.append({**p, "cuerpo": cuerpo, "titulo": titulo, "lang": idioma(llano), "cats": cs,
                      "resumen": texto(y.get("description") or p["excerpt"]["rendered"])[:300] or llano[:200],
                      "seo_titulo": texto(y.get("title") or titulo), "minutos": max(1, round(len(llano.split()) / 220)),
                      "url": f"{base}{p['slug']}/"})
    posts.sort(key=lambda p: p["date"], reverse=True)

    # --- piezas comunes ---
    robots = '<meta name="robots" content="noindex, nofollow">' if arg.prueba else '<meta name="robots" content="index, follow, max-image-preview:large">'
    marco, cabecera, pie = plantilla("base.html"), plantilla("_cabecera.html"), plantilla("_pie.html")
    # Huella del CSS y el JS en su dirección: así el navegador no sirve una copia vieja tras un cambio
    import hashlib
    huella = hashlib.sha1((RAIZ / "src" / "css" / "sitio.css").read_bytes() + (RAIZ / "src" / "js" / "sitio.js").read_bytes()).hexdigest()[:8]
    marco = marco.replace("css/sitio.css", f"css/sitio.css?v={huella}").replace("js/sitio.js", f"js/sitio.js?v={huella}")
    comun = dict(base=base, publico=PUBLICO, contacto=CONF["contacto_url"], telefono=CONF["telefono"], telefono_enlace=CONF["telefono_enlace"],
                 direccion=CONF["direccion"], instagram=CONF["instagram"], pinterest=CONF["pinterest"], tiktok=CONF["tiktok"],
                 youtube=CONF["youtube"], equipo=CONF["equipo_url"], anio=time.strftime("%Y"))

    def escribir(ruta, cuerpo, titulo, descripcion, canonica, lang="en", clase="", imagen="", sobre_foto=False):
        destino = sal / ruta
        destino.parent.mkdir(parents=True, exist_ok=True)
        cab = llenar(cabecera, **comun, modo="sobre-foto" if sobre_foto else "")
        og = f'<meta property="og:image" content="{html.escape(imagen)}">' if imagen else ""
        destino.write_text(llenar(marco, **comun, lang=lang, titulo=html.escape(titulo), descripcion=html.escape(descripcion),
                                  canonica=html.escape(canonica), robots=robots, og_imagen=og, clase=clase,
                                  cabecera=cab, contenido=cuerpo, pie=llenar(pie, **comun)), encoding="utf-8")

    t_tarjeta = plantilla("_tarjeta.html")

    def tarjeta(p, ancho=640, carga="lazy"):
        f = foto(p, ancho)
        img = (f'<img src="{html.escape(f[0])}" alt="{html.escape(f[1])}" width="{f[2] or ""}" height="{f[3] or ""}" loading="{carga}" decoding="async">'
               if f else '<span class="sin-foto" aria-hidden="true"></span>')
        c = p["cats"][0]["name"] if p["cats"] else "Journal"
        return llenar(t_tarjeta, url=p["url"], imagen=img, categoria=html.escape(html.unescape(c)), titulo=html.escape(p["titulo"]),
                      resumen=html.escape(p["resumen"][:150].rsplit(" ", 1)[0] + "…" if len(p["resumen"]) > 150 else p["resumen"]),
                      fecha=fecha(p["date"], p["lang"]), iso=p["date"][:10], lang=p["lang"])

    # --- cada blog ---
    t_entrada = plantilla("entrada.html")
    por_cat = {}
    for p in posts:
        for c in p["cats"]:
            por_cat.setdefault(c["id"], []).append(p)
    for p in posts:
        otros = [q for c in p["cats"] for q in por_cat[c["id"]] if q is not p]
        vistos, rel = set(), []
        for q in otros + posts:                      # completa con los más recientes si la categoría es corta
            if q["id"] not in vistos and q is not p and q["lang"] == p["lang"]:
                vistos.add(q["id"]); rel.append(q)
            if len(rel) == 3:
                break
        f = foto(p, 1600)
        portada = (f'<figure class="entrada-foto"><img src="{html.escape(f[0])}" alt="{html.escape(f[1])}" width="{f[2] or ""}" height="{f[3] or ""}" fetchpriority="high" decoding="async"></figure>'
                   if f else "")
        if f and f[0].rsplit("/", 1)[-1].rsplit(".", 1)[0][:18] in p["cuerpo"][:1500]:
            portada = ""                             # el blog ya abre con esa misma foto
        etiquetas = "".join(f'<a href="{url_cat(c)}">{html.escape(html.unescape(c["name"]))}</a>' for c in p["cats"][:3] if c["count"])
        es = p["lang"] == "es"
        cuerpo = llenar(t_entrada, **comun, titulo=html.escape(p["titulo"]), resumen=html.escape(p["resumen"]), fecha=fecha(p["date"], p["lang"]), iso=p["date"][:10],
                        minutos=f'{p["minutos"]} min de lectura' if es else f'{p["minutos"]} min read', etiquetas=etiquetas, portada=portada,
                        cuerpo=p["cuerpo"], relacionados="".join(tarjeta(q, 480) for q in rel),
                        seguir="Sigue leyendo" if es else "Keep reading", volver="Todos los artículos" if es else "All journal entries",
                        cierre_titulo="¿Planeas tu boda en Yucatán?" if es else "Planning a wedding in Yucatán?",
                        cierre_texto=("Cuéntanos qué tienes en mente y te respondemos con ideas, fechas y haciendas que encajan." if es else
                                      "Tell us what you have in mind and we will reply with ideas, dates and haciendas that fit."),
                        cierre_boton="Escríbenos" if es else "Start planning with us")
        escribir(f"{p['slug']}/index.html", cuerpo, p["seo_titulo"], p["resumen"], f"{PUBLICO}/{p['slug']}/", p["lang"], "pagina-entrada", f[0] if f else "")

    # --- listados: journal y categorías ---
    t_lista = plantilla("lista.html")
    destacadas = [c for c in sorted(cats.values(), key=lambda c: -c["count"]) if c["count"] >= 8][:10]

    def listado(carpeta, lista, titulo, intro, canonica, activa=None):
        total = max(1, -(-len(lista) // POR_PAGINA))
        for n in range(1, total + 1):
            trozo = lista[(n - 1) * POR_PAGINA:n * POR_PAGINA]
            ruta = carpeta if n == 1 else f"{carpeta}page/{n}/"
            nav = ""
            if total > 1:
                ant = f'<a href="{base}{carpeta if n == 2 else f"{carpeta}page/{n-1}/"}" rel="prev">← Newer</a>' if n > 1 else "<span></span>"
                sig = f'<a href="{base}{carpeta}page/{n+1}/" rel="next">Older →</a>' if n < total else "<span></span>"
                nav = f'<nav class="paginas" aria-label="Pages">{ant}<span>Page {n} of {total}</span>{sig}</nav>'
            aqui = ' aria-current="page"'
            filtros = f'<a href="{base}journal/"{"" if activa else aqui}>All</a>' + "".join(
                f'<a href="{url_cat(c)}"{aqui if activa == c["id"] else ""}>{html.escape(html.unescape(c["name"]))}</a>' for c in destacadas)
            cuerpo = llenar(t_lista, **comun, titulo=html.escape(titulo), intro=html.escape(intro), filtros=filtros, total=len(lista),
                            tarjetas="".join(tarjeta(p, 640, "eager" if i < 3 else "lazy") for i, p in enumerate(trozo)), paginas=nav)
            escribir(f"{ruta}index.html", cuerpo, f"{titulo}{f' · Page {n}' if n > 1 else ''} · YUC’ATÅLOVE", intro, canonica + (f"page/{n}/" if n > 1 else ""), "en", "pagina-lista")

    listado("journal/", posts, "Journal", "Real weddings, haciendas and planning notes from our team in Mérida.", f"{PUBLICO}/journal/")
    for c in cats.values():
        if c["count"] and por_cat.get(c["id"]):
            nombre = html.unescape(c["name"])
            listado(f"c/{c['slug']}/", por_cat[c["id"]], nombre, texto(c.get("description") or "") or f"Journal entries about {nombre}.",
                    f"{PUBLICO}/c/{c['slug']}/", c["id"])

    # --- portada ---
    haciendas = [c for c in sorted(cats.values(), key=lambda c: -c["count"]) if re.match(r"(hacienda|quinta)-", c["slug"]) and c["slug"] != "hacienda-wedding-venue" and c["count"] >= 3][:8]
    def foto_cat(c):                                 # foto de la boda más reciente de esa hacienda
        f = next((foto(p, 1024) for p in por_cat.get(c["id"], []) if foto(p, 1024)), None)
        return f' data-foto="{html.escape(f[0])}"' if f else ""
    filas = "".join(f'<li><a href="{url_cat(c)}"{foto_cat(c)}><span class="nombre">{html.escape(html.unescape(c["name"]))}</span><span class="cuenta">{c["count"]} {"story" if c["count"] == 1 else "stories"}</span></a></li>' for c in haciendas)
    recientes = [p for p in posts if p["lang"] == "en" and foto(p, 640) and len(p["titulo"]) >= 20][:5]   # títulos cortos: entradas de trabajo
    # Video de inicio opcional: si existe src/recursos/video/inicio.mp4 sustituye a la foto (la foto queda como póster).
    b = comun["base"]
    foto_inicio = (f'<picture><source media="(max-width: 700px)" srcset="{b}recursos/fotos/portada-800.webp">'
                   f'<img src="{b}recursos/fotos/portada-1400.webp" srcset="{b}recursos/fotos/portada-1400.webp 1400w, {b}recursos/fotos/portada-2200.webp 2200w" sizes="100vw" '
                   'alt="A couple walks hand in hand across the lawn of a nineteenth-century hacienda in Yucatán" width="2200" height="1467" fetchpriority="high"></picture>')
    if (SRC / "recursos/video/inicio.mp4").exists():
        movil = f'<source media="(max-width: 700px)" src="{b}recursos/video/inicio-movil.mp4" type="video/mp4">' if (SRC / "recursos/video/inicio-movil.mp4").exists() else ""
        foto_inicio = (f'<picture><video class="inicio-video" autoplay muted loop playsinline preload="auto" poster="{b}recursos/fotos/portada-1400.webp" aria-label="A wedding in Yucatán">'
                       f'{movil}<source src="{b}recursos/video/inicio.mp4" type="video/mp4"></video></picture>')
    nombres = [re.sub(r"^(Hacienda|Quinta)\s+", "", html.unescape(c["name"])).strip() for c in haciendas]
    marquesina = "".join(f'<span>{html.escape(n)}</span><i class="pasaje-punto"></i>' for n in nombres * 2)
    portada = llenar(plantilla("portada.html"), **comun, haciendas=filas, total_blogs=len(posts), inicio_medio=foto_inicio, marquesina=marquesina,
                     destacado=tarjeta(recientes[0], 1024), recientes="".join(tarjeta(p, 480) for p in recientes[1:]))
    escribir("index.html", portada, "Wedding Planners in Yucatán, Mexico · YUC’ATÅLOVE",
             "Destination wedding planners based in Mérida. We plan weddings in haciendas, cenotes and colonial houses across Yucatán.",
             PUBLICO + "/", "en", "pagina-portada", f"{PUBLICO}{base}recursos/fotos/portada-1400.webp", sobre_foto=True)
    escribir("404.html", llenar(plantilla("404.html"), **comun), "Page not found · YUC’ATÅLOVE", "This page does not exist.", PUBLICO + "/", "en", "pagina-404")

    # --- archivos ---
    for carpeta in ("css", "js", "recursos"):
        shutil.copytree(SRC / carpeta, sal / carpeta)
    (sal / ".nojekyll").write_text("")
    (sal / "robots.txt").write_text("User-agent: *\nDisallow: /\n" if arg.prueba else f"User-agent: *\nDisallow:\n\nSitemap: {PUBLICO}/sitemap.xml\n")
    urls = [PUBLICO + "/", PUBLICO + "/journal/"] + [f"{PUBLICO}/{p['slug']}/" for p in posts] + [f"{PUBLICO}/c/{c['slug']}/" for c in cats.values() if c["count"] and por_cat.get(c["id"])]
    (sal / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                     + "".join(f"<url><loc>{html.escape(u)}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    informe = {"blogs": len(posts), "categorias": sum(1 for c in cats.values() if c["count"] and por_cat.get(c["id"])),
               "enlaces_rotos_quitados": len(quitados), "blogs_con_enlaces_quitados": len({o for o, _ in quitados}),
               "en_espanol": sum(1 for p in posts if p["lang"] == "es"), "sin_foto_destacada": sum(1 for p in posts if not foto(p, 640))}
    (sal / "informe.json").write_text(json.dumps({**informe, "detalle_enlaces_quitados": sorted(set(quitados))}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Sitio generado en", sal, informe)


if __name__ == "__main__":
    main()
