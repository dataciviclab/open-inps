# inps_dipendenti_pubblici — note

## Fonte

- Osservatorio INPS #440 — dipendenti pubblici: enti, giornate e retribuzioni per regione e forma giuridica, 2022-2026, via API JSON.

## Struttura

- Clean: 420 righe, 8 colonne (`anno`, `dimensione`, `regione`, `tipo_ente`, `forma_giuridica`, `n_enti`, `giorni_totali`, `retribuzione_totale`).
- Mart: `mart_dp_regione` (300 righe, 6 colonne), `mart_dp_forma_giuridica` (120 righe, 4 colonne).

## Grano e chiave

- Clean: chiave `[anno, dimensione, regione, tipo_ente, forma_giuridica, n_enti]` unica nello snapshot; `not_null`: `[anno, dimensione]`.
  - `mart_dp_regione`: chiave `[anno, regione, tipo_ente]`, `not_null`: `[anno, regione, tipo_ente]`.
  - `mart_dp_forma_giuridica`: chiave `[anno, forma_giuridica, n_enti, retribuzione_totale]`, `not_null`: `[anno, forma_giuridica]`.

## Qualità

- Null nel clean: `regione` 120, `tipo_ente` 120, `forma_giuridica` 300, `n_enti` 40, `giorni_totali` 120, `retribuzione_totale` 40.
- Null in `mart_dp_forma_giuridica`: `n_enti` 40, `retribuzione_totale` 40.

## Cautele

- La fonte API ripete righe identiche (30 gruppi nello snapshot: 450 → 420 righe dopo `SELECT DISTINCT` nel clean).
- Il ramo `anno_forma_giuridica` della fonte contiene valori anomali/incoerenti (codici `01`..`08`, etichette con misure NULL o valori duplicati): la chiave clean include `n_enti` e `mart_dp_forma_giuridica` va letto con cautela; il tratto è da verificare a monte.
- Non sommare questo dataset con obs 435 (`inps_lavoratori_pubblici`): definizioni e perimetri sono diversi.
- `tipo_ente` include righe di totale (`Totale`) nel clean; i mart escludono i totali per dimensione.
