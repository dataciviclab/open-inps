-- INPS Rapporti Lavoro — MART Provincia
-- Assunzioni/cessazioni per anno, sesso, provincia.
-- La grana provincia dell'API non espone la tipologia di rapporto: niente
-- colonna morta tipo_rapporto nel contratto.

SELECT
    anno,
    sesso,
    provincia,
    n_rapporti
FROM clean_input
WHERE dimensione = 'anno_sesso_provincia'
  AND sesso IN ('Maschi', 'Femmine')
  AND (provincia IS NULL OR provincia NOT LIKE '%Totale%')
