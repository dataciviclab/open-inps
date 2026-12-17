# inps_naspi — note

## Fonte

- Osservatori INPS #395 (beneficiari) e #396 (trattamenti) — NASpI, copertura 2020-2024.

## Struttura

- Clean: 550 righe, 8 colonne (`anno`, `dimensione`, `fonte`, `sesso`, `regione`, `classe_eta`, `durata_mesi`, `n_beneficiari`).
- Mart: `mart_naspi_regione` (200 righe, 4 colonne), `mart_naspi_eta` (90 righe, 4 colonne), `mart_naspi_durata` (240 righe, 4 colonne).

## Grano e chiave

- Clean: chiave `[anno, dimensione, fonte, sesso, regione, classe_eta, durata_mesi]` unica nello snapshot; `not_null`: `[anno, dimensione, fonte, sesso]`.
  - `mart_naspi_regione`: chiave `[anno, sesso, regione]`, `not_null`: `[anno, sesso, regione]`.
  - `mart_naspi_eta`: chiave `[anno, sesso, classe_eta]`, `not_null`: `[anno, sesso, classe_eta]`.
  - `mart_naspi_durata`: chiave `[anno, sesso, durata_mesi]`, `not_null`: `[anno, sesso, durata_mesi]`.

## Qualità

- Null nel clean: `regione` 350, `classe_eta` 450, `durata_mesi` 300.
- Nessun valore null nei mart.

## Cautele

- I mart separano tre viste: beneficiari per regione, beneficiari per età, trattamenti per durata teorica; non sommarle tra loro.
- `fonte` distingue i due osservatori (395/396) e `dimensione` la vista; i mart filtrano la vista dedicata.
- `regione`, `classe_eta`, `durata_mesi` sono NULL fuori dalla vista corrispondente.
