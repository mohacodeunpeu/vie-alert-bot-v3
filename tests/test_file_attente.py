import json
from datetime import datetime

import apply_log


def _ecrire(tmp_path, log, pending):
    (tmp_path / "applied_log.json").write_text(json.dumps(log), encoding="utf-8")
    (tmp_path / "pending_review.json").write_text(json.dumps(pending), encoding="utf-8")


def test_echec_ne_compte_pas_dans_le_quota(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    today = datetime.now().strftime("%Y-%m-%d 10:00:00")
    _ecrire(tmp_path, [
        {"date": today, "offer_id": "1", "status": "applied", "success": False},
        {"date": today, "offer_id": "2", "status": "applied", "success": True},
    ], [])
    assert apply_log.count_today() == 1


def test_file_contient_echecs_et_quota(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    _ecrire(tmp_path, [
        {"offer_id": "1", "status": "applied", "success": False},
        {"offer_id": "2", "status": "applied", "success": True},
    ], [
        {"offer_id": "3", "score": 66, "status": "pending_review"},
        {"offer_id": "4", "score": 40, "status": "pending_review"},
        {"offer_id": "5", "score": 40, "status": "pending_review", "raison": "quota"},
    ])
    assert apply_log.ids_a_retenter(50, applied={"2"}) == {"1", "3", "5"}


def test_deja_postule_ou_trop_d_echecs_exclus(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    echecs = [{"offer_id": "9", "status": "applied", "success": False}] * apply_log.MAX_ECHECS
    _ecrire(tmp_path, echecs + [{"offer_id": "1", "status": "applied", "success": False}], [])
    assert apply_log.ids_a_retenter(50, applied={"1"}) == set()


def test_retirer_pending(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    _ecrire(tmp_path, [], [{"offer_id": "3"}, {"offer_id": "4"}])
    apply_log.retirer_pending("3")
    reste = json.loads((tmp_path / "pending_review.json").read_text(encoding="utf-8"))
    assert [r["offer_id"] for r in reste] == ["4"]
