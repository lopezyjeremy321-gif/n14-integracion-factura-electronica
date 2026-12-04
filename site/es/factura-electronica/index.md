---
title: "Integración XRechnung y Factur-X para SaaS | Jeiperd"
description: "Conecto Stripe, WooCommerce, su ERP o código propio para emitir XRechnung y Factur-X validadas con las reglas EN 16931. Agende 15 minutos."
url: "https://n14-integracion-factura-electronica.vercel.app/es/factura-electronica/"
lang: "es"
updated: "2026-12-04"
---

## Para quién es

### SaaS en Stripe que factura a empresas alemanas

Sus clientes por encima de 800.000 € emiten factura electrónica desde 2027 y empiezan a pedir XRechnung o ZUGFeRD a sus proveedores.

### Software español que vende en Francia

Desde septiembre de 2026 todas las empresas francesas reciben factura electrónica; las pymes la emiten desde septiembre de 2027.

### Tienda WooCommerce B2B con clientes en la UE

Factur-X: un PDF que su cliente lee como siempre y su contabilidad importa sin teclear.

### Empresa que recibe facturas alemanas

Lectura, validación y propuesta de asiento automáticas, con aprobación humana antes de contabilizar.

## Qué hago y qué no

- Conectar su fuente de facturas con una librería abierta y probada (la de mi prueba P9 u otra de la comparativa)
- Validar cada factura con los artefactos oficiales EN 16931 y XRechnung antes de emitirla
- Conectar la API del punto de acceso Peppol o de la plataforma autorizada que usted contrate
- Entregar código, informe de pruebas y guía de operación en su repositorio

- Asesoría fiscal: su asesor decide tipos de IVA, exenciones e inversión del sujeto pasivo
- Ser plataforma autorizada en Francia, punto de acceso Peppol o software Verifactu
- Prometer que su empresa cumple toda la normativa: entrego documentos que pasan la validación técnica oficial vigente
- Tocar producción sin un entorno de pruebas aprobado antes

## La prueba técnica, con cifras medidas

Antes de venderlo lo construí y lo medí con los ejemplos oficiales y con errores sembrados a propósito:

**99/99**ejemplos oficiales CEN y KoSIT aceptados

**30/30**errores sembrados detectados con su regla

**12/12**conversiones CII ↔ UBL sin pérdida

**6/6**PDF Factur-X que pasan veraPDF PDF/A-3b

