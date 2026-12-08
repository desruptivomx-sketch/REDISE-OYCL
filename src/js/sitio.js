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
