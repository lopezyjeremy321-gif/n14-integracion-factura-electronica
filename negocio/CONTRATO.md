# Contrato de servicios de integración de factura electrónica (BORRADOR)

> Borrador para revisión por un abogado antes de usarlo. No es asesoría legal. Los campos entre corchetes se completan con cada cliente.

**Partes:** Jeremy López, profesional independiente, República Dominicana («el Integrador»), y [CLIENTE], [país, n.º de registro] («el Cliente»).

## 1. Objeto
El Integrador conecta el sistema de facturación del Cliente ([Stripe / WooCommerce / ERP / código propio]) para que genere facturas electrónicas en formato [XRechnung UBL/CII | Factur-X] según la norma EN 16931. El trabajo incluye:
- validar cada documento con los artefactos oficiales publicados (CEN, KoSIT, FNFE-MPE);
- si se contrata, conectar la API del proveedor de envío que elija el Cliente.

El alcance concreto, el precio y el plazo están en el Anexo A (propuesta aceptada).

## 2. Lo que el Integrador NO es ni hace
- **No es asesor fiscal ni contable.**
  - No decide qué tipo o categoría de IVA aplica a cada operación, ni si una operación tiene inversión del sujeto pasivo, exención u otro régimen.
  - El Cliente lo determina con su asesor y se lo indica por escrito al Integrador.
- **No es productor de software de facturación ni proveedor de envío.**
  - No es una plataforma autorizada en Francia, ni un punto de acceso Peppol, ni un sistema Verifactu.
  - El envío a clientes o administraciones lo hace el proveedor que contrate el Cliente, con sus propias condiciones.
- **No promete que la integración cumpla toda la normativa aplicable.**
  - Entrega documentos que superan la validación técnica oficial vigente en la fecha de entrega, con el informe de pruebas.
  - Si las normas cambian (por ejemplo, XRechnung 4.0), las actualizaciones entran en el mantenimiento opcional o en un nuevo encargo.

## 3. Responsabilidades del Cliente
- Dar acceso a un entorno de pruebas (staging) y a datos de prueba o anonimizados. Nunca producción, salvo para el paso final acordado.
- Confirmar con su asesor fiscal los datos fiscales de cada caso: tipos de IVA, motivos de exención y referencias que exigen sus clientes, como la Leitweg-ID.
- Contratar y pagar al proveedor de envío, si lo usa, y aceptar sus términos.
- Revisar y aprobar las facturas de prueba antes de pasar a producción.

## 4. Entregables
- Código de la integración, en el repositorio del Cliente.
- Informe de pruebas: facturas probadas, resultado de la validación oficial y errores corregidos.
- Guía de operación: qué hacer si una factura no valida y cómo actualizar los artefactos.
- 30 días de garantía de corrección de defectos de la integración entregada. Se refiere solo a defectos del código entregado, no a cambios de normativa ni de alcance.

## 5. Precio y pago
- [US$ importe] según el Anexo A: 50 % al aceptar y 50 % a la entrega.
- Mantenimiento opcional: [US$ importe]/mes, cancelable con 30 días de aviso.
- Pago vía Creem u otro medio acordado.

## 6. Confidencialidad y datos
- El Integrador trata los datos del Cliente solo para este encargo.
- No los copia fuera de los entornos acordados.
- Borra sus copias al terminar y lo confirma por escrito.
- Si hay datos personales de la UE, se firma un acuerdo de encargo del tratamiento (art. 28 RGPD).

## 7. Límite de responsabilidad
La responsabilidad total del Integrador por este contrato se limita al importe pagado por el Cliente en los 12 meses anteriores al hecho. No responde de:
- sanciones derivadas de decisiones fiscales del Cliente;
- fallos del proveedor de envío;
- cambios normativos posteriores a la entrega.

## 8. Propiedad intelectual
- El código hecho a medida pasa al Cliente cuando este paga.
- Las librerías abiertas mantienen su licencia (MIT, BSD, Apache-2.0, EUPL-1.2, MPL-2.0).

## 9. Ley y jurisdicción
[A definir con el abogado.]

Firmas: ______________________ (Integrador) ______________________ (Cliente). Fecha: __________
