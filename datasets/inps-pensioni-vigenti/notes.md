# inps_pensioni_vigenti — note

## Fonte

- Osservatorio INPS #378 — stock di pensioni vigenti 2022-2026, per sesso, classe d'importo, classe di età e regione.

## Struttura

- Clean: 620 righe, 10 colonne (`anno`, `dimensione`, `sesso`, `classe_importo`, `classe_eta`, `regione`, `n_pensioni`, `importo_totale_eur`, `importo_medio_mensile_eur`, `eta_media`).
- Mart: `mart_vigenti_importo` (160 righe, 6 colonne), `mart_vigenti_eta` (140 righe, 5 colonne), `mart_vigenti_regione` (200 righe, 5 colonne).

## Grano e chiave

- Clean: chiave `[anno, dimensione, sesso, classe_importo, classe_eta, regione]` unica nello snapshot; `not_null`: `[anno, dimensione, sesso]`.
  - `mart_vigenti_importo`: chiave `[anno, sesso, chiave]`, `not_null`: `[anno, sesso, chiave]`.
  - `mart_vigenti_eta`: chiave `[anno, sesso, chiave]`, `not_null`: `[anno, sesso, chiave]`.
  - `mart_vigenti_regione`: chiave `[anno, sesso, chiave]`, `not_null`: `[anno, sesso, chiave]`.

## Qualità

- Null nel clean: `classe_importo` 450, `classe_eta` 470, `regione` 320, `importo_totale_eur` 450, `eta_media` 150.
- Nessun valore null nei mart.

## Cautele

- I tre mart (`importo`, `eta`, `regione`) sono viste diverse dello stesso stock: non sommarli.
- La misura fonte `tot_impSUM` è in milioni di euro e il clean la moltiplica per un milione in `importo_totale_eur` (verificato ~12,95 mensilità incrociando n × importo medio).
- `importo_totale_eur` e `eta_media` sono NULL in alcune viste (450 e 150 righe rispettivamente): non trattarli come zero.
- `importo_totale_eur` è presente solo nella vista per classe d'importo; le altre viste leggono `n_pensioni` e `importo_medio_mensile_eur`.
