-- INPS Conto Economico — CLEAN
-- CKAN open data: CE generale + GIAS, 2022-2024, importi in euro.
-- Ogni file annuale contiene l'anno corrente + il comparativo precedente:
-- il 2023 è presente sia nel file 2023 sia nel comparativo del file 2024,
-- con valori/righe diversi (il 2024 ha una vista rivista). Si sceglie una
-- sola edizione per (anno, fonte): l'edizione dell'anno stesso se esiste,
-- altrimenti la più vecchia disponibile (2022 dal file 2023).
-- Il Progressivo della fonte non è confrontabile tra edizioni, ma dentro
-- l'edizione scelta identifica la riga: la chiave clean è
-- (anno, fonte, progressivo): la stessa voce può comparire due volte
-- (descrizioni duplicate nel GIAS, es. voci "di pertinenza" o fondi).

WITH raw AS (
    SELECT
        cast_int("Anno") AS anno,
        normalize_string(fonte) AS fonte,
        cast_int(edizione) AS edizione,
        cast_int("Progressivo") AS progressivo,
        normalize_string("Denominazione Conto") AS voce,
        normalize_italian_number("Importo") AS importo_eur
    FROM raw_input
),
scelta AS (
    SELECT
        fonte,
        anno,
        COALESCE(
            MIN(CASE WHEN edizione = anno THEN edizione END),
            MIN(edizione)
        ) AS edizione_scelta
    FROM raw
    GROUP BY 1, 2
)
SELECT
    r.anno,
    r.fonte,
    r.voce,
    r.importo_eur,
    r.edizione,
    r.progressivo
FROM raw r
JOIN scelta s
  ON s.fonte = r.fonte
 AND s.anno = r.anno
 AND s.edizione_scelta = r.edizione
WHERE r.voce IS NOT NULL
  AND r.importo_eur IS NOT NULL
ORDER BY r.anno, r.fonte, r.progressivo
