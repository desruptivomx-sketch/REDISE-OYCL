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
    var fijar = function () { cabecera.classList.toggle("fija", window.scrollY > window.innerHeight * 0.55); };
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

  /* Hilo con anillos: al entrar en pantalla se dibuja solo, de principio a fin, y los anillos caen uno tras otro.
     No depende de cuánto se desplace la persona. Sin movimiento reducido. */
  var hilo = document.querySelector("[data-hilo]");
  if (hilo && "IntersectionObserver" in window && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    var lienzo = hilo.querySelector(".hilo-lienzo");
    if (lienzo.getBoundingClientRect().top > window.innerHeight * 0.8) {
      hilo.style.setProperty("--avance", "0");
      var dibujar = function () {
        var inicio = null, dura = 2800;
        var paso = function (t) {
          if (inicio === null) inicio = t;
          var x = Math.min(1, (t - inicio) / dura);
          var suave = x < 0.5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2;
          hilo.style.setProperty("--avance", suave.toFixed(3));
          if (x < 1) requestAnimationFrame(paso);
        };
        requestAnimationFrame(paso);
      };
      var ojo = new IntersectionObserver(function (e) {
        if (e[0].isIntersecting) { ojo.disconnect(); dibujar(); }
      }, { rootMargin: "0px 0px -30% 0px" });
      ojo.observe(lienzo);
    }
  }

  var piezas = document.querySelectorAll("[data-aparece]");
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
