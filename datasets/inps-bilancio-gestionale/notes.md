# inps_bilancio_gestionale — note

## Fonte

- Open data CKAN INPS — Rendiconto gestionale 2023-2024: capitoli di entrata (accertato/riscosso) e uscita (impegnato/pagato), previsioni e residui; numeri già DOUBLE (`decimal=,`).

## Struttura

- Clean: 1897 righe, 12 colonne (`anno`, `tipo`, `codice`, `denominazione`, `previsioni_iniziali_eur`, `previsioni_definitive_eur`, `importo_esercizio_eur`, `residui_iniziali_eur`, `residui_totali_eur`, `previsioni_cassa_eur`, `incassi_pagamenti_eur`, `residui_finali_eur`).
- Mart: `mart_rg_top_entrate` (786 righe, 7 colonne), `mart_rg_top_uscite` (672 righe, 7 colonne), `mart_rg_contributi_lavoratori` (62 righe, 6 colonne), `mart_rg_incentivi` (102 righe, 7 colonne).

## Grano e chiave

- Clean: chiave `[anno, tipo, codice]` unica nello snapshot; `not_null`: `[anno, tipo, codice]`.
  - `mart_rg_top_entrate`: chiave `[anno, codice]`, `not_null`: `[anno, codice]`.
  - `mart_rg_top_uscite`: chiave `[anno, codice]`, `not_null`: `[anno, codice]`.
  - `mart_rg_contributi_lavoratori`: chiave `[anno, codice]`, `not_null`: `[anno, codice]`.
  - `mart_rg_incentivi`: chiave `[anno, codice]`, `not_null`: `[anno, codice]`.

## Qualità

- Nessun valore null nel clean.
- Nessun valore null nei mart.

## Cautele

- `tipo` distingue entrata e uscita; non sommare i due lati senza criterio.
- `mart_rg_incentivi` copre solo i capitoli di uscita e assegna la famiglia con parole chiave sul titolo (classificazione operativa, non giuridica): un titolo nuovo senza keyword finisce in "Altre misure". Il totale non include le minori entrate contributive (33,6 mld nel 2024 contro 40,7 mld del focus INPS, vedi README).
