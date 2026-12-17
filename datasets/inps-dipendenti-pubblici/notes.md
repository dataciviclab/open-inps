# inps_dipendenti_pubblici — note

## Fonte

- Osservatorio INPS **#440** — Enti pubblici dati annuali, via API JSON (`extract.py`), copertura **2021-2025** (aggiornata al 2026-12).
- Due grane: `anno_regione` (enti/retribuzioni/giornate per regione e tipo ente) e `anno_forma_giuridica` (enti/retribuzioni per forma giuridica).

## Struttura

- Clean: **340** righe, 8 colonne (`anno`, `dimensione`, `regione`, `tipo_ente`, `forma_giuridica`, `n_enti`, `giorni_totali`, `retribuzione_totale`).
  - 300 righe `anno_regione` (20 regioni × 3 tipi ente × 5 anni) + 40 righe `anno_forma_giuridica` (7 forme + `Totale` × 5 anni).
- Mart: `mart_dp_regione` (200 righe, 6 colonne), `mart_dp_forma_giuridica` (35 righe, 4 colonne).

## Grano e chiave

- Clean: chiave `[anno, dimensione, regione, tipo_ente, forma_giuridica]` unica; `not_null`: `[anno, dimensione]`.
- `mart_dp_regione`: chiave `[anno, regione, tipo_ente]` (esclusi i totali `tipo_ente = 'Totale'`: 20 regioni × 2 tipi × 5 anni = 200).
- `mart_dp_forma_giuridica`: chiave `[anno, forma_giuridica]` (7 forme × 5 anni = 35; esclusa la riga `Totale`).

## Qualità

- Null nel clean: `regione` 40, `tipo_ente` 40, `forma_giuridica` 300, `giorni_totali` 40 (le viste non usano tutte le dimensioni; `giorni_totali` esiste solo per `anno_regione`).
- Nessun valore null nei due mart.
- La risposta API contiene 17 valori per forma/anno ma solo 8 attivi (7 forme + `Totale`); i 9 segnaposto con misura `.` sono scartati dal clean (45 righe su 85).

## Cautele

- **Codici vs etichette**: per il 2021-2022 l'API restituisce i codici `01, 02, 04, 05, 06, 07, 08`; dal 2023 restituisce le etichette testuali. Il clean mappa i codici per continuità con le etichette 2023 (somma dei dettagli = `Totale` ogni anno): la mappatura non è esposta dall'API e va confermata con INPS.
- **Varianti accentate**: nel 2025 la fonte usa `università`/`Autorità`, nel 2023-2024 `universita'`/`Autorita'`: il clean normalizza alla forma senza accento.
- Le righe `Totale` restano nel clean per riferimento ma sono escluse dai mart; non sommare `tipo_ente = 'Totale'` con i dettagli.
- Non sommare questo dataset con `inps_lavoratori_pubblici` (obs 435): definizioni e perimetri diversi.
