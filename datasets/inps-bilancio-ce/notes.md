# inps_bilancio_ce — note

## Fonte

- Open data CKAN INPS — Conto Economico generale + GIAS, file 2023-2024 con comparative 2022, importi in euro (fonte iniettata dal toolkit).

## Struttura

- Clean: 615 righe, 4 colonne (`anno`, `fonte`, `voce`, `importo_eur`).
- Mart: `mart_ce_voci` (615 righe, 5 colonne), `mart_ce_aggregati` (27 righe, 3 colonne), `mart_ce_confronto_fonti` (358 righe, 4 colonne).

## Grano e chiave

- Clean: chiave `[anno, fonte, voce, importo_eur]` unica nello snapshot; `not_null`: `[anno, fonte, voce, importo_eur]`.
  - `mart_ce_voci`: chiave `[anno, fonte, voce, importo_eur]`, `not_null`: `[anno, fonte, voce, importo_eur]`.
  - `mart_ce_aggregati`: chiave `[anno, voce]`, `not_null`: `[anno, voce]`.
  - `mart_ce_confronto_fonti`: chiave `[anno, voce, importo_generale_eur, importo_gias_eur]`, `not_null`: `[anno, voce]`.

## Qualità

- Nessun valore null nel clean.
- Null in `mart_ce_confronto_fonti`: `importo_generale_eur` 62, `importo_gias_eur` 37.

## Cautele

- `voce` non è unica per `(anno, fonte)`: nei dati ci sono 5 gruppi con la stessa voce e importi diversi (es. voci GIAS duplicate o a zero). La chiave include `importo_eur`.
- `mart_ce_confronto_fonti` fa FULL OUTER JOIN su `anno`+`voce`: anche lui può avere più righe per `(anno, voce)` (5 gruppi) e importi NULL quando manca una delle fonti (62 generale, 37 GIAS).
- `importo_eur` ha segno (uscite negative); `mart_ce_aggregati` riguarda solo la fonte `generale`.
