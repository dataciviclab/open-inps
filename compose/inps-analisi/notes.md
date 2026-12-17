# inps_analisi — note

## Fonte

- Compose multi-dataset: clean `inps_pensioni_vigenti` come raw locale + 14 dataset di supporto (pensioni liquidate/serie, retribuzioni, rapporti lavoro/cessazioni, pensionamento, lavoratori PA/redditi, NASpI, DIS-COLL, CIG, Assegno Unico, RdC/PdC, dipendenti pubblici). Unifica 14 metriche nazionali e territoriali.

## Struttura

- Clean: **4.433** righe, 5 colonne (`anno`, `metrica`, `sesso`, `valore`, `regione`).
- Mart: `mart_nazionale` (216 righe, 7 colonne), `mart_territoriale` (4.217 righe, 8 colonne), `mart_lifecycle` (110 righe, 7 colonne), `mart_benchmark` (29 righe, 29 colonne).

## Grano e chiave

- Clean: chiave `[anno, metrica, sesso, regione]` unica; `not_null`: `[anno, metrica, sesso]`; `regione` è NULL per le metriche nazionali.
- `mart_nazionale`: `[anno, metrica, sesso]`; `mart_territoriale`: `[anno, metrica, sesso, regione]`; `mart_lifecycle`: `[anno, metrica, sesso]`; `mart_benchmark`: `[anno]`.

## Qualità

- Null nel clean: `regione` 216 (metriche nazionali).
- Null in `mart_nazionale`: `yoy_pct` 23, `indice_genere` 30 (metriche senza split Maschi/Femmine); `mart_territoriale`: `yoy_pct` 429; `mart_lifecycle`: `valore_prec` 9; `mart_benchmark`: molti indicatori null negli anni senza entrambe le serie.

## Cautele

- Compose da eseguire dopo i dataset singoli (`make run` poi `make compose`).
- Non sommare metriche con definizioni diverse (es. pensioni liquidate per anno vs flussi per decorrenza trimestrale) e non confrontare anni parziali 2025-2026 con anni completi.
- `indice_genere` in `mart_nazionale` è il rapporto Femmine/Maschi × 100 calcolato per anno e metrica (stesso valore sulle righe di quella metrica; NULL per le metriche con solo `Totale`).
- `share_pct` in `mart_lifecycle` è la quota percentuale del valore sul totale della metrica nello stesso anno.
- In `mart_benchmark` molti indicatori sono NULL negli anni senza entrambe le serie (copertura non uniforme).
