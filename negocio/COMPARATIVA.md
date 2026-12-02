# Comparativa de librerías, validadores y APIs para Factur-X / XRechnung y Peppol

**Investigación pública del 2026-12-02.** Se leyeron solo páginas públicas oficiales de cada herramienta: sin registros, sin formularios y sin contactar a nadie.
- «no verificado»: la página abierta no lo decía.
- Precios: solo los que aparecían en la página abierta.
- No es una recomendación comercial; cada cliente elige su proveedor de envío.

## Librerías y validadores abiertos (lo que uso para integrar)
| Herramienta | Qué hace | Licencia | Lenguaje | Fuente |
|---|---|---|---|---|
| factur-x (Akretion) | Genera PDF Factur-X (XML CII incrustado), lee y extrae el XML, comprueba XSD y Schematron. Última versión: 7.10 (2026-11-19) | BSD | Python | https://github.com/akretion/factur-x |
| drafthorse (pretix) | Lee y escribe XML ZUGFeRD 2.3 y lo adjunta al PDF. Solo comprueba XSD, no las reglas de perfil. XRechnung no aparece citado | Apache-2.0 | Python | https://github.com/pretix/python-drafthorse |
| Mustangproject | Lee, escribe y valida ZUGFeRD 1/2, Factur-X y XRechnung (CII). Convierte CII→UBL. Según su web, la v2.26.0 soporta ZUGFeRD 2.5.0 y XRechnung 3.0.2. Tiene una versión de pago (Mustangserver) con precio no público | Apache-2.0 | Java | https://www.mustangproject.org/ |
| Validador KoSIT | Motor de XSD + Schematron. Las reglas XRechnung van en una configuración aparte; también hay configuración para Peppol BIS. Se usa como línea de comandos, librería o servicio HTTP | Apache-2.0 | Java 11+ | https://github.com/itplr-kosit/validator |
| ZUGFeRD-csharp | Crea y lee ZUGFeRD. **En retirada**: el repo anuncia que se archivaría el 2026-12-01 y remite a un sucesor comercial | Apache-2.0 | C#/.NET | https://github.com/stephanstapel/ZUGFeRD-csharp |
| Konik | **Abandonado**: archivado el 2022-12-20 | AGPL-3.0+ | Java/.NET | https://github.com/konik-io/konik |
| efx (P9, propio) | Genera XRechnung (UBL y CII) y Factur-X PDF/A-3. Valida con los artefactos oficiales CEN y KoSIT. Convierte CII↔UBL sin pérdida o rechaza lo que no cubre | MIT | Python | https://github.com/lopezyjeremy321-gif/pp09-api-factur-x |

## APIs comerciales y redes de envío (las elige el cliente; yo integro)
| Proveedor | Qué dice su web | Peppol (lista oficial OpenPeppol, 25-11-2026) | Francia: plataforma autorizada (lista impots.gouv.fr, 20-11-2026) | Precio público | Sandbox |
|---|---|---|---|---|---|
| Storecove | Una API para 31 países. Alemania: XRechnung UBL/CII y ZUGFeRD, envío por Peppol o correo. Francia: Factur-X, UBL y CII | AP + SMP | Sí | No (la página de precios dio 404) | Sí, 30 días |
| Invopop | Alemania: ZUGFeRD/Factur-X. Envío por Peppol. Francia: plataforma autorizada, Chorus Pro y Peppol. Basado en el formato abierto GOBL. XRechnung: no verificado | AP + SMP | Sí | Dev 0 €/mes (200 «Pops»), Pro 500 €/mes, Enterprise a medida | Sí |
| B2Brouter | Más de 22 formatos: UBL 2.1, Factur-X/ZUGFeRD, CII, Peppol BIS 3.0, Facturae… XRechnung no citado | AP + SMP | Sí | Portal: Basic 0 €, Professional 110 €/año, Business 300 €/año (+IVA). API: no publicado | Sí |
| ecosio (Vertex) | Peppol UBL de/a XML, JSON y CSV. Conexión con ERP por API, SFTP o AS2 | AP + SMP | Sí | No | No verificado |
| Pagero (Thomson Reuters) | La web redirige a Thomson Reuters, sin detalle de producto | AP | Sí | No | No verificado |

**Listas oficiales**
- Plataformas autorizadas de Francia: https://www.impots.gouv.fr/je-consulte-la-liste-des-plateformes-agreees.
  - Página modificada el 23-11-2026.
  - El PDF principal (20-11-2026) tiene unos 159 operadores. Es un recuento aproximado hecho a partir del PDF.
  - Hay una segunda lista de 5 operadores pendientes de pruebas de interoperabilidad.
- Proveedores con certificación Peppol: https://peppol.org/members/peppol-certified-service-providers/ (actualizada el 25-11-2026).
- Formatos en Alemania:
  - ZUGFeRD 2.5.2 (FeRD): https://www.ferd-net.de/standards/zugferd.
  - XRechnung 3.0 (KoSIT): https://xeinkauf.de/xrechnung/. Según esa página, la 3.0 rige al menos hasta el 31-07-2027; la 4.0 se publicó en versión preliminar en sept 2026 y se espera la final a principios de la primavera de 2027.

## España (segundo plano hasta 2028)
- Información de la AEAT para productores de software Verifactu: https://sede.agenciatributaria.gob.es/Sede/iva/sistemas-informaticos-facturacion-verifactu.html (actualizada el 27-11-2026).
- La AEAT publica una aplicación gratuita.
- Plazo de adaptación: antes del 6-10-2028, según la nota de la AEAT sobre la ampliación del plazo.
- No hay lista de proveedores en esta comparativa.

## Qué significa para el servicio
1. La parte que el cliente no quiere aprender es **generar y validar** bien el XML/PDF. Las librerías abiertas son buenas, pero exigen conocer la norma.
2. El **envío** (Peppol en Alemania; plataforma autorizada en Francia) lo hace un proveedor acreditado. Jeremy no lo es ni pretende serlo: integra la API del proveedor que elija el cliente.
3. XRechnung 4.0 llega en 2027: es un buen argumento para el mantenimiento mensual (actualizar artefactos y volver a probar).
