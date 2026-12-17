# inps_dis_coll — note

## Fonte

- Osservatori INPS #397 (beneficiari) e #398 (trattamenti) — DIS-COLL, copertura 2020-2024.

## Struttura

- Clean: 22 righe, 8 colonne (`anno`, `dimensione`, `tipo_dato`, `sesso`, `n_trattamenti`, `giorni_teorici`, `giorni_pagati`, `importo_fonte`).
- Mart: `mart_dis_coll_nazionale` (20 righe, 7 colonne).

## Grano e chiave

- Clean: chiave `[anno, dimensione, tipo_dato, sesso]` unica nello snapshot; `not_null`: `[dimensione, tipo_dato]`.
  - `mart_dis_coll_nazionale`: chiave `[anno, tipo_dato, sesso]`, `not_null`: `[anno, tipo_dato, sesso]`.

## Qualità

- Null nel clean: `anno` 2, `sesso` 2.
- Nessun valore null nei mart.

## Cautele

- Solo grana nazionale anno × sesso: i tagli territoriali/per età dell'API non sono additivi al totale nazionale (backend SAS) e non vengono estratti.
- `importo_fonte` (STOT_PAGSUM) non è validato come euro assoluti: usarlo solo per confronti relativi, non come importo di spesa.
- `tipo_dato` distingue beneficiari e trattamenti; alcune righe hanno `anno` o `sesso` NULL nello snapshot (totali/righe non assegnate) e la chiave li include come gruppo.
- Complemento NASpI per co.co.co.: non sommarlo a NASpI.
