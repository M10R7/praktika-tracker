"""
AI Practice Triage Service (ADR-002, Lab 12).
Real bilingual (RU/KZ) LLM student consultant & classifier with:
- Mandatory pre-flight PII-Redactor (Law of RK No. 94-V)
- Accurate language detection (KZ / RU) independent of UI locale
- Multi-provider OpenAI-compatible routing (Groq, Gemini, Ollama, Custom, Pollinations)
- Half-Open Circuit Breaker with Retry-After cooldown tracking + response cache
- 15-article Smart Bilingual Knowledge Base (Word + Char N-Gram Cosine Similarity)
Author: Сәбитов Азамат (гр. АЖ-47)
"""

import json
import math
import os
import re
import time
from collections import Counter
from enum import Enum

import requests

# Ensure local .env (if present) is loaded even when module is imported standalone
import src.core.config  # noqa: F401


class TriageCategory(str, Enum):
    CONTRACT_SIGN = "CONTRACT_SIGN"
    STATUS_TRACK = "STATUS_TRACK"
    COMPANY_BIN = "COMPANY_BIN"
    SCAN_UPLOAD = "SCAN_UPLOAD"
    ESCALATE_COMPLEX = "ESCALATE_COMPLEX"


KZ_CHARS = set("әғқңөұүһіӘҒҚҢӨҰҮҺІ")

KZ_HINTS = (
    "сәлем",
    "салем",
    "қалай",
    "калай",
    "қайда",
    "кайда",
    "бола ма",
    "қоймай",
    "коймай",
    "жатыр",
    "өтініш",
    "отиниш",
    "бұйрық",
    "буйрык",
    "жсн",
    "бсн",
    "мөр",
    "шарт",
    "келісімшарт",
    "келисимшарт",
    "жүктеу",
    "жуктеу",
    "жұмыс",
    "жумыс",
    "керек",
    "емес",
    "бар ма",
    "не істе",
    "не исте",
    "менің",
    "менин",
    "базаны",
    "ауыстыр",
    "тәжірибе",
    "тажирибе",
    "кері қайтар",
    "рахмет",
)

RU_EXACT_WORDS = {
    "как",
    "где",
    "что",
    "если",
    "меня",
    "мой",
    "моя",
    "мои",
    "мне",
    "нет",
    "есть",
    "или",
    "для",
    "при",
    "не",
    "иин",
    "бин",
    "шаг",
    "шага",
    "шаге",
}

RU_STEMS = (
    "сделать",
    "оформит",
    "создат",
    "получит",
    "скачат",
    "загрузит",
    "отправит",
    "проверит",
    "узнат",
    "поменят",
    "сменит",
    "подписат",
    "подпис",
    "печат",
    "договор",
    "заявк",
    "заявлен",
    "приказ",
    "статус",
    "ошибк",
    "отклонил",
    "отклонен",
    "отказ",
    "помог",
    "подскаж",
    "привет",
    "здравствуй",
    "добрый",
    "работаю",
    "больничн",
    "мобильност",
    "дуальн",
    "трудов",
    "срок",
    "дедлайн",
    "предприят",
    "отчет",
    "отчёт",
    "скан",
    "весит",
    "бланк",
    "почему",
    "зачем",
    "когда",
    "куда",
    "можно",
    "нельзя",
    "нужно",
    "надо",
    "распечат",
    "начать",
)

WORD_RE = re.compile(r"[a-zа-яёәғқңөұүһі0-9]+", re.IGNORECASE)


def detect_language(text: str, preferred_lang: str | None = None) -> str:
    """
    Detects whether the student inquiry is in Kazakh ('kz') or Russian ('ru').
    Prioritizes the actual language of the student's message over the UI locale.
    """
    if any(ch in KZ_CHARS for ch in text):
        return "kz"
    lowered = text.lower()
    if any(hint in lowered for hint in KZ_HINTS):
        return "kz"

    tokens = set(WORD_RE.findall(lowered))
    if tokens & RU_EXACT_WORDS:
        return "ru"
    if any(stem in lowered for stem in RU_STEMS):
        return "ru"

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


