"""
Unit and API tests for AI Practice Triage & PII-Redactor (ADR-002 / Lab 12).
Author: Сәбитов Азамат (гр. АЖ-47)
"""

import pytest
from fastapi.testclient import TestClient

from src.main import app
from src.services.ai_triage import (
    detect_language,
    parse_llm_json_response,
    redact_pii,
    triage_student_inquiry,
)

client = TestClient(app)


def test_pii_redactor_masks_iin_phone_and_email():
    """Law of RK No. 94-V: 12-digit IIN/BIN, phone and email must be redacted."""
    raw = "ИИН 030514500012, звоните +7 (707) 812-44-55 или azamat.sabitov@enu.kz"
    cleaned, count = redact_pii(raw)
    assert "030514500012" not in cleaned
    assert "812-44-55" not in cleaned
    assert "azamat.sabitov@enu.kz" not in cleaned
    assert "<IIN_BIN>" in cleaned
    assert "<PHONE>" in cleaned
    assert "<EMAIL>" in cleaned
    assert count == 3


@pytest.mark.parametrize(
    "text,expected_category",
    [
        ("Где скачать бланк трехстороннего договора 107?", "CONTRACT_SIGN"),
        ("Kaspi компаниясы мөр (печать) қоймай жатыр, бола ма?", "CONTRACT_SIGN"),
        ("Менің өтінішім қай кезеңде тұр? Бұйрыққа кірдім бе?", "STATUS_TRACK"),
        ("БИН выдает ошибку контрольного разряда, базаны ауыстыруға бола ма?", "COMPANY_BIN"),
        ("Скан PDF весит 14 мегабайт и сервер его отклоняет", "SCAN_UPLOAD"),
        ("Я уезжаю по программе академической мобильности в Польшу", "ESCALATE_COMPLEX"),
        ("Мен ресми түрде Junior болып жұмыс істеймін, еңбек шартым бар", "ESCALATE_COMPLEX"),
    ],
)
def test_ai_triage_bilingual_classification(text: str, expected_category: str):
    res = triage_student_inquiry(text, use_llm=False)
    assert res["category"] == expected_category
    assert "ADR-002" in res["disclaimer"]


def test_api_support_triage_endpoint():
    """POST /api/v1/support/triage masks PII and returns actionable guidance."""
    res = client.post(
        "/api/v1/support/triage",
        json={
            "message": "Мой ИИН 030514500012, почему не грузится скан PDF 15 МБ?",
            "use_llm": False,
        },
    )
    assert res.status_code == 200
    data = res.json()
    assert data["category"] == "SCAN_UPLOAD"
    assert data["pii_redacted_count"] == 1
    assert "030514500012" not in data["redacted_text"]
    assert data["needs_human_coordinator"] is False


def test_api_support_triage_escalation_flag():
    """Complex cases must set needs_human_coordinator=True."""
    res = client.post(
        "/api/v1/support/triage",
        json={
            "message": "Заболел, есть больничный лист, прошу перенести сроки практики",
            "use_llm": False,
        },
    )
    assert res.status_code == 200
    data = res.json()
    assert data["category"] == "ESCALATE_COMPLEX"
    assert data["needs_human_coordinator"] is True


def test_ai_triage_kazakh_auto_language_reply():
    """Kazakh student questions must receive Kazakh guidance even in fallback mode."""
    res = triage_student_inquiry(
        "Kaspi компаниясы мөр қоймай жатыр, ЭЦҚ арқылы бола ма?", use_llm=False
    )
    assert detect_language("мөр қоймай жатыр") == "kz"
    assert res["category"] == "CONTRACT_SIGN"
    assert "ЕҰУ" in res["suggested_reply"]
    assert res["latency_ms"] >= 0


def test_llm_json_response_parser():
    """Parser must handle raw JSON and markdown-wrapped JSON cleanly."""
    cat, reply = parse_llm_json_response(
        '```json\n{"category": "COMPANY_BIN", "reply": "БСН 12 цифрдан тұрады."}\n```'
    )
    assert cat == "COMPANY_BIN"
    assert reply == "БСН 12 цифрдан тұрады."
