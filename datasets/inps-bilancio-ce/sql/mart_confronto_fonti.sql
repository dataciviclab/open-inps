-- INPS Conto Economico — MART Confronto generale vs GIAS
-- Per anno e voce: differenza tra CE generale e GIAS (quando presente).
-- Il GIAS può avere più righe con la stessa descrizione (es. voci duplicate
-- con Progressivo diverso): si somma per (anno, voce) prima del join, così il
-- confronto resta 1:1 e non moltiplica le righe.

WITH gen AS (
    SELECT anno, voce, SUM(importo_eur) AS importo_generale_eur
    FROM clean_input
    WHERE fonte = 'generale'
    GROUP BY 1, 2
),
gias AS (
    SELECT anno, voce, SUM(importo_eur) AS importo_gias_eur
    FROM clean_input
    WHERE fonte = 'gias'
    GROUP BY 1, 2
)
SELECT
    coalesce(gen.anno, gias.anno) AS anno,
    coalesce(gen.voce, gias.voce) AS voce,
    gen.importo_generale_eur,
    gias.importo_gias_eur
FROM gen
FULL OUTER JOIN gias
  ON gen.anno = gias.anno
 AND gen.voce = gias.voce
ORDER BY anno, abs(coalesce(gen.importo_generale_eur, gias.importo_gias_eur)) DESC
