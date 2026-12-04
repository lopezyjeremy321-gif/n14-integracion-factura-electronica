"""Genera site/: /es/factura-electronica/ (ES principal, también en /es/) y /e-invoicing/ (EN, también en /). La cabecera
«hallmark» es la línea de tiempo de plazos con su estado de verificación real y el marcador «hoy». Uso: python scripts/build_site.py"""
from __future__ import annotations

import html
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from integracion.alcance import DIAS_ENTRANTES, ENTRANTES, MANTENIMIENTO, NIVELES  # noqa: E402

SITE = ROOT / "site"
URL = "https://n14-integracion-factura-electronica.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/n14-integracion-factura-electronica"
P9 = "https://pp09-api-factur-x.vercel.app"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
HOY = "2026-12-02"
E = html.escape
PRUEBA = json.loads((ROOT / "integracion" / "prueba_p9.json").read_text(encoding="utf-8"))
DOCS = [("CUESTIONARIO.md", "Diagnostic questionnaire (30 min)", "Cuestionario del diagnóstico (30 min)"), ("CONTRATO.md", "Contract (draft)", "Contrato (borrador)"),
        ("COMPARATIVA.md", "Comparison of libraries, validators and APIs (with sources)", "Comparativa de librerías, validadores y APIs (con fuentes)"),
        ("ALIANZAS.md", "Partner messages (drafts)", "Mensajes para aliados (borradores)"), ("METRICAS.md", "Metrics and cut-off rule", "Métricas y regla de corte")]

# (fecha, país, texto, estado, fuente) — «conf» solo si se abrió la fuente oficial el 2026-12-02 (detalle en DECISIONES.md)
HITOS = [
    ("2025-01-01", {"es": "Alemania", "en": "Germany"}, {"es": "Toda empresa debe poder recibir factura electrónica B2B", "en": "Every business must be able to receive B2B e-invoices"}, "conf", "https://www.gesetze-im-internet.de/ustg_1980/__14.html"),
    ("2026-01-01", {"es": "Bélgica", "en": "Belgium"}, {"es": "Factura electrónica B2B obligatoria", "en": "B2B e-invoicing mandatory"}, "conf", "https://efacture.belgium.be/fr"),
    ("2026-09-01", {"es": "Francia", "en": "France"}, {"es": "Todas reciben; grandes y medianas emiten", "en": "All receive; large and mid-size issue"}, "conf", "https://www.impots.gouv.fr/professionnel/je-decouvre-la-facturation-electronique"),
    ("2027-01-01", {"es": "Alemania", "en": "Germany"}, {"es": "Emisión obligatoria si factura > 800.000 €", "en": "Issuing mandatory above EUR 800,000 turnover"}, "conf", "https://www.gesetze-im-internet.de/ustg_1980/__27.html"),
    ("2027-03", {"es": "XRechnung 4.0", "en": "XRechnung 4.0"}, {"es": "Versión final prevista a principios de la primavera", "en": "Final version expected early spring"}, "anun", "https://xeinkauf.de/xrechnung/"),
    ("2027-09-01", {"es": "Francia", "en": "France"}, {"es": "Pymes y micro emiten", "en": "SMEs and micro-businesses issue"}, "conf", "https://www.impots.gouv.fr/professionnel/je-decouvre-la-facturation-electronique"),
    ("2028-01-01", {"es": "Alemania", "en": "Germany"}, {"es": "Emisión obligatoria para todas", "en": "Issuing mandatory for everyone"}, "conf", "https://www.gesetze-im-internet.de/ustg_1980/__27.html"),
    ("2028-10-06", {"es": "España", "en": "Spain"}, {"es": "Verifactu (aplazado; convalidación pendiente)", "en": "Verifactu (postponed; pending validation)"}, "conf", "https://sede.agenciatributaria.gob.es/Sede/iva/sistemas-informaticos-facturacion-verifactu/nota-informativa-ampliacion-plazo-adaptacion-facturacion.html"),
    ("2030-07-01", {"es": "UE (ViDA)", "en": "EU (ViDA)"}, {"es": "Información digital B2B transfronteriza", "en": "Cross-border B2B digital reporting"}, "conf", "https://taxation-customs.ec.europa.eu/taxation/vat/vat-digital-age-vida_en"),
]
ACONFIRMAR = {"es": ["Formatos que acepta Alemania según el BMF (XRechnung; ZUGFeRD/Factur-X ≥ 2.0.1 sin MINIMUM ni BASIC-WL): la web del BMF dio error 503.",
                     "Que Francia cite Factur-X por su nombre (impots.gouv.fr habla de «UBL, CII o mixto»).", "Peppol como canal obligatorio en Bélgica.",
                     "Convalidación en el Congreso del RDL 43/2026 (Verifactu)."],
              "en": ["Formats Germany accepts per the BMF (XRechnung; ZUGFeRD/Factur-X ≥ 2.0.1 excluding MINIMUM and BASIC-WL): the BMF site returned 503.",
                     "France naming Factur-X explicitly (impots.gouv.fr says “UBL, CII or mixed”).", "Peppol as Belgium's mandatory channel.",
                     "Congress validation of Royal Decree-law 43/2026 (Verifactu)."]}

