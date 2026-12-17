# inps_bilancio_ce — note

## Fonte

- Open data CKAN INPS — Conto Economico **generale** e **GIAS**, file 2023 e 2024 (ciascuno contiene l'anno corrente e il comparativo precedente), importi in euro.
- Il 2022 è presente solo come comparativo nel file 2023; il 2023 compare sia nel file 2023 sia nel comparativo del file 2024 con contenuti diversi (vista rivista).

## Struttura

- Clean: **605** righe, 6 colonne (`anno`, `fonte`, `voce`, `importo_eur`, `edizione`, `progressivo`).
  - Per ogni `(anno, fonte)` si sceglie una sola edizione: l'edizione dell'anno stesso se esiste, altrimenti la più vecchia disponibile (2022 dal file 2023, 2023 dal file 2023, 2024 dal file 2024).
- Mart: `mart_ce_voci` (605 righe, 5 colonne), `mart_ce_aggregati` (27 righe, 3 colonne), `mart_ce_confronto_fonti` (347 righe, 4 colonne).

## Grano e chiave

- Clean: chiave `[anno, fonte, progressivo]` unica; `not_null`: `[anno, fonte, voce, importo_eur, edizione, progressivo]`.
- `mart_ce_voci`: chiave `[anno, fonte, voce, importo_eur]`; `mart_ce_aggregati`: `[anno, voce]`; `mart_ce_confronto_fonti`: `[anno, voce]`.
- `progressivo` è il numero di riga del file di quell'edizione: unico dentro l'edizione scelta, non confrontabile tra edizioni.

## Qualità

- Nessun valore null nel clean.
- `mart_ce_confronto_fonti`: `importo_generale_eur` null 56 (voci presenti solo nel GIAS), `importo_gias_eur` null 37 (voci presenti solo nel generale).

## Cautele

- Non mescolare le edizioni: nel 2023 il comparativo del file 2024 differisce dall'edizione 2023 (generale: somma -2,891 mld contro -2,874 mld; GIAS: 15,775 mld contro 10,848 mld, mancano ad es. assegnazioni a riserve legali e plusvalenze). Il clean usa l'edizione dell'anno e conserva `edizione` per tracciarlo.
- Il GIAS può avere **la stessa descrizione su più righe** con `progressivo`/importo diverso (es. `- di pertinenza dell'INPS...` o `Assegnazione al Fondo di accantonamento...`): in `mart_ce_voci` restano righe distinte con lo stesso `(anno, fonte, voce)`, per questo la chiave include `importo_eur`.
- `mart_ce_confronto_fonti` somma gli importi per `(anno, voce)` prima del FULL OUTER JOIN: il confronto è 1:1 per voce e non moltiplica le righe; gli importi null indicano lato assente.
- `importo_eur` ha segno (uscite negative); `mart_ce_aggregati` riguarda solo la fonte `generale`.
