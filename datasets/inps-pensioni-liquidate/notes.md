# inps_pensioni_liquidate — note

## Fonte

- Osservatorio INPS #370 — nuove pensioni liquidate 2021-2025, per sesso, classe d'importo e regione.

## Struttura

- Clean: 470 righe, 7 colonne (`anno`, `dimensione`, `sesso`, `classe_importo`, `regione`, `n_pensioni`, `importo_medio_mensile_eur`).
- Mart: `mart_liquidate_importo` (160 righe, 5 colonne), `mart_liquidate_regione` (200 righe, 5 colonne).

## Grano e chiave

- Clean: chiave `[anno, dimensione, sesso, classe_importo, regione]` unica nello snapshot; `not_null`: `[anno, dimensione, sesso]`.
  - `mart_liquidate_importo`: chiave `[anno, sesso, chiave]`, `not_null`: `[anno, sesso, chiave]`.
  - `mart_liquidate_regione`: chiave `[anno, sesso, chiave]`, `not_null`: `[anno, sesso, chiave]`.

## Qualità

- Null nel clean: `classe_importo` 300, `regione` 170.
- Nessun valore null nei mart.

## Cautele

- I due mart (`importo`, `regione`) sono viste diverse della stessa popolazione: non sommarli.
- `dimensione` distingue le viste (importo vs regione); `classe_importo` e `regione` sono NULL fuori dalla propria vista.
- Le nuove pensioni liquidate per anno non sono lo stock vigente: usare `inps_pensioni_vigenti` per lo stock e non sommare i due dataset.
