# inps_lavoratori_redditi — note

## Fonte

- Osservatorio INPS #465 — lavoratori, reddito cumulato e settimane lavorate per posizione prevalente, regione, età e cittadinanza, 2014-2024.

## Struttura

- Clean: 1105 righe, 11 colonne (`anno`, `dimensione`, `sesso`, `posizione_prevalente`, `regione`, `classe_eta`, `cittadinanza`, `stato_pensionato`, `n_lavoratori`, `reddito_cumulato`, `settimane_lavorate`).
- Mart: `mart_lavoratori_redditi_posizione` (286 righe, 6 colonne), `mart_lavoratori_redditi_regione` (462 righe, 6 colonne), `mart_lavoratori_redditi_eta` (242 righe, 6 colonne), `mart_lavoratori_redditi_cittadinanza` (44 righe, 6 colonne).

## Grano e chiave

- Clean: chiave `[anno, dimensione, sesso, posizione_prevalente, regione, classe_eta, cittadinanza, stato_pensionato]` unica nello snapshot; `not_null`: `[dimensione]`.
  - `mart_lavoratori_redditi_posizione`: chiave `[anno, sesso, posizione_prevalente]`, `not_null`: `[anno, sesso, posizione_prevalente]`.
  - `mart_lavoratori_redditi_regione`: chiave `[anno, sesso, regione]`, `not_null`: `[anno, sesso, regione]`.
  - `mart_lavoratori_redditi_eta`: chiave `[anno, sesso, classe_eta]`, `not_null`: `[anno, sesso, classe_eta]`.
  - `mart_lavoratori_redditi_cittadinanza`: chiave `[anno, sesso, cittadinanza]`, `not_null`: `[anno, sesso, cittadinanza]`.

## Qualità

- Null nel clean: `anno` 5, `sesso` 5, `posizione_prevalente` 819, `regione` 643, `classe_eta` 863, `cittadinanza` 1061, `stato_pensionato` 1039.
- Nessun valore null nei mart.

## Cautele

- I quattro mart sono viste diverse della stessa popolazione per dimensione: non sommarli.
- `reddito_cumulato` e `settimane_lavorate` sono misure della fonte; `posizione_prevalente` è la posizione lavorativa prevalente nell'anno.
- Le dimensioni non usate in una vista sono NULL (es. `cittadinanza` 1061 null su 1105, `classe_eta` 863, `regione` 643): filtrare per `dimensione` o usare il mart dedicato.
- Copertura fino al 2024; non usare per anni successivi.
