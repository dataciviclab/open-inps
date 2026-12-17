# inps_analisi — note

## Fonte

- Compose multi-dataset: clean `inps_pensioni_vigenti` come raw locale + 14 dataset di supporto (pensioni liquidate/serie, retribuzioni, rapporti lavoro/cessazioni, pensionamento, lavoratori PA/redditi, NASpI, DIS-COLL, CIG, Assegno Unico, RdC/PdC, dipendenti pubblici). Unifica 14 metriche nazionali e territoriali.

## Struttura

- Clean: 4377 righe, 5 colonne (`anno`, `metrica`, `sesso`, `valore`, `regione`).
- Mart: `mart_nazionale` (214 righe, 7 colonne), `mart_territoriale` (4163 righe, 8 colonne), `mart_lifecycle` (108 righe, 7 colonne), `mart_benchmark` (29 righe, 29 colonne).

## Grano e chiave

- Clean: chiave `[anno, metrica, sesso, regione]` unica nello snapshot; `not_null`: `[anno, metrica, sesso]`.
  - `mart_nazionale`: chiave `[anno, metrica, sesso]`, `not_null`: `[anno, metrica, sesso]`.
  - `mart_territoriale`: chiave `[anno, metrica, sesso, regione]`, `not_null`: `[anno, metrica, sesso, regione]`.
  - `mart_lifecycle`: chiave `[anno, metrica, sesso]`, `not_null`: `[anno, metrica, sesso]`.
  - `mart_benchmark`: chiave `[anno]`, `not_null`: `[anno]`.

## Qualità

- Null nel clean: `regione` 214.
- Null in `mart_nazionale`: `yoy_pct` 23, `indice_genere` 214.
- Null in `mart_territoriale`: `yoy_pct` 427.
- Null in `mart_lifecycle`: `share_pct` 108, `valore_prec` 9.
- Null in `mart_benchmark`: `rapporto_pensioni_lavoratori` 24, `rapporto_cessazioni_assunzioni_pct` 16, `rapporto_naspi_assunzioni_pct` 24, `rapporto_dis_coll_naspi_pct` 24, `gap_genere_assunzioni_pct` 16, `gap_genere_cessazioni_pct` 16, `gap_genere_naspi_pct` 24, `assunzioni` 16, `assunzioni_m` 16, `assunzioni_f` 16, `cessazioni` 16, `cessazioni_m` 16, `cessazioni_f` 16, `lavoratori` 24, `lavoratori_pa` 18, `lavoratori_redditi` 18, `pensionamento` 23, `naspi` 24, `dis_coll` 24, `rdc` 24, `cig` 25, `liquidate` 24.

## Cautele

- Compose da eseguire dopo i dataset singoli (`make run` poi `make compose`).
- Non sommare metriche con definizioni diverse (es. pensioni liquidate per anno vs flussi per decorrenza trimestrale) e non confrontare anni parziali 2025-2026 con anni completi.
- `indice_genere` in `mart_nazionale` è NULL su tutte le righe e `share_pct` in `mart_lifecycle` è NULL su tutte le righe dello snapshot; non usarli finché non popolati.
- In `mart_benchmark` molti indicatori sono NULL negli anni senza entrambe le serie (copertura non uniforme).
