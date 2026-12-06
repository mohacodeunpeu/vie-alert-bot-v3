import json

import auth
import main
import scraper


class R:
    def __init__(self, code, data=None, text=""):
        self.status_code, self._d, self.text = code, data, text

    def json(self):
        return self._d


def _run(monkeypatch, tmp_path, post, get, token="t"):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(auth, "get_token", lambda: token)
    monkeypatch.setattr(scraper.requests, "post", post)
    monkeypatch.setattr(scraper.requests, "get", get)
    monkeypatch.setattr(scraper.time, "sleep", lambda s: None)
    offers = scraper.fetch_offers()
    main._ecrire_sante(len(offers), 0)
    return offers, json.loads((tmp_path / "vie_sante.json").read_text())


def test_toutes_les_sources_en_panne(monkeypatch, tmp_path):
    _, s = _run(monkeypatch, tmp_path, lambda *a, **k: R(403, text="Unavailable"), lambda *a, **k: R(500))
    assert s["verdict"] == "sources_indisponibles"
    assert s["sources"]["civiweb"]["detail"] == "HTTP 403"


def test_jeton_refuse(monkeypatch, tmp_path):
    _, s = _run(monkeypatch, tmp_path, lambda *a, **k: R(401), lambda *a, **k: R(500))
    assert s["verdict"] == "erreur_authentification"


def test_source_officielle_sans_nouveaute(monkeypatch, tmp_path):
    raw = {"id": 1, "missionTitle": "Business developer", "organizationName": "X", "creationDate": "2026-12-05T10:00:00"}
    calls = []

    def post(url, json=None, **k):
        calls.append(json)
        return R(200, {"result": [raw], "count": 1})

    offers, s = _run(monkeypatch, tmp_path, post, lambda *a, **k: R(500))
    assert url_ok(calls) and offers and s["verdict"] == "ok_sans_nouveaute"


def url_ok(calls):
    return calls[0]["skip"] == 0 and calls[0]["limit"] == scraper.CIVIWEB_PAGE_SIZE
