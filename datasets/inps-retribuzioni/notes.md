# inps_retribuzioni — note

## Fonte

- Osservatori INPS #347 (2014-2018), #492 (2019-2024) e #525 (2025) — retribuzioni del lavoro privato per regione, età e sezione ATECO (2007 fino al 2024, ATECO 2025 dal 2025).

## Struttura

- Clean: 890 righe, 14 colonne (`anno`, `fonte`, `dimensione`, `sesso`, `regione`, `classe_eta`, `settore_label`, `settore_codice`, `settore_nace`, `n_lavoratori`, `retribuzione_totale`, `settimane_retribuite`, `settimane_utili`, `giornate_retribuite`).
- Mart: `mart_retribuzioni_regione` (504 righe, 11 colonne), `mart_retribuzioni_eta` (154 righe, 11 colonne), `mart_retribuzioni_settore` (217 righe, 12 colonne).

## Grano e chiave

- Clean: chiave `[anno, fonte, dimensione, sesso, regione, classe_eta, settore_label]` unica nello snapshot; `not_null`: `[anno, n_lavoratori, retribuzione_totale, fonte, dimensione]`.
  - `mart_retribuzioni_regione`: chiave `[anno, fonte, sesso, regione]`, `not_null`: `[anno, fonte, sesso, regione]`.
  - `mart_retribuzioni_eta`: chiave `[anno, fonte, sesso, classe_eta]`, `not_null`: `[anno, fonte, sesso, classe_eta]`.
  - `mart_retribuzioni_settore`: chiave `[anno, fonte, settore_codice, settore_nace, settore_label]`, `not_null`: `[anno, fonte, settore_codice, settore_nace, settore_label]`.

## Qualità

- Null nel clean: `sesso` 218, `regione` 386, `classe_eta` 722, `settore_label` 672, `settore_codice` 673, `settore_nace` 673.
- Nessun valore null nei mart.

## Cautele

- `retribuzione_totale` è la retribuzione annua in euro (RRSUM); `settimane_retribuite` e `settimane_utili` sono settimane, non unità lavorative (le vecchie colonne mislabel sono state rimosse nel 2026-10, vedi README).
- `fonte` distingue i tre osservatori (347/492/525): non sommare anni con fonti diverse senza tenere conto del cambio ATECO 2007 → 2025.
- I tre mart (regione, età, settore) sono viste diverse: non sommarli.
- Il mapping ATECO a `settore_codice`/`settore_nace` usa parole chiave con catch-all `S`/`Altri servizi`; `settore_label` conserva l'etichetta originale.