SMART_KB_ENTRIES: list[dict] = [
    {
        "id": "how_to_make_contract",
        "category": TriageCategory.CONTRACT_SIGN.value,
        "action_url": "/apply",
        "needs_human": False,
        "keywords": (
            "как сделать договор оформить договор создать договор получить договор "
            "где взять договор составить договор новый договор пошагово договор "
            "шарт қалай жасаймын шартты қалай рәсімдеймін келісімшарт жасау"
        ),
        "ru": {
            "title": "Как оформить договор практики (форма № 107)",
            "reply": (
                "Чтобы оформить трёхсторонний договор МОН РК № 107 (с реквизитами НАО «ЕНУ им. Л.Н. Гумилева», БИН 010140003011): "
                "1) Подайте заявку в разделе «Подать заявление» (/apply) и выберите базу практики; "
                "2) Дождитесь одобрения координатора ФИТ ЕНУ; "
                "3) Введите свой ИИН в трекере (/tracker) и нажмите «Скачать договор (DOCX)» — заполненный бланк сформируется автоматически."
            ),
            "action_label": "Перейти к подаче заявления",
        },
        "kz": {
            "title": "№ 107 практика шартын қалай рәсімдеуге болады",
            "reply": (
                "ҚР БҒМ № 107 үшжақты шартын («Л.Н. Гумилев атындағы ЕҰУ» КеАҚ, БСН 010140003011) рәсімдеу үшін: "
                "1) «Өтініш беру» (/apply) бетінде өтінім жіберіп, практика базасын таңдаңыз; "
                "2) ЕҰУ АТФ үйлестірушісінің мақұлдауын күтіңіз; "
                "3) Трекерге (/tracker) ЖСН енгізіп, «Шартты жүктеу (DOCX)» батырмасын басыңыз — дайын шарт автоматты түрде жасалады."
            ),
            "action_label": "Өтініш беру бетіне өту",
        },
    },
    {
        "id": "no_stamp_ecp",
        "category": TriageCategory.CONTRACT_SIGN.value,
        "action_url": "/tracker",
        "needs_human": False,
        "keywords": (
            "нет печати мокрая печать круглая печать без печати эцп эцқ "
            "мөр қоймай жатыр мөр жоқ гарантийное письмо кепілдік хат "
            "подпись директора электронная подпись kaspi компаниясы"
        ),
        "ru": {
            "title": "Подписание договора без мокрой печати (ЭЦП)",
            "reply": (
                "Если у IT-компании нет круглой (мокрой) печати, ФИТ НАО «ЕНУ им. Л.Н. Гумилева» принимает договор № 107 "
                "с электронной цифровой подписью (ЭЦП) юридического лица либо с официальным гарантийным письмом на бланке предприятия. "
                "Скачайте DOCX в трекере и прикрепите подписанный скан (PDF/JPG/PNG)."
            ),
            "action_label": "Перейти в трекер договора",
        },
        "kz": {
            "title": "Дөңгелек мөрсіз шартқа қол қою (ЭЦҚ)",
            "reply": (
                "Егер IT-компанияда дөңгелек (дымқыл) мөр болмаса, «Л.Н. Гумилев атындағы ЕҰУ» КеАҚ АТФ заңды тұлғаның ЭЦҚ-сымен "
                "қол қойылған № 107 шартты немесе компания бланкісіндегі ресми кепілдік хатты қабылдайды. "
                "Трекерден DOCX жүктеп, қол қойылған PDF-сканерді тіркеңіз."
            ),
            "action_label": "Шарт трекеріне өту",
        },
    },
    {
        "id": "download_docx_contract",
        "category": TriageCategory.CONTRACT_SIGN.value,
        "action_url": "/tracker",
        "needs_human": False,
        "keywords": (
            "где скачать бланк договора скачать docx шаблон 107 кнопка скачать договор "
            "не вижу договор шартты қайдан жүктеймін үлгісін жүктеу"
        ),
        "ru": {
            "title": "Где скачать готовый бланк договора (DOCX)",
            "reply": (
                "Кнопка «Скачать договор (DOCX)» открывается в трекере (/tracker) по вашему 12-значному ИИН сразу после перевода заявки "
                "в статус «Согласовано» координатором ФИТ ЕНУ. В файл уже подставлены ваши данные, реквизиты ЕНУ (БИН 010140003011) и базы практики."
            ),
            "action_label": "Открыть трекер по ИИН",
        },
        "kz": {
            "title": "Дайын шарт бланкісін (DOCX) қайдан жүктеуге болады",
            "reply": (
                "«Шартты жүктеу (DOCX)» батырмасы ЕҰУ АТФ үйлестірушісі өтінішті «Келісілді» мәртебесіне ауыстырған соң бірден "
                "трекерде (/tracker) 12 таңбалы ЖСН бойынша ашылады. Файлда ЕҰУ (БСН 010140003011) және компания деректемелері дайын тұрады."
            ),
            "action_label": "ЖСН бойынша трекерді ашу",
        },
    },
    {
        "id": "move_to_order_step5",
        "category": TriageCategory.STATUS_TRACK.value,
        "action_url": "/tracker",
        "needs_human": False,
        "keywords": (
            "как перейти на 5 шаг шаг 4 шаг 5 приказ декана бұйрыққа кірдім бе "
            "попасть в приказ когда приказ зачисление в приказ номер приказа декан бұйрығы"
        ),
        "ru": {
            "title": "Переход на шаг 5 — включение в приказ деканата",
            "reply": (
                "Чтобы заявка перешла с шага 4 («Договор DOCX») на шаг 5 («Приказ декана»), скачайте договор, подпишите его на предприятии "
                "и загрузите скан через кнопку «Загрузить скан с печатью». После проверки координатор ФИТ ЕНУ присвоит номер приказа (например, № 172-П)."
            ),
            "action_label": "Проверить этап в трекере",
        },
        "kz": {
            "title": "5-кезеңге өту — декан бұйрығына енгізу",
            "reply": (
                "Өтініш 4-кезеңнен («DOCX шарты») 5-кезеңге («Декан бұйрығы») өтуі үшін шартты жүктеп, кәсіпорында қол қойғызып, "
                "сканерді трекерге жүктеңіз. Тексерген соң ЕҰУ АТФ үйлестірушісі декан бұйрығының нөмірін (мысалы, № 172-П) бекітеді."
            ),
            "action_label": "Трекердегі кезеңді тексеру",
        },
    },
    {
        "id": "check_status_iin",
        "category": TriageCategory.STATUS_TRACK.value,
        "action_url": "/tracker",
        "needs_human": False,
        "keywords": (
            "проверить статус где моя заявка на каком этапе заявка не найдена "
            "ошибка 429 трекер иин өтініш мәртебесі қай кезеңде тұр жсн тексеру"
        ),
        "ru": {
            "title": "Проверка статуса заявления по ИИН (SEC-01)",
            "reply": (
                "Введите 12-значный ИИН в форму трекера выше — отобразится 5-шаговая шкала прогресса без пароля и регистрации. "
                "ФИО и ИИН маскируются по Закону РК № 94-V; действует защита от перебора (до 15 запросов/мин, код 429 снимается через минуту)."
            ),
            "action_label": "Проверить статус по ИИН",
        },
        "kz": {
            "title": "ЖСН бойынша өтініш мәртебесін тексеру (SEC-01)",
            "reply": (
                "Жоғарыдағы трекерге 12 таңбалы ЖСН енгізіңіз — құпиясөзсіз 5 кезеңді прогресс шкаласы көрінеді. "
                "Аты-жөні мен ЖСН ҚР № 94-V Заңы бойынша автоматты бүркемеленеді (минутына 15 сұранысқа дейін қорғаныс бар)."
            ),
            "action_label": "ЖСН бойынша мәртебені тексеру",
        },
    },
    {
        "id": "rejected_application",
        "category": TriageCategory.STATUS_TRACK.value,
        "action_url": "/apply",
        "needs_human": False,
        "keywords": (
            "заявку отклонили статус отклонено причина отказа отказ координатора "
            "что делать если отклонили өтініш қабылданбады кері қайтарылды"
        ),
        "ru": {
            "title": "Что делать, если заявление отклонено (US-06)",
            "reply": (
                "Откройте карточку заявки в трекере по ИИН — в красном блоке указана точная причина отказа от координатора ФИТ ЕНУ. "
                "Исправьте замечание (например, уточните БИН или профиль компании) и подайте исправленную заявку на странице «Подать заявление»."
            ),
            "action_label": "Подать исправленную заявку",
        },
        "kz": {
            "title": "Өтініш кері қайтарылса не істеу керек (US-06)",
            "reply": (
                "Трекерде ЖСН бойынша карточканы ашыңыз — қызыл блокта ЕҰУ АТФ үйлестірушісінің нақты себебі көрсетілген. "
                "Ескертуді түзетіп, «Өтініш беру» бөлімі арқылы жаңа өтініш жіберіңіз."
            ),
            "action_label": "Түзетілген өтініш беру",
        },
    },
    {
        "id": "print_pdf_sheet",
        "category": TriageCategory.STATUS_TRACK.value,
        "action_url": "/tracker",
        "needs_human": False,
        "keywords": (
            "распечатать отчет печать pdf справка о статусе лист статуса "
            "басып шығару pdf есеп скачать отчет для кафедры"
        ),
        "ru": {
            "title": "Печать и сохранение PDF-листа статуса",
            "reply": (
                "После поиска заявки по ИИН в трекере нажмите «Печать / PDF отчёт» справа внизу карточки. "
                "Портал сформирует официальный лист статуса НАО «ЕНУ им. Л.Н. Гумилева» с полями подписей координатора и ментора."
            ),
            "action_label": "Открыть лист статуса в трекере",
        },
        "kz": {
            "title": "Мәртебе парағын басып шығару және PDF сақтау",
            "reply": (
                "Трекерде ЖСН бойынша өтінішті тапқан соң төменгі оң жақтағы «Басып шығару / PDF есеп» батырмасын басыңыз. "
                "Портал үйлестіруші мен жетекші қолдарына арналған ЕҰУ ресми парағын дайындайды."
            ),
            "action_label": "Трекерде мәртебе парағын ашу",
        },
    },
    {
        "id": "practice_types_and_start",
        "category": TriageCategory.STATUS_TRACK.value,
        "action_url": "/apply",
        "needs_human": False,
        "keywords": (
            "с чего начать как подать заявку виды практики производственная преддипломная "
            "учебная исследовательская неден бастау керек өтініш қалай беремін"
        ),
        "ru": {
            "title": "С чего начать оформление практики в ФИТ ЕНУ",
            "reply": (
                "Маршрут состоит из 5 шагов: 1) Выберите базу в /companies и подайте заявку в /apply (учебная, производственная, преддипломная или исследовательская); "
                "2) Дождитесь одобрения координатора; 3) Скачайте авто-договор DOCX; 4) Загрузите скан с печатью/ЭЦП; 5) Получите номер приказа деканата."
            ),
            "action_label": "Перейти к подаче заявления",
        },
        "kz": {
            "title": "ЕҰУ АТФ-да практиканы рәсімдеуді неден бастау керек",
            "reply": (
                "Процесс 5 кезеңнен тұрады: 1) /companies тізілімінен базаны таңдап, /apply бетінде өтініш беріңіз; "
                "2) Үйлестіруші мақұлдауын күтіңіз; 3) Автоматты DOCX шартты жүктеңіз; 4) Мөр/ЭЦҚ қойылған сканерді тіркеңіз; 5) Декан бұйрығын бақылаңыз."
            ),
            "action_label": "Өтініш беру бетіне өту",
        },
    },
    {
        "id": "bin_validation_error",
        "category": TriageCategory.COMPANY_BIN.value,
        "action_url": "/companies",
        "needs_human": False,
        "keywords": (
            "ошибка бин неверный бин контрольный разряд 12 цифр не принимается бин "
            "бсн қате бсн дұрыс емес бақылау разряды кгд мкк"
        ),
        "ru": {
            "title": "Ошибка проверки БИН организации (алгоритм КГД РК)",
            "reply": (
                "Портал проверяет БИН локально по 12-му контрольному разряду КГД МФ РК: убедитесь, что вводите 12-значный БИН юридического лица, "
                "а не личный ИИН директора (у БИН 5-я цифра обычно 4, 5 или 6). Либо выберите проверенную компанию из реестра партнёров ФИТ ЕНУ (/companies)."
            ),
            "action_label": "Открыть реестр проверенных баз",
        },
        "kz": {
            "title": "Ұйым БСН-ін тексеру қатесі (ҚР МКК алгоритмі)",
            "reply": (
                "Портал БСН-ді ҚР ҚМ МКК 12-бақылау разряды бойынша автоматты тексереді: директордың жеке ЖСН-ін емес, "
                "заңды тұлғаның 12 таңбалы БСН-ін енгізгеніңізге көз жеткізіңіз. Немесе ЕҰУ АТФ серіктестер тізілімінен (/companies) таңдаңыз."
            ),
            "action_label": "Тексерілген базалар тізілімін ашу",
        },
    },
    {
        "id": "choose_or_change_company",
        "category": TriageCategory.COMPANY_BIN.value,
        "action_url": "/companies",
        "needs_human": False,
        "keywords": (
            "выбрать компанию база практики своя компания добавить организацию "
            "поменять базу сменить компанию реестр баз базаны ауыстыру жаңа ұйым"
        ),
        "ru": {
            "title": "Выбор или смена базы практики ФИТ ЕНУ",
            "reply": (
                "В реестре ФИТ ЕНУ (/companies) аккредитованы IT-партнёры (Kaspi, АО «НИТ», Нацбанк РК, Astana Hub и др.) — "
                "реквизиты подставятся автоматически. Если вашей компании нет в реестре, переключитесь на «Ввести новую компанию» в форме /apply и укажите её валидный БИН."
            ),
            "action_label": "Перейти в реестр баз практики",
        },
        "kz": {
            "title": "ЕҰУ АТФ практика базасын таңдау немесе ауыстыру",
            "reply": (
                "ЕҰУ АТФ тізілімінде (/companies) негізгі IT-серіктестер (Kaspi, «ҰАТ» АҚ, ҚР Ұлттық Банкі, Astana Hub т.б.) тіркелген. "
                "Егер компанияңыз тізімде жоқ болса, /apply бетінде «Жаңа ұйым енгізу» режимін таңдап, дұрыс БСН көрсетіңіз."
            ),
            "action_label": "Практика базалары тізіліміне өту",
        },
    },
    {
        "id": "scan_size_and_format",
        "category": TriageCategory.SCAN_UPLOAD.value,
        "action_url": "/tracker",
        "needs_human": False,
        "keywords": (
            "скан pdf 14 мб 15 мб больше 10 мб мегабайт не загружается zip архив "
            "сжать pdf camscanner загрузить скан сканер жүктеу файл үлкен jpg png"
        ),
        "ru": {
            "title": "Загрузка скана договора (форматы и лимит 10 МБ)",
            "reply": (
                "Сервер принимает только PDF, JPG и PNG размером строго до 10 МБ (архивы ZIP блокируются проверкой безопасности). "
                "Если скан весит больше 10 МБ, сожмите PDF до 150 DPI и загрузите его через «Загрузить скан с печатью» в карточке трекера."
            ),
            "action_label": "Загрузить скан-копию",
        },
        "kz": {
            "title": "Шарт сканерін жүктеу (форматтар және 10 МБ шегі)",
            "reply": (
                "Сервер көлемі 10 МБ дейінгі PDF, JPG және PNG файлдарын ғана қабылдайды (ZIP мұрағаттары қауіпсіздік ережесі бойынша бұғатталады). "
                "Егер файл 10 МБ-тан үлкен болса, PDF-ті 150 DPI дейін сығып, трекердегі «Мөрлі сканерді жүктеу» батырмасы арқылы тіркеңіз."
            ),
            "action_label": "Сканер көшірмесін жүктеу",
        },
    },
    {
        "id": "academic_mobility",
        "category": TriageCategory.ESCALATE_COMPLEX.value,
        "action_url": "/coordinator",
        "needs_human": True,
        "keywords": (
            "академическая мобильность за границей польша обмен зарубежная стажировка "
            "академиялық ұтқырлық шетелде оқу"
        ),
        "ru": {
            "title": "Академическая мобильность — эскалация координатору",
            "reply": (
                "Прохождение практики по программе академической мобильности (включая зарубежные вузы и стажировки) "
                "оформляется индивидуально через координатора практики и деканат ФИТ ЕНУ. Подготовьте письмо-приглашение для ручного согласования."
            ),
            "action_label": "Передать координатору практики",
        },
        "kz": {
            "title": "Академиялық ұтқырлық — үйлестірушіге жолдау",
            "reply": (
                "Академиялық ұтқырлық бағдарламасы (шетелдік ЖОО мен тағылымдамалар) бойынша практика ЕҰУ АТФ үйлестірушісімен "
                "және деканатымен жеке келісіледі. Қолмен келісу үшін шақыру хатын дайындаңыз."
            ),
            "action_label": "Практика үйлестірушісіне жолдау",
        },
    },
    {
        "id": "official_employment_dual",
        "category": TriageCategory.ESCALATE_COMPLEX.value,
        "action_url": "/coordinator",
        "needs_human": True,
        "keywords": (
            "официально работаю трудовой договор дуальное обучение junior "
            "работаю по специальности трудоустройство еңбек шарты ресми жұмыс істеймін дуалды"
        ),
        "ru": {
            "title": "Официальное трудоустройство и дуальное обучение",
            "reply": (
                "Если вы официально трудоустроены по IT-специальности, практику можно оформить по месту работы на основании трудового договора и справки. "
                "Поскольку требуется проверка соответствия должности образовательной программе, обращение эскалировано координатору ФИТ ЕНУ."
            ),
            "action_label": "Передать координатору практики",
        },
        "kz": {
            "title": "Ресми жұмысқа орналасу және дуалды оқыту",
            "reply": (
                "Егер IT-мамандығы бойынша ресми жұмыс істесеңіз, еңбек шарты мен жұмыс орнынан анықтама негізінде практиканы жұмыс орнында өтуге болады. "
                "Лауазым сәйкестігін тексеру үшін өтініш ЕҰУ АТФ үйлестірушісіне жолданды."
            ),
            "action_label": "Практика үйлестірушісіне жолдау",
        },
    },
    {
        "id": "sick_leave_dates",
        "category": TriageCategory.ESCALATE_COMPLEX.value,
        "action_url": "/coordinator",
        "needs_human": True,
        "keywords": (
            "больничный заболел перенос сроков продлить практику дедлайн даты практики "
            "ауырып қалдым ауру парағы денсаулық анықтама мерзімді ауыстыру"
        ),
        "ru": {
            "title": "Больничный лист и перенос сроков практики",
            "reply": (
                "Перенос или продление сроков практики по состоянию здоровья оформляется отдельным распоряжением деканата ФИТ ЕНУ "
                "при наличии официальной медицинской справки (форма 027/у или больничный лист). Обращение помечено приоритетом High для координатора."
            ),
            "action_label": "Передать координатору практики",
        },
        "kz": {
            "title": "Ауру парағы және практика мерзімін ауыстыру",
            "reply": (
                "Денсаулық жағдайына байланысты практика мерзімін ауыстыру немесе ұзарту ресми медициналық анықтама негізінде "
                "ЕҰУ АТФ деканатының жеке өкімімен рәсімделеді. Өтініш үйлестірушіге жоғары басымдықпен жолданды."
            ),
            "action_label": "Практика үйлестірушісіне жолдау",
        },
    },
    {
        "id": "mentor_zero_login",
        "category": TriageCategory.ESCALATE_COMPLEX.value,
        "action_url": "/coordinator",
        "needs_human": True,
        "keywords": (
            "конфликт ментор сменить руководителя руководитель предприятия "
            "ссылка для ментора zero login жетекшіні ауыстыру ментор сілтеме"
        ),
        "ru": {
            "title": "Подтверждение или смена руководителя от предприятия",
            "reply": (
                "Для подтверждения практики координатор может отправить ментору одноразовую ссылку Zero-Login (без регистрации). "
                "Если возник конфликт или требуется смена руководителя/базы, вопрос решается лично координатором ФИТ ЕНУ."
            ),
            "action_label": "Передать координатору практики",
        },
        "kz": {
            "title": "Кәсіпорын жетекшісін растау немесе ауыстыру",
            "reply": (
                "Практиканы растау үшін үйлестіруші менторға тіркелусіз бір реттік Zero-Login сілтемесін жібере алады. "
                "Егер даулы жағдай туындаса немесе жетекшіні ауыстыру қажет болса, өтінішті ЕҰУ АТФ үйлестірушісі жеке қарайды."
            ),
            "action_label": "Практика үйлестірушісіне жолдау",
        },
    },
]

