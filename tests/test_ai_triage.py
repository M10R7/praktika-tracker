"""
Unit and API tests for AI Practice Triage & PII-Redactor (ADR-002 / Lab 12).
Author: Сәбитов Азамат (гр. АЖ-47)
"""

from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient

from src.main import app
from src.services.ai_triage import (
    KZ_CHARS,
    detect_language,
    parse_llm_json_response,
    parse_retry_after_seconds,
    redact_pii,
    reset_triage_state,
    resolve_llm_provider,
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


def test_russian_question_in_kazakh_ui_stays_russian():
    """Russian query must ALWAYS get a Russian step-by-step reply even when UI is in KZ."""
    assert detect_language("как сделать договор", preferred_lang="kz") == "ru"
    res = triage_student_inquiry("как сделать договор", use_llm=False, lang="kz")
    assert res["category"] == "CONTRACT_SIGN"
    assert not any(ch in KZ_CHARS for ch in res["suggested_reply"])
    assert "/apply" in res["suggested_reply"]
    assert res["action_url"] == "/apply"


def test_kazakh_without_diacritics_detected_correctly():
    """Kazakh typed on a Russian keyboard should still receive a Kazakh reply."""
    assert detect_language("салем калай шарт жасаймын", preferred_lang="ru") == "kz"
    res = triage_student_inquiry("салем калай шарт жасаймын", use_llm=False, lang="ru")
    assert res["category"] == "CONTRACT_SIGN"
    assert any(ch in KZ_CHARS for ch in res["suggested_reply"])


def test_smart_kb_distinguishes_subtopics_in_same_category():
    """Smart Local KB must give tailored answers to distinct questions within CONTRACT_SIGN."""
    r_make = triage_student_inquiry("как сделать договор", use_llm=False, lang="ru")
    r_ecp = triage_student_inquiry(
        "у компании нет мокрой печати, можно ЭЦП?", use_llm=False, lang="ru"
    )
    r_dl = triage_student_inquiry(
        "где скачать готовый бланк договора 107?", use_llm=False, lang="ru"
    )

    assert r_make["category"] == r_ecp["category"] == r_dl["category"] == "CONTRACT_SIGN"
    assert len({r_make["category_title"], r_ecp["category_title"], r_dl["category_title"]}) == 3
    assert "Подайте заявку" in r_make["suggested_reply"]
    assert "ЭЦП" in r_ecp["suggested_reply"]
    assert "Согласовано" in r_dl["suggested_reply"]


def test_llm_402_cooldown_activates_half_open_circuit_breaker():
    """HTTP 402 rate limit should engage cooldown so subsequent calls don't hang waiting on 402."""
    reset_triage_state()
    assert parse_retry_after_seconds('{"message": "Retry after 40s"}') == 40

    mock_resp = MagicMock()
    mock_resp.status_code = 402
    mock_resp.text = '{"error":{"code":"FREE_LIMIT","message":"Retry after 35s"}}'
    mock_resp.headers = {}

    with patch("src.services.ai_triage.requests.post", return_value=mock_resp) as mock_post:
        r1 = triage_student_inquiry("как сделать договор", use_llm=True, lang="kz")
        r2 = triage_student_inquiry("как перейти на 5 шаг в приказ?", use_llm=True, lang="kz")

        assert mock_post.call_count == 1
        assert "Smart Local KB" in r1["engine_used"]
        assert "limit:" in r1["engine_used"]
        assert "Smart Local KB" in r2["engine_used"]
        assert r1["category"] == "CONTRACT_SIGN"
        assert r2["category"] == "STATUS_TRACK"
        assert "Подайте заявку" in r1["suggested_reply"]
        assert "приказ" in r2["suggested_reply"].lower()
    reset_triage_state()


def test_llm_success_cached_on_repeat_request():
    """Successful Live LLM answers should be cached to avoid redundant calls."""
    reset_triage_state()
    mock_resp = MagicMock()
    mock_resp.status_code = 200
    mock_resp.json.return_value = {
        "choices": [
            {
                "message": {
                    "content": '{"category": "CONTRACT_SIGN", "reply": "Подайте заявку в /apply и скачайте договор в /tracker."}'
                }
            }
        ]
    }

    with patch("src.services.ai_triage.requests.post", return_value=mock_resp) as mock_post:
        r1 = triage_student_inquiry("как сделать договор", use_llm=True, lang="kz")
        r2 = triage_student_inquiry("как сделать договор", use_llm=True, lang="kz")

        assert mock_post.call_count == 1
        assert "Live LLM" in r1["engine_used"]
        assert "cached" in r2["engine_used"]
        assert r1["suggested_reply"] == r2["suggested_reply"]
    reset_triage_state()


def test_resolve_llm_provider_priority(monkeypatch):
    """Groq > Gemini > Ollama > Pollinations default provider resolution."""
    for key in (
        "GROQ_API_KEY",
        "GEMINI_API_KEY",
        "OLLAMA_MODEL",
        "AI_TRIAGE_ENDPOINT",
        "AI_TRIAGE_API_KEY",
    ):
        monkeypatch.delenv(key, raising=False)

    assert resolve_llm_provider()[0] == "Pollinations"

    monkeypatch.setenv("OLLAMA_MODEL", "qwen2.5:7b")
    assert resolve_llm_provider()[0] == "Ollama"

    monkeypatch.setenv("GEMINI_API_KEY", "test-gemini")
    assert resolve_llm_provider()[0] == "Gemini"

    monkeypatch.setenv("GROQ_API_KEY", "test-groq")
    assert resolve_llm_provider()[0] == "Groq"