T = {
    "es": {"path": "/es/factura-electronica/", "other": "/e-invoicing/", "ol": "English", "lo": "en",
           "title": "Integración de factura electrónica Factur-X y XRechnung para software y SaaS",
           "desc": "Conecto su facturación (Stripe, WooCommerce, ERP o código propio) para emitir XRechnung y Factur-X válidos, comprobados con las reglas oficiales de CEN y KoSIT. Precio cerrado, plazos verificados en fuentes oficiales.",
           "skip": "Saltar al contenido", "tag": "Jeremy López · Jeiperd Solutions",
           "h1": "Integración de factura electrónica XRechnung y Factur-X para SaaS y software",
           "hero": "Sus clientes de Alemania y Francia van a pedirle factura electrónica. Para equipos SaaS y de software que facturan a empresas alemanas o francesas: genero XRechnung o Factur-X desde su facturación actual, los valido con las reglas oficiales antes de emitir y, si lo necesita, los conecto con el proveedor de envío que usted elija. Precio cerrado.",
           "cta": "Calcule su alcance", "cta2": "Agenda 15 minutos", "hoy": "hoy", "conf": "confirmado", "anun": "anunciado", "pend": "a confirmar",
           "linea_h": "Plazos, con su estado de verificación", "linea_n": "«Confirmado» = leído en la fuente oficial el 2 dic 2026. No es asesoría legal ni fiscal.",
           "quien_h": "Para quién es", "quien": [("SaaS en Stripe que factura a empresas alemanas", "Sus clientes por encima de 800.000 € emiten factura electrónica desde 2027 y empiezan a pedir XRechnung o ZUGFeRD a sus proveedores."),
                                                ("Software español que vende en Francia", "Desde septiembre de 2026 todas las empresas francesas reciben factura electrónica; las pymes la emiten desde septiembre de 2027."),
                                                ("Tienda WooCommerce B2B con clientes en la UE", "Factur-X: un PDF que su cliente lee como siempre y su contabilidad importa sin teclear."),
                                                ("Empresa que recibe facturas alemanas", "Lectura, validación y propuesta de asiento automáticas, con aprobación humana antes de contabilizar.")],
           "hago_h": "Qué hago y qué no", "hago": ["Conectar su fuente de facturas con una librería abierta y probada (la de mi prueba P9 u otra de la comparativa)",
                                                    "Validar cada factura con los artefactos oficiales EN 16931 y XRechnung antes de emitirla",
                                                    "Conectar la API del punto de acceso Peppol o de la plataforma autorizada que usted contrate",
                                                    "Entregar código, informe de pruebas y guía de operación en su repositorio"],
           "nohago": ["Asesoría fiscal: su asesor decide tipos de IVA, exenciones e inversión del sujeto pasivo", "Ser plataforma autorizada en Francia, punto de acceso Peppol o software Verifactu",
                      "Prometer que su empresa cumple toda la normativa: entrego documentos que pasan la validación técnica oficial vigente", "Tocar producción sin un entorno de pruebas aprobado antes"],
           "prueba_h": "La prueba técnica, con cifras medidas", "prueba_p": "Antes de venderlo lo construí y lo medí con los ejemplos oficiales y con errores sembrados a propósito:",
           "c1": "ejemplos oficiales CEN y KoSIT aceptados", "c2": "errores sembrados detectados con su regla", "c3": "conversiones CII ↔ UBL sin pérdida", "c4": "PDF Factur-X que pasan veraPDF PDF/A-3b",
           "prueba_l": "Ver la API y los resultados (P9)",
           "cfg_h": "Calcule su alcance", "cfg_p": "Seis preguntas y verá el nivel, el precio y el plazo. No se envía nada: el botón abre un correo con sus respuestas, que sirven de base para el diagnóstico de 30 minutos.",
           "f": {"formatos": "¿Qué formato le piden?", "origen": "¿Dónde nacen sus facturas?", "volumen": "Facturas al mes", "notas": "¿Emite notas de crédito?", "envio": "¿Necesita conectar un proveedor de envío (Peppol o plataforma autorizada)?", "entrantes": "¿Quiere automatizar también las facturas que recibe?"},
           "op": {"formatos": [("xrechnung", "XRechnung (Alemania)"), ("facturx", "Factur-X / ZUGFeRD"), ("ambos", "Los dos")], "origen": [("stripe", "Stripe u otra pasarela con API"), ("propio", "Nuestro propio código"), ("woocommerce", "WooCommerce"), ("erp", "Un ERP (Odoo, SAP Business One…)")]},
           "si": "Sí", "no": "No", "out": {"nivel": "Nivel", "precio": "Precio", "dias": "Plazo", "mant": "Mantenimiento (opcional)"},
           "txt": {"dias": "{d} días hábiles", "mant": "{m} al mes"}, "cfg_btn": "Enviarme este alcance",
           "precios_h": "Precios", "precios_n": f"Añadido: automatización de facturas recibidas (extraer, validar, proponer asiento, aprobación humana, enviar a contabilidad) +US${f"{ENTRANTES:,}".replace(",", ".")} y +{DIAS_ENTRANTES} días. Mantenimiento opcional: US${MANTENIMIENTO['base']}, {MANTENIMIENTO['envio']} o {MANTENIMIENTO['entrantes']} al mes, por ejemplo para actualizar a XRechnung 4.0 en 2027. Precios de apertura, a validar con los primeros clientes.",
           "proceso_h": "Cómo trabajamos", "proceso": ["Diagnóstico de 30 minutos con el cuestionario (gratis).", "Propuesta con precio cerrado y lista de lo que usted aporta.", "Integración en su entorno de pruebas, con sus facturas reales anonimizadas.",
                                                      "Informe de pruebas: cada factura validada con las reglas oficiales.", "Paso a producción cuando usted lo aprueba; 30 días de corrección de defectos."],
           "comp_h": "Herramientas que conozco (comparativa pública)", "comp_p": "Investigación del 2 dic 2026 en las páginas oficiales de cada una. Usted elige el proveedor de envío; yo lo integro.",
           "comp_th": ["Herramienta", "Tipo", "Notas"],
           "comp": [("factur-x (Akretion)", "Librería Python, BSD", "Genera y lee Factur-X; la uso en P9"), ("Mustangproject", "Librería Java, Apache-2.0", "ZUGFeRD, Factur-X, XRechnung; convierte CII→UBL"),
                    ("Validador KoSIT", "Validador Java, Apache-2.0", "El de referencia para XRechnung"), ("Storecove", "API comercial, Peppol AP + plataforma autorizada FR", "Sandbox de 30 días; precio no público"),
                    ("Invopop", "API comercial, Peppol AP + plataforma autorizada FR", "Plan Dev 0 €/mes, Pro 500 €/mes"), ("B2Brouter", "API y portal, Peppol AP + plataforma autorizada FR", "Sandbox; portal desde 0 €"),
                    ("ecosio", "Peppol AP + plataforma autorizada FR", "Conectores ERP; precio no público")],
           "comp_l": "Comparativa completa con fuentes", "docs_h": "Documentos", "faq_h": "Preguntas",
           "faq": [("¿Y Verifactu?", "Está aplazado al 6 de octubre de 2028 (nota de la AEAT, RDL 43/2026, pendiente de convalidación). Es otro sistema. Si para entonces lo necesita, lo hablamos; hoy la prisa está en Alemania y Francia."),
                   ("¿Por qué no contratar directamente una plataforma de facturación?", "Puede, y para muchas pymes es lo mejor. Esto es para quien ya tiene su propio software o pasarela (Stripe, ERP) y necesita que de ahí salgan facturas válidas, o para conectar la API de esa plataforma."),
                   ("¿Qué pasa con mis datos?", "Trabajo en su entorno de pruebas con datos anonimizados. Lo que guarde se borra al terminar y lo confirmo por escrito; con datos personales de la UE firmamos un acuerdo de encargo del tratamiento."),
                   ("¿En qué idioma trabajamos?", "Español o inglés. Lo que ve su cliente final (el PDF) puede ir en alemán o francés.")],
           "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)"},
    "en": {"path": "/e-invoicing/", "other": "/es/factura-electronica/", "ol": "Español", "lo": "es",
           "title": "Factur-X and XRechnung e-invoicing integration for software and SaaS",
           "desc": "I connect your billing (Stripe, WooCommerce, ERP or your own code) so it issues valid XRechnung and Factur-X invoices, checked with the official CEN and KoSIT rules. Fixed price, deadlines checked against official sources.",
           "skip": "Skip to content", "tag": "Jeremy López · Jeiperd Solutions",
           "h1": "XRechnung and Factur-X e-invoicing integration for SaaS and software",
           "hero": "Your customers in Germany and France will ask you for e-invoices. For SaaS and software teams that invoice German or French businesses: I generate XRechnung or Factur-X from your current billing, validate them with the official rules before they go out and, if you need it, connect them to the transmission provider you choose. Fixed price.",
           "cta": "Scope your project", "cta2": "Book 15 minutes", "hoy": "today", "conf": "confirmed", "anun": "announced", "pend": "to confirm",
           "linea_h": "Deadlines, with how sure we are", "linea_n": "“Confirmed” = read on the official source on 2 Dec 2026. Not legal or tax advice.",
           "quien_h": "Who it is for", "quien": [("A SaaS on Stripe invoicing German businesses", "Customers above EUR 800,000 turnover must issue e-invoices from 2027 and are starting to ask their suppliers for XRechnung or ZUGFeRD."),
                                                ("Software selling in France", "Since September 2026 every French business receives e-invoices; SMEs issue them from September 2027."),
                                                ("A B2B WooCommerce shop with EU customers", "Factur-X: a PDF your customer reads as usual and their accounting imports without typing."),
                                                ("A company receiving German invoices", "Automatic reading, validation and a proposed booking entry, with human approval before posting.")],
           "hago_h": "What I do and don't", "hago": ["Connect your invoice source to a proven open-source library (the one in my P9 test or another from the comparison)",
                                                    "Validate every invoice against the official EN 16931 and XRechnung artefacts before it is issued",
                                                    "Connect the API of the Peppol access point or French approved platform you choose",
                                                    "Deliver code, a test report and an operations guide in your repository"],
           "nohago": ["Tax advice: your adviser decides VAT rates, exemptions and reverse charge", "Act as a French approved platform, a Peppol access point or Verifactu software",
                      "Promise your company meets every regulation: I deliver documents that pass the official technical validation in force", "Touch production without an approved test environment first"],
           "prueba_h": "The technical proof, with measured numbers", "prueba_p": "Before selling it I built it and measured it against the official examples and deliberately seeded errors:",
           "c1": "official CEN and KoSIT examples accepted", "c2": "seeded errors caught with the right rule", "c3": "lossless CII ↔ UBL conversions", "c4": "Factur-X PDFs passing veraPDF PDF/A-3b",
           "prueba_l": "See the API and the results (P9)",
           "cfg_h": "Scope your project", "cfg_p": "Six questions and you'll see the tier, price and timeline. Nothing is sent: the button opens an email with your answers, the starting point for the 30-minute diagnostic.",
           "f": {"formatos": "Which format are you asked for?", "origen": "Where are your invoices created?", "volumen": "Invoices per month", "notas": "Do you issue credit notes?", "envio": "Do you need a transmission provider connected (Peppol or approved platform)?", "entrantes": "Do you also want to automate incoming invoices?"},
           "op": {"formatos": [("xrechnung", "XRechnung (Germany)"), ("facturx", "Factur-X / ZUGFeRD"), ("ambos", "Both")], "origen": [("stripe", "Stripe or another gateway with an API"), ("propio", "Our own code"), ("woocommerce", "WooCommerce"), ("erp", "An ERP (Odoo, SAP Business One…)")]},
           "si": "Yes", "no": "No", "out": {"nivel": "Tier", "precio": "Price", "dias": "Timeline", "mant": "Maintenance (optional)"},
           "txt": {"dias": "{d} business days", "mant": "{m} a month"}, "cfg_btn": "Email me this scope",
           "precios_h": "Prices", "precios_n": f"Add-on: incoming-invoice automation (extract, validate, propose a booking entry, human approval, send to accounting) +US${ENTRANTES:,} and +{DIAS_ENTRANTES} days. Optional maintenance: US${MANTENIMIENTO['base']}, {MANTENIMIENTO['envio']} or {MANTENIMIENTO['entrantes']} a month, e.g. to move to XRechnung 4.0 in 2027. Opening prices, to be validated with the first clients.",
           "proceso_h": "How we work", "proceso": ["30-minute diagnostic with the questionnaire (free).", "Proposal with a fixed price and a list of what you provide.", "Integration in your test environment, with your real invoices anonymised.",
                                                    "Test report: every invoice validated with the official rules.", "Go-live when you approve it; 30 days of defect fixes."],
           "comp_h": "Tools I know (public comparison)", "comp_p": "Researched on 2 Dec 2026 on each tool's official pages. You pick the transmission provider; I integrate it.",
           "comp_th": ["Tool", "Type", "Notes"],
           "comp": [("factur-x (Akretion)", "Python library, BSD", "Builds and reads Factur-X; used in P9"), ("Mustangproject", "Java library, Apache-2.0", "ZUGFeRD, Factur-X, XRechnung; converts CII→UBL"),
                    ("KoSIT validator", "Java validator, Apache-2.0", "The reference validator for XRechnung"), ("Storecove", "Commercial API, Peppol AP + French approved platform", "30-day sandbox; pricing not public"),
                    ("Invopop", "Commercial API, Peppol AP + French approved platform", "Dev plan EUR 0/month, Pro EUR 500/month"), ("B2Brouter", "API and portal, Peppol AP + French approved platform", "Sandbox; portal from EUR 0"),
                    ("ecosio", "Peppol AP + French approved platform", "ERP connectors; pricing not public")],
           "comp_l": "Full comparison with sources", "docs_h": "Documents", "faq_h": "Questions",
           "faq": [("What about Spain's Verifactu?", "Postponed to 6 October 2028 (AEAT notice, Royal Decree-law 43/2026, pending validation). It is a different system. The urgency today is Germany and France."),
                   ("Why not just buy an e-invoicing platform?", "You can, and for many small businesses that's best. This is for teams that already have their own software or gateway (Stripe, ERP) and need valid invoices to come out of it, or need that platform's API connected."),
                   ("What happens with our data?", "I work in your test environment with anonymised data. Anything I keep is deleted at the end and confirmed in writing; with EU personal data we sign a data processing agreement."),
                   ("Which language?", "English or Spanish. What your end customer sees (the PDF) can be in German or French.")],
           "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)"},
}