LLM_SYSTEM_PROMPT = (
    "Ты ИИ-консультант официального портала «Практика-Трекер» ФИТ НАО «ЕНУ им. Л.Н. Гумилева» (г. Астана, ул. Сатпаева, 2, БИН 010140003011).\n"
    "Билингвальный глоссарий: БИН = каз. БСН, ИИН = каз. ЖСН, договор = каз. шарт, печать = каз. мөр, ЭЦП = каз. ЭЦҚ, приказ = каз. бұйрық.\n"
    "Строгие правила факультета:\n"
    "1) CONTRACT_SIGN (договор / шарт): типовой трехсторонний Формы № 107 МОН РК, автоматически генерируется в DOCX после одобрения куратором (/apply -> одобрение -> /tracker). Если у IT-компании нет мокрой печати — подходит ЭЦП (ЭЦҚ) или официальное гарантийное письмо.\n"
    "2) COMPANY_BIN (БИН / БСН / база практики): проверяется локально по 12-му контрольному разряду КГД МФ РК; выбрать партнера можно в /companies, подать заявку в /apply.\n"
    "3) SCAN_UPLOAD (скан / PDF / JPG / PNG / ZIP): только PDF/JPG/PNG до 10 МБ (ZIP не принимается), загрузка в /tracker.\n"
    "4) STATUS_TRACK (статус / ИИН / ЖСН / приказ / бұйрық): проверяются по 12-значному ИИН (ЖСН) в /tracker (ФИО и ИИН маскируются по Закону РК № 94-V).\n"
    "5) ESCALATE_COMPLEX (эскалация куратору): академическая мобильность, официальное трудоустройство / работа по специальности (трудовой договор / еңбек шарты), дуальное обучение, больничный, смена сроков/ментора или нестандартные вопросы.\n\n"
    "Ответь СТРОГО валидным JSON без markdown-обертки:\n"
    '{"category": "ОДНА ИЗ: CONTRACT_SIGN | STATUS_TRACK | COMPANY_BIN | SCAN_UPLOAD | ESCALATE_COMPLEX", '
    '"reply": "Конкретный, пошаговый и вежливый ответ по вопросу студента (2-4 предложения) СТРОГО на языке, указанном в теге [LANG=...]. Не упоминай технические коды категорий внутри reply и не выдумывай несуществующие законы."}'
)

