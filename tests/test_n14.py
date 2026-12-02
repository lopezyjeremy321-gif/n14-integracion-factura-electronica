"""Pruebas de N14: contraste, calculadora JS = Python (node), reglas y rango de precios de la lista auditada, línea de tiempo,
borradores marcados como tales, palabras prohibidas y correos privados."""
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

from integracion.alcance import DIAS_ENTRANTES, ENTRANTES, MANTENIMIENTO, NIVELES, configurar

ROOT = Path(__file__).resolve().parent.parent


def _lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


PARES = {"texto": ("#141a2b", "#f8f7f3"), "apagado": ("#4a5166", "#ffffff"), "apagado en papel": ("#4a5166", "#f8f7f3"), "enlace": ("#2a4fb0", "#f8f7f3"),
         "enlace en tarjeta": ("#2a4fb0", "#ffffff"), "botón principal": ("#ffffff", "#2a4fb0"), "peligro": ("#a8321e", "#ffffff"), "estado": ("#141a2b", "#e2e8f7"),
         "estado pendiente": ("#141a2b", "#f7e2dd"), "tabla cabecera": ("#141a2b", "#eceae3"), "héroe": ("#f2f4fa", "#1d2a4d"), "héroe apagado": ("#c3cbe0", "#1d2a4d"),
         "hito": ("#f2f4fa", "#24345c"), "hito apagado": ("#c3cbe0", "#24345c"), "hoy": ("#1d2a4d", "#f2b33d"), "botón ámbar": ("#1d2a4d", "#f2b33d"),
         "oscuro texto": ("#eef0f7", "#0e1220"), "oscuro tarjeta": ("#eef0f7", "#161b2c"), "oscuro apagado": ("#bcc3d6", "#161b2c"), "oscuro enlace": ("#9db4ff", "#0e1220"),
         "oscuro enlace tarjeta": ("#9db4ff", "#161b2c"), "oscuro botón": ("#161b2c", "#9db4ff"), "oscuro peligro": ("#ff9f8c", "#161b2c"), "oscuro estado": ("#eef0f7", "#25305a"),
         "oscuro estado pendiente": ("#eef0f7", "#3a201c"), "oscuro tabla cabecera": ("#eef0f7", "#1f263b"), "oscuro héroe": ("#f2f4fa", "#121a33"), "oscuro héroe apagado": ("#c3cbe0", "#121a33"),
         "oscuro hito": ("#f2f4fa", "#1c2647"), "oscuro hito apagado": ("#c3cbe0", "#1c2647")}
PROHIBIDAS = re.compile(r"\b(certificad[oa]s?|garantizad[oa]s?|certified|guaranteed)\b", re.I)
PRIVADOS = ("luisfeliz073", "lopezyjeremy321@gmail")


class Contraste(unittest.TestCase):
    def test_tokens(self):
        malos = {k: round(ratio(a, b), 2) for k, (a, b) in PARES.items() if ratio(a, b) < 4.5}
        self.assertFalse(malos, malos)

    def test_pares_en_el_css(self):
        css = (ROOT / "web" / "site.css").read_text(encoding="utf-8").lower()
        for k, (a, b) in PARES.items():
            self.assertIn(a, css, k)
            self.assertIn(b, css, k)


