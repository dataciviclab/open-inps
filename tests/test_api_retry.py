"""Adapter API INPS — retry sui guasti transitori del backend SAS.

adapter: il backend tronca le risposte grandi (``IncompleteRead``) e ogni tanto
chiude la connessione. Sono guasti transitori, non errori di query: il 1/11/2026
la pipeline è caduta su ``inps_pensionamento_flussi`` dopo 24.828 byte parziali,
mentre lo stesso payload oggi risponde. ``api_post`` deve ritentare da sola e
restituire ``{"error": ...}`` solo quando i tentativi sono esauriti.

Il trasporto è ``lab_connectors.http.HttpClient``: questi test sostituiscono il
client con ``FakeHttpClient`` e verificano la classificazione transient/fatal,
che resta responsabilità dell'adapter.
"""

from __future__ import annotations

import gzip
import sys
from http.client import IncompleteRead, RemoteDisconnected
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import common
from lab_connectors.http import HttpResult
from lab_connectors.testing import FakeHttpClient, fake_response

URL = f"{common.API_BASE}/getDatiOsservatorio/"


@pytest.fixture(autouse=True)
def _no_sleep(monkeypatch):
    """Il backoff non deve allungare i test."""
    monkeypatch.setattr(common.time, "sleep", lambda _seconds: None)


def _client_con(result: HttpResult, monkeypatch) -> FakeHttpClient:
    fake = FakeHttpClient()
    fake.responses[URL] = result
    monkeypatch.setattr(common, "_new_client", lambda _timeout: fake)
    return fake


def test_guasto_transitorio_viene_ritentato(monkeypatch):
    esiti = iter([("transient", "Response incompleta (24828 bytes)"), ("ok", {"row_id": 1})])
    chiamate = []

    def fake(_url, _data, _timeout):
        chiamate.append(1)
        return next(esiti)

    monkeypatch.setattr(common, "_post_once", fake)

    risultato = common.api_post("getDatiOsservatorio", {"id_osservatorio": "475"})

    assert risultato == {"row_id": 1}
    assert len(chiamate) == 2


def test_tentativi_esauriti_riportano_errore(monkeypatch):
    chiamate = []

    def fake(_url, _data, _timeout):
        chiamate.append(1)
        return "transient", "Response incompleta (24828 bytes)"

    monkeypatch.setattr(common, "_post_once", fake)

    risultato = common.api_post("getDatiOsservatorio", {"id_osservatorio": "475"}, retries=3)

    assert "Response incompleta" in risultato["error"]
    assert len(chiamate) == 3


def test_errore_fatale_non_viene_ritentato(monkeypatch):
    chiamate = []

    def fake(_url, _data, _timeout):
        chiamate.append(1)
        return "fatal", "HTTP 400: Bad Request"

    monkeypatch.setattr(common, "_post_once", fake)

    risultato = common.api_post("getDatiOsservatorio", {})

    assert "HTTP 400" in risultato["error"]
    assert len(chiamate) == 1


@pytest.mark.parametrize(
    ("codice", "esito_atteso"),
    [(503, "transient"), (429, "transient"), (400, "fatal"), (404, "fatal")],
)
def test_classificazione_http(monkeypatch, codice, esito_atteso):
    """5xx e 429 meritano un altro tentativo, gli altri 4xx no."""
    _client_con(HttpResult(response=fake_response(codice, text="errore"), err=None), monkeypatch)

    esito, messaggio = common._post_once(URL, b"{}", 5)

    assert esito == esito_atteso
    assert f"HTTP {codice}" in messaggio


@pytest.mark.parametrize(
    "eccezione",
    [
        RemoteDisconnected("Remote end closed connection without response"),
        ConnectionResetError(104, "Connection reset by peer"),
        IncompleteRead(b"parziale", 1048576),
    ],
)
def test_connessione_che_cade_e_transitoria(monkeypatch, eccezione):
    """Il backend che chiude la connessione è un guasto ritentabile."""
    _client_con(HttpResult(response=None, err=eccezione), monkeypatch)

    esito, messaggio = common._post_once(URL, b"{}", 5)

    assert esito == "transient"
    assert messaggio


class _Risposta:
    """Response-like minima: HttpClient espone solo status/reason/content."""

    def __init__(self, content: bytes, status_code: int = 200, reason: str = "OK") -> None:
        self.content = content
        self.status_code = status_code
        self.reason = reason


def test_risposta_gzip_viene_decompressa(monkeypatch):
    payload = b'{"row_id": 9, "values": []}'
    _client_con(
        HttpResult(response=_Risposta(gzip.compress(payload)), err=None),
        monkeypatch,
    )

    esito, valore = common._post_once(URL, b"{}", 5)

    assert esito == "ok"
    assert valore == {"row_id": 9, "values": []}


def test_json_troncato_e_transitorio(monkeypatch):
    """HTTP 200 con JSON incompleto è il guasto tipico del backend SAS."""
    _client_con(HttpResult(response=fake_response(200, text='{"values": ['), err=None), monkeypatch)

    esito, messaggio = common._post_once(URL, b"{}", 5)

    assert esito == "transient"
    assert "JSON non valido" in messaggio


def test_api_post_ritenta_dopo_un_reset(monkeypatch):
    """Fine a fine: il reset consuma un tentativo, il secondo passa."""
    chiamate = []

    def fake_new_client(_timeout):
        chiamate.append(1)
        fake = FakeHttpClient()
        if len(chiamate) == 1:
            fake.responses[URL] = HttpResult(
                response=None,
                err=RemoteDisconnected("Remote end closed connection without response"),
            )
        else:
            fake.responses[URL] = HttpResult(
                response=fake_response(200, text='{"row_id": 7}'),
                err=None,
            )
        return fake

    monkeypatch.setattr(common, "_new_client", fake_new_client)

    risultato = common.api_post("getDatiOsservatorio", {"id_osservatorio": "475"})

    assert risultato == {"row_id": 7}
    assert len(chiamate) == 2


def test_post_invia_content_type_json(monkeypatch):
    fake = _client_con(
        HttpResult(response=fake_response(200, text="{}"), err=None),
        monkeypatch,
    )

    common._post_once(URL, b'{"id_osservatorio":"475"}', 5)

    assert fake.requests[0][2]["headers"]["Content-Type"] == "application/json"
    assert fake.requests[0][2]["data"] == b'{"id_osservatorio":"475"}'
