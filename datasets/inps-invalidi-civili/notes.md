# inps_invalidi_civili — note

## Fonte

- Osservatori INPS #381 (prestazioni per sesso/categoria/sede INPS), #383 (residenza) e #384 (serie storica 2002-2026) — invalidi civili.

## Struttura

- Clean: 460 righe, 10 colonne (`anno`, `dimensione`, `sesso`, `categoria`, `sottocategoria`, `classe_eta`, `regione`, `tipo_prestazione`, `n_prestazioni`, `importo_medio_mensile_eur`).
- Mart: `mart_invalidi_categoria` (110 righe, 6 colonne), `mart_invalidi_eta` (70 righe, 5 colonne), `mart_invalidi_regione` (180 righe, 5 colonne), `mart_invalidi_serie` (100 righe, 5 colonne).

## Grano e chiave

- Clean: chiave `[anno, dimensione, sesso, categoria, sottocategoria, classe_eta, regione, tipo_prestazione]` unica nello snapshot; `not_null`: `[anno, n_prestazioni, dimensione, sesso]`.
  - `mart_invalidi_categoria`: chiave `[anno, categoria, sottocategoria, sesso]`, `not_null`: `[anno, categoria, sottocategoria, sesso]`.
  - `mart_invalidi_eta`: chiave `[anno, classe_eta, sesso]`, `not_null`: `[anno, classe_eta, sesso]`.
  - `mart_invalidi_regione`: chiave `[anno, regione, sesso]`, `not_null`: `[anno, regione, sesso]`.
  - `mart_invalidi_serie`: chiave `[anno, tipo_prestazione, sesso]`, `not_null`: `[anno, tipo_prestazione, sesso]`.

## Qualità

- Null nel clean: `categoria` 350, `sottocategoria` 350, `classe_eta` 390, `regione` 280, `tipo_prestazione` 360.
- Nessun valore null nei mart.

## Cautele

- I quattro mart (`categoria`, `eta`, `regione`, `serie`) sono viste diverse dello stesso stock di prestazioni: non sommarli.
- Sono prestazioni, non persone: una persona può ricevere più prestazioni (pensione + indennità).
- La vista regionale espone 18 regioni: Valle d'Aosta e Trentino-Alto Adige non sono separati (accorpati a Piemonte e Veneto); non usare per analisi pro-capite su quei territori.
- `importo_medio_mensile_eur` non è spesa annua: le mensilità variano per prestazione (12 indennità, 13 pensioni) e la spesa non va derivata senza un'assunzione esplicita.
- `mart_invalidi_regione` usa la residenza del titolare (obs 383), non la sede INPS.
