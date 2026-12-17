# inps_rapporti_lavoro — note

## Fonte

- Osservatorio INPS #489 — nuovi rapporti di lavoro 2014-2026, per sesso, regione/provincia, tipo rapporto e classe di età.

## Struttura

- Clean: 6734 righe, 8 colonne (`anno`, `dimensione`, `sesso`, `tipo_rapporto`, `regione`, `provincia`, `classe_eta`, `n_rapporti`).
- Mart: `mart_rapporti_regione` (3276 righe, 5 colonne), `mart_rapporti_provincia` (2808 righe, 5 colonne), `mart_rapporti_eta` (78 righe, 4 colonne).

## Grano e chiave

- Clean: chiave `[anno, dimensione, sesso, tipo_rapporto, regione, provincia, classe_eta]` unica nello snapshot; `not_null`: `[anno, dimensione, sesso]`.
  - `mart_rapporti_regione`: chiave `[anno, sesso, regione, tipo_rapporto]`, `not_null`: `[anno, sesso, regione, tipo_rapporto]`.
  - `mart_rapporti_provincia`: chiave `[anno, sesso, provincia]`, `not_null`: `[anno, sesso, provincia]`.
  - `mart_rapporti_eta`: chiave `[anno, sesso, classe_eta]`, `not_null`: `[anno, sesso, classe_eta]`.

## Qualità

- Null nel clean: `tipo_rapporto` 2912, `regione` 2912, `provincia` 3926, `classe_eta` 6630, `n_rapporti` 4.
- Null in `mart_rapporti_regione`: `n_rapporti` 4.
- Null in `mart_rapporti_provincia`: `tipo_rapporto` 2808.

## Cautele

- I tre mart sono viste diverse (regione×tipo, provincia, età): non sommarli.
- `mart_rapporti_provincia` ha `tipo_rapporto` NULL su tutte le 2.808 righe (la vista provincia dell'API non include il tipo): la chiave è `[anno, sesso, provincia]`.
- `n_rapporti` ha 4 righe NULL nello snapshot; `regione`, `provincia`, `classe_eta`, `tipo_rapporto` sono NULL fuori dalla vista.
- Le assunzioni per provincia non vanno sommate alle cessazioni (dataset separato) senza filtrare il tipo.