class Calculadora(unittest.TestCase):
    CASOS = [("xrechnung", "stripe", 100, False, False, False), ("facturx", "propio", 500, False, False, False), ("ambos", "stripe", 10, False, False, False),
             ("xrechnung", "woocommerce", 50, False, False, False), ("xrechnung", "stripe", 501, False, False, False), ("facturx", "stripe", 20, True, False, False),
             ("xrechnung", "erp", 10, False, False, False), ("xrechnung", "stripe", 10, False, True, False), ("ambos", "erp", 9000, True, True, True),
             ("xrechnung", "stripe", 100, False, False, True), ("raro", "otro", "abc", False, False, False), ("xrechnung", "stripe", "-5", False, False, False),
             ("xrechnung", "stripe", "5001.9", False, False, False), ("xrechnung", "stripe", "1e4", False, False, False), ("xrechnung", "stripe", None, False, False, False)]

    def test_js_igual_que_python(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node no instalado")
        c = {"NIVELES": NIVELES, "ENTRANTES": ENTRANTES, "DIAS_ENTRANTES": DIAS_ENTRANTES, "MANTENIMIENTO": MANTENIMIENTO}
        js = (f"const N=require({json.dumps(str(ROOT / 'web' / 'alcance.js'))});const c={json.dumps(c)};"
              f"console.log(JSON.stringify({json.dumps(self.CASOS)}.map(a=>N.configurar(c,...a))))")
        out = json.loads(subprocess.run([node, "-e", js], capture_output=True, text=True, check=True).stdout)
        self.assertEqual(out, [configurar(*x) for x in self.CASOS])

    def test_reglas(self):
        self.assertEqual(configurar(), {"nivel": "esencial", "precio": 1500, "dias": 7, "mantenimiento": 150})
        self.assertEqual(configurar(formatos="ambos")["nivel"], "estandar")
        self.assertEqual(configurar(envio=True), {"nivel": "completo", "precio": 4000, "dias": 18, "mantenimiento": 250})
        self.assertEqual(configurar(entrantes=True)["precio"], 2500)

    def test_rango_de_la_lista_auditada(self):
        """La lista auditada fija US$1.500–4.000 por integración (sin añadidos)."""
        precios = [n["precio"] for n in NIVELES.values()]
        self.assertEqual((min(precios), max(precios)), (1500, 4000))


class Pagina(unittest.TestCase):
    def test_linea_de_tiempo_ordenada_y_con_fuente_oficial(self):
        import scripts.build_site as b
        fechas = [h[0] for h in b.HITOS]
        self.assertEqual(fechas, sorted(fechas))
        for h in b.HITOS:
            self.assertTrue(h[4].startswith("https://"), h)
            self.assertIn(h[3], ("conf", "anun"))

    def test_borradores_marcados(self):
        for f in ("CONTRATO.md", "ALIANZAS.md", "TEXTOS-PLATAFORMAS.md", "PROSPECCION.md", "CREEM-PRODUCTOS.md"):
            self.assertIn("BORRADOR", (ROOT / "negocio" / f).read_text(encoding="utf-8"), f)

    def test_opt_out_en_cada_mensaje(self):
        t = (ROOT / "negocio" / "PROSPECCION.md").read_text(encoding="utf-8")
        self.assertGreaterEqual(t.count("won't write again") + t.count("no volveré a escribirle"), 2)


class Textos(unittest.TestCase):
    def archivos(self):
        for base in ("negocio", "web", "scripts", "integracion"):
            for p in (ROOT / base).rglob("*"):
                if p.suffix in (".md", ".csv", ".py", ".js", ".html", ".css", ".json"):
                    yield p
        yield from (ROOT / x for x in ("README.md", "README.en.md", "AGENTS.md", "DECISIONES.md", "PENDIENTES.md") if (ROOT / x).exists())

    def test_sin_palabras_prohibidas(self):
        # Las URLs oficiales se excluyen (p. ej. peppol.org/.../peppol-certified-service-providers/): la regla es sobre lo que afirmamos.
        malos = [(p.name, m.group(0)) for p in self.archivos() for m in PROHIBIDAS.finditer(re.sub(r"https?://\S+", "", p.read_text(encoding="utf-8")))]
        self.assertFalse(malos, malos)

    def test_sin_correos_privados(self):
        for p in self.archivos():
            t = p.read_text(encoding="utf-8").lower()
            for x in PRIVADOS:
                self.assertNotIn(x, t, p.name)


if __name__ == "__main__":
    unittest.main()