def head(lang, t):
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(t["title"])}</title><meta name="description" content="{E(t["desc"])}"><link rel="canonical" href="{URL}{t["path"]}">
<link rel="alternate" hreflang="es" href="{URL}/es/factura-electronica/"><link rel="alternate" hreflang="en" href="{URL}/e-invoicing/">
<meta property="og:title" content="{E(t["title"])}"><meta property="og:description" content="{E(t["desc"])}"><meta property="og:image" content="{URL}/og.png">
<meta name="theme-color" content="#1d2a4d"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">"""


def linea(lang, t) -> str:
    items, puesto = [], False
    for fecha, pais, texto, estado, fuente in HITOS:
        if not puesto and fecha > HOY:
            items.append(f'<li class="hito hoy"><span class="f">{HOY}</span><span class="p">{t["hoy"]}</span><span class="t">{"usted está aquí" if lang == "es" else "you are here"}</span></li>')
            puesto = True
        clase = "hito pasado" if fecha <= HOY else "hito"
        items.append(f'<li class="{clase}"><span class="f">{fecha}</span><span class="p">{E(pais[lang])}</span><span class="t">{E(texto[lang])}</span>'
                     f'<span class="e"><a href="{E(fuente)}">{t[estado]}</a></span></li>')
    return f'<h2 class="mono" id="h-linea">{t["linea_h"]}</h2><ol class="linea" aria-labelledby="h-linea">{"".join(items)}</ol><p>{E(t["linea_n"])}</p>'


