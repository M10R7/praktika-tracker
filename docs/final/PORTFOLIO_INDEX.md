# Итоговое портфолио проекта «Практика-Трекер» (Неделя 15)

**Студент:** Сәбитов Азамат (гр. АЖ-47, Solo PM & Full-cycle Developer)  
**Университет:** Евразийский национальный университет имени Л.Н. Гумилева (г. Астана), ФИТ  
**Дисциплина:** Управление ИТ-проектами (15 недель, 2026 г.) | **Преподаватель:** Самбетбаева М. А.  
**Репозиторий:** [github.com/M10R7/praktika-tracker](https://github.com/M10R7/praktika-tracker)

---

## Полная карта артефактов (15/15 позиций чек-листа силлабуса)

| № | Требуемый артефакт силлабуса (Неделя 15) | Файл в репозитории / Отчет | Статус |
|---:|---|---|:---:|
| 1 | **Устав проекта и бизнес-кейс с моделью TCO/ROI** | [`docs/finmodel/budget_and_unit_economics.md`](../finmodel/budget_and_unit_economics.md), [`docs/finmodel.xlsx`](../finmodel.xlsx) | ✅ Готово |
| 2 | **ADR-лог (не менее 3 решений)** | [`ADR-001`](../adr/ADR-001-delivery-model.md), [`ADR-002`](../adr/ADR-002-ai-triage.md), [`ADR-003`](../adr/ADR-003-database-and-async-docx.md) | ✅ Готово (3 ADR) |
| 3 | **Матрица стейкхолдеров и план коммуникаций** | [`docs/requirements/stakeholders.md`](../requirements/stakeholders.md) | ✅ Готово |
| 4 | **Story map, бэклог в трекере, спецификация НФТ** | [`story_map.md`](../requirements/story_map.md), [`backlog.md`](../requirements/backlog.md), [`nfr.md`](../requirements/nfr.md) | ✅ Готово |
| 5 | **WBS, план релизов, карта зависимостей, RACI** | [`wbs.md`](../plan/wbs.md), [`release_plan.md`](../plan/release_plan.md), [`dependencies.md`](../plan/dependencies.md), [`raci.md`](../plan/raci.md), [`capacity.md`](../plan/capacity.md) | ✅ Готово |
| 6 | **Вероятностная оценка сроков (Монте-Карло, notebook)** | [`notebooks/monte_carlo_forecast.ipynb`](../../notebooks/monte_carlo_forecast.ipynb), [`docs/plan/slide_when_ready.pptx`](../plan/slide_when_ready.pptx) | ✅ Готово |
| 7 | **RAID-лог, модель угроз, чек-лист соответствия** | [`raid_log.md`](../security/raid_log.md), [`threat_model_stride.md`](../security/threat_model_stride.md), [`compliance_checklist.md`](../security/compliance_checklist.md) | ✅ Готово |
| 8 | **SoW, SLA/SLO, бюджет и юнит-экономика** | [`docs/contracts/`](../contracts/), [`docs/ops/sla.md`](../ops/sla.md), [`docs/finmodel/budget_and_unit_economics.md`](../finmodel/budget_and_unit_economics.md) | ✅ Готово |
| 9 | **Отчет по метрикам потока за 2 спринта, протоколы ретроспектив** | [`sprint_metrics_report.md`](../process/sprint_metrics_report.md), [`flow_metrics.csv`](../process/flow_metrics.csv), [`retrospective_protocols.md`](../process/retrospective_protocols.md) | ✅ Готово |
| 10 | **CI/CD-пайплайн и дашборд DORA** | [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml), [`scripts/dora.py`](../../scripts/dora.py), [`docs/ops/dora_dashboard.md`](../ops/dora_dashboard.md), [`release_plan_and_rollback.md`](../ops/release_plan_and_rollback.md) | ✅ Готово |
| 11 | **План тестирования, протокол UAT, postmortem, runbook** | [`test_strategy.md`](../qa/test_strategy.md), [`uat_protocol.md`](../qa/uat_protocol.md), [`postmortem_inc_001.md`](../ops/postmortem_inc_001.md), [`runbook_db_recovery.md`](../ops/runbook_db_recovery.md), [`tests/load/k6_test.js`](../../tests/load/k6_test.js) | ✅ Готово |
| 12 | **Карточка ИИ-функции, eval-набор, расчет стоимости инференса** | [`ai_feature_card.md`](../ai/ai_feature_card.md), [`evals/dataset.jsonl`](../../evals/dataset.jsonl), [`scripts/run_lz12_eval.py`](../../scripts/run_lz12_eval.py), [`scripts/calc_lz12_economics.py`](../../scripts/calc_lz12_economics.py) | ✅ Готово |
| 13 | **Автоматизация PM-процесса + журнал верификации** | [`scripts/pm_weekly_assistant.py`](../../scripts/pm_weekly_assistant.py), [`.github/workflows/weekly-status.yml`](../../.github/workflows/weekly-status.yml), [`docs/ai/pm_assistant_guide.md`](../ai/pm_assistant_guide.md), [`docs/reports/`](../reports/) | ✅ Готово |
| 14 | **Таблица WSJF, дашборд руководителя, статус-отчет** | [`wsjf_portfolio.xlsx`](../portfolio/wsjf_portfolio.xlsx), [`scripts/dashboard.py`](../../scripts/dashboard.py), [`one_page_status_report.md`](../portfolio/one_page_status_report.md), [`change_management_plan.md`](../portfolio/change_management_plan.md) | ✅ Готово |
| 15 | **Документ извлеченных уроков, презентация защиты и резюме** | [`lessons_learned.md`](lessons_learned.md), [`defense_presentation.pptx`](defense_presentation.pptx), [`resume_junior_pm.md`](resume_junior_pm.md) | ✅ Готово |

---

## Рабочий инкремент (MVP 1.0 + UI v4.3 + Live AI Triage)
- **Стек:** FastAPI, SQLAlchemy 2.0 (SQLite WAL / PostgreSQL 16), Jinja2 + Swiss Academic Registry UI (`DESIGN.md`, `Golos Text` + `IBM Plex Mono`, Lucide SVG, 100% RU/KZ), `python-docx`, SlowAPI, Live Bilingual AI Practice Triage (`ADR-002`: Groq / Gemini / Ollama / Pollinations + PII-Redactor + Half-Open Circuit Breaker + 15-article Smart Local KB), Docker Compose.
- **Качество:** **72/72 автотеста Pytest пройдены**, покрытие кода **86.80%** (CI-порог ≥ 80%), `ruff check .` = **0 ошибок**, **GitHub Actions CI: 4/4 GREEN**.
- **Быстрый запуск:** `python run.py` (портал `http://127.0.0.1:8000`) и `streamlit run scripts/dashboard.py` (дашборд руководителя).
