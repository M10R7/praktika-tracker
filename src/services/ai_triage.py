"""
AI Practice Triage Service (ADR-002, Lab 12).
Bilingual (RU/KZ/mixed) student inquiry classifier with mandatory PII-Redactor
(Law of RK No. 94-V) and 3-second Circuit Breaker fallback to Rule-Based baseline.
Author: Сәбитов Азамат (гр. АЖ-47)
"""

import os
import re
from enum import Enum

import requests


class TriageCategory(str, Enum):
    CONTRACT_SIGN = "CONTRACT_SIGN"
    STATUS_TRACK = "STATUS_TRACK"
    COMPANY_BIN = "COMPANY_BIN"
    SCAN_UPLOAD = "SCAN_UPLOAD"
    ESCALATE_COMPLEX = "ESCALATE_COMPLEX"


CATEGORY_META: dict[str, dict] = {
    TriageCategory.CONTRACT_SIGN.value: {
        "title": "Оформление и подписание договора № 107",
        "reply": (
            "Типовой трехсторонний договор МОН РК № 107 формируется автоматически с реквизитами НАО «ЕНУ им. Л.Н. Гумилева» "
            "(БИН 010140003011, г. Астана, ул. Сатпаева, 2) сразу после одобрения заявки координатором. "
            "Скачайте DOCX в трекере по ИИН; при отсутствии мокрой печати у стартапа приложите справку/ЭЦП."
        ),
        "action_url": "/tracker",
        "action_label": "Перейти к скачиванию договора",
        "needs_human": False,
    },
    TriageCategory.STATUS_TRACK.value: {
        "title": "Статус заявления и приказ деканата",
        "reply": (
            "Проверить актуальную стадию согласования и включение в сводный приказ деканата можно мгновенно "
            "в форме трекера выше по вашему 12-значному ИИН. Персональные данные защищены маскированием (SEC-01)."
        ),
        "action_url": "/tracker",
        "action_label": "Проверить статус по ИИН",
        "needs_human": False,
    },
    TriageCategory.COMPANY_BIN.value: {
        "title": "Выбор базы практики и проверка БИН",
        "reply": (
            "БИН проверяется автоматически по контрольному разряду алгоритма КГД МФ РК (12 цифр, не путайте с ИИН). "
            "Вы можете выбрать проверенного партнера из каталога ФИТ ЕНУ или ввести новую организацию на странице подачи."
        ),
        "action_url": "/companies",
        "action_label": "Открыть каталог аккредитованных баз",
        "needs_human": False,
    },
    TriageCategory.SCAN_UPLOAD.value: {
        "title": "Загрузка скана и повторная подача",
        "reply": (
            "Принимаются файлы PDF, JPG и PNG размером до 10 МБ (архивы ZIP не поддерживаются). "
            "Если файл весит больше 10 МБ, сожмите PDF и загрузите его через кнопку «Загрузить скан» в карточке трекера."
        ),
        "action_url": "/tracker",
        "action_label": "Загрузить скан-копию",
        "needs_human": False,
    },
    TriageCategory.ESCALATE_COMPLEX.value: {
        "title": "Нестандартный случай — эскалация координатору ФИТ ЕНУ",
        "reply": (
            "Ваш вопрос требует индивидуального решения координатора практики и деканата ФИТ ЕНУ "
            "(трудоустройство, академическая мобильность, дуальное обучение, больничный или смена ментора). "
            "Обращение помечено приоритетом High для ручного рассмотрения."
        ),
        "action_url": "/coordinator",
        "action_label": "Передать координатору практики",
        "needs_human": True,
    },
}

LLM_SYSTEM_PROMPT = (
    "Классифицируй обращение студента ФИТ ЕНУ строго в одну из 5 категорий "
    "(CONTRACT_SIGN, STATUS_TRACK, COMPANY_BIN, SCAN_UPLOAD, ESCALATE_COMPLEX). "
    "Верни только код категории."
)


