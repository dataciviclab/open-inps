# inps_rapporti_lavoro — note

## Fonte

- Osservatorio INPS **#489** — nuovi rapporti di lavoro 2014-2026, per sesso, regione/provincia, tipo rapporto e classe di età.

## Struttura

- Clean: 6.734 righe, 8 colonne (`anno`, `dimensione`, `sesso`, `tipo_rapporto`, `regione`, `provincia`, `classe_eta`, `n_rapporti`).
- Mart: `mart_rapporti_regione` (3.276), `mart_rapporti_provincia` (2.808), `mart_rapporti_eta` (78).

## Grano e chiave

- Clean: chiave `[anno, dimensione, sesso, tipo_rapporto, regione, provincia, classe_eta]` unica; `not_null`: `[anno, dimensione, sesso]`.
- `mart_rapporti_regione`: `[anno, sesso, regione, tipo_rapporto]`; `mart_rapporti_provincia`: `[anno, sesso, provincia]`; `mart_rapporti_eta`: `[anno, sesso, classe_eta]`.

## Qualità

- Null nel clean: `tipo_rapporto` 2.912, `regione` 2.912, `provincia` 3.926, `classe_eta` 6.630, `n_rapporti` 4 (dimensioni non usate dalla vista).
- `mart_rapporti_regione`: `n_rapporti` null 4; gli altri mart non hanno null.

## Cautele

- I tre mart sono viste diverse (regione×tipo, provincia, età): non sommarli.
- La grana provincia dell'API non include la tipologia di rapporto: `mart_rapporti_provincia` **non espone** `tipo_rapporto`; per il tipo usare `mart_rapporti_regione`.
- `regione`, `provincia`, `classe_eta`, `tipo_rapporto` sono NULL fuori dalla vista corrispondente.
- Non sommare assunzioni e cessazioni (`inps_rapporti_cessazioni` è un dataset separato) senza filtrare il tipo.