# Runtime state for Half-Open Circuit Breaker & in-memory LLM response cache
_LLM_CACHE_TTL_SEC = 600.0
_LLM_CACHE_MAX_SIZE = 128
_LLM_CACHE: dict[tuple[str, str], tuple[float, str, str | None, str]] = {}
_PROVIDER_COOLDOWN_UNTIL: dict[str, float] = {}


def reset_triage_state() -> None:
    """Clears in-memory LLM cache and provider cooldown timers (used in tests)."""
    _LLM_CACHE.clear()
    _PROVIDER_COOLDOWN_UNTIL.clear()


def _extract_features(text: str) -> Counter[str]:
    """Builds a hybrid word + character 3-gram weighted vector for Russian/Kazakh matching."""
    feats: Counter[str] = Counter()
    words = WORD_RE.findall(text.lower())
    for w in words:
        if len(w) >= 2:
            feats[f"w:{w}"] += 2.0
        if len(w) >= 4:
            padded = f"^{w}$"
            for i in range(len(padded) - 2):
                feats[f"g:{padded[i : i + 3]}"] += 0.5
    return feats


def _cosine_similarity(vec_a: Counter[str], vec_b: Counter[str]) -> float:
    if not vec_a or not vec_b:
        return 0.0
    common = set(vec_a.keys()) & set(vec_b.keys())
    if not common:
        return 0.0
    dot = sum(vec_a[k] * vec_b[k] for k in common)
    norm_a = math.sqrt(sum(v * v for v in vec_a.values()))
    norm_b = math.sqrt(sum(v * v for v in vec_b.values()))
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    return dot / (norm_a * norm_b)


