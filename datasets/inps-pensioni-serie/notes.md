# inps_pensioni_serie — note

## Fonte

- Osservatori INPS #390 (pensioni vigenti 1998-2026) e #376 (pensioni liquidate 1997-2025).

## Struttura

- Clean: 3602 righe, 10 colonne (`anno`, `dimensione`, `tipo_pensione`, `sesso`, `categoria`, `tipo_gestione`, `regione`, `n_pensioni`, `importo_medio_mensile_eur`, `eta_media`).
- Mart: `mart_pensioni_serie_categoria` (564 righe, 7 colonne), `mart_pensioni_serie_tipogest` (574 righe, 6 colonne), `mart_pensioni_serie_regione` (2320 righe, 6 colonne).

## Grano e chiave

- Clean: chiave `[anno, dimensione, tipo_pensione, sesso, categoria, tipo_gestione, regione]` unica nello snapshot; `not_null`: `[dimensione, tipo_pensione]`.
  - `mart_pensioni_serie_categoria`: chiave `[anno, tipo_pensione, sesso, categoria]`, `not_null`: `[anno, tipo_pensione, sesso, categoria]`.
  - `mart_pensioni_serie_tipogest`: chiave `[anno, tipo_pensione, sesso, tipo_gestione]`, `not_null`: `[anno, tipo_pensione, sesso, tipo_gestione]`.
  - `mart_pensioni_serie_regione`: chiave `[anno, tipo_pensione, sesso, regione]`, `not_null`: `[anno, tipo_pensione, sesso, regione]`.

## Qualità

- Null nel clean: `anno` 6, `sesso` 6, `categoria` 3022, `tipo_gestione` 2906, `regione` 1282, `n_pensioni` 138, `importo_medio_mensile_eur` 138, `eta_media` 138.
- Nessun valore null nei mart.

## Cautele

- `tipo_pensione` distingue vigente e liquidata; non sommare i due tipi.
- I tre mart (`categoria`, `tipogest`, `regione`) sono viste diverse per dimensione: non sommarli.
- Righe con misure NULL (138 su 3602) presenti nello snapshot: leggerle come mancanti, non come zero.
- Il 2026 è parziale (serie vigenti) e il 2025 è l'ultimo anno delle liquidate: attenzione al confronto tra anni.
- 6 righe del clean hanno `anno` NULL (totali pluriennali, es. 552.256.519 pensioni vigenti): non sommarle al clean; i mart filtrano sesso e misura.
