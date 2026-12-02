// Calculadora de alcance de la integración Factur-X / XRechnung. Misma lógica que integracion/alcance.py (test con node).
// No envía nada a ningún servidor: el botón abre un correo con las respuestas.
"use strict";
const N14 = {
  FORMATOS: ["xrechnung", "facturx", "ambos"],
  ORIGENES: ["stripe", "propio", "woocommerce", "erp"],
  configurar(c, formatos, origen, volumen, notasCredito, envio, entrantes) {
    let v = Math.trunc(parseFloat(volumen));
    v = Number.isFinite(v) ? Math.max(0, v) : 0;
    formatos = N14.FORMATOS.includes(formatos) ? formatos : "xrechnung";
    origen = N14.ORIGENES.includes(origen) ? origen : "stripe";
    let nivel = "esencial";
    if (envio || v > 5000 || origen === "erp") nivel = "completo";
    else if (formatos === "ambos" || origen === "woocommerce" || notasCredito || v > 500) nivel = "estandar";
    const n = c.NIVELES[nivel];
    return {
      nivel, precio: n.precio + (entrantes ? c.ENTRANTES : 0), dias: n.dias + (entrantes ? c.DIAS_ENTRANTES : 0),
      mantenimiento: entrantes ? c.MANTENIMIENTO.entrantes : envio ? c.MANTENIMIENTO.envio : c.MANTENIMIENTO.base,
    };
  },
};
if (typeof module !== "undefined") module.exports = N14;

if (typeof document !== "undefined") {
  const f = document.getElementById("alcance");
  if (f) {
    const c = JSON.parse(document.getElementById("datos-alcance").textContent);
    const lang = document.documentElement.lang === "es" ? "es" : "en";
    const fmt = (x) => "US$" + x.toLocaleString(lang === "es" ? "es-ES" : "en-US", { useGrouping: "always" });
    const leer = () => {
      const d = new FormData(f);
      return N14.configurar(c, d.get("formatos"), d.get("origen"), d.get("volumen"), d.get("notas") === "si", d.get("envio") === "si", d.get("entrantes") === "si");
    };
    const pintar = () => {
      const r = leer();
      document.getElementById("a-nivel").textContent = c.NIVELES[r.nivel].nombre[lang];
      document.getElementById("a-precio").textContent = fmt(r.precio);
      document.getElementById("a-dias").textContent = c.textos.dias.replace("{d}", r.dias);
      document.getElementById("a-mant").textContent = c.textos.mant.replace("{m}", fmt(r.mantenimiento));
    };
    f.addEventListener("input", pintar);
    f.addEventListener("change", pintar);
    pintar();
    f.addEventListener("submit", (ev) => {
      ev.preventDefault();
      const r = leer();
      const lineas = [...f.querySelectorAll("[data-etiqueta]")].map((el) => `${el.dataset.etiqueta}: ${el.tagName === "SELECT" ? el.selectedOptions[0].textContent : (el.value || "—")}`);
      lineas.push(`${c.NIVELES[r.nivel].nombre[lang]} · ${fmt(r.precio)} · ${c.textos.dias.replace("{d}", r.dias)}`);
      const asunto = encodeURIComponent(lang === "es" ? "Diagnóstico de factura electrónica" : "E-invoicing integration scope");
      window.location.href = `mailto:jeremy@jeiperdservices.com?subject=${asunto}&body=${encodeURIComponent(lineas.join("\n"))}`;
    });
  }
}
