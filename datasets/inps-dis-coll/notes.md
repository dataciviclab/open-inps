# inps_dis_coll — note

## Fonte

- Osservatori INPS **#397** (beneficiari) e **#398** (trattamenti) — DIS-COLL, copertura **2021-2025**.

## Struttura

- Clean: 22 righe, 8 colonne (`anno`, `dimensione`, `tipo_dato`, `sesso`, `n_trattamenti`, `giorni_teorici`, `giorni_pagati`, `importo_fonte`).
- Mart: `mart_dis_coll_nazionale` (20 righe, 7 colonne).

## Grano e chiave

- Clean: chiave `[anno, dimensione, tipo_dato, sesso]` unica; `not_null`: `[dimensione, tipo_dato]` (2 righe di totale con `anno`/`sesso` NULL).
- `mart_dis_coll_nazionale`: `[anno, tipo_dato, sesso]`.

## Qualità

- Null nel clean: `anno` 2, `sesso` 2 — sono due righe di totale senza anno (107.463 beneficiari e 110.932 trattamenti); il mart filtra `sesso IN ('Maschi','Femmine')` e quindi le esclude.
- Nessun valore null nel mart.

## Cautele

- Solo grana nazionale anno × sesso: i tagli territoriali/per età dell'API non sono additivi al totale nazionale (backend SAS) e non vengono estratti.
- `importo_fonte` (STOT_PAGSUM) non è validato come euro assoluti: usarlo solo per confronti relativi, non come importo di spesa.
- `tipo_dato` distingue beneficiari e trattamenti; il totale nazionale senza anno nel clean non va sommato ai dettagli.
- Complemento NASpI per co.co.co.: non sommarlo a NASpI.
