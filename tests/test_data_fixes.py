"""Regressioni dati: dipendenti pubblici, bilancio CE, compose e rapporti lavoro.

Saltano in CI quando i parquet locali non sono presenti.
"""

from __future__ import annotations

import os

import pytest

try:
    from lab_connectors.duckdb.core import safe_connect

    HAS_DUCKDB = True
except ImportError:
    HAS_DUCKDB = False

REPO_ROOT = os.path.dirname(os.path.dirname(__file__))
OUT = os.path.join(REPO_ROOT, "out", "data")

pytestmark = [
    pytest.mark.skipif(not HAS_DUCKDB, reason="duckdb non installato"),
    pytest.mark.skipif(not os.path.isdir(OUT), reason="out locali assenti (CI)"),
]


def _clean(slug: str) -> str:
    return os.path.join(OUT, "clean", slug, "2026", f"{slug}_2026_clean.parquet")


def _mart(slug: str, table: str) -> str:
    return os.path.join(OUT, "mart", slug, "2026", f"{table}.parquet")


def test_dipendenti_pubblici_clean_e_mart_normalizzati() -> None:
    clean = _clean("inps_dipendenti_pubblici")
    with safe_connect() as con:
        rows = con.execute(f"SELECT count(*) FROM read_parquet('{clean}')").fetchone()[0]
        assert rows == 340
        null_measures = con.execute(
            f"""
            SELECT count(*) FROM read_parquet('{clean}')
            WHERE n_enti IS NULL AND retribuzione_totale IS NULL
            """
        ).fetchone()[0]
        assert null_measures == 0
        forme = {
            r[0]
            for r in con.execute(
                f"SELECT DISTINCT forma_giuridica FROM read_parquet('{clean}') "
                "WHERE forma_giuridica IS NOT NULL"
            ).fetchall()
        }
        assert "Totale" in forme
        assert not forme & {"01", "02", "04", "05", "06", "07", "08"}
        assert "Accademia, conservatorio, universita'" in forme
        assert "Accademia, conservatorio, università" not in forme

        regione = _mart("inps_dipendenti_pubblici", "mart_dp_regione")
        assert con.execute(f"SELECT count(*) FROM read_parquet('{regione}')").fetchone()[0] == 200
        assert (
            con.execute(
                f"SELECT count(*) FROM read_parquet('{regione}') "
                "WHERE tipo_ente LIKE '%Totale%'"
            ).fetchone()[0]
            == 0
        )
        forma = _mart("inps_dipendenti_pubblici", "mart_dp_forma_giuridica")
        assert con.execute(f"SELECT count(*) FROM read_parquet('{forma}')").fetchone()[0] == 35
        assert (
            con.execute(
                f"SELECT count(*) FROM read_parquet('{forma}') "
                "WHERE forma_giuridica LIKE '%Totale%'"
            ).fetchone()[0]
            == 0
        )


def test_bilancio_ce_una_edizione_per_anno() -> None:
    clean = _clean("inps_bilancio_ce")
    with safe_connect() as con:
        n, editioni = con.execute(
            f"""
            SELECT count(*), count(DISTINCT edizione)
            FROM read_parquet('{clean}')
            """
        ).fetchone()
        assert n == 605
        multi = con.execute(
            f"""
            SELECT count(*) FROM (
                SELECT anno, fonte FROM read_parquet('{clean}')
                GROUP BY 1, 2 HAVING count(DISTINCT edizione) > 1
            )
            """
        ).fetchone()[0]
        assert multi == 0
        ed2023 = con.execute(
            f"""
            SELECT DISTINCT edizione FROM read_parquet('{clean}')
            WHERE anno = 2023 AND fonte = 'gias'
            """
        ).fetchall()
        assert ed2023 == [(2023,)]
        dup_pk = con.execute(
            f"""
            SELECT count(*) FROM (
                SELECT anno, fonte, progressivo FROM read_parquet('{clean}')
                GROUP BY ALL HAVING count(*) > 1
            )
            """
        ).fetchone()[0]
        assert dup_pk == 0
        confronto = _mart("inps_bilancio_ce", "mart_ce_confronto_fonti")
        dup_conf = con.execute(
            f"""
            SELECT count(*) FROM (
                SELECT anno, voce FROM read_parquet('{confronto}')
                GROUP BY ALL HAVING count(*) > 1
            )
            """
        ).fetchone()[0]
        assert dup_conf == 0


def test_compose_colonne_calcolate_non_tutte_nulle() -> None:
    with safe_connect() as con:
        naz = _mart("inps_analisi", "mart_nazionale")
        tot, non_null = con.execute(
            f"""
            SELECT count(*), count(indice_genere) FROM read_parquet('{naz}')
            """
        ).fetchone()
        assert tot > 0
        assert 0 < non_null < tot
        life = _mart("inps_analisi", "mart_lifecycle")
        tot_l, non_null_l = con.execute(
            f"""
            SELECT count(*), count(share_pct) FROM read_parquet('{life}')
            """
        ).fetchone()
        assert tot_l > 0
        assert non_null_l == tot_l


def test_rapporti_lavoro_provincia_senza_colonna_morta() -> None:
    prov = _mart("inps_rapporti_lavoro", "mart_rapporti_provincia")
    with safe_connect() as con:
        cols = [
            d[0]
            for d in con.execute(f"SELECT * FROM read_parquet('{prov}') LIMIT 0").description
        ]
    assert cols == ["anno", "sesso", "provincia", "n_rapporti"]
