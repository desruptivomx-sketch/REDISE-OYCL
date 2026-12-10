/* YUC'ATÅLOVE · comportamiento mínimo: menú en móvil, cabecera sobre la foto y aparición de cabezas de sección. */
(function () {
  "use strict";
  document.documentElement.classList.add("js");

  var cabecera = document.querySelector("[data-cabecera]");
  var boton = document.querySelector("[data-menu-boton]");
  var menu = document.querySelector("[data-menu]");

  if (boton && menu) {
    var cerrar = function () {
      menu.classList.remove("abierto");
      cabecera.classList.remove("menu-abierto");
      boton.setAttribute("aria-expanded", "false");
      boton.textContent = "Menu";
    };
    boton.addEventListener("click", function () {
      var abre = !menu.classList.contains("abierto");
      if (!abre) return cerrar();
      menu.classList.add("abierto");
      cabecera.classList.add("menu-abierto");
      boton.setAttribute("aria-expanded", "true");
      boton.textContent = "Close";
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && menu.classList.contains("abierto")) { cerrar(); boton.focus(); }
    });
    window.addEventListener("resize", function () { if (window.innerWidth > 760) cerrar(); });
  }

  /* En la portada la cabecera es transparente hasta que se deja atrás la foto. */
  if (cabecera && cabecera.classList.contains("sobre-foto")) {
    var fijar = function () { cabecera.classList.toggle("fija", window.scrollY > (document.documentElement.classList.contains("relato") ? 40 : window.innerHeight * 0.55)); };
    fijar();
    window.addEventListener("scroll", fijar, { passive: true });
  }

  /* Índice de haciendas: al señalar un nombre se ve una boda de esa hacienda. Solo con puntero fino. */
  var indice = document.querySelector("[data-indice]");
  var marco = document.querySelector("[data-indice-foto]");
  if (indice && marco && window.matchMedia("(hover: hover) and (min-width: 901px)").matches) {
    var imagen = marco.querySelector("img");
    var pie = marco.querySelector("figcaption");
    var actual = null;
    var mostrar = function (a) {
      if (a === actual || !a.dataset.foto) return;
      actual = a;
      indice.querySelectorAll("a").forEach(function (x) { x.classList.toggle("activa", x === a); });
      var nueva = new Image();
      nueva.onload = function () {
        if (actual !== a) return;
        imagen.classList.add("cambia");
        setTimeout(function () {
          imagen.removeAttribute("srcset");
          imagen.src = a.dataset.foto;
          imagen.alt = "A wedding at " + a.querySelector(".nombre").textContent;
          pie.textContent = a.querySelector(".nombre").textContent;
          imagen.classList.remove("cambia");
        }, 180);
      };
      nueva.src = a.dataset.foto;
    };
    indice.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("mouseenter", function () { mostrar(a); });
      a.addEventListener("focus", function () { mostrar(a); });
    });
  }

  /* Hilo: al entrar en pantalla se dibuja solo, de principio a fin, y los nudos aparecen uno tras otro.
     No depende de cuánto se desplace la persona. Sin movimiento reducido. */
  var hilo = document.querySelector("[data-hilo]");
  if (hilo && "IntersectionObserver" in window && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    var lienzo = hilo.querySelector(".hilo-lienzo");
    if (lienzo.getBoundingClientRect().top > window.innerHeight * 0.8) {
      hilo.style.setProperty("--avance", "0");
      var dibujar = function () {
        var inicio = null, dura = 1800;
        var paso = function (t) {
          if (inicio === null) inicio = t;
          var x = Math.min(1, (t - inicio) / dura);
          var suave = x < 0.5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2;
          hilo.style.setProperty("--avance", suave.toFixed(3));
          if (x < 1) requestAnimationFrame(paso);
        };
        requestAnimationFrame(paso);
      };
      var ojoHilo = new IntersectionObserver(function (e) {
        if (e[0].isIntersecting) { ojoHilo.disconnect(); dibujar(); }
      }, { rootMargin: "0px 0px -30% 0px" });
      ojoHilo.observe(lienzo);
    }
  }

  // Relato de la portada: cada capítulo recibe --p (0 a 1) según el avance del scroll.
  var recorridos = [].slice.call(document.querySelectorAll("[data-recorrido]"));
  if (recorridos.length && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
    document.documentElement.classList.add("relato");
    document.querySelectorAll("[data-palabras]").forEach(function (el) {
      var texto = el.textContent.trim(), palabras = texto.split(/\s+/);
      el.setAttribute("aria-label", texto);
      el.innerHTML = palabras.map(function (w, i) {
        return '<span aria-hidden="true" style="--i:' + i + '">' + w + "</span>";
      }).join(" ");
      el.style.setProperty("--n", palabras.length);
    });
    var parejas = document.querySelector("[data-parejas]");
    var tira = parejas && parejas.querySelector(".tira");
    var ancho = matchMedia("(min-width: 901px)");
    var medir = function () {
      if (!tira) return;
      var viaje = ancho.matches ? Math.max(0, tira.scrollWidth - innerWidth + 40) : 0;
      parejas.style.setProperty("--viaje", viaje + "px");
    };
    // El valor mostrado persigue al real con inercia: el movimiento se siente más lento y pesado.
    var corriendo = false;
    var pintar = function () {
      var vh = innerHeight, seguir = false;
      recorridos.forEach(function (el) {
        var r = el.getBoundingClientRect();
        if ((r.bottom < -vh || r.top > vh * 2) && el._p != null && (el._p === 0 || el._p === 1)) return;
        var modo = el.getAttribute("data-recorrido");
        var meta = modo === "fijo" ? -r.top / Math.max(1, r.height - vh) : modo === "cruza" ? (vh - r.top) / (vh + r.height) : (vh - r.top) / vh;
        meta = Math.min(1, Math.max(0, meta));
        var ahora = el._p == null ? meta : el._p + (meta - el._p) * 0.26;
        if (Math.abs(meta - ahora) < 0.001) ahora = meta; else seguir = true;
        if (ahora !== el._p) { el._p = ahora; el.style.setProperty("--p", ahora.toFixed(4)); }
      });
      corriendo = seguir;
      if (seguir) requestAnimationFrame(pintar);
    };
    var pedir = function () { if (!corriendo) { corriendo = true; requestAnimationFrame(pintar); } };
    medir(); pintar();
    addEventListener("scroll", pedir, { passive: true });
    addEventListener("resize", function () { medir(); pedir(); });
    addEventListener("load", function () { medir(); pedir(); });
  }

  var quieto = matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Titulares: cada palabra sube desde una ranura al aparecer la cabecera.
  document.querySelectorAll(".seccion-cabeza[data-aparece] h2, .cierre-texto h2").forEach(function (h) {
    var n = 0;
    h.innerHTML = h.textContent.trim().split(/\s+/).map(function (w) {
      return '<span class="palabra"><span style="--i:' + (n++) + '">' + w + "</span></span>";
    }).join(" ");
  });

  // Fotos que se descubren de arriba abajo al entrar en pantalla.
  document.querySelectorAll(".haciendas-foto, .diario .tarjeta-foto, .parejas .tira li").forEach(function (f) { f.classList.add("revela"); });

  // Botones magnéticos: se inclinan un poco hacia el cursor.
  if (!quieto && matchMedia("(pointer: fine)").matches) {
    document.querySelectorAll(".boton").forEach(function (b) {
      b.addEventListener("pointermove", function (e) {
        var r = b.getBoundingClientRect();
        b.style.transform = "translate(" + ((e.clientX - r.left - r.width / 2) * 0.2).toFixed(1) + "px," + ((e.clientY - r.top - r.height / 2) * 0.35).toFixed(1) + "px)";
      });
      b.addEventListener("pointerleave", function () { b.style.transform = ""; });
    });
  }

  var piezas = document.querySelectorAll("[data-aparece], .revela");
  if (!("IntersectionObserver" in window)) {
    piezas.forEach(function (p) { p.classList.add("visto"); });
    return;
  }
  var ojo = new IntersectionObserver(function (entradas) {
    entradas.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.add("visto"); ojo.unobserve(e.target); }
    });
  }, { rootMargin: "0px 0px -12% 0px" });
  piezas.forEach(function (p) { ojo.observe(p); });
})();
