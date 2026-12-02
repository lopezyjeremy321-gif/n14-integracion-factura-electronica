# Métricas, KPI y regla de corte

## KPI a 90 días (desde que Jeremy apruebe precios y textos)
- **2 aliados activos** (agencias o gestorías que hayan enviado al menos un caso) **o 2 proyectos pagados**.

## Embudo (se lleva en `CRM.csv`)
| Métrica | Cómo se mide | Objetivo semanal [inferencia] |
|---|---|---|
| Prospectos cualificados | Filas nuevas con evidencia pública (URL) | 15 |
| Mensajes enviados (con aprobación de Jeremy) | `etapa` = contactado | 10 |
| Respuestas | `etapa` = respondió | 2 |
| Diagnósticos de 30 min | `etapa` = diagnóstico | 1 |
| Propuestas | `etapa` = propuesta | — |
| Ganados | `etapa` = ganado | — |
| Bajas (opt-out) | `etapa` = baja | se respetan siempre |

## Regla de corte
- **A los 90 días:** si no hay 2 aliados ni 2 proyectos, se para la prospección en frío. El servicio queda como página y como complemento de otros servicios.
- **A los 45 días:** si las respuestas son menos del 5 % de los mensajes, se cambia el segmento (por ejemplo, de SaaS a agencias) antes de insistir.
