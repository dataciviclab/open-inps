# inps_flussi_settore — note

## Fonte

- Osservatori INPS #407/#406 (NACE Rev.2, 2014-2024) e #528/#530 (NACE Rev.2.1, 2025-2026) — assunzioni e cessazioni per settore.

## Struttura

- Clean: 9241 righe, 11 colonne (`anno`, `dimensione`, `flusso`, `nace_class`, `sesso`, `settore_codice`, `settore_nace`, `settore_label_api`, `regione`, `tipo_flusso`, `n_rapporti`).
- Mart: `mart_flussi_settore` (2656 righe, 8 colonne), `mart_flussi_settore_regione` (5433 righe, 7 colonne).

## Grano e chiave

- Clean: chiave `[anno, dimensione, flusso, nace_class, sesso, settore_label_api, regione, tipo_flusso]` unica nello snapshot; `not_null`: `[dimensione, flusso, nace_class]`.
  - `mart_flussi_settore`: chiave `[anno, flusso, nace_class, sesso, settore_codice, settore_nace, tipo_flusso]`, `not_null`: `[anno, flusso, nace_class, sesso, settore_codice, settore_nace, tipo_flusso]`.
  - `mart_flussi_settore_regione`: chiave `[anno, flusso, nace_class, settore_codice, settore_nace, regione]`, `not_null`: `[anno, flusso, nace_class, settore_codice, settore_nace, regione]`.

## Qualità

- Null nel clean: `anno` 32, `sesso` 5545, `settore_codice` 136, `settore_nace` 136, `settore_label_api` 32, `regione` 3728, `tipo_flusso` 5517, `n_rapporti` 472.
- Nessun valore null nei mart.

## Cautele

- Due grane: nazionale (`anno_sesso_settore_tipo`) e regionale (`anno_settore_regione`, senza sesso/tipo per limite di risposta API); non sommarle tra loro.
- Le etichette NACE del backend non sono una chiave stabile (accenti, spazi, Rev.2 vs Rev.2.1): il clean mappa a `settore_codice`/`settore_nace` con catch-all `Z`/`Altre attivita`; `settore_label_api` conserva l'etichetta originale.
- `flusso` distingue assunzioni e cessazioni; `tipo_flusso` è la tipologia contrattuale; non sommare tipologie diverse senza filtro.
- Alcune righe hanno `anno` NULL (32) o `n_rapporti` NULL (472): leggerle come mancanti, non come zero.
- 32 righe del clean hanno `anno` NULL (aggregati pluriennali, es. `Z`/`Altre attivita`): non sommarle al clean; i mart filtrano i totali di dimensione.
