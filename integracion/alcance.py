"""Calculadora de alcance y precio de la integración Factur-X / XRechnung. Misma lógica en web/alcance.js (test con node).
TODOS los precios son [inferencia] dentro del rango de la lista auditada (US$1.500–4.000 por integración): Jeremy debe aprobarlos."""

import math
import re

NUM = re.compile(r"\s*([+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?)")
NIVELES = {
    "esencial": {"precio": 1500, "dias": 7, "nombre": {"es": "Esencial", "en": "Essential"},
                 "incluye": {"es": ["Un formato de salida (XRechnung o Factur-X)", "Un sistema de origen con API (Stripe o su propio código)",
                                    "Hasta 500 facturas al mes", "Validación oficial antes de emitir y pruebas con 20 facturas reales anonimizadas"],
                             "en": ["One output format (XRechnung or Factur-X)", "One source system with an API (Stripe or your own code)",
                                    "Up to 500 invoices a month", "Official validation before issuing and tests with 20 real anonymised invoices"]}},
    "estandar": {"precio": 2500, "dias": 12, "nombre": {"es": "Estándar", "en": "Standard"},
                 "incluye": {"es": ["XRechnung y Factur-X (UBL y CII)", "WooCommerce o varios planes/monedas", "Notas de crédito",
                                    "Hasta 5.000 facturas al mes", "Pruebas con 50 facturas reales anonimizadas"],
                             "en": ["XRechnung and Factur-X (UBL and CII)", "WooCommerce or several plans/currencies", "Credit notes",
                                    "Up to 5,000 invoices a month", "Tests with 50 real anonymised invoices"]}},
    "completo": {"precio": 4000, "dias": 18, "nombre": {"es": "Completo", "en": "Complete"},
                 "incluye": {"es": ["Todo lo del Estándar", "Conexión con el proveedor de envío que usted elija (punto de acceso Peppol o plataforma autorizada en Francia)",
                                    "ERP o más de 5.000 facturas al mes", "Reintentos, registro de envíos y alertas"],
                             "en": ["Everything in Standard", "Connection to the transmission provider you choose (Peppol access point or French approved platform)",
                                    "ERP or more than 5,000 invoices a month", "Retries, delivery log and alerts"]}},
}
ENTRANTES = 1000          # automatización de facturas recibidas (extraer, validar, proponer asiento, aprobación humana)
DIAS_ENTRANTES = 5
MANTENIMIENTO = {"base": 150, "envio": 250, "entrantes": 400}   # US$/mes, opcional
FORMATOS = ("xrechnung", "facturx", "ambos")
ORIGENES = ("stripe", "propio", "woocommerce", "erp")


def configurar(formatos="xrechnung", origen="stripe", volumen=100, notas_credito=False, envio=False, entrantes=False) -> dict:
    m = NUM.match(str(volumen))           # como parseFloat de JS: toma el número del principio
    x = float(m.group(1)) if m else 0.0
    v = max(0, int(x)) if math.isfinite(x) else 0
    formatos = formatos if formatos in FORMATOS else "xrechnung"
    origen = origen if origen in ORIGENES else "stripe"
    if envio or v > 5000 or origen == "erp":
        nivel = "completo"
    elif formatos == "ambos" or origen == "woocommerce" or notas_credito or v > 500:
        nivel = "estandar"
    else:
        nivel = "esencial"
    n = NIVELES[nivel]
    return {"nivel": nivel, "precio": n["precio"] + (ENTRANTES if entrantes else 0), "dias": n["dias"] + (DIAS_ENTRANTES if entrantes else 0),
            "mantenimiento": MANTENIMIENTO["entrantes"] if entrantes else MANTENIMIENTO["envio"] if envio else MANTENIMIENTO["base"]}
