# N14 · Factur-X / XRechnung e-invoicing integration for software and SaaS

**Who it is for:** SaaS and software teams that invoice businesses in **Germany** or **France** and must issue valid XRechnung or Factur-X invoices without learning EN 16931.

**The offer:** a fixed-price integration (US$1,500–4,000, **[inference]**, pending Jeremy's approval) into your billing (Stripe, WooCommerce, ERP or your own code). It includes:
- official validation before every invoice is issued;
- optionally, the connection to the transmission provider you choose.

Technical proof: P9 (https://pp09-api-factur-x.vercel.app/), with these measured results:
- 99/99 official examples accepted;
- 30/30 seeded errors caught;
- 12/12 lossless conversions;
- 6/6 PDF/A-3b passing veraPDF.

Page: https://n14-integracion-factura-electronica.vercel.app/e-invoicing/

**What the audited plan changed:**
- The buyer pivots from Spanish SMEs (Verifactu) to developers and SaaS invoicing Germany and France.
- Spanish urgency is frozen: Verifactu is postponed to 6 Oct 2028 (AEAT notice, Royal Decree-law 43/2026).
- The price range is US$1,500–4,000.

**Verification:**
- axe: 0 violations (ES/EN, light/dark).
- No horizontal scroll on mobile.
- The scope calculator was used in a real browser and matches Python.
- Timeline: every milestone links to its official source.
- Unit tests pass.

Nothing has been sent or posted anywhere: all outreach texts are drafts in `negocio/`. Not tax advice. Licence: MIT.
