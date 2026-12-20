/* LeOS v3 "Portal" — borrador.
   1) Cabecera rotativa: cada visita elige una de las bandas de img/portal/.
   2) Fecha larga en el teletipo. Sin JS, la página se ve igual con la cabecera de FFX. */
(function () {
  var NOMBRES = { ffx: "Final Fantasy X", nms: "No Man's Sky", hk: "Hollow Knight", outer: "Outer Wilds" };
  var cab = document.getElementById("cab");
  if (cab) {
    var lista = (cab.getAttribute("data-cabeceras") || "").split(/\s+/).filter(Boolean);
    if (lista.length) {
      var elegida = lista[Math.floor(Math.random() * lista.length)];
      cab.style.backgroundImage = "url('../img/portal/cabecera-" + elegida + ".png')";
      var credito = document.getElementById("cab-credito");
      if (credito && NOMBRES[elegida]) credito.textContent = "Foto: " + NOMBRES[elegida];
    }
  }
  var fecha = document.querySelector(".js-fecha");
  if (fecha) {
    try {
      fecha.textContent = new Date().toLocaleDateString("es-MX", { weekday: "long", day: "numeric", month: "long", year: "numeric" });
    } catch (e) { /* se queda la fecha escrita */ }
  }
})();
