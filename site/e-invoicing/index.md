---
title: "XRechnung and Factur-X integration for SaaS | Jeiperd"
description: "I connect Stripe, WooCommerce, your ERP or own code to issue XRechnung and Factur-X invoices checked with EN 16931 rules. Book a 15-min call."
url: "https://n14-integracion-factura-electronica.vercel.app/e-invoicing/"
lang: "en"
updated: "2026-12-04"
---

## Who it is for

### A SaaS on Stripe invoicing German businesses

Customers above EUR 800,000 turnover must issue e-invoices from 2027 and are starting to ask their suppliers for XRechnung or ZUGFeRD.

### Software selling in France

Since September 2026 every French business receives e-invoices; SMEs issue them from September 2027.

### A B2B WooCommerce shop with EU customers

Factur-X: a PDF your customer reads as usual and their accounting imports without typing.

### A company receiving German invoices

Automatic reading, validation and a proposed booking entry, with human approval before posting.

## What I do and don't

- Connect your invoice source to a proven open-source library (the one in my P9 test or another from the comparison)
- Validate every invoice against the official EN 16931 and XRechnung artefacts before it is issued
- Connect the API of the Peppol access point or French approved platform you choose
- Deliver code, a test report and an operations guide in your repository

- Tax advice: your adviser decides VAT rates, exemptions and reverse charge
- Act as a French approved platform, a Peppol access point or Verifactu software
- Promise your company meets every regulation: I deliver documents that pass the official technical validation in force
- Touch production without an approved test environment first

## The technical proof, with measured numbers

Before selling it I built it and measured it against the official examples and deliberately seeded errors:

**99/99**official CEN and KoSIT examples accepted

**30/30**seeded errors caught with the right rule

**12/12**lossless CII ↔ UBL conversions

**6/6**Factur-X PDFs passing veraPDF PDF/A-3b