[Ver la API y los resultados (P9)](https://pp09-api-factur-x.vercel.app/es/)

## Calcule su alcance

Seis preguntas y verá el nivel, el precio y el plazo. No se envía nada: el botón abre un correo con sus respuestas, que sirven de base para el diagnóstico de 30 minutos.

Nivel—

Precio—

Plazo—

Mantenimiento (opcional)—

## Precios

### Esencial

**US$1.500** · 7 días

- Un formato de salida (XRechnung o Factur-X)
- Un sistema de origen con API (Stripe o su propio código)
- Hasta 500 facturas al mes
- Validación oficial antes de emitir y pruebas con 20 facturas reales anonimizadas

### Estándar

**US$2.500** · 12 días

- XRechnung y Factur-X (UBL y CII)
- WooCommerce o varios planes/monedas
- Notas de crédito
- Hasta 5.000 facturas al mes
- Pruebas con 50 facturas reales anonimizadas

### Completo

**US$4.000** · 18 días

- Todo lo del Estándar
- Conexión con el proveedor de envío que usted elija (punto de acceso Peppol o plataforma autorizada en Francia)
- ERP o más de 5.000 facturas al mes
- Reintentos, registro de envíos y alertas

Añadido: automatización de facturas recibidas (extraer, validar, proponer asiento, aprobación humana, enviar a contabilidad) +US$1.000 y +5 días. Mantenimiento opcional: US$150, 250 o 400 al mes, por ejemplo para actualizar a XRechnung 4.0 en 2027. Precios de apertura, a validar con los primeros clientes.

## Cómo trabajamos

- Diagnóstico de 30 minutos con el cuestionario (gratis).
- Propuesta con precio cerrado y lista de lo que usted aporta.
- Integración en su entorno de pruebas, con sus facturas reales anonimizadas.
- Informe de pruebas: cada factura validada con las reglas oficiales.
- Paso a producción cuando usted lo aprueba; 30 días de corrección de defectos.

## Herramientas que conozco (comparativa pública)

Investigación del 2 dic 2026 en las páginas oficiales de cada una. Usted elige el proveedor de envío; yo lo integro.

| Herramienta | Tipo | Notas |
| factur-x (Akretion) | Librería Python, BSD | Genera y lee Factur-X; la uso en P9 |
| Mustangproject | Librería Java, Apache-2.0 | ZUGFeRD, Factur-X, XRechnung; convierte CII→UBL |
| Validador KoSIT | Validador Java, Apache-2.0 | El de referencia para XRechnung |
| Storecove | API comercial, Peppol AP + plataforma autorizada FR | Sandbox de 30 días; precio no público |
| Invopop | API comercial, Peppol AP + plataforma autorizada FR | Plan Dev 0 €/mes, Pro 500 €/mes |
| B2Brouter | API y portal, Peppol AP + plataforma autorizada FR | Sandbox; portal desde 0 € |
| ecosio | Peppol AP + plataforma autorizada FR | Conectores ERP; precio no público |

[Comparativa completa con fuentes](https://n14-integracion-factura-electronica.vercel.app/docs/COMPARATIVA.md)

### A confirmar

- Formatos que acepta Alemania según el BMF (XRechnung; ZUGFeRD/Factur-X ≥ 2.0.1 sin MINIMUM ni BASIC-WL): la web del BMF dio error 503.
- Que Francia cite Factur-X por su nombre (impots.gouv.fr habla de «UBL, CII o mixto»).
- Peppol como canal obligatorio en Bélgica.
- Convalidación en el Congreso del RDL 43/2026 (Verifactu).

## Documentos

- [Cuestionario del diagnóstico (30 min)](https://n14-integracion-factura-electronica.vercel.app/docs/CUESTIONARIO.md)
- [Contrato (borrador)](https://n14-integracion-factura-electronica.vercel.app/docs/CONTRATO.md)
- [Comparativa de librerías, validadores y APIs (con fuentes)](https://n14-integracion-factura-electronica.vercel.app/docs/COMPARATIVA.md)
- [Mensajes para aliados (borradores)](https://n14-integracion-factura-electronica.vercel.app/docs/ALIANZAS.md)
- [Métricas y regla de corte](https://n14-integracion-factura-electronica.vercel.app/docs/METRICAS.md)

## Preguntas

### ¿Y Verifactu?

Está aplazado al 6 de octubre de 2028 (nota de la AEAT, RDL 43/2026, pendiente de convalidación). Es otro sistema. Si para entonces lo necesita, lo hablamos; hoy la prisa está en Alemania y Francia.

### ¿Por qué no contratar directamente una plataforma de facturación?

Puede, y para muchas pymes es lo mejor. Esto es para quien ya tiene su propio software o pasarela (Stripe, ERP) y necesita que de ahí salgan facturas válidas, o para conectar la API de esa plataforma.

### ¿Qué pasa con mis datos?

Trabajo en su entorno de pruebas con datos anonimizados. Lo que guarde se borra al terminar y lo confirmo por escrito; con datos personales de la UE firmamos un acuerdo de encargo del tratamiento.

### ¿En qué idioma trabajamos?

Español o inglés. Lo que ve su cliente final (el PDF) puede ir en alemán o francés.

### ¿Cuánto cuesta integrar factura electrónica XRechnung o Factur-X en un SaaS que cobra con Stripe?

El Esencial cuesta US$1.500: un formato, un sistema de origen con API como Stripe o su propio código, y hasta 500 facturas al mes. El Estándar cuesta US$2.500 y el Completo US$4.000; son precios cerrados de apertura, con 50 % al empezar y 50 % a la entrega.

### ¿Cuánto tarda una integración de XRechnung o Factur-X para una empresa de software?

El Esencial tarda 7 días, el Estándar 12 y el Completo 18; la automatización de facturas recibidas suma 5 días. El paso a producción es cuando usted lo aprueba, con 30 días de corrección de defectos después.

### ¿Pueden conectar mi facturación con un punto de acceso Peppol o una plataforma autorizada en Francia?

Sí, el nivel Completo conecta el proveedor de envío que usted elija, con reintentos, registro de envíos y alertas. Integro su API; yo no soy punto de acceso Peppol ni plataforma autorizada.

### ¿Cómo sé que mis facturas electrónicas pasarán la validación antes de llegar a clientes alemanes o franceses?

Cada factura se valida con los artefactos oficiales EN 16931 y XRechnung antes de emitirla, y recibe un informe de pruebas. En la prueba técnica P9 se aceptaron 99 de 99 ejemplos oficiales CEN y KoSIT y se detectaron 30 de 30 errores sembrados.

### ¿La integración de factura electrónica decide los tipos de IVA y la inversión del sujeto pasivo?

No. Los tipos de IVA, las exenciones y la inversión del sujeto pasivo los decide su asesor fiscal, y esto no es asesoría legal ni fiscal. Lo que entrego son documentos que pasan la validación técnica oficial vigente.

### ¿Cuánto cuesta el mantenimiento de la factura electrónica, por ejemplo para pasar a XRechnung 4.0 en 2027?

El mantenimiento opcional cuesta US$150, 250 o 400 al mes, por ejemplo para actualizar a XRechnung 4.0, cuya versión final está prevista a principios de la primavera de 2027.

### ¿Qué diferencia hay entre XRechnung y Factur-X para facturar a clientes alemanes o franceses?

XRechnung es una factura electrónica solo en XML basada en EN 16931, en sintaxis UBL o CII. Factur-X es híbrida: un PDF/A-3 que una persona lee, con XML CII dentro que el software contable importa. El nivel Estándar genera ambas.

### ¿Una factura en PDF enviada por correo sigue valiendo como factura electrónica en Alemania?

En general no: aquí factura electrónica es un formato estructurado que el software procesa, como XRechnung o ZUGFeRD/Factur-X, y un PDF normal no lo es. Confirme su caso con su asesor fiscal; esto no es asesoría legal ni fiscal.

### ¿Desde cuándo tienen que emitir facturas electrónicas B2B las empresas alemanas?

Según la fuente oficial leída el 2 de diciembre de 2026: todas deben poder recibirlas desde el 1 de enero de 2025, emitir es obligatorio desde el 1 de enero de 2027 por encima de 800.000 EUR de facturación y para todas desde el 1 de enero de 2028. No es asesoría legal.

### ¿Cuándo tienen que emitir factura electrónica las pymes y microempresas en Francia?

Desde el 1 de septiembre de 2027, según el calendario de esta página. Desde el 1 de septiembre de 2026 todas las empresas francesas reciben y las grandes y medianas emiten. Fechas leídas en la fuente oficial el 2 de diciembre de 2026; no es asesoría legal.

### ¿Es obligatoria la factura electrónica B2B en Bélgica y tiene que ir por Peppol?

La factura electrónica B2B en Bélgica figura como obligatoria desde el 1 de enero de 2026. Que Peppol sea el canal obligatorio sigue marcado como pendiente de confirmar, así que verifíquelo con su asesor.

### ¿Qué es ViDA y cuándo empieza el reporte digital transfronterizo en la UE?

ViDA (el IVA en la era digital) es el paquete europeo que trae el reporte digital de operaciones B2B transfronterizas, previsto aquí para el 1 de julio de 2030. Queda lejos; hoy el trabajo está en Alemania y Francia.

### ¿Qué es la norma EN 16931 y por qué importa para mis facturas?

EN 16931 es la norma europea que define los datos básicos de una factura electrónica. XRechnung y Factur-X se basan en ella, por eso cada factura que genero se valida con las reglas oficiales EN 16931 antes de emitirse.

### ¿Qué diferencia hay entre la sintaxis UBL y CII en factura electrónica?

Son dos sintaxis XML admitidas por EN 16931 que llevan los mismos datos con distinta estructura. El Estándar cubre las dos, y en la prueba P9 las 12 conversiones de CII a UBL fueron sin pérdidas.

### ¿Qué perfiles de ZUGFeRD o Factur-X acepta Alemania como factura electrónica?

Según lo publicado, ZUGFeRD/Factur-X 2.0.1 o posterior sin los perfiles MINIMUM y BASIC-WL, pero sigue pendiente de confirmar porque la web del BMF dio error al consultarla. Confírmelo con su asesor.

### ¿ZUGFeRD y Factur-X son lo mismo?

En sus versiones actuales son el nombre alemán y el francés del mismo formato híbrido PDF más XML, así que un archivo sirve para ambos mercados. Si un cliente alemán pide ZUGFeRD, confirme qué perfil necesita.

### ¿Qué es la Leitweg-ID y la necesito en mis facturas XRechnung?

La Leitweg-ID es una referencia de enrutamiento que exigen los organismos públicos alemanes en las facturas que reciben. Se la da su cliente y usted confirma qué referencias pide cada uno; yo la llevo al campo correcto de la factura.

### ¿Qué es Peppol y necesito mi propio punto de acceso para enviar facturas?

Peppol es una red en la que emisor y receptor intercambian facturas a través de proveedores de punto de acceso. No necesita tener uno propio: contrata un proveedor y, en el nivel Completo, conecto su API a su facturación.

### ¿Qué es una plataforma autorizada para la factura electrónica en Francia?

Es una plataforma autorizada por la administración tributaria francesa para transmitir facturas electrónicas y sus datos dentro de la reforma francesa. Integro la API de la que usted elija; yo no soy una ni transmito facturas.

### ¿Puedo seguir cobrando con Stripe y enviar XRechnung o Factur-X?

Sí. Sus facturas se siguen creando en Stripe; la integración las lee por API, genera la factura electrónica y la valida antes de que salga. Stripe como origen entra en el nivel Esencial.

### ¿Pueden añadir Factur-X a una tienda WooCommerce B2B?

Sí. WooCommerce como origen está en el nivel Estándar, US$2.500 y 12 días, que además cubre los dos formatos, notas de crédito y hasta 5.000 facturas al mes.

### ¿Pueden generar facturas electrónicas desde un ERP como Odoo o SAP Business One?

Sí. Un ERP como origen entra en el nivel Completo, US$4.000 y 18 días, que también incluye conectar su proveedor de envío con reintentos, registro de envíos y alertas.

### ¿Qué pasa si mi empresa emite más de 5.000 facturas al mes?

Más de 5.000 facturas al mes va en el nivel Completo, de US$4.000. El Esencial cubre hasta 500 al mes y el Estándar hasta 5.000.

### ¿Las notas de crédito entran en la integración de factura electrónica?

Las notas de crédito se incluyen desde el nivel Estándar. El Esencial cubre solo facturas, en un formato y desde un sistema de origen con API.

### ¿La integración admite varios planes, monedas o tipos de IVA en una misma factura?

Varios planes o monedas forman parte del nivel Estándar. La integración puede llevar varios tipos de IVA, pero qué tipo corresponde a cada línea lo decide su asesor fiscal, no yo.

### ¿Con cuántas facturas reales se prueba antes de pasar a producción?

El Esencial se prueba con 20 facturas reales anonimizadas y el Estándar con 50, todas validadas con las reglas oficiales. Usted revisa y aprueba las facturas de prueba antes de tocar producción.

### ¿Cómo se paga el proyecto de factura electrónica y puedo pagar el anticipo en línea?

Se paga 50 % al empezar y 50 % a la entrega. Los anticipos son US$750 para el Esencial, US$1.250 para el Estándar y US$2.000 para el Completo con el pago de Creem, que actúa como comerciante registrado y gestiona impuestos y facturas.

### ¿Cuánto cuesta automatizar las facturas XRechnung que recibo de proveedores alemanes?

El complemento de facturas recibidas cuesta US$1.000 y suma 5 días. Extrae los datos, valida la factura, propone el asiento contable, espera la aprobación de una persona y luego la envía a su contabilidad.

### ¿Las facturas recibidas se contabilizan solas sin que nadie las revise?

No. La automatización propone el asiento y una persona de su equipo lo aprueba antes de que se contabilice.

### ¿El diagnóstico de 30 minutos es gratis y qué obtengo de él?

Sí, es gratis. Antes rellena un cuestionario breve, y sale con el nivel, un precio cerrado, el plazo y la lista de lo que debe aportar. En la llamada no se da asesoría fiscal.

### ¿Qué tengo que aportar para una integración de XRechnung o Factur-X?

Un entorno de pruebas, datos de prueba o anonimizados, la confirmación escrita de su asesor fiscal sobre el IVA y las referencias de cada caso, el contrato con su proveedor de envío si lo usa, y la aprobación de las facturas de prueba.

### ¿Necesitan acceso a nuestro sistema de facturación en producción?

No. Todo el trabajo se hace en un entorno de pruebas aprobado con datos anonimizados; producción solo se toca en el paso final acordado, cuando usted lo aprueba.

### ¿Qué recibo exactamente al terminar la integración?

El código de la integración en su propio repositorio, un informe de pruebas con cada factura validada con las reglas oficiales y los errores corregidos, y una guía de operación.

### ¿De quién es el código de factura electrónica cuando termina el proyecto?

El código hecho a medida pasa a ser suyo cuando lo paga, según el borrador de contrato. Las librerías abiertas que usa mantienen su propia licencia, como MIT, BSD o Apache-2.0.

### ¿Qué librerías de código abierto usan para generar XRechnung y Factur-X?

Depende del proyecto: factur-x de Akretion (Python, BSD) se usó en la prueba P9, Mustangproject (Java, Apache-2.0) trabaja ZUGFeRD, Factur-X y XRechnung, y el validador KoSIT revisa XRechnung.

### ¿Qué es el validador KoSIT y para qué se usa?

Es el validador de referencia para XRechnung, una herramienta Java de código abierto con licencia Apache-2.0. Pasarlo con los artefactos oficiales antes de emitir detecta errores de reglas antes de que el sistema de su cliente rechace la factura.

### ¿Con qué proveedores de Peppol o de API de factura electrónica pueden integrar?

Usted elige; la comparativa pública incluye Storecove, Invopop, B2Brouter y ecosio, todos listados como punto de acceso Peppol y plataforma autorizada en Francia. Integro la API del que escoja.

### ¿La suscripción a Peppol o a la plataforma autorizada está incluida en el precio?

No. Usted contrata y paga directamente al proveedor de envío y acepta sus condiciones. Mi precio cubre conectar su API a su facturación.

### ¿Qué pasa si una factura electrónica no pasa la validación después de salir a producción?

La guía de operación explica qué hacer cuando una factura no valida y cómo actualizar los artefactos. En el nivel Completo, el envío tiene reintentos, registro de envíos y alertas.

### ¿Qué cubren los 30 días de corrección de defectos después de producción?

Los defectos del código de integración que entregué. Los cambios de normativa, como una nueva versión de XRechnung, o de alcance no entran; van al mantenimiento opcional o a un nuevo encargo.

### ¿Qué pasa con mi integración si cambian las reglas de factura electrónica después de la entrega?

Las facturas entregadas pasan la validación técnica oficial vigente en la fecha de entrega. Los cambios posteriores se cubren con el mantenimiento opcional o con un nuevo encargo.

### ¿Puedo cancelar el mantenimiento mensual de factura electrónica?

Sí. Según el borrador de contrato, el mantenimiento se cancela con 30 días de aviso.

### ¿Los PDF de Factur-X son archivos PDF/A-3 válidos?

En la prueba técnica P9, 6 de 6 PDF de Factur-X pasaron la validación de veraPDF para PDF/A-3b, el formato PDF de archivo en el que se basa Factur-X.

### ¿La prueba P9 es un proyecto de un cliente real?

No. P9 es una prueba técnica que construí antes de vender el servicio, medida con ejemplos oficiales CEN y KoSIT y con errores sembrados a propósito. Su API y resultados son públicos.

### ¿Qué significa detectar 30 de 30 errores sembrados?

Introduje a propósito 30 errores en facturas de prueba y la validación marcó cada uno con la regla correcta. Muestra que las comprobaciones funcionan antes de que salga una factura real.

### ¿Necesito XRechnung o Factur-X si solo vendo a consumidores finales?

Los plazos de esta página son de facturación B2B, y el diagnóstico pregunta si vende B2B, B2G o B2C. Si una obligación le aplica lo confirma su asesor fiscal; esto no es asesoría legal.

### ¿El precio es cerrado o se cobra por horas?

Cerrado. Tras el diagnóstico recibe una propuesta con precio cerrado y la lista de lo que aporta. Los precios actuales son de apertura, a validar con los primeros clientes.

### ¿Dónde están ubicados y en qué zona horaria trabajan?

Soy Jeremy López, de Jeiperd Solutions, en República Dominicana, y trabajo en UTC-4.

### ¿La calculadora de alcance de esta página envía o guarda mis respuestas?

No. Las seis preguntas muestran nivel, precio y plazo en su navegador, y el botón abre un correo con sus respuestas; la página no envía ni guarda nada.

### ¿Su responsabilidad está limitada si algo sale mal con las facturas electrónicas?

Sí. En el borrador de contrato la responsabilidad se limita a lo pagado en los 12 meses anteriores, y no cubre sanciones por decisiones fiscales suyas, fallos del proveedor de envío ni cambios normativos posteriores a la entrega.

## Contratar

Pago seguro con Creem (comercio registrado: se ocupa de impuestos y facturas). Lo marcado «50% deposit» se paga dos veces: al empezar y a la entrega. Lo que va con presupuesto a medida se paga con un enlace que va con su presupuesto.

- [Factur-X/XRechnung integration · Essential · 50% deposit · US$750](https://www.creem.io/payment/prod_6CdLkC7EVCDQvh8gEVMTxu)
- [Factur-X/XRechnung integration · Standard · 50% deposit · US$1.250](https://www.creem.io/payment/prod_18Pk2PFRlbkzoj2PIBTzUO)
- [Factur-X/XRechnung integration · Complete · 50% deposit · US$2.000](https://www.creem.io/payment/prod_EZDaPwmi4igv4eJljXdTK)
- [Inbound invoice automation add-on · US$1.000](https://www.creem.io/payment/prod_4rcpXDVMMrskMD9h2Yn82k)
- [E-invoicing maintenance · Basic · US$150/mes](https://www.creem.io/payment/prod_6eSWtmk1frVICZ9KdH2kps)
- [E-invoicing maintenance · Standard · US$250/mes](https://www.creem.io/payment/prod_qtu5mmLg9E3nuP02H2srV)
- [E-invoicing maintenance · Complete · US$400/mes](https://www.creem.io/payment/prod_7IlhZ2TqUsndYDbtgDLyOg)

## Contacto

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com) · [Agenda 15 minutos](https://cal.com/viralclip-studio/15min)
