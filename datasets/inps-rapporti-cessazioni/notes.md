# inps_rapporti_cessazioni — note

## Fonte

- Osservatorio INPS #490 — cessazioni di rapporti di lavoro 2014-2026, per sesso, regione/provincia, tipologia e motivo; query spezzata anno per anno per il limite di risposta API (~3,4 MB).

## Struttura

- Clean: 27300 righe, 8 colonne (`anno`, `dimensione`, `sesso`, `tipo_cessazione`, `motivo_cessazione`, `regione`, `provincia`, `n_cessazioni`).
- Mart: `mart_cessazioni_regione` (3276 righe, 5 colonne), `mart_cessazioni_provincia` (16848 righe, 5 colonne), `mart_cessazioni_motivo` (3276 righe, 5 colonne).

## Grano e chiave

- Clean: chiave `[anno, dimensione, sesso, tipo_cessazione, motivo_cessazione, regione, provincia]` unica nello snapshot; `not_null`: `[anno, dimensione, sesso]`.
  - `mart_cessazioni_regione`: chiave `[anno, sesso, regione, tipo_cessazione]`, `not_null`: `[anno, sesso, regione, tipo_cessazione]`.
  - `mart_cessazioni_provincia`: chiave `[anno, sesso, provincia, tipo_cessazione]`, `not_null`: `[anno, sesso, provincia, tipo_cessazione]`.
  - `mart_cessazioni_motivo`: chiave `[anno, sesso, regione, motivo_cessazione]`, `not_null`: `[anno, sesso, regione, motivo_cessazione]`.

## Qualità

- Null nel clean: `tipo_cessazione` 3822, `motivo_cessazione` 23478, `regione` 19656, `provincia` 7644, `n_cessazioni` 15.
- Null in `mart_cessazioni_regione`: `n_cessazioni` 7.
- Null in `mart_cessazioni_provincia`: `n_cessazioni` 7.
- Null in `mart_cessazioni_motivo`: `n_cessazioni` 1.

## Cautele

- I tre mart sono viste diverse (regione×tipo, provincia×tipo, regione×motivo): non sommarli tra loro.
- `n_cessazioni` ha 15 righe NULL nello snapshot e `motivo_cessazione`/`regione`/`provincia`/`tipo_cessazione` sono NULL fuori dalla vista.
- Non sommare regione e provincia né tipologie e motivi come se fossero dimensioni indipendenti.
- Le label display non sono stabili su questo osservatorio: le query usano i field id della struttura.
