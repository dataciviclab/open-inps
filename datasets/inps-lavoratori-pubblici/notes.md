# inps_lavoratori_pubblici — note

## Fonte

- Osservatorio INPS #435 — lavoratori, retribuzioni, giornate e unità per gruppo contrattuale, età, tipo contratto e regione, 2014-2024.

## Struttura

- Clean: 2810 righe, 12 colonne (`anno`, `dimensione`, `gruppo_contrattuale`, `classe_eta`, `tipo_contratto`, `tempo_parziale`, `regione`, `n_lavoratori`, `retribuzioni_totali`, `giornate_lavorate`, `settimane_retribuite`, `unita_lavorative`).
- Mart: `mart_lavoratori_pa_gruppo` (77 righe, 7 colonne), `mart_lavoratori_pa_eta` (833 righe, 6 colonne), `mart_lavoratori_pa_tipo_contratto` (154 righe, 6 colonne), `mart_lavoratori_pa_regione` (1587 righe, 6 colonne).

## Grano e chiave

- Clean: chiave `[anno, dimensione, gruppo_contrattuale, classe_eta, tipo_contratto, tempo_parziale, regione]` unica nello snapshot; `not_null`: `[dimensione]`.
  - `mart_lavoratori_pa_gruppo`: chiave `[anno, gruppo_contrattuale]`, `not_null`: `[anno, gruppo_contrattuale]`.
  - `mart_lavoratori_pa_eta`: chiave `[anno, gruppo_contrattuale, classe_eta]`, `not_null`: `[anno, gruppo_contrattuale, classe_eta]`.
  - `mart_lavoratori_pa_tipo_contratto`: chiave `[anno, gruppo_contrattuale, tipo_contratto]`, `not_null`: `[anno, gruppo_contrattuale, tipo_contratto]`.
  - `mart_lavoratori_pa_regione`: chiave `[anno, gruppo_contrattuale, regione]`, `not_null`: `[anno, gruppo_contrattuale, regione]`.

## Qualità

- Null nel clean: `anno` 5, `gruppo_contrattuale` 5, `classe_eta` 1977, `tipo_contratto` 2656, `tempo_parziale` 2656, `regione` 1223.
- Nessun valore null nei mart.

## Cautele

- Nessuna dimensione genere: il campo SESSO dell'osservatorio è rotto sull'API (SAS -320).
- Non sommare con `inps_dipendenti_pubblici` (obs 440: enti/giornate/retribuzioni): definizioni e perimetri diversi.
- `unita_lavorative` è una misura della fonte, non giorni/persone; le misure arrivano in formato italiano e vanno lette dopo la normalizzazione del clean.
- I mart sono viste diverse per dimensione (gruppo, età, tipo contratto, regione): non sommarli.
