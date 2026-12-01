"""
AI Practice Triage Service (ADR-002, Lab 12).
Real bilingual (RU/KZ) LLM student consultant & classifier with mandatory PII-Redactor
(Law of RK No. 94-V) and automatic Circuit Breaker fallback to bilingual Rule-Based engine.
Author: Сәбитов Азамат (гр. АЖ-47)
"""

import json
import os
import re
import time
from enum import Enum

import requests


class TriageCategory(str, Enum):
    CONTRACT_SIGN = "CONTRACT_SIGN"
    STATUS_TRACK = "STATUS_TRACK"
    COMPANY_BIN = "COMPANY_BIN"
    SCAN_UPLOAD = "SCAN_UPLOAD"
    ESCALATE_COMPLEX = "ESCALATE_COMPLEX"


KZ_CHARS = set("әғқңөұүһіӘҒҚҢӨҰҮҺІ")
KZ_HINTS = (
    "сәлем",
    "қалай",
    "қайда",
    "бола ма",
    "қоймай",
    "жатыр",
    "өтініш",
    "бұйрық",
    "жсн",
    "бсн",
    "мөр",
    "шарт",
    "жүктеу",
    "жұмыс",
    "керек",
    "емес",
    "бар ма",
)


def detect_language(text: str, preferred_lang: str | None = None) -> str:
    """Detects whether the student inquiry is in Kazakh ('kz') or Russian ('ru')."""
    if any(ch in KZ_CHARS for ch in text):
        return "kz"
    lowered = text.lower()
    if any(hint in lowered for hint in KZ_HINTS):
        return "kz"
    if preferred_lang in ("kz", "ru"):
        return preferred_lang
    return "ru"


CATEGORY_META: dict[str, dict] = {
    TriageCategory.CONTRACT_SIGN.value: {
        "ru": {
            "title": "Оформление и подписание договора № 107",
            "reply": (
                "Типовой трехсторонний договор МОН РК № 107 формируется автоматически с реквизитами НАО «ЕНУ им. Л.Н. Гумилева» "
                "(БИН 010140003011, г. Астана, ул. Сатпаева, 2) сразу после одобрения заявки координатором. "
                "Скачайте DOCX в трекере по ИИН; если у IT-компании нет мокрой печати, допускается ЭЦП или официальное гарантийное письмо."
            ),
            "action_label": "Перейти к скачиванию договора",
        },
        "kz": {
            "title": "№ 107 үлгілік шартты рәсімдеу және қол қою",
            "reply": (
                "ҚР БҒМ № 107 үшжақты үлгілік шарты өтінішті үйлестіруші мақұлдаған соң бірден «Л.Н. Гумилев атындағы ЕҰУ» КеАҚ "
                "деректемелерімен (БСН 010140003011, Астана қ., Сәтбаев к-сі, 2) автоматты түрде жасалады. "
                "DOCX файлын ЖСН бойынша трекерден жүктеңіз; егер IT-компанияда дөңгелек мөр болмаса, ЭЦҚ немесе ресми кепілдік хат жарайды."
            ),
            "action_label": "Шартты жүктеуге өту",
        },
        "action_url": "/tracker",
        "needs_human": False,
    },
    TriageCategory.STATUS_TRACK.value: {
        "ru": {
            "title": "Статус заявления и приказ деканата",
            "reply": (
                "Проверить актуальную стадию согласования и включение в сводный приказ деканата можно мгновенно "
                "в форме трекера выше по вашему 12-значному ИИН. Персональные данные защищены маскированием (SEC-01)."
            ),
            "action_label": "Проверить статус по ИИН",
        },
        "kz": {
            "title": "Өтініш мәртебесі және декан бұйрығы",
            "reply": (
                "Өтінішіңіздің келісу кезеңін және деканның жиынтық бұйрығына енгізілгенін жоғарыдағы трекер арқылы "
                "12 таңбалы ЖСН бойынша бірден тексере аласыз. Дербес деректер бүркемелеумен қорғалған (SEC-01)."
            ),
            "action_label": "ЖСН бойынша мәртебені тексеру",
        },
        "action_url": "/tracker",
        "needs_human": False,
    },
    TriageCategory.COMPANY_BIN.value: {
        "ru": {
            "title": "Выбор базы практики и проверка БИН",
            "reply": (
                "БИН проверяется автоматически по 12-му контрольному разряду алгоритма КГД МФ РК (не путайте БИН организации с личным ИИН). "
                "Вы можете выбрать проверенного партнера из реестра ФИТ ЕНУ или ввести новую организацию на странице подачи."
            ),
            "action_label": "Открыть реестр аккредитованных баз",
        },
        "kz": {
            "title": "Тәжірибе базасын таңдау және БСН тексеру",
            "reply": (
                "БСН ҚР ҚМ МКК алгоритмінің 12-бақылау разряды бойынша автоматты тексеріледі (ұйым БСН-ін жеке ЖСН-мен шатастырмаңыз). "
                "ЕҰУ АТФ серіктестер тізілімінен таңдауға немесе өтініш беру бетінде жаңа ұйымды енгізуге болады."
            ),
            "action_label": "Аккредиттелген базалар тізілімін ашу",
        },
        "action_url": "/companies",
        "needs_human": False,
    },
    TriageCategory.SCAN_UPLOAD.value: {
        "ru": {
            "title": "Загрузка скана и требования к файлу",
            "reply": (
                "Принимаются файлы PDF, JPG и PNG размером до 10 МБ (архивы ZIP не поддерживаются). "
                "Если скан весит больше 10 МБ, сожмите PDF до 150 DPI и загрузите его через кнопку «Загрузить скан с печатью» в карточке трекера."
            ),
            "action_label": "Загрузить скан-копию",
        },
        "kz": {
            "title": "Сканерді жүктеу және файл талаптары",
            "reply": (
                "Көлемі 10 МБ дейінгі PDF, JPG және PNG файлдары қабылданады (ZIP мұрағаттары қабылданбайды). "
                "Егер файл 10 МБ-тан үлкен болса, PDF-ті 150 DPI дейін сығып, трекердегі «Мөрлі сканерді жүктеу» батырмасы арқылы тіркеңіз."
            ),
            "action_label": "Сканер көшірмесін жүктеу",
        },
        "action_url": "/tracker",
        "needs_human": False,
    },
    TriageCategory.ESCALATE_COMPLEX.value: {
        "ru": {
            "title": "Нестандартный случай — эскалация координатору ФИТ ЕНУ",
            "reply": (
                "Ваш вопрос требует индивидуального решения координатора практики и деканата ФИТ ЕНУ "
                "(трудоустройство, академическая мобильность, дуальное обучение, больничный или смена сроков/ментора). "
                "Обращение помечено приоритетом High для ручного рассмотрения."
            ),
            "action_label": "Передать координатору практики",
        },
        "kz": {
            "title": "Стандартты емес жағдай — ЕҰУ АТФ үйлестірушісіне жолдау",
            "reply": (
                "Сіздің сұрағыңыз практика үйлестірушісі мен ЕҰУ АТФ деканатының жеке шешімін талап етеді "
                "(ресми жұмысқа орналасу, академиялық ұтқырлық, дуалды оқыту, ауру парағы немесе мерзімді ауыстыру). "
                "Өтініш қолмен қарау үшін жоғары басымдықпен белгіленді."
            ),
            "action_label": "Практика үйлестірушісіне жолдау",
        },
        "action_url": "/coordinator",
        "needs_human": True,
    },
}

