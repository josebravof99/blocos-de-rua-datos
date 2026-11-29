# Revisión v1.1.9 (pendiente de publicación)

Esta revisión corrige problemas de formato detectados en una auditoría del consolidado. **No cambia el número de filas (4.889), las coordenadas ni los hexágonos.** Cada fila modificada lleva en «Observaciones / límites» una nota que empieza por «Revisión v1.1.9.».

## Horarios corregidos con la fuente original

| Fila CSV | Año | Bloco | Campo | Antes | Después | Evidencia |
| ---: | --- | --- | --- | --- | --- | --- |
| 838 | 2019 | Bloco Jah É | Dispersión | `20:00:18:00` | `20:00` | JSON G1, id 58: «20:00:18:00» para 04/03 y 10/03 |
| 1011 | 2019 | Bloco Jah É | Dispersión | `20:00:18:00` | `18:00` | Ídem; mismo orden que la concentración «15:00;14:00» |
| 965 | 2019 | Vou de Táxi | Dispersión | `20` | `20:00` | JSON G1, id 568: «20:00;20;00;20:00» (errata «20;00») |
| 1023 | 2019 | Vou de Táxi | Dispersión | `00` | `20:00` | Ídem |
| 3380 | 2025 | Cordão do Balaio do Canjico | Dispersión | `!8:00` | `18:00` | La Portaria Conjunta 1/2025 publica «!8:00» |
| 2340 | 2024 | Batucada de Nego Véio | Dispersión | `inho` | *(vacío)* | El PDF oficial de 2024 (fila 54) publica «inho», que no es interpretable |
| 134 | 2018 | Pilantragi | Concentración / dispersión | `13:30 (montagem às 12:00)` / `18:30 (desmontagem até às 19h30)` | `13:30` / `18:30` | El texto de montaje pasa a observaciones |
| 234 | 2018 | Moocalor, Meô! | Concentración | `14:00 (12:00 montagem)` | `14:00` | El texto de montaje pasa a observaciones |
| 3519 | 2026 | Perdi foi Tudo | Dispersión | *(vacío)* | `17:00` | Mapa oficial CarnavalSP 2026 (SRC-2026-GEO): fin 2026-02-07 17:00 |

## Ausencias y repeticiones documentadas (sin cambio de datos)

- **Filas 121 y 262 (2018):** el JSON G1 no informa la hora de dispersión.
- **Filas 807, 851, 905 (D-Rrete) y 918 (Plusamba), 2019:** el JSON G1 no informa el recorrido.
- **Filas 2980 y 2981 (Bloco do Jatobá, 2025-02-23):** la Portaria Conjunta 1/2025 publica dos filas con el mismo horario y recorridos distintos. Se conservan ambas.
- **Filas 216 y 221 (Agrada Gregos, 2018-02-10):** el JSON G1 contiene dos registros (ids 11 y 492) que comparten horario y recorrido y difieren en la concentración. Se conservan ambos.
- **ID en fuente repetido en 2019:** la fuente G1 asigna los ids 600 a 603 a dos blocos distintos cada uno. Las demás repeticiones de 2019 corresponden a un registro con varias fechas expandido en varias filas.

## Otros cambios

- **Precio en 2027:** los 780 registros pasan de vacío a «No informado en la fuente», como en 2023 y 2025. El anexo de preaprobación no publica información de acceso.
- **Codificación:** 1.328 observaciones tenían caracteres mal codificados («SÃ£o Paulo», «PompÃ©ia», «Acesso Ã Estação»). Ahora se leen correctamente («São Paulo», «Pompéia», «Acesso à Estação»). El cambio afecta al CSV, al Excel y a las notas del mapa.

## Archivos actualizados

`datos/blocos.csv`, `BlocosdeRuaData.xlsx` (hoja Consolidado) y `aplicacion/datos/mapa.sqlite.gz` (solo la columna `notes` de `points`).
