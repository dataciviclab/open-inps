# inps_rdc_pdc — note

## Fonte

- Osservatorio INPS #452 — nuclei beneficiari di Reddito/Pensione di Cittadinanza con almeno una mensilità, copertura 2019-2023.

## Struttura

- Clean: 311 righe, 10 colonne (`anno`, `dimensione`, `misura`, `regione`, `componenti_nucleo`, `con_disabili`, `con_minori`, `n_nuclei`, `n_componenti`, `importo_medio_mensile_eur`).
- Mart: `mart_rdc_pdc_nazionale` (10 righe, 5 colonne), `mart_rdc_pdc_regione` (200 righe, 6 colonne), `mart_rdc_pdc_componenti` (56 righe, 6 colonne), `mart_rdc_pdc_fragili` (40 righe, 7 colonne).

## Grano e chiave

- Clean: chiave `[anno, dimensione, misura, regione, componenti_nucleo, con_disabili, con_minori]` unica nello snapshot; `not_null`: `[dimensione]`.
  - `mart_rdc_pdc_nazionale`: chiave `[anno, misura]`, `not_null`: `[anno, misura]`.
  - `mart_rdc_pdc_regione`: chiave `[anno, misura, regione]`, `not_null`: `[anno, misura, regione]`.
  - `mart_rdc_pdc_componenti`: chiave `[anno, misura, componenti_nucleo]`, `not_null`: `[anno, misura, componenti_nucleo]`.
  - `mart_rdc_pdc_fragili`: chiave `[anno, misura, con_disabili, con_minori]`, `not_null`: `[anno, misura]`.

## Qualità

- Null nel clean: `anno` 5, `misura` 5, `regione` 111, `componenti_nucleo` 255, `con_disabili` 291, `con_minori` 291.
- Null in `mart_rdc_pdc_fragili`: `con_disabili` 20, `con_minori` 20.

## Cautele

- I quattro mart sono viste diverse dello stesso stock di nuclei: non sommarli.
- Nessuna dimensione genere sull'osservatorio; `misura` distingue Reddito e Pensione di Cittadinanza.
- `con_disabili` e `con_minori` sono NULL in 20 righe ciascuno nello snapshot (viste che filtra una sola dimensione): leggere i null, non sommarli a zero.
- Dopo il 2023 il perimetro è coperto da Assegno Unico (`inps_assegno_unico`): non estendere la serie senza nuova fonte.
- 5 righe del clean hanno `anno` NULL e sono totali complessivi (7.516.216 nuclei, 16.936.834 componenti sul 2019-2023): non sommarle al clean; i mart filtrano anno/misura.