# Precompute KB feature vectors once at module import for sub-millisecond retrieval
_KB_INDEX: list[tuple[dict, Counter[str]]] = [
    (
        entry,
        _extract_features(f"{entry['keywords']} {entry['ru']['title']} {entry['kz']['title']}"),
    )
    for entry in SMART_KB_ENTRIES
]


def retrieve_smart_kb_answer(text: str, category: str) -> dict | None:
    """
    Finds the most specific FIT ENU knowledge base article within the predicted category
    using hybrid word + character trigram cosine similarity.
    """
    query_vec = _extract_features(text)
    if not query_vec:
        return None

    best_entry: dict | None = None
    best_score = 0.0
    for entry, entry_vec in _KB_INDEX:
        if entry["category"] != category:
            continue
        score = _cosine_similarity(query_vec, entry_vec)
        if score > best_score:
            best_score = score
            best_entry = entry

    if best_entry is not None and best_score >= 0.08:
        return best_entry
    return None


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
    """Fast deterministic bilingual fallback classifier (sub-ms, 0 cost)."""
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
            "ментор",
            "жетекшіні ауыстыр",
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
            "png",
            "zip",
            "загрузить скан",
            "сканер",
            "жүктеу",
            "прикрепить",
            "camscanner",
        ]
    ) or ("pdf" in t and not any(p in t for p in ("печать", "распечат", "басып шығар"))):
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
            "отклонил",
            "отклонено",
            "отказ",
            "кері қайтар",
            "распечат",
            "басып шығар",
            "с чего начать",
            "неден бастау",
            "подать заявк",
            "шаг 4",
            "шаг 5",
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


