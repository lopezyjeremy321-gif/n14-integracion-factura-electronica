# N14 · Integración de factura electrónica Factur-X / XRechnung para software y SaaS

**Para quién:** equipos SaaS y de software, en español o inglés, que facturan a empresas de **Alemania** o **Francia** y necesitan emitir XRechnung o Factur-X válidos sin aprenderse la norma EN 16931.

**Qué se vende:** la integración en su facturación (Stripe, WooCommerce, ERP o código propio):
- validación con las reglas oficiales antes de emitir;
- opcionalmente, la conexión con el proveedor de envío que elija el cliente (Peppol o plataforma autorizada en Francia);
- precio cerrado de **US$1.500–4.000** **[inferencia]**.

Prueba técnica: **P9** (https://pp09-api-factur-x.vercel.app/es/), con estos resultados:
- 99/99 ejemplos oficiales aceptados;
- 30/30 errores sembrados detectados;
- 12/12 conversiones sin pérdida;
- 6/6 PDF/A-3b validados en veraPDF.

Página: https://n14-integracion-factura-electronica.vercel.app/es/factura-electronica/ · English: https://n14-integracion-factura-electronica.vercel.app/e-invoicing/

![Página](docs/capturas/pagina-claro.png)
![Calculadora](docs/capturas/calculadora.png)

## Qué cambió respecto al prompt original (lista auditada)
- **Pivote:** el cliente principal ya no son las pymes españolas (Verifactu), sino los **desarrolladores y SaaS que facturan a Alemania y Francia**.
- La urgencia española queda congelada: Verifactu se aplaza al **6 oct 2028**, confirmado en la nota de la AEAT y en el RDL 43/2026, con la convalidación pendiente.
- Precio de la integración: **US$1.500–4.000**, según la lista auditada (el prompt decía 1.500–6.000).
- Las gestorías españolas pasan a segundo plano, como alianza para 2028.

## Qué hay
- **Página ES/EN.** La cabecera es una línea de tiempo de plazos: cada hito enlaza a su fuente oficial y lleva el marcador «hoy». El resto de la página:
  - para quién es;
  - qué hago y qué no;
  - cifras reales de P9;
  - calculadora de alcance;
  - precios, proceso, comparativa, documentos y preguntas.
- `integracion/alcance.py` + `web/alcance.js`: la calculadora, con la misma lógica en los dos archivos (un test la compara con node).
- `negocio/`:
  - `CUESTIONARIO.md`: diagnóstico de 30 minutos.
  - `CONTRATO.md`: borrador. Jeremy integra; no es asesor fiscal, ni productor de software Verifactu, ni plataforma de envío. Incluye las responsabilidades de cada parte y un límite de responsabilidad.
  - `COMPARATIVA.md`: librerías, validadores y APIs, con fuentes y fecha.
  - `ALIANZAS.md`: borradores para agencias y gestorías.
  - `TEXTOS-PLATAFORMAS.md`: Upwork, Contra y Workana.
  - `PROSPECCION.md`: borradores con interés legítimo y opt-out.
  - `CRM.csv`.
  - `METRICAS.md`: KPI y regla de corte.
  - `CREEM-PRODUCTOS.md`.

**Nada se ha enviado ni publicado en plataformas.**

## Verificación (`verificacion/resultados.json`)
- axe: **0 violaciones** (ES y EN, claro y oscuro).
- Móvil a 390 px sin scroll horizontal y 0 errores de JS.
- Calculadora usada en el navegador: los dos casos probados coinciden con Python.
- Línea de tiempo: 9 hitos con enlace oficial más el marcador «hoy».
- Documentos servidos.
- Pruebas unitarias: contraste, JS = Python, rango de precios de la lista auditada, borradores marcados, opt-out, palabras prohibidas y correos.

Comandos:
- Sitio: `python scripts/build_site.py`.
- Verificación: `python scripts/verify_site.py` (puerto 4613).
- Pruebas: `python -m unittest discover -s tests -t .`

## Plazos (estado comprobado el 2026-12-02)
- **Confirmados en fuente oficial:**
  - Alemania: §27(38) UStG.
  - Francia: impots.gouv.fr.
  - España: AEAT y BOE.
  - Bélgica: efacture.belgium.be.
  - UE (ViDA): web de la Comisión.
- **A confirmar:**
  - los formatos que acepta Alemania según el BMF (su web dio 503);
  - que Francia cite Factur-X por su nombre;
  - Peppol como canal obligatorio en Bélgica;
  - la convalidación del RDL 43/2026.

El detalle está en [DECISIONES.md](DECISIONES.md).

Licencia: MIT. Fuentes: Literata, Mulish y Victor Mono (OFL-1.1).