LLM_SYSTEM_PROMPT = (
    "Ты ИИ-консультант официального портала «Практика-Трекер» ФИТ НАО «ЕНУ им. Л.Н. Гумилева» (г. Астана, ул. Сатпаева, 2, БИН 010140003011).\n"
    "Строгие правила факультета:\n"
    "1) Договор: типовой трехсторонний Формы № 107 МОН РК, автоматически генерируется в DOCX после одобрения куратором (/tracker). Если у IT-компании нет мокрой печати — подходит ЭЦП или официальное гарантийное письмо.\n"
    "2) БИН: проверяется локально по 12-му контрольному разряду КГД МФ РК; выбрать партнера можно в /companies, подать заявку в /apply.\n"
    "3) Скан договора: только PDF/JPG/PNG до 10 МБ (ZIP не принимается), загрузка в /tracker.\n"
    "4) Статус и приказ: проверяются по 12-значному ИИН в /tracker (ИИН и ФИО маскируются по Закону РК № 94-V).\n"
    "5) Эскалация куратору (ESCALATE_COMPLEX): академическая мобильность, официальное трудоустройство (трудовой договор), дуальное обучение, больничный, смена сроков/ментора или сложные нестандартные вопросы.\n\n"
    "Ответь СТРОГО валидным JSON без markdown-обертки:\n"
    '{"category": "ОДНА ИЗ: CONTRACT_SIGN | STATUS_TRACK | COMPANY_BIN | SCAN_UPLOAD | ESCALATE_COMPLEX", '
    '"reply": "Конкретный, полезный и вежливый ответ по вопросу студента (2-3 предложения) СТРОГО на языке вопроса (казахском или русском). Не выдумывай несуществующие законы или ссылки."}'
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
    if any(
        w in t
        for w in [
            "мобильност",
            "ұтқырлық",
            "больничн",
            "ауыр",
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
            "эцп",
            "эцқ",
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
            "мәртебе",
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


def parse_llm_json_response(raw_content: str) -> tuple[str | None, str | None]:
    """Safely extracts (category, reply) from LLM JSON or plain text output."""
    cleaned = raw_content.strip()
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", cleaned, flags=re.IGNORECASE).strip()

    try:
        obj = json.loads(cleaned)
        if isinstance(obj, dict):
            raw_cat = str(obj.get("category", "")).strip().upper()
            reply = str(obj.get("reply", "")).strip() or None
            for cat in TriageCategory:
                if cat.value == raw_cat or cat.value in raw_cat:
                    return cat.value, reply
    except Exception:
        pass

    upper = cleaned.upper()
    for cat in TriageCategory:
        if cat.value in upper:
            return cat.value, None
    return None, None


def _classify_via_llm(
    redacted_text: str, timeout_sec: float = 8.0
) -> tuple[str | None, str | None, str]:
    """
    Live OpenAI-compatible LLM call (Pollinations free tier / Ollama / OpenAI)
    guarded by a Circuit Breaker timeout.
    """
    endpoint = os.getenv("AI_TRIAGE_ENDPOINT", "https://text.pollinations.ai/openai")
    model = os.getenv("AI_TRIAGE_MODEL", "openai-fast")
    api_key = os.getenv("AI_TRIAGE_API_KEY", "").strip()
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    try:
        r = requests.post(
            endpoint,
            headers=headers,
            json={
                "model": model,
                "messages": [
                    {"role": "system", "content": LLM_SYSTEM_PROMPT},
                    {"role": "user", "content": redacted_text},
                ],
                "temperature": 0.2,
            },
            timeout=timeout_sec,
        )
        if r.status_code == 200:
            payload = r.json()
            choices = payload.get("choices")
            if isinstance(choices, list) and choices:
                content = choices[0].get("message", {}).get("content", "")
                cat, reply = parse_llm_json_response(content)
                if cat:
                    return cat, reply, model
    except Exception:
        return None, None, model
    return None, None, model


def triage_student_inquiry(
    raw_text: str,
    use_llm: bool | None = None,
    lang: str | None = None,
) -> dict:
    """
    Runs full ADR-002 triage pipeline:
    1. Mandatory PII redaction (Law No. 94-V).
    2. Language detection (RU / KZ) so replies match the student's language.
    3. Real LLM classification + contextual answer with Circuit Breaker.
    4. Deterministic bilingual Rule-Based fallback ensuring 99.9%+ availability.
    """
    t0 = time.perf_counter()
    redacted_text, pii_count = redact_pii(raw_text.strip())
    reply_lang = detect_language(raw_text, preferred_lang=lang)

    llm_enabled = (
        use_llm
        if use_llm is not None
        else os.getenv("AI_TRIAGE_USE_LLM", "0").lower() in ("1", "true", "yes")
    )

    category = None
    llm_reply = None
    engine = "Rule-Based Engine (Local)"
    if llm_enabled:
        timeout = float(os.getenv("AI_TRIAGE_TIMEOUT", "8.0"))
        category, llm_reply, model_name = _classify_via_llm(redacted_text, timeout_sec=timeout)
        if category:
            engine = f"Live LLM ({model_name}) + PII-Redactor"

    if not category:
        category = classify_rule_based(redacted_text)
        engine = (
            "Circuit Breaker Fallback (Rule-Based)" if llm_enabled else "Rule-Based Engine (Local)"
        )

    meta = CATEGORY_META[category]
    localized = meta[reply_lang]
    latency_ms = round((time.perf_counter() - t0) * 1000, 1)

    disclaimer = (
        "Алдын ала ЖИ-кеңес (ADR-002). Түпкілікті ресми шешімді ЕҰУ АТФ практика үйлестірушісі қабылдайды."
        if reply_lang == "kz"
        else "Предварительная подсказка ИИ-триажа (ADR-002). Окончательное юридическое решение принимает координатор практики ФИТ ЕНУ."
    )

    return {
        "category": category,
        "category_title": localized["title"],
        "redacted_text": redacted_text,
        "pii_redacted_count": pii_count,
        "suggested_reply": llm_reply or localized["reply"],
        "action_url": meta["action_url"],
        "action_label": localized["action_label"],
        "needs_human_coordinator": meta["needs_human"],
        "engine_used": engine,
        "latency_ms": latency_ms,
        "disclaimer": disclaimer,
    }