def parse_retry_after_seconds(response_text: str, header_val: str | None = None) -> int:
    """Extracts cooldown seconds from HTTP 402/429 headers or JSON body (capped to 60s)."""
    if header_val and header_val.strip().isdigit():
        return max(5, min(60, int(header_val.strip())))
    match = re.search(r"retry\s+after\s+(\d+)\s*s?", response_text, flags=re.IGNORECASE)
    if match:
        return max(5, min(60, int(match.group(1))))
    return 45


def resolve_llm_provider() -> tuple[str, str, str, str]:
    """
    Resolves the active OpenAI-compatible LLM provider in priority order:
    1. Groq (GROQ_API_KEY) — free & ultra-fast (~300ms)
    2. Google Gemini (GEMINI_API_KEY) — free OpenAI-compatible endpoint
    3. Local Ollama (OLLAMA_MODEL) — offline, zero limits
    4. Custom AI_TRIAGE_ENDPOINT
    5. Default zero-config Pollinations free tier (1 req / 45s per IP)
    """
    groq_key = os.getenv("GROQ_API_KEY", "").strip()
    if groq_key:
        return (
            "Groq",
            "https://api.groq.com/openai/v1/chat/completions",
            os.getenv("GROQ_MODEL", "openai/gpt-oss-120b").strip(),
            groq_key,
        )

    gemini_key = os.getenv("GEMINI_API_KEY", "").strip()
    if gemini_key:
        return (
            "Gemini",
            "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions",
            os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip(),
            gemini_key,
        )

    ollama_model = os.getenv("OLLAMA_MODEL", "").strip()
    if ollama_model:
        return (
            "Ollama",
            os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434/v1/chat/completions").strip(),
            ollama_model,
            "",
        )

    custom_endpoint = os.getenv("AI_TRIAGE_ENDPOINT", "").strip()
    if custom_endpoint:
        return (
            "Custom LLM",
            custom_endpoint,
            os.getenv("AI_TRIAGE_MODEL", "openai-fast").strip(),
            os.getenv("AI_TRIAGE_API_KEY", "").strip(),
        )

    return (
        "Pollinations",
        "https://text.pollinations.ai/openai",
        os.getenv("AI_TRIAGE_MODEL", "openai-fast").strip(),
        os.getenv("AI_TRIAGE_API_KEY", "").strip(),
    )


