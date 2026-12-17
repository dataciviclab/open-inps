-- INPS Dipendenti Pubblici — CLEAN
-- Macro toolkit: cast_int, remove_dot_thousands, normalize_string
--
-- La risposta API dell'osservatorio 440 contiene per anno_forma_giuridica:
-- - righe con misura "." (segnaposto per forme non attive): scartate;
-- - codici 01..08 per il 2021-2022 ed etichette testuali dal 2023: i codici
--   sono mappati per continuità con le etichette 2023 (da confermare con INPS);
-- - varianti accentate 2025 ("università"/"Autorità"): normalizzate.
-- Le righe "Totale" restano nel clean; i mart filtrano i totali di dimensione.

WITH raw AS (
    SELECT
        cast_int(anno) AS anno,
        normalize_string(dimensione) AS dimensione,
        normalize_string(Regione) AS regione,
        normalize_string("Tipo ente") AS tipo_ente,
        CASE normalize_string("Forma giuridica")
            WHEN '01' THEN 'Autorita'' indipendente, organo costituzionale'
            WHEN '02' THEN 'Amministrazione dello Stato'
            WHEN '04' THEN 'Regione e autonomia locale'
            WHEN '05' THEN 'Azienda o ente del servizio sanitario nazionale'
            WHEN '06' THEN 'Accademia, conservatorio, universita'''
            WHEN '07' THEN 'Ente pubblico non economico'
            WHEN '08' THEN 'Ente di Diritto Privato'
            WHEN 'Autorità indipendente, organo costituzionale'
                THEN 'Autorita'' indipendente, organo costituzionale'
            WHEN 'Accademia, conservatorio, università'
                THEN 'Accademia, conservatorio, universita'''
            ELSE normalize_string("Forma giuridica")
        END AS forma_giuridica,
        remove_dot_thousands(num_entiSUM) AS n_enti,
        remove_dot_thousands(giorni_tot_corrSUM) AS giorni_totali,
        remove_dot_thousands(retrimp_tot_corrSUM) AS retribuzione_totale
    FROM raw_input
)

SELECT DISTINCT
    anno,
    dimensione,
    regione,
    tipo_ente,
    forma_giuridica,
    n_enti,
    giorni_totali,
    retribuzione_totale
FROM raw
WHERE COALESCE(n_enti, giorni_totali, retribuzione_totale) IS NOT NULL