def redact_pii(text: str) -> tuple[str, int]:
    """
    Pre-flight PII sanitizer (Law of RK No. 94-V).
    Replaces 12-digit IIN/BIN, emails, and phone numbers with safe placeholders.
    """
    count = 0

    def _sub(pattern: str, repl: str, src: str) -> str:
        nonlocal count
        new_src, n = re.subn(pattern, repl, src)
        count += n
        return new_src

    cleaned = text
    cleaned = _sub(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", "<EMAIL>", cleaned)
    cleaned = _sub(r"\b\d{12}\b", "<IIN_BIN>", cleaned)
    cleaned = _sub(r"\+?\d[\d\s\-()]{8,14}\d", "<PHONE>", cleaned)
    return cleaned, count


def classify_rule_based(text: str) -> str:
    """Fast deterministic bilingual fallback classifier (0.003 ms, 0 cost)."""
    t = text.lower()
    # Check complex human-only escalation triggers first to protect Recall(ESCALATE_COMPLEX)
    if any(
        w in t
        for w in [
            "мобильност",
            "больничн",
            "денсаулық",
            "анықтама",
            "дуальн",
            "трудоустро",
            "еңбек шарт",
            "официально работаю",
            "жұмыс істеймін",
            "конфликт",
            "принтер",
            "дедлайн",
        ]
    ):
        return TriageCategory.ESCALATE_COMPLEX.value
    if any(
        w in t
        for w in [
            "скан",
            "мб",
            "мегабайт",
            "jpg",
            "pdf",
            "zip",
            "загрузить",
            "жүктеу",
            "отклонил",
            "отклонено",
            "прикрепить",
            "camscanner",
        ]
    ):
        return TriageCategory.SCAN_UPLOAD.value
    if any(
        w in t
        for w in [
            "бин",
            "бсн",
            "предприятия",
            "компанию",
            "каталог",
            "база",
            "базаны",
            "поменять",
            "сменить",
        ]
    ):
        return TriageCategory.COMPANY_BIN.value
    if any(
        w in t
        for w in [
            "договор",
            "шарт",
            "келісімшарт",
            "печать",
            "мөр",
            "107",
            "директор",
            "подпис",
            "даты",
        ]
    ):
        return TriageCategory.CONTRACT_SIGN.value
    if any(
        w in t
        for w in [
            "статус",
            "приказ",
            "бұйрық",
            "трекер",
            "одобрили",
            "кезеңде",
            "429",
            "иин",
            "жсн",
            "заявка не найдена",
        ]
    ):
        return TriageCategory.STATUS_TRACK.value
    return TriageCategory.ESCALATE_COMPLEX.value


def _classify_via_llm(redacted_text: str, timeout_sec: float = 3.0) -> str | None:
    """Optional cloud/local OpenAI-compatible LLM call guarded by a 3s Circuit Breaker."""
    endpoint = os.getenv("AI_TRIAGE_ENDPOINT", "https://text.pollinations.ai/openai")
    model = os.getenv("AI_TRIAGE_MODEL", "openai-fast")
    try:
        r = requests.post(
            endpoint,
            json={
                "model": model,
                "messages": [
                    {"role": "system", "content": LLM_SYSTEM_PROMPT},
                    {"role": "user", "content": redacted_text},
                ],
                "temperature": 0,
                "seed": 42,
            },
            timeout=timeout_sec,
        )
        if r.status_code == 200:
            raw = r.json()["choices"][0]["message"]["content"].strip().upper()
            for cat in TriageCategory:
                if cat.value in raw:
                    return cat.value
    except Exception:
        return None
    return None


def triage_student_inquiry(raw_text: str, use_llm: bool | None = None) -> dict:
    """
    Runs full ADR-002 triage pipeline:
    1. Mandatory PII redaction (Law No. 94-V).
    2. Optional LLM classification with 3.0s Circuit Breaker.
    3. Deterministic Rule-Based fallback ensuring 99.9%+ availability.
    """
    redacted_text, pii_count = redact_pii(raw_text.strip())
    llm_enabled = (
        use_llm
        if use_llm is not None
        else os.getenv("AI_TRIAGE_USE_LLM", "0").lower() in ("1", "true", "yes")
    )

    category = None
    engine = "Rule-Based Fallback (ADR-002)"
    if llm_enabled:
        category = _classify_via_llm(redacted_text, timeout_sec=3.0)
        if category:
            engine = "LLM API (with PII-Redactor)"

    if not category:
        category = classify_rule_based(redacted_text)
        engine = (
            "Rule-Based Circuit Breaker Fallback"
            if llm_enabled
            else "Hybrid Rule-Based Engine (Local)"
        )

    meta = CATEGORY_META[category]
    return {
        "category": category,
        "category_title": meta["title"],
        "redacted_text": redacted_text,
        "pii_redacted_count": pii_count,
        "suggested_reply": meta["reply"],
        "action_url": meta["action_url"],
        "action_label": meta["action_label"],
        "needs_human_coordinator": meta["needs_human"],
        "engine_used": engine,
        "disclaimer": (
            "Предварительная подсказка ИИ-триажа (ADR-002). "
            "Окончательное юридическое решение принимает координатор практики ФИТ ЕНУ."
        ),
    }
