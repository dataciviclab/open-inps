# inps_assegno_unico — note

## Fonte

- Osservatori INPS **#498** (figli) e **#499** (nuclei) via API JSON (`extract.py`), copertura **2022-2026**.

## Struttura

- Clean: 220 righe, 7 colonne (`anno`, `dimensione`, `regione`, `fascia_isee`, `n_figli`, `importo_medio_figlio`, `importo_medio_nucleo`).
- Mart: `mart_au_regione` (100 righe, 4 colonne), `mart_au_isee` (15 righe, 4 colonne).

## Grano e chiave

- Clean: chiave `[anno, dimensione, regione, fascia_isee]` unica; `not_null`: `[anno, dimensione]`.
- `mart_au_regione`: `[anno, regione]`; `mart_au_isee`: `[anno, fascia_isee]`.

## Qualità

- Null nel clean: `regione` 20, `fascia_isee` 200, `importo_medio_figlio` 100, `importo_medio_nucleo` 120 (dimensioni/misure delle viste non pertinenti).
- Nessun valore null nei mart.

## Cautele

- `dimensione` distingue viste diverse (figli per regione/ISEE, nuclei per regione): non sommare righe di viste diverse.
- `fascia_isee` è valorizzata solo nella vista ISEE, `regione` solo nella vista regionale; `n_figli` e gli importi medi non sono comparabili tra figli e nuclei.
- La copertura arriva al 2026; verificare la completezza degli anni più recenti prima di confronti temporali.
