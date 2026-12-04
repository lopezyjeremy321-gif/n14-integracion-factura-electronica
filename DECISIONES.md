# DECISIONES · N14 (n14-integracion-factura-electronica)

| Fecha | Decisión | Por qué |
|---|---|---|
| 2026-12-02 | **Ajuste de la lista auditada:** el servicio pasa a ser «API/integración Factur-X y XRechnung para desarrolladores». La urgencia española queda congelada y el rango es US$1.500–4.000 por integración. El prompt original (N14) iba dirigido a pymes españolas (Verifactu) con un rango de US$1.500–6.000. | `LISTA-40-AUDITADA.md` manda sobre el prompt. |
| 2026-12-02 | Rutas: la página principal en ES es `/es/factura-electronica/`, como pide el prompt; la EN está en `/e-invoicing/` y en `/`. | Prompt N14 y método del brief (EN en `/`). |
| 2026-12-02 | Niveles **Esencial US$1.500 / 7 días, Estándar US$2.500 / 12 días, Completo US$4.000 / 18 días**. **[inferencia] Jeremy debe aprobarlo.** | Dentro del rango de la lista auditada. Los plazos son estimaciones a partir de la prueba P9; no se han medido con un cliente real. |
| 2026-12-02 | Añadido: automatización de facturas recibidas, **+US$1.000 y +5 días**. Mantenimiento opcional de **US$150, 250 o 400 al mes** (base, con proveedor de envío, con facturas recibidas). **[inferencia] Jeremy debe aprobarlo.** | El prompt pide la automatización de facturas entrantes con mantenimiento de US$150–400 al mes. XRechnung 4.0 (prevista en 2027 según xeinkauf.de) justifica el mantenimiento. |
| 2026-12-02 | Reglas de la calculadora. **Completo** si hay proveedor de envío, más de 5.000 facturas al mes o un ERP. **Estándar** si hay dos formatos, WooCommerce, notas de crédito o más de 500 facturas al mes. **Esencial** en el resto de casos. **[inferencia]** | Siguen la complejidad real vista en P9: las notas de crédito y los descuentos no están aún en el modelo común. |
| 2026-12-02 | Línea de tiempo (hallmark) con 9 hitos. Cada uno enlaza a su fuente oficial y lleva el marcador «hoy» (2026-12-02). XRechnung 4.0 se marca «anunciado» y se fecha 2027-03, porque xeinkauf.de dice «principios de la primavera de 2027». | Datos reales, comprobados por un subagente que solo leyó fuentes oficiales (detalle abajo). |
| 2026-12-02 | Comparativa de herramientas hecha por un subagente que solo leyó páginas públicas oficiales. Los precios solo aparecen si estaban en la página abierta. | El prompt pide investigación con fuentes y fecha. No se inventa nada. |
| 2026-12-02 | El test de palabras prohibidas excluye las URLs. | La URL oficial de la lista de proveedores de OpenPeppol contiene una de esas palabras. La regla trata de lo que afirmamos nosotros. |
| 2026-12-02 | Fuentes: Literata 700, Mulish 400/700 y Victor Mono 400 (Fontsource 5.3.0 vía jsDelivr, **OFL-1.1**). | Combinación no usada en los otros proyectos. |
| 2026-12-02 | Se reutiliza el `.venv` de pp09 (playwright, axe). N14 no tiene dependencias propias en tiempo de ejecución. | El sitio es estático. |

## Fechas: fuentes oficiales abiertas el 2026-12-02
**Alemania**
- §27 Abs. 38 UStG: https://www.gesetze-im-internet.de/ustg_1980/__27.html. **Confirmados** la transición hasta 2026, el umbral de 800.000 € en 2027 y la obligación para todos en 2028.
- §14 UStG: https://www.gesetze-im-internet.de/ustg_1980/__14.html. **Confirmada de forma indirecta** la recepción desde 2025: el receptor no puede negarse.
- FAQ y BMF-Schreiben del BMF: **HTTP 503**. Los formatos aceptados quedan **a confirmar**.