def _reply_matches_language(reply: str, expected_lang: str) -> bool:
    """Guards against an LLM accidentally answering in the wrong language."""
    if not reply or len(reply.strip()) < 10:
        return False
    has_kz = any(ch in KZ_CHARS for ch in reply)
    if expected_lang == "ru" and has_kz:
        return False
    return True


def _classify_via_llm(
    redacted_text: str,
    reply_lang: str,
    timeout_sec: float = 8.0,
) -> tuple[str | None, str | None, str, str | None]:
    """
    Calls the resolved OpenAI-compatible LLM with Half-Open Circuit Breaker
    and Retry-After cooldown awareness.
    Returns: (category, reply, engine_label, fallback_reason)
    """
    provider_label, endpoint, model, api_key = resolve_llm_provider()
    now = time.monotonic()

    cooldown_until = _PROVIDER_COOLDOWN_UNTIL.get(endpoint, 0.0)
    if cooldown_until > now:
        remaining = max(1, math.ceil(cooldown_until - now))
        return None, None, model, f"{provider_label} limit: {remaining}s"

    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    lang_tag = "KZ (Қазақша)" if reply_lang == "kz" else "RU (Русский)"
    try:
        r = requests.post(
            endpoint,
            headers=headers,
            json={
                "model": model,
                "messages": [
                    {"role": "system", "content": LLM_SYSTEM_PROMPT},
                    {"role": "user", "content": f"[LANG={lang_tag}] {redacted_text}"},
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
                    if reply and not _reply_matches_language(reply, reply_lang):
                        reply = None
                    return cat, reply, f"{provider_label}: {model}", None
            return None, None, model, "invalid LLM payload"

        if r.status_code in (402, 429):
            retry_sec = parse_retry_after_seconds(r.text, r.headers.get("Retry-After"))
            _PROVIDER_COOLDOWN_UNTIL[endpoint] = time.monotonic() + retry_sec
            return None, None, model, f"{provider_label} limit: {retry_sec}s"

        return None, None, model, f"HTTP {r.status_code}"
    except Exception:
        return None, None, model, "timeout / offline"


def triage_student_inquiry(
    raw_text: str,
    use_llm: bool | None = None,
    lang: str | None = None,
) -> dict:
    """
    Runs full ADR-002 triage pipeline:
    1. Mandatory PII redaction (Law No. 94-V).
    2. Language detection (RU / KZ) prioritizing the student's actual text.
    3. Live LLM classification + contextual answer (with cache & Half-Open Circuit Breaker).
    4. Smart Bilingual Knowledge Base (TF-IDF/N-Gram cosine retrieval) fallback ensuring 99.9%+ availability.
    """
    t0 = time.perf_counter()
    redacted_text, pii_count = redact_pii(raw_text.strip())
    reply_lang = detect_language(raw_text, preferred_lang=lang)

    llm_enabled = (
        use_llm
        if use_llm is not None
        else os.getenv("AI_TRIAGE_USE_LLM", "0").lower() in ("1", "true", "yes")
    )

    category: str | None = None
    llm_reply: str | None = None
    engine = "Smart Local KB (TF-IDF + Rules)"
    fallback_reason: str | None = None
    cache_key = (redacted_text.lower(), reply_lang)

    if llm_enabled:
        now = time.monotonic()
        cached = _LLM_CACHE.get(cache_key)
        if cached and cached[0] > now:
            _, category, llm_reply, cached_model = cached
            engine = f"Live LLM ({cached_model}, cached) + PII-Redactor"
        else:
            timeout = float(os.getenv("AI_TRIAGE_TIMEOUT", "8.0"))
            category, llm_reply, model_label, fallback_reason = _classify_via_llm(
                redacted_text, reply_lang=reply_lang, timeout_sec=timeout
            )
            if category:
                engine = f"Live LLM ({model_label}) + PII-Redactor"
                if len(_LLM_CACHE) >= _LLM_CACHE_MAX_SIZE:
                    _LLM_CACHE.clear()
                _LLM_CACHE[cache_key] = (now + _LLM_CACHE_TTL_SEC, category, llm_reply, model_label)

    if not category:
        category = classify_rule_based(redacted_text)
        if llm_enabled:
            suffix = f" ({fallback_reason})" if fallback_reason else " (Circuit Breaker)"
            engine = f"Smart Local KB{suffix}"
        else:
            engine = "Smart Local KB (TF-IDF + Rules)"

    kb_match = retrieve_smart_kb_answer(redacted_text, category)
    if kb_match is not None:
        localized = kb_match[reply_lang]
        action_url = kb_match["action_url"]
        needs_human = kb_match["needs_human"]
    else:
        meta = CATEGORY_META[category]
        localized = meta[reply_lang]
        action_url = meta["action_url"]
        needs_human = meta["needs_human"]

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
        "action_url": action_url,
        "action_label": localized["action_label"],
        "needs_human_coordinator": needs_human,
        "engine_used": engine,
        "latency_ms": latency_ms,
        "disclaimer": disclaimer,
    }
