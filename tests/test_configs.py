"""Test: i dataset.yml sono validi (validazione config del toolkit, zero rete).

Copre il **config check** (`validate_config`: sezioni, `dataset.name`, `years`,
almeno una `raw.sources`/`support`) — la stessa funzione che il toolkit chiama
prima del run. **Non** copre il parse/normalizzazione completo di `load_config`
(tipi delle fonti, opzioni): quello resta nel job `validate-config` sui config
cambiati.

Il preflight completo include anche il probe delle fonti: su
``opendata.inps.it`` la risposta supera i 60s (o non arriva) sul runner, e tre
dataset facevano fallire questo test per un problema di rete, non di config.
La raggiungibilità delle fonti la verifica la pipeline a ogni run.
"""

import glob
import os

import pytest
from toolkit.core.dataset_loader import validate_config

REPO_ROOT = os.path.dirname(os.path.dirname(__file__))
DATASET_CONFIGS = sorted(glob.glob(os.path.join(REPO_ROOT, "datasets", "*", "dataset.yml")))
COMPOSE_CONFIGS = sorted(glob.glob(os.path.join(REPO_ROOT, "compose", "*", "dataset.yml")))


@pytest.mark.policy
@pytest.mark.parametrize(
    "config_path",
    DATASET_CONFIGS,
    ids=[os.path.basename(os.path.dirname(p)) for p in DATASET_CONFIGS],
)
def test_dataset_config_valid(config_path):
    """Ogni dataset.yml deve passare la validazione di config (senza rete)."""
    report = validate_config(config_path)
    assert report["ok"], f"Config non valida in {config_path}: {report['errors']}"


@pytest.mark.policy
@pytest.mark.parametrize(
    "config_path",
    COMPOSE_CONFIGS,
    ids=[os.path.basename(os.path.dirname(p)) for p in COMPOSE_CONFIGS],
)
def test_compose_config_valid(config_path):
    """Ogni compose dataset.yml deve passare la validazione di config (senza rete)."""
    report = validate_config(config_path)
    assert report["ok"], f"Config non valida in {config_path}: {report['errors']}"