def page(lang: str) -> str:
    t, es = T[lang], lang == "es"
    fmt = (lambda n: f"{n:,}".replace(",", ".")) if es else (lambda n: f"{n:,}")
    niveles = "".join(f'<div class="plan"><h3>{E(n["nombre"][lang])}</h3><p class="precio"><b>US${fmt(n["precio"])}</b> · {n["dias"]} {"días" if es else "days"}</p><ul>{"".join(f"<li>{E(x)}</li>" for x in n["incluye"][lang])}</ul></div>' for n in NIVELES.values())
    sino = lambda name: f'<select id="f-{name}" name="{name}" data-etiqueta="{E(t["f"][name])}"><option value="no">{t["no"]}</option><option value="si">{t["si"]}</option></select>'
    opts = lambda name: f'<select id="f-{name}" name="{name}" data-etiqueta="{E(t["f"][name])}">' + "".join(f'<option value="{v}">{E(x)}</option>' for v, x in t["op"][name]) + "</select>"
    form = (f'<label for="f-formatos">{t["f"]["formatos"]}</label>{opts("formatos")}<label for="f-origen">{t["f"]["origen"]}</label>{opts("origen")}'
            f'<label for="f-volumen">{t["f"]["volumen"]}</label><input id="f-volumen" name="volumen" type="number" min="0" max="1000000" value="100" inputmode="numeric" data-etiqueta="{E(t["f"]["volumen"])}">'
            f'<label for="f-notas">{t["f"]["notas"]}</label>{sino("notas")}<label for="f-envio">{t["f"]["envio"]}</label>{sino("envio")}<label for="f-entrantes">{t["f"]["entrantes"]}</label>{sino("entrantes")}')
    salida = "".join(f'<div><dt>{t["out"][k]}</dt><dd id="a-{k}">—</dd></div>' for k in ("nivel", "precio", "dias", "mant"))
    datos = {"NIVELES": {k: {x: v[x] for x in ("precio", "dias", "nombre")} for k, v in NIVELES.items()}, "ENTRANTES": ENTRANTES, "DIAS_ENTRANTES": DIAS_ENTRANTES, "MANTENIMIENTO": MANTENIMIENTO, "textos": t["txt"]}
    p = PRUEBA
    cifras = "".join(f'<div class="cifra"><b>{a}/{b}</b><span>{E(t[k])}</span></div>' for k, (a, b) in
                     (("c1", p["corpus_oficial"]), ("c2", p["errores_sembrados"][:2]), ("c3", p["conversiones"]), ("c4", p["factur_x"])))
    quien = "".join(f'<div class="tarjeta"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in t["quien"])
    comp = "".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>" for a, b, c in t["comp"])
    docs = "".join(f'<li><a href="/docs/{f}">{E(es_n if es else en_n)}</a></li>' for f, en_n, es_n in DOCS)
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in t["faq"])
    pend = "".join(f"<li>{E(x)}</li>" for x in ACONFIRMAR[lang])
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"], "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL},
          "areaServed": ["DE", "FR", "ES"], "offers": {"@type": "AggregateOffer", "priceCurrency": "USD", "lowPrice": 1500, "highPrice": 4000}}
    return head(lang, t) + f"""<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span>{t["tag"]}</span><a href="{t["other"]}" hreflang="{t["lo"]}" lang="{t["lo"]}">{t["ol"]}</a></div>
<div class="hero"><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p><p class="acciones"><a class="cta" href="#cfg">{t["cta"]}</a><a class="cta sec" href="{CAL}">{t["cta2"]}</a></p>
{linea(lang, t)}</div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-quien"><h2 id="h-quien">{t["quien_h"]}</h2><div class="tarjetas">{quien}</div></section>
<section aria-labelledby="h-hago"><h2 id="h-hago">{t["hago_h"]}</h2><ul class="si">{"".join(f"<li>{E(x)}</li>" for x in t["hago"])}</ul><ul class="no">{"".join(f"<li>{E(x)}</li>" for x in t["nohago"])}</ul></section>
<section aria-labelledby="h-prueba"><h2 id="h-prueba">{t["prueba_h"]}</h2><p class="lead">{E(t["prueba_p"])}</p><div class="cifras">{cifras}</div>
<p><a href="{P9}{"/es/" if es else "/"}">{t["prueba_l"]}</a></p></section>
<section id="cfg" aria-labelledby="h-cfg"><h2 id="h-cfg">{t["cfg_h"]}</h2><p class="lead">{E(t["cfg_p"])}</p>
<div class="cfg"><form id="alcance" class="form-cfg">{form}<button class="cta sec" type="submit">{t["cfg_btn"]}</button></form><dl class="cfg-out" aria-live="polite">{salida}</dl></div>
<script type="application/json" id="datos-alcance">{json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")}</script></section>
<section aria-labelledby="h-precios"><h2 id="h-precios">{t["precios_h"]}</h2><div class="planes">{niveles}</div><p class="aviso">{E(t["precios_n"])}</p></section>
<section aria-labelledby="h-proceso"><h2 id="h-proceso">{t["proceso_h"]}</h2><ol class="pasos">{"".join(f"<li>{E(x)}</li>" for x in t["proceso"])}</ol></section>
<section aria-labelledby="h-comp"><h2 id="h-comp">{t["comp_h"]}</h2><p class="lead">{E(t["comp_p"])}</p>
<div class="scroll"><table class="tabla"><thead><tr>{"".join(f'<th scope="col">{x}</th>' for x in t["comp_th"])}</tr></thead><tbody>{comp}</tbody></table></div>
<p><a href="/docs/COMPARATIVA.md">{t["comp_l"]}</a></p>
<h3>{t["pend"].capitalize()}</h3><ul>{pend}</ul></section>
<section aria-labelledby="h-docs"><h2 id="h-docs">{t["docs_h"]}</h2><ul>{docs}</ul></section>
<section aria-labelledby="h-faq"><h2 id="h-faq">{t["faq_h"]}</h2>{faq}</section>
<section id="contacto" aria-labelledby="h-c"><h2 id="h-c">{"Contacto" if es else "Contact"}</h2><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="{CAL}">{t["cta2"]}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="{REPO}">GitHub</a></p></footer><script src="/alcance.js"></script></body></html>"""


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    for d in ("es/factura-electronica", "e-invoicing", "docs"):
        (SITE / d).mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("site.css", "alcance.js", "favicon.svg", "vercel.json"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    for f, *_ in DOCS:
        shutil.copy(ROOT / "negocio" / f, SITE / "docs" / f)
    if (ROOT / "web" / "og.png").exists():
        shutil.copy(ROOT / "web" / "og.png", SITE / "og.png")
    for lang, rutas in (("en", ("", "e-invoicing")), ("es", ("es", "es/factura-electronica"))):
        for r in rutas:
            (SITE / r / "index.html").write_text(page(lang), encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in ("/e-invoicing/", "/es/factura-electronica/")) + "</urlset>\n", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import creem  # enlaces de pago de Creem (negocio/creem-links.json)
    print("enlaces de Creem en", creem.inyectar(ROOT), "páginas")
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
