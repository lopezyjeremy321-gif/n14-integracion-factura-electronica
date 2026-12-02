# AGENTS.md · N14 Integración de factura electrónica

| Qué | Dónde / comando |
|---|---|
| Página | `python scripts/build_site.py` → `site/` (Vercel `n14-integracion-factura-electronica`, Root Directory `site`) |
| Calculadora (precios [inferencia]) | `integracion/alcance.py` y `web/alcance.js` (misma lógica; test con node) |
| Cifras de la prueba P9 | `integracion/prueba_p9.json` (copiadas de `pp09-api-factur-x/verificacion/evaluacion.json`) |
| Verificación | `PLAYWRIGHT_BROWSERS_PATH=D:/ClaudeBrain/cache/ms-playwright python scripts/verify_site.py` (puerto 4613) → `verificacion/resultados.json` |
| Pruebas | `python -m unittest discover -s tests -t .` |
| Python | el `.venv` de `pp09-api-factur-x` (playwright + axe) |

## Reglas
- **Prohibido sin aprobación de Jeremy:** enviar mensajes, publicar en Upwork/Contra/Workana, crear productos en Creem, registrarse en proveedores o sandboxes.
- Jeremy integra; no da asesoría fiscal, no es plataforma autorizada ni punto de acceso Peppol, ni software Verifactu.
- Fechas regulatorias: solo «confirmado» si se abrió la fuente oficial; si no, «a confirmar».
- Prospección: interés legítimo B2B, opt-out en cada mensaje, se respetan las bajas.