[See the API and the results (P9)](https://pp09-api-factur-x.vercel.app/)

## Scope your project

Six questions and you'll see the tier, price and timeline. Nothing is sent: the button opens an email with your answers, the starting point for the 30-minute diagnostic.

Tier—

Price—

Timeline—

Maintenance (optional)—

## Prices

### Essential

**US$1,500** · 7 days

- One output format (XRechnung or Factur-X)
- One source system with an API (Stripe or your own code)
- Up to 500 invoices a month
- Official validation before issuing and tests with 20 real anonymised invoices

### Standard

**US$2,500** · 12 days

- XRechnung and Factur-X (UBL and CII)
- WooCommerce or several plans/currencies
- Credit notes
- Up to 5,000 invoices a month
- Tests with 50 real anonymised invoices

### Complete

**US$4,000** · 18 days

- Everything in Standard
- Connection to the transmission provider you choose (Peppol access point or French approved platform)
- ERP or more than 5,000 invoices a month
- Retries, delivery log and alerts

Add-on: incoming-invoice automation (extract, validate, propose a booking entry, human approval, send to accounting) +US$1,000 and +5 days. Optional maintenance: US$150, 250 or 400 a month, e.g. to move to XRechnung 4.0 in 2027. Opening prices, to be validated with the first clients.

## How we work

- 30-minute diagnostic with the questionnaire (free).
- Proposal with a fixed price and a list of what you provide.
- Integration in your test environment, with your real invoices anonymised.
- Test report: every invoice validated with the official rules.
- Go-live when you approve it; 30 days of defect fixes.

## Tools I know (public comparison)

Researched on 2 Dec 2026 on each tool's official pages. You pick the transmission provider; I integrate it.

| Tool | Type | Notes |
| factur-x (Akretion) | Python library, BSD | Builds and reads Factur-X; used in P9 |
| Mustangproject | Java library, Apache-2.0 | ZUGFeRD, Factur-X, XRechnung; converts CII→UBL |
| KoSIT validator | Java validator, Apache-2.0 | The reference validator for XRechnung |
| Storecove | Commercial API, Peppol AP + French approved platform | 30-day sandbox; pricing not public |
| Invopop | Commercial API, Peppol AP + French approved platform | Dev plan EUR 0/month, Pro EUR 500/month |
| B2Brouter | API and portal, Peppol AP + French approved platform | Sandbox; portal from EUR 0 |
| ecosio | Peppol AP + French approved platform | ERP connectors; pricing not public |

[Full comparison with sources](https://n14-integracion-factura-electronica.vercel.app/docs/COMPARATIVA.md)

### To confirm

- Formats Germany accepts per the BMF (XRechnung; ZUGFeRD/Factur-X ≥ 2.0.1 excluding MINIMUM and BASIC-WL): the BMF site returned 503.
- France naming Factur-X explicitly (impots.gouv.fr says “UBL, CII or mixed”).
- Peppol as Belgium's mandatory channel.
- Congress validation of Royal Decree-law 43/2026 (Verifactu).

## Documents

- [Diagnostic questionnaire (30 min)](https://n14-integracion-factura-electronica.vercel.app/docs/CUESTIONARIO.md)
- [Contract (draft)](https://n14-integracion-factura-electronica.vercel.app/docs/CONTRATO.md)
- [Comparison of libraries, validators and APIs (with sources)](https://n14-integracion-factura-electronica.vercel.app/docs/COMPARATIVA.md)
- [Partner messages (drafts)](https://n14-integracion-factura-electronica.vercel.app/docs/ALIANZAS.md)
- [Metrics and cut-off rule](https://n14-integracion-factura-electronica.vercel.app/docs/METRICAS.md)

## Questions

### What about Spain's Verifactu?

Postponed to 6 October 2028 (AEAT notice, Royal Decree-law 43/2026, pending validation). It is a different system. The urgency today is Germany and France.

### Why not just buy an e-invoicing platform?

You can, and for many small businesses that's best. This is for teams that already have their own software or gateway (Stripe, ERP) and need valid invoices to come out of it, or need that platform's API connected.

### What happens with our data?

I work in your test environment with anonymised data. Anything I keep is deleted at the end and confirmed in writing; with EU personal data we sign a data processing agreement.

### Which language?

English or Spanish. What your end customer sees (the PDF) can be in German or French.

### How much does it cost to add XRechnung or Factur-X e-invoicing to a SaaS that bills through Stripe?

Essential is US$1,500: one format, one source system with an API such as Stripe or your own code, and up to 500 invoices a month. Standard is US$2,500 and Complete US$4,000; these are fixed opening prices, paid 50% to start and 50% on delivery.

### How long does an XRechnung or Factur-X integration take for a software company?

Essential takes 7 days, Standard 12 days and Complete 18 days; incoming-invoice automation adds 5 days. Go-live happens when you approve it, followed by 30 days of defect fixes.

### Can you connect my billing to a Peppol access point or a French approved platform?

Yes, the Complete tier connects the transmission provider you choose, with retries, a delivery log and alerts. I integrate its API; I don't act as a Peppol access point or French approved platform myself.

### How do I know my e-invoices will pass validation before they reach German or French customers?

Every invoice is validated against the official EN 16931 and XRechnung artefacts before it is issued, and you get a test report. In the P9 technical test, 99 of 99 official CEN and KoSIT examples were accepted and 30 of 30 seeded errors were caught.

### Will the e-invoicing integration decide VAT rates and reverse charge for my invoices?

No. Your tax adviser decides VAT rates, exemptions and reverse charge, and this is not legal or tax advice. The deliverable is documents that pass the official technical validation in force.

### What does e-invoicing maintenance cost, for example to move to XRechnung 4.0 in 2027?

Optional maintenance is US$150, 250 or 400 a month, for example to move to XRechnung 4.0, whose final version is expected in early spring 2027.

### What is the difference between XRechnung and Factur-X for invoicing German or French customers?

XRechnung is a pure XML e-invoice based on EN 16931, in UBL or CII syntax. Factur-X is a hybrid: a PDF/A-3 a person can read, with CII XML embedded that accounting software imports. The Standard tier produces both.

### Is a PDF invoice sent by email still accepted as an e-invoice under the German B2B rules?

Generally no: an e-invoice in this sense is a structured format software can process, such as XRechnung or ZUGFeRD/Factur-X, and a plain PDF is not. Confirm your own case with your tax adviser; this is not legal or tax advice.

### When do German companies have to start issuing B2B e-invoices?

According to the official source read on 2 Dec 2026: every business must be able to receive since 1 January 2025, issuing is mandatory from 1 January 2027 above EUR 800,000 turnover, and for everyone from 1 January 2028. Not legal or tax advice.

### When do French SMEs and micro-businesses have to issue e-invoices?

From 1 September 2027, per the timeline on this page. Since 1 September 2026 every French business receives e-invoices and large and mid-size companies issue them. Dates as read on the official source on 2 Dec 2026; not legal advice.

### Is B2B e-invoicing mandatory in Belgium and does it have to go through Peppol?

B2B e-invoicing in Belgium is listed as mandatory from 1 January 2026. Whether Peppol is the mandatory channel is still marked as to confirm on this page, so check it with your adviser before relying on it.

### What is ViDA and when does EU cross-border digital reporting start?

ViDA (VAT in the Digital Age) is the EU package that brings digital reporting for cross-border B2B transactions, listed here for 1 July 2030. It is far off; the work today is Germany and France.

### What is EN 16931 and why does it matter for my invoices?

EN 16931 is the European standard for the core data of an electronic invoice. XRechnung and Factur-X are built on it, so every invoice I generate is validated against the official EN 16931 rules before it is issued.

### What is the difference between UBL and CII e-invoice syntax?

They are two XML syntaxes allowed by EN 16931 that carry the same invoice data with different structures. Standard covers both, and in the P9 test 12 of 12 CII to UBL conversions were lossless.

### Which ZUGFeRD or Factur-X profiles does Germany accept as an e-invoice?

Reportedly ZUGFeRD/Factur-X 2.0.1 or later excluding the MINIMUM and BASIC-WL profiles, but this is still marked as to confirm because the BMF site returned an error when checked. Confirm it with your adviser.

### Is ZUGFeRD the same thing as Factur-X?

In current versions they are the German and French names for the same hybrid PDF plus XML format, so one file can serve both markets. If a German customer asks for ZUGFeRD, a correct Factur-X profile is usually what they mean; confirm the profile they need.

### What is a Leitweg-ID and do I need one on my XRechnung invoices?

A Leitweg-ID is a routing reference German public bodies require on invoices sent to them. Your customer gives it to you, and you confirm the references each customer requires; I map that field into the invoice.

### What is Peppol and do I need my own access point to send e-invoices?

Peppol is a network where sender and receiver exchange e-invoices through access point providers. You don't need to run one: you contract a provider and, in the Complete tier, I connect its API to your billing.

### What is a French approved platform for e-invoicing?

It is a platform approved by the French tax administration to transmit e-invoices and invoice data under the French reform. I integrate the API of the one you choose; I am not one and do not transmit invoices myself.

### Can I keep billing in Stripe and still send XRechnung or Factur-X?

Yes. Your invoices keep being created in Stripe; the integration reads them through the API, generates the e-invoice and validates it before it goes out. Stripe as the source fits the Essential tier.

### Can you add Factur-X to a B2B WooCommerce shop?

Yes. WooCommerce is a source in the Standard tier, US$2,500 and 12 days, which also covers both formats, credit notes and up to 5,000 invoices a month.

### Can you generate e-invoices from an ERP such as Odoo or SAP Business One?

Yes. An ERP as the source falls into the Complete tier, US$4,000 and 18 days, which also includes connecting your transmission provider with retries, a delivery log and alerts.

### What if my company sends more than 5,000 invoices a month?

Volumes above 5,000 invoices a month go in the Complete tier at US$4,000. Essential covers up to 500 a month and Standard up to 5,000.

### Are credit notes included in the e-invoicing integration?

Credit notes are included from the Standard tier. Essential covers invoices only, in one format, from one source system with an API.

### Can the integration handle several plans, currencies or VAT rates on one invoice?

Several plans or currencies are part of the Standard tier. The integration can carry several VAT rates, but which rate applies to each line is decided by your tax adviser, not by me.

### How many real invoices are tested before go-live?

Essential is tested with 20 real anonymised invoices and Standard with 50, all validated with the official rules. You review and approve the test invoices before anything reaches production.

### How do I pay for the e-invoicing project and can I pay the deposit online?

You pay 50% to start and 50% on delivery. The deposits are US$750 for Essential, US$1,250 for Standard and US$2,000 for Complete through Creem checkout, which acts as merchant of record and handles tax and invoices.

### How much does it cost to automate incoming XRechnung invoices from German suppliers?

The incoming-invoice add-on is US$1,000 and adds 5 days. It extracts the data, validates the invoice, proposes a booking entry, waits for human approval and then sends it to your accounting.

### Will incoming e-invoices be posted to my accounting without anyone checking them?

No. The automation proposes a booking entry, and a person on your side approves it before it is posted to accounting.

### Is the 30-minute e-invoicing diagnostic free and what comes out of it?

Yes, it is free. You fill in a short questionnaire first, and you leave with the tier, a fixed price, a timeline and the list of what you need to provide. No tax advice is given on the call.

### What do I need to provide for an XRechnung or Factur-X integration?

A test environment, test or anonymised data, written confirmation from your tax adviser of the VAT treatment and references each case needs, your transmission provider contract if you use one, and approval of the test invoices.

### Do you need access to our production billing system?

No. All the work happens in an approved test environment with anonymised data; production is only touched for the final step we agree, once you approve it.

### What exactly do I receive at the end of the integration?

The integration code in your own repository, a test report with every invoice validated against the official rules and the errors fixed, and an operations guide.

### Who owns the e-invoicing code once the project is finished?

The custom code becomes yours when you pay for it, per the draft contract. The open-source libraries it uses keep their own licences, such as MIT, BSD or Apache-2.0.

### Which open-source libraries do you use to build XRechnung and Factur-X?

It depends on the project: factur-x by Akretion (Python, BSD) was used in the P9 test, Mustangproject (Java, Apache-2.0) handles ZUGFeRD, Factur-X and XRechnung, and the KoSIT validator checks XRechnung.

### What is the KoSIT validator and why is it used?

It is the reference validator for XRechnung, an open-source Java tool under Apache-2.0. Running it with the official artefacts before issuing catches rule errors before your customer's system rejects the invoice.

### Which Peppol or e-invoicing API providers can you integrate?

You choose; the public comparison covers Storecove, Invopop, B2Brouter and ecosio, all listed as Peppol access points and French approved platforms. I integrate the API of the one you pick.

### Is the Peppol or approved platform subscription included in the price?

No. You contract and pay the transmission provider directly and accept its terms. My price covers connecting its API to your billing.

### What happens if an e-invoice fails validation after go-live?

The operations guide explains what to do when an invoice doesn't validate and how to update the artefacts. In the Complete tier, sending has retries, a delivery log and alerts.

### What does the 30 days of defect fixes after go-live cover?

Defects in the integration code I delivered. Changes in the rules, such as a new XRechnung version, or new scope are not included; they go into optional maintenance or a new project.

### What happens to my integration when the e-invoicing rules change after delivery?

The delivered invoices pass the official technical validation in force on the delivery date. Later rule changes are handled through optional maintenance or a new engagement.

### Can I cancel the monthly e-invoicing maintenance?

Yes. Under the draft contract, maintenance can be cancelled with 30 days' notice.

### Are the Factur-X PDFs valid PDF/A-3 files?

In the P9 technical test, 6 of 6 Factur-X PDFs passed veraPDF validation for PDF/A-3b, the archival PDF format Factur-X is built on.

### Is the P9 test a real client project?

No. P9 is a technical test I built before selling the service, measured against official CEN and KoSIT examples and deliberately seeded errors. Its API and results are public.

### What does catching 30 of 30 seeded errors mean?

I deliberately introduced 30 mistakes into test invoices, and the validation flagged every one with the correct rule. It shows the checks work before a real invoice goes out.

### Do I need XRechnung or Factur-X if I only sell to consumers?

The deadlines on this page are about B2B invoicing, and the diagnostic asks whether you sell B2B, B2G or B2C. Whether a mandate applies to you is for your tax adviser to confirm; this is not legal advice.

### Is the price fixed or billed by the hour?

Fixed. After the diagnostic you get a proposal with a fixed price and the list of what you provide. Current prices are opening prices, to be validated with the first clients.

### Where are you based and what time zone do you work in?

I am Jeremy López, Jeiperd Solutions, in the Dominican Republic, working on UTC-4.

### Does the scope calculator on this page send or store my answers?

No. The six questions show tier, price and timeline in your browser, and the button opens an email with your answers; nothing is sent from the page and nothing is stored.

### Is your liability limited if something goes wrong with the e-invoices?

Yes. In the draft contract, liability is capped at what you paid in the previous 12 months, and excludes penalties from your tax decisions, failures of the transmission provider and rule changes after delivery.

## Buy

Secure checkout by Creem (merchant of record: it handles tax and invoices). Items marked “50% deposit” are paid twice: when we start and on delivery. Anything quoted separately is paid with a link sent with your quote.

- [Factur-X/XRechnung integration · Essential · 50% deposit · US$750](https://www.creem.io/payment/prod_6CdLkC7EVCDQvh8gEVMTxu)
- [Factur-X/XRechnung integration · Standard · 50% deposit · US$1,250](https://www.creem.io/payment/prod_18Pk2PFRlbkzoj2PIBTzUO)
- [Factur-X/XRechnung integration · Complete · 50% deposit · US$2,000](https://www.creem.io/payment/prod_EZDaPwmi4igv4eJljXdTK)
- [Inbound invoice automation add-on · US$1,000](https://www.creem.io/payment/prod_4rcpXDVMMrskMD9h2Yn82k)
- [E-invoicing maintenance · Basic · US$150/month](https://www.creem.io/payment/prod_6eSWtmk1frVICZ9KdH2kps)
- [E-invoicing maintenance · Standard · US$250/month](https://www.creem.io/payment/prod_qtu5mmLg9E3nuP02H2srV)
- [E-invoicing maintenance · Complete · US$400/month](https://www.creem.io/payment/prod_7IlhZ2TqUsndYDbtgDLyOg)

## Contact

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com) · [Book 15 minutes](https://cal.com/viralclip-studio/15min)