**Francia**
- https://www.impots.gouv.fr/professionnel/je-decouvre-la-facturation-electronique: **confirmados** la recepción desde el 1-9-2026, la emisión de GE/ETI desde el 1-9-2026 y la de PME/micro desde el 1-9-2027, con los formatos «UBL, CII o mixto».
- https://www.impots.gouv.fr/facturation-electronique-et-plateformes-agreees: **confirmada** la plataforma autorizada obligatoria.
- Factur-X citado por su nombre: **a confirmar**.

**España**
- BOE-A-2026-24701 (RDL 43/2026, BOE del 25-11-2026).
- Nota de la AEAT (enlazada en la página): «antes del 6 de octubre de 2028», **confirmado**.
- La Moncloa: la convalidación está pendiente, **confirmado**.

**Bélgica**
- https://efacture.belgium.be/fr: B2B obligatorio desde el 1-1-2026, **confirmado**.
- Peppol como canal obligatorio: **a confirmar**.

**UE (ViDA)**
- https://taxation-customs.ec.europa.eu/taxation/vat/vat-digital-age-vida_en: 1-7-2030, **confirmado**.
- EUR-Lex no cargó.

**XRechnung 4.0**
- https://xeinkauf.de/xrechnung/: versión preliminar en septiembre de 2026 y versión final prevista a principios de la primavera de 2027 (**anunciado**).

**Fuera de la página:** las fechas de Polonia (KSeF) no se verificaron y no se usan.

## 2026-12-02 · Precios aprobados y Creem

- **Precios aprobados por delegación**: Jeremy delegó la aprobación en el chat el 2026-12-02 («sé tú el juez»). Se aprueban los precios ya publicados; se revisan tras el primer cliente real con horas medidas.
- Productos creados en Creem (merchant of record, tienda Jeiperd, modo live, categoría fiscal «Digital goods or service»). Solo productos de precio fijo; lo que es «desde» o a medida sigue por presupuesto.
- Los productos «50% deposit» se cobran dos veces: al firmar y al entregar (el mismo enlace sirve para ambos pagos).
- La página muestra una sección «Contratar / Buy» generada por `scripts/creem.py` a partir de `negocio/creem-links.json`.

| Producto | Precio | Enlace de pago |
|---|---|---|
| Factur-X/XRechnung integration · Essential · 50% deposit | US$750 | https://www.creem.io/payment/prod_6CdLkC7EVCDQvh8gEVMTxu |
| Factur-X/XRechnung integration · Standard · 50% deposit | US$1,250 | https://www.creem.io/payment/prod_18Pk2PFRlbkzoj2PIBTzUO |
| Factur-X/XRechnung integration · Complete · 50% deposit | US$2,000 | https://www.creem.io/payment/prod_EZDaPwmi4igv4eJljXdTK |
| Inbound invoice automation add-on | US$1,000 | https://www.creem.io/payment/prod_4rcpXDVMMrskMD9h2Yn82k |
| E-invoicing maintenance · Basic | US$150/mes | https://www.creem.io/payment/prod_6eSWtmk1frVICZ9KdH2kps |
| E-invoicing maintenance · Standard | US$250/mes | https://www.creem.io/payment/prod_qtu5mmLg9E3nuP02H2srV |
| E-invoicing maintenance · Complete | US$400/mes | https://www.creem.io/payment/prod_7IlhZ2TqUsndYDbtgDLyOg |


## 2026-12-04 · Sin páginas propias para el añadido de entrada ni para el mantenimiento

- El añadido de facturas entrantes solo aparece como extra de un paquete (+US$1,000, +5 días, una frase) y el mantenimiento va ligado a los paquetes. No hay material para una página propia sin inventar, así que siguen dentro de la página principal.
- Un solo botón principal por página: enlaces de Creem y botón del configurador en estilo secundario (`cta sec`). Se quitan fondos crema, bordes laterales de color y la palabra «reales» como relleno; el H1 dice el servicio.
