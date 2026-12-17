# inps_cig — note

## Fonte

- Osservatorio INPS #512 — CIG ore autorizzate, copertura 2023-2026, via API JSON.

## Struttura

- Clean: 385 righe, 7 colonne (`anno`, `dimensione`, `gestione`, `ramo`, `regione`, `mese`, `oretot`).
- Mart: `mart_cig_regione` (320 righe, 4 colonne), `mart_cig_ramo` (20 righe, 3 colonne), `mart_cig_mensile` (45 righe, 3 colonne).

## Grano e chiave

- Clean: chiave `[anno, dimensione, gestione, ramo, regione, mese]` unica nello snapshot; `not_null`: `[anno, dimensione]`.
  - `mart_cig_regione`: chiave `[anno, regione, gestione]`, `not_null`: `[anno, regione, gestione]`.
  - `mart_cig_ramo`: chiave `[anno, ramo]`, `not_null`: `[anno, ramo]`.
  - `mart_cig_mensile`: chiave `[anno, mese]`, `not_null`: `[anno, mese]`.

## Qualità

- Null nel clean: `gestione` 65, `ramo` 365, `regione` 65, `mese` 340, `oretot` 44.
- Null in `mart_cig_regione`: `oretot` 43.
- Null in `mart_cig_ramo`: `oretot` 1.

## Cautele

- `dimensione` distingue le viste (anno-regione-gestione, anno-ramo, anno-mese): i mart filtrano la vista corrispondente e non vanno sommati tra loro.
- `oretot` è NULL su alcune righe (43 in regione, 1 in ramo nello snapshot): non trattarlo come zero.
- `gestione`, `ramo`, `regione`, `mese` sono NULL nelle viste che non li usano.
