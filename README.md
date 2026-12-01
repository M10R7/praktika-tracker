# «Практика-Трекер» (Praktika Tracker) — MVP 1.0 Release

[![CI/CD Pipeline](https://github.com/M10R7/praktika-tracker/actions/workflows/ci.yml/badge.svg)](https://github.com/M10R7/praktika-tracker/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/Python-3.11%20%7C%203.12%20%7C%203.13-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688.svg)](https://fastapi.tiangolo.com/)
[![Tests](https://img.shields.io/badge/Tests-72%20passed%20(86.8%25%20coverage)-brightgreen.svg)](tests/)
[![Code Style](https://img.shields.io/badge/Code%20Style-Ruff%20Passed-black.svg)](https://astral.sh/ruff)
[![License](https://img.shields.io/badge/Academic-FIT%20ENU%20Astana-gold.svg)](docs/final/PORTFOLIO_INDEX.md)

> **Полнофункциональный программный комплекс сквозного управления и мониторинга производственной практики студентов ИТ-специальностей.**  
> Разработан в соответствии с требованиями ГОСО РК, Типовой формы № 107 МОН РК, Закона РК № 94-V «О персональных данных» и академическими стандартами Факультета информационных технологий **НАО «Евразийский национальный университет имени Л.Н. Гумилева» (г. Астана)**.

---

## 👤 Сведения об авторе и проекте

- **Исполнитель (Solo PM & Full-Cycle Developer):** Сәбитов Азамат
- **Учебная группа:** АЖ-47 (Факультет информационных технологий, ФИТ ЕНУ)
- **Университет:** НАО «Евразийский национальный университет имени Л.Н. Гумилева» (г. Астана, ул. Сатпаева, 2, БИН `010140003011`)
- **Дисциплина:** Управление ИТ-проектами (15 недель, ЛЗ 1–15)
- **Преподаватель / Руководитель:** Самбетбаева Мадина Аралбаевна
- **Модель поставки:** Гибридная модель (*Hybrid Delivery Model*, [ADR-001](docs/adr/ADR-001-delivery-model.md))

---

## 📚 Быстрая навигация по всем 15 лабораторным работам (ЛЗ 1–15)

> Сводный индекс портфолио: [`docs/final/PORTFOLIO_INDEX.md`](docs/final/PORTFOLIO_INDEX.md) · Подробная шпаргалка к защите: [`docs/final/LAB_BY_LAB_DEFENSE_MAP.md`](docs/final/LAB_BY_LAB_DEFENSE_MAP.md)

| ЛЗ | Тема курса | Основные артефакты в репозитории | Ключевой результат |
|---:|---|---|---|
| **ЛЗ 1** | Инициация и Устав проекта | [`README.md`](README.md), [`wiki/Home.md`](wiki/Home.md), [`src/templates/index.html`](src/templates/index.html) | 250+ студ. ФИТ ЕНУ; срок `14–21 дн → 15 мин`; ошибки БИН `15% → 0%` |
| **ЛЗ 2** | Модель поставки, ADR, Git-конвенции | [`ADR-001`](docs/adr/ADR-001-delivery-model.md), [`branching_and_commits.md`](docs/conventions/branching_and_commits.md), [`team_agreement.md`](docs/conventions/team_agreement.md), [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE/) | Гибридная модель (Вехи `M0–M3` + 2-нед. спринты), Conventional Commits |
| **ЛЗ 3** | Бизнес-кейс, бюджет и TCO/ROI | [`finmodel.xlsx`](docs/finmodel.xlsx), [`budget_and_unit_economics.md`](docs/finmodel/budget_and_unit_economics.md) | 1-й год `515 500 ₸`, выгода `448 000 ₸/год`, окупаемость `BEP = 244 < 250 студ.` |
| **ЛЗ 4** | Стейкхолдеры, Story Map, Бэклог, 14 НФТ | [`stakeholders.md`](docs/requirements/stakeholders.md), [`story_map.md`](docs/requirements/story_map.md), [`backlog.md`](docs/requirements/backlog.md), [`nfr.md`](docs/requirements/nfr.md) | 18 User Stories + 3 SEC-задачи + 14 измеримых НФТ ISO 25010 (вкл. RU/KZ) |
| **ЛЗ 5** | WBS, план релизов, зависимости, RACI, Capacity | [`wbs.md`](docs/plan/wbs.md), [`release_plan.md`](docs/plan/release_plan.md), [`dependencies.md`](docs/plan/dependencies.md), [`raci.md`](docs/plan/raci.md), [`capacity.md`](docs/plan/capacity.md) | Solo Capacity `180 ч → 100 чистых ч` (буфер 26 ч), План Б на все `EXT-01..05` |
| **ЛЗ 6** | Planning Poker и симуляция Монте-Карло | [`monte_carlo_forecast.ipynb`](notebooks/monte_carlo_forecast.ipynb), [`results.json`](notebooks/results.json), [`slide_when_ready.pptx`](docs/plan/slide_when_ready.pptx) | 10 000 прогонов: детерм. `9 нед (58.4%)`, **P85 = 11 нед**, факт MVP = 9 нед |
| **ЛЗ 7** | Риски (RAID), STRIDE, Закон РК № 94-V | [`raid_log.md`](docs/security/raid_log.md), [`threat_model_stride.md`](docs/security/threat_model_stride.md), [`compliance_checklist.md`](docs/security/compliance_checklist.md) | 22 риска, `SlowAPI` (`SEC-01`), маскирование ИИН/ФИО, аудит-лог (`SEC-02`) |
| **ЛЗ 8** | Контракты (SoW), SLA/SLO, 3-летний TCO | [`sow.md`](docs/contracts/sow.md), [`sla.md`](docs/ops/sla.md), [`budget_and_unit_economics.md`](docs/finmodel/budget_and_unit_economics.md), [`docker-compose.yml`](docker-compose.yml) | 3Y TCO: PS.kz `726.5k ₸` vs AWS `1 706k ₸` (ДЦ Алматы, 100% Закон № 94-V) |
| **ЛЗ 9** | Метрики потока (CFD, Закон Литтла), ретро | [`sprint_metrics_report.md`](docs/process/sprint_metrics_report.md), [`flow_metrics.csv`](docs/process/flow_metrics.csv), [`retrospective_protocols.md`](docs/process/retrospective_protocols.md) | После `WIP=1`: Cycle Time **-48%** (`2.75 → 1.42 дн`), Throughput **+50%** (`4 → 6`) |
| **ЛЗ 10** | CI/CD-пайплайн, DORA, релиз и откат | [`ci.yml`](.github/workflows/ci.yml), [`dora.py`](scripts/dora.py), [`dora_dashboard.md`](docs/ops/dora_dashboard.md), [`release_plan_and_rollback.md`](docs/ops/release_plan_and_rollback.md) | CI **4/4 GREEN**; DORA **High**: `2.06/нед`, `31.4 ч`, `CFR 10%`, `MTTR 18.5 мин` |
| **ЛЗ 11** | QA-стратегия, UAT (8/8), k6, Postmortem, Runbook | [`test_strategy.md`](docs/qa/test_strategy.md), [`uat_protocol.md`](docs/qa/uat_protocol.md), [`postmortem_inc_001.md`](docs/ops/postmortem_inc_001.md), [`runbook_db_recovery.md`](docs/ops/runbook_db_recovery.md), [`k6_test.js`](tests/load/k6_test.js), [`ADR-003`](docs/adr/ADR-003-database-and-async-docx.md) | **72/72 pytest (86.80%)**, UAT **8/8**, k6 250 VUs → **P95 = 115.8 мс**, WAL + PG16 |
| **ЛЗ 12** | ИИ-функция (Evals 36, экономика, ADR-002) | [`ai_feature_card.md`](docs/ai/ai_feature_card.md), [`ADR-002`](docs/adr/ADR-002-ai-triage.md), [`dataset.jsonl`](evals/dataset.jsonl), [`run_lz12_eval.py`](scripts/run_lz12_eval.py), [`ai_triage.py`](src/services/ai_triage.py) | Accuracy **91.7%**, Macro-F1 **90.5%**, живая LLM (Groq/Gemini/Ollama) + `PII-Redactor` + Smart Local KB |
| **ЛЗ 13** | ИИ-ассистент Solo PM + журнал верификации | [`pm_weekly_assistant.py`](scripts/pm_weekly_assistant.py), [`weekly-status.yml`](.github/workflows/weekly-status.yml), [`pm_assistant_guide.md`](docs/ai/pm_assistant_guide.md), [`weekly_status_sprint2_3_verified.md`](docs/reports/weekly_status_sprint2_3_verified.md) | Автосборка отчёта `35 → 7.3 мин` (**-79%**), аудит 4/22 галлюцинаций (18.2%) |
| **ЛЗ 14** | Портфель WSJF (10), Дашборд, статус, ADKAR | [`wsjf_portfolio.xlsx`](docs/portfolio/wsjf_portfolio.xlsx), [`dashboard.py`](scripts/dashboard.py), [`one_page_status_report.md`](docs/portfolio/one_page_status_report.md), [`change_management_plan.md`](docs/portfolio/change_management_plan.md) | ТОП-3 WSJF (`11.33 / 9.67 / 8.67`), моб. приложение (`0.25`) отклонено, live-синхронизация БД |
| **ЛЗ 15** | Защита, Портфолио 15/15, 3 ADR, уроки, резюме | [`PORTFOLIO_INDEX.md`](docs/final/PORTFOLIO_INDEX.md), [`defense_presentation.pptx`](docs/final/defense_presentation.pptx), [`lessons_learned.md`](docs/final/lessons_learned.md), [`resume_junior_pm.md`](docs/final/resume_junior_pm.md) | 15/15 позиций чек-листа закрыты, 3 ADR (`001`–`003`), 100% воспроизводимость |

---

## 📌 Назначение и решаемая проблема

Ежегодно на 4 курсе бакалавриата ФИТ ЕНУ более **250 студентов** распределяются по 40+ ИТ-компаниям (АО «Kaspi Bank», ТОО «BTS Digital», АО «Казахтелеком», ТОО «Kolesa Group», Halyk Bank, Нацбанк РК и др.).

**Система «Практика-Трекер» автоматизирует 100% жизненного цикла:**
1. **Онлайн-подача заявки (`/apply`)** с мгновенной локальной валидацией ИИН и БИН по контрольному разряду КГД МФ РК (`W1/W2`);
2. **Публичный трекер статуса (`/tracker`)** с 5-шаговой шкалой, маскированием ПДн (`SEC-01`, Закон РК № 94-V), Rate Limiting (`15 req/min`), печатной формой PDF-листа статуса и загрузкой сканов (PDF/JPG/PNG до 10 МБ);
3. **Живой двуязычный ИИ-консультант (`/tracker` → `POST /api/v1/support/triage`, `ADR-002`)** с обязательным `PII-Redactor`, автоопределением языка RU/KZ, поддержкой Groq (`openai/gpt-oss-120b`), Google Gemini, Ollama и Pollinations, кэшем ответов и Half-Open Circuit Breaker на 15-статейный Smart Local KB;
4. **Автогенерация трёхстороннего договора DOCX** по официальной **Форме № 107 МОН РК** с реквизитами ЕНУ (`БИН 010140003011`);
5. **Рабочее место координатора (`/coordinator`)** с боковой карточкой `ContextView`, **Zero-Login** ссылками подтверждения для менторов предприятий, завершением практики (`in_order → completed`), обязательной причиной отклонения (`US-06`) и журналом аудита (`SEC-02`);
6. **Автогенерация сводного приказа декана DOCX** с алфавитной группировкой по базам практики и автоподбором свободного номера;
7. **Живая аналитика на главной (`/`)** на основе SQL `GROUP BY` по реальной БД + экспорт единого реестра в **Excel/CSV (UTF-8 BOM)**.

---

## 🏛 Архитектура и стек технологий

```mermaid
graph TD
    Client["Пользовательский браузер (Студент / Координатор / Ментор)"]

    subgraph Frontend["Frontend — Swiss Academic Registry (RU / KZ, Dark/Light, Ctrl+K)"]
        UI_Home["Главная + Live SQL графики /"]
        UI_Apply["Подача заявки /apply"]
        UI_Track["Трекер + ИИ-консультант /tracker"]
        UI_Coord["Кабинет деканата /coordinator"]
        UI_Comp["Реестр баз практики /companies"]
    end

    subgraph Backend["Backend API Layer (FastAPI + Pydantic v2)"]
        RateLimit["Rate Limiter (SlowAPI 15/min)"]
        AppRouter["/api/v1/applications + Zero-Login Mentor"]
        TrackRouter["/api/v1/tracker"]
        OrderRouter["/api/v1/orders"]
        CompRouter["/api/v1/companies"]
        StatsRouter["/api/v1/stats + /api/v1/export"]
        SupportRouter["/api/v1/support/triage (ADR-002)"]
    end

    subgraph CoreServices["Domain & AI Services"]
        IINVal["IIN & BIN Validators (KGD RK W1/W2)"]
        DocGen["DOCX Generators (Form 107 + Dean Order)"]
        AuditService["Append-Only Audit Log (SEC-02)"]
        AiTriage["PII-Redactor -> Live LLM (Groq/Gemini/Ollama) -> Smart Local KB"]
    end

    subgraph DataStorage["Data Persistence (ADR-003)"]
        DB[("SQLite WAL (Dev) / PostgreSQL 16 (Prod)")]
        FileStore["Storage (DOCX Contracts, Orders & Scans)"]
    end

    Client --> Frontend
    Frontend --> Backend
    Backend --> CoreServices
    CoreServices --> DataStorage
```

### Технологический стек:
- **Backend Core:** Python 3.11–3.13, FastAPI, Pydantic v2, Uvicorn;
- **БД и ORM (`ADR-003`):** SQLAlchemy 2.0, SQLite WAL (мгновенный локальный старт `python run.py`) и PostgreSQL 16 (Docker / VPS PS.kz через `DATABASE_URL`);
- **Документы:** `python-docx` (Типовая Форма № 107 МОН РК и сводный приказ декана);
- **ИИ-триаж (`ADR-002`):** OpenAI-compatible мультипровайдер (Groq `openai/gpt-oss-120b` / Gemini / Ollama / Pollinations), локальный `PII-Redactor`, кэш и 15-статейный Smart Local KB (косинусное сходство слов и 3-грамм);
- **Безопасность:** SlowAPI (`15/minute`), валидация контрольных разрядов КГД РК, маскирование ПДн, `status_audit_logs`, Gitleaks + Trivy в CI;
- **Frontend (`DESIGN.md`):** Jinja2, Swiss Academic Registry (`Golos Text` + `IBM Plex Mono`, Lucide SVG), 100% двуязычный интерфейс `RU / KZ`, светлая/тёмная тема, палитра команд `Ctrl+K`;
- **Качество и аналитика:** Pytest (**72 теста, 86.80% покрытия**), Ruff, k6, Streamlit (`scripts/dashboard.py`).

---

## 🚀 Быстрый запуск

### Вариант 1: Локальный запуск (1 команда, без внешних зависимостей)

```powershell
cd praktika-tracker
pip install -r requirements.txt
python run.py
```

*(Опционально для мгновенной безлимитной Live LLM в ИИ-консультанте: скопируйте `.env.example` в `.env` и укажите бесплатный `GROQ_API_KEY` или `GEMINI_API_KEY`. Без ключа работает встроенный Pollinations + Smart Local KB.)*

Веб-интерфейс после старта:
- 🌐 **Главная и Live-аналитика:** http://127.0.0.1:8000/
- 📝 **Подача заявки студентом:** http://127.0.0.1:8000/apply
- 🔍 **Публичный трекер и ИИ-консультант:** http://127.0.0.1:8000/tracker
- 📊 **Кабинет координатора / деканата:** http://127.0.0.1:8000/coordinator
- 🏢 **Реестр аккредитованных баз:** http://127.0.0.1:8000/companies
- 📚 **Swagger / OpenAPI:** http://127.0.0.1:8000/docs
- 📈 **Дашборд руководителя (ЛЗ 14):** `streamlit run scripts/dashboard.py`

### Вариант 2: Docker Compose (Production-ready с PostgreSQL 16)

```bash
docker compose up -d --build
```

---

## 🧪 Демонстрационные данные для проверки преподавателем

База данных (`src/database/seed.py`) автоматически предзаполняется реалистичными записями ФИТ ЕНУ:

### 1. Проверка публичного трекера по ИИН (`/tracker`):
| ИИН студента | ФИО студента | База практики | Начальный статус | Что можно проверить |
|---|---|---|---|---|
| `030514500012` | Сәбитов Азамат Ерланович | АО «Kaspi Bank» | `approved` (Согласовано) | Скачивание DOCX № 107, загрузка скана |
| `030822600023` | Смагулова Динара Болатовна | ТОО «Kolesa Group» | `approved` (Согласовано) | Скачивание DOCX № 107, печать PDF |
| `031110500039` | Касымов Бахтияр Даниярович | АО «Казахтелеком» | `in_order` (В приказе) | 5-й шаг, доступен перевод в `completed` |
| `030219600045` | Омарова Асель Сериковна | ТОО «BTS Digital» | `in_order` (В приказе) | Маскирование ПДн, договор DOCX |
| `030915500062` | Жолдасов Нурлан Кайратович | АО «Kaspi Bank» | `under_review` (На проверке) | Одобрение / отклонение в `/coordinator` |
| `030412500088` | Токтаров Руслан Берикович | ТОО «KazTech Innovations» | `rejected` (Отклонено) | Отображается причина отказа (`US-06`) |

### 2. Проверка валидатора БИН при подаче заявки (`/apply`):
- **АО «Kaspi Bank»:** `081240012740` (валидный БИН)
- **АО «Казахтелеком»:** `941240000193` (валидный БИН)
- **ТОО «BTS Digital»:** `180540018590` (валидный БИН)
- **ТОО «KazTech Innovations»:** `200540001235` (валидный БИН)
- **Невалидный БИН для проверки ошибки:** `123456789012` (ошибка 12-го контрольного разряда КГД РК)

---

## 🔬 Тестирование и CI/CD

```powershell
cd praktika-tracker
ruff format --check .
ruff check .
pytest -v --cov=src --cov-fail-under=80
```

**Актуальный результат прогона (подтверждается в GitHub Actions на каждый коммит):**
- `tests/test_ai_triage.py` — **18 passed** (PII-Redactor, RU/KZ автоопределение, Smart Local KB, кэш, Circuit Breaker, мультипровайдер)
- `tests/test_api_endpoints.py` — **6 passed**
- `tests/test_bin_validator.py` — **11 passed**
- `tests/test_contract_service.py` — **5 passed**
- `tests/test_health.py` — **2 passed**
- `tests/test_iin_validator.py` — **15 passed**
- `tests/test_mvp_workflow.py` — **15 passed**
- **Итого:** **72 passed**, покрытие кода **86.80%** (CI-порог ≥ 80%), `ruff check .` = **0 ошибок**, **4/4 джоба CI GREEN**.
