"""Verificación de N14: axe (WCAG 2.2 AA + buenas prácticas) en ES y EN, claro y oscuro; móvil 390 px sin scroll horizontal;
la calculadora usada de verdad (se cambian respuestas y se compara con Python); la línea de tiempo con el marcador «hoy»;
documentos servidos. Salida: verificacion/sitio.json y verificacion/resultados.json. Uso: python scripts/verify_site.py"""
import functools
import json
import re
import subprocess
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from integracion.alcance import configurar  # noqa: E402
from scripts.build_site import HITOS  # noqa: E402

TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]
PAGINAS = ("/es/factura-electronica/", "/e-invoicing/", "/", "/es/")
PUERTO = 5124


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def guess_type(self, path):
        return "text/javascript" if str(path).endswith(".js") else super().guess_type(path)


def main():
    s = ThreadingHTTPServer(("127.0.0.1", PUERTO), functools.partial(Q, directory=str(ROOT / "site")))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{PUERTO}"
    out = {"axe": {}}
    axe = Axe()
    shots = ROOT / "docs" / "capturas"
    shots.mkdir(parents=True, exist_ok=True)
    errores = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for scheme in ("light", "dark"):
            ctx = b.new_context(color_scheme=scheme, viewport={"width": 1280, "height": 900})
            pg = ctx.new_page()
            for path in PAGINAS[:2]:
                pg.goto(base + path)
                pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
                v = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                out["axe"][f"{path} {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
            pg.goto(base + PAGINAS[0])
            pg.screenshot(path=str(shots / f"pagina-{'oscuro' if scheme == 'dark' else 'claro'}.png"), full_page=(scheme == "light"))
            if scheme == "light":
                pg.screenshot(path=str(ROOT / "web" / "og.png"), clip={"x": 0, "y": 0, "width": 1200, "height": 630})
            ctx.close()
        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errores.append(str(e)))
        pg.on("console", lambda m: errores.append(m.text) if m.type == "error" else None)
        pg.goto(base + PAGINAS[0])
        leer = lambda: {k: pg.inner_text(f"#a-{k}") for k in ("nivel", "precio", "dias", "mant")}
        inicial = leer()
        casos = []
        for entrada, kw in ((("ambos", "stripe", "300", "no", "no", "no"), dict(formatos="ambos", origen="stripe", volumen=300)),
                            (("xrechnung", "erp", "8000", "si", "si", "si"), dict(formatos="xrechnung", origen="erp", volumen=8000, notas_credito=True, envio=True, entrantes=True))):
            pg.select_option("#f-formatos", entrada[0])
            pg.select_option("#f-origen", entrada[1])
            pg.fill("#f-volumen", entrada[2])
            pg.select_option("#f-notas", entrada[3])
            pg.select_option("#f-envio", entrada[4])
            pg.select_option("#f-entrantes", entrada[5])
            pagina, py = leer(), configurar(**kw)
            casos.append({"entrada": entrada, "pagina": pagina, "python": py,
                          "igual": int(re.sub(r"\D", "", pagina["precio"])) == py["precio"] and str(py["dias"]) in pagina["dias"] and str(py["mantenimiento"]) in pagina["mant"]})
        pg.locator("#cfg").scroll_into_view_if_needed()
        pg.screenshot(path=str(shots / "calculadora.png"))
        linea = {"hitos": pg.locator(".linea .hito").count(), "hoy": pg.locator(".linea .hito.hoy").count(), "pasados": pg.locator(".linea .hito.pasado").count(),
                 "enlaces_oficiales": pg.locator(".linea .hito a").count()}
        archivos = {}
        for f in ("/docs/CUESTIONARIO.md", "/docs/CONTRATO.md", "/docs/COMPARATIVA.md", "/docs/ALIANZAS.md", "/docs/METRICAS.md", "/og.png", "/sitemap.xml"):
            r = pg.request.get(base + f)
            archivos[f] = r.status == 200 and len(r.body()) > 200
        ctx.close()
        m = b.new_context(viewport={"width": 390, "height": 844}, color_scheme="dark")
        pg = m.new_page()
        for path in PAGINAS:
            pg.goto(base + path)
            out[f"movil_sin_scroll_horizontal {path}"] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        pg.goto(base + PAGINAS[0])
        pg.screenshot(path=str(shots / "movil-oscuro.png"))
        b.close()
    s.shutdown()
    out.update({"calculadora": {"inicial": inicial, "casos": casos}, "linea": linea, "archivos": archivos, "errores_js": errores})
    out["axe_total"] = sum(sum(x["n"] for x in v) for v in out["axe"].values())
    (ROOT / "verificacion" / "sitio.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    pruebas = subprocess.run([sys.executable, "-X", "utf8", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"], cwd=ROOT, capture_output=True, text=True)
    n = re.search(r"Ran (\d+) tests", pruebas.stderr)
    res = {"fecha": "2026-12-02", "calculadora": out["calculadora"], "linea_de_tiempo": linea, "axe_violaciones_total": out["axe_total"], "paginas_x_modos": len(out["axe"]),
           "errores_js": len(errores), "movil_sin_scroll_horizontal": all(v for k, v in out.items() if k.startswith("movil_")), "archivos": archivos,
           "pruebas": {"ejecutadas": int(n.group(1)) if n else 0, "ok": pruebas.returncode == 0, "saltadas": pruebas.stderr.count("skipped")}}
    res["criterios"] = {
        "calculadora_empieza_en_esencial": inicial["nivel"] == "Esencial" and "1.500" in inicial["precio"],
        "calculadora_igual_que_python": all(c["igual"] for c in casos) and len(casos) == 2,
        "linea_con_hoy_y_todos_los_hitos": linea["hoy"] == 1 and linea["hitos"] == len(HITOS) + 1 and linea["enlaces_oficiales"] == len(HITOS),
        "documentos_servidos": all(archivos.values()), "axe_0": out["axe_total"] == 0, "movil_ok": res["movil_sin_scroll_horizontal"],
        "sin_errores_js": not errores, "pruebas_ok": res["pruebas"]["ok"],
    }
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res["criterios"], ensure_ascii=False, indent=1))
    print(json.dumps(out["axe"], ensure_ascii=False))


if __name__ == "__main__":
    main()
