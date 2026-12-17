# inps_bilancio_missioni — note

## Fonte

- Open data CKAN INPS — Missioni/Programmi/COFOG (file 2023 e 2024 con comparative 2022), competenza e cassa in euro; fonti cp1252 con delimitatore `;` e decimale `,`.

## Struttura

- Clean: 132 righe, 7 colonne (`anno`, `missione`, `programma`, `gruppo_cofog`, `prestazione`, `competenza_eur`, `cassa_eur`).
- Mart: `mart_bilancio_missioni` (21 righe, 5 colonne), `mart_bilancio_prestazioni` (132 righe, 8 colonne), `mart_bilancio_confronto` (7 righe, 7 colonne).

## Grano e chiave

- Clean: chiave `[anno, missione, programma, gruppo_cofog, prestazione]` unica nello snapshot; `not_null`: `[anno, missione, programma, gruppo_cofog, prestazione]`.
  - `mart_bilancio_missioni`: chiave `[anno, missione]`, `not_null`: `[anno, missione]`.
  - `mart_bilancio_prestazioni`: chiave `[anno, missione, programma, gruppo_cofog, prestazione]`, `not_null`: `[anno, missione, programma, gruppo_cofog, prestazione]`.
  - `mart_bilancio_confronto`: chiave `[missione]`, `not_null`: `[missione]`.

## Qualità

- Nessun valore null nel clean.
- Null in `mart_bilancio_confronto`: `variazione_pct` 1.

## Cautele

- I file 2023 e 2024 si sovrappongono sull'anno 2023: il clean applica `SELECT DISTINCT` su tutte le colonne.
- `mart_bilancio_confronto` confronta il primo e l'ultimo anno disponibili (2022 → 2024) e richiede entrambi i valori valorizzati.
- Spesa per competenza e cassa sono misure distinte; `mart_bilancio_missioni` aggrega per anno e missione, `mart_bilancio_prestazioni` è il dettaglio per prestazione.
