"""
Интерактивный дашборд руководителя проекта «Практика-Трекер» (Streamlit).
Запуск: streamlit run scripts/dashboard.py
Отображает: вехи (Milestones), метрики потока (Flow), DORA, бюджет, топ-риски, зависимости и портфель WSJF.

Автор: Сәбитов Азамат (гр. АЖ-47, ФИТ ЕНУ им. Л.Н. Гумилева, г. Астана)
"""

import json
import sqlite3
from pathlib import Path

import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent

st.set_page_config(
    page_title="Дашборд руководителя — Практика-Трекер (ФИТ ЕНУ)",
    page_icon="📊",
    layout="wide",
)

# Load project telemetry
flow_df = pd.read_csv(BASE_DIR / "docs" / "process" / "flow_metrics.csv")
with open(BASE_DIR / "docs" / "ops" / "dora_metrics.json", encoding="utf-8") as f:
    dora_data = json.load(f)
with open(BASE_DIR / "docs" / "reports" / "raw_github_facts.json", encoding="utf-8") as f:
    gh_facts = json.load(f)


def load_live_db_summary() -> dict | None:
    db_path = BASE_DIR / "praktika.db"
    if not db_path.exists():
        return None
    try:
        conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
        cur = conn.cursor()
        apps_total = cur.execute("SELECT COUNT(*) FROM internship_applications").fetchone()[0]
        students_total = cur.execute("SELECT COUNT(*) FROM students").fetchone()[0]
        orders_total = cur.execute("SELECT COUNT(*) FROM dean_orders").fetchone()[0]
        conn.close()
        return {
            "applications": apps_total,
            "students": students_total,
            "orders": orders_total,
        }
    except Exception:
        return None


live_db = load_live_db_summary()

st.title("📊 Дашборд руководителя проекта «Практика-Трекер»")
st.caption(
    "ФИТ ЕНУ им. Л.Н. Гумилева (г. Астана) | Solo PM & Dev: Сәбитов Азамат (гр. АЖ-47) | Отчетный период: Неделя 15 (Готов к защите)"
)

# Top KPI Cards (Executive RAG Strip)
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Общий статус", "🟢 GREEN", "CI/CD: 4/4 jobs pass")
col2.metric("Прогресс по вехам", "100% (4/4)", "M0–M3 выполнены")
col3.metric("Бюджет (Год 1)", "445k / 515.5k ₸", "Экономия +15k CAPEX")
col4.metric("DORA Уровень", "High Performer", "MTTR 18.5 мин")
col5.metric("Автотесты Pytest", "66 pass (87%)", "Порог CI >= 80%, 0 UAT blockers")

if live_db:
    st.info(
        f"Живая синхронизация с БД портала (`praktika.db`): студентов в базе — **{live_db['students']}**, "
        f"заявлений — **{live_db['applications']}**, приказов деканата — **{live_db['orders']}**."
    )

st.divider()

tab1, tab2, tab3, tab4 = st.tabs(
    [
        "🎯 Вехи, Бюджет и Зависимости",
        "📈 Метрики Потока и DORA",
        "⚖️ Портфель WSJF (10 инициатив)",
        "🚨 Топ-риски и Статус CI",
    ]
)

with tab1:
    c_left, c_right = st.columns(2)
    with c_left:
        st.subheader("Прогресс по контрольным вехам (Milestones)")
        ms_df = pd.DataFrame(
            [
                {
                    "Веха": "M0: Инициация, Устав, Бэклог",
                    "Срок": "Нед. 2",
                    "Готовность (%)": 100,
                    "Статус": "🟢 Сдано",
                },
                {
                    "Веха": "M1: Walking Skeleton (FastAPI + БД)",
                    "Срок": "Нед. 4",
                    "Готовность (%)": 100,
                    "Статус": "🟢 Сдано",
                },
                {
                    "Веха": "M2: MVP Release 1.0 (ДОК/Приказ/Трекер)",
                    "Срок": "Нед. 8",
                    "Готовность (%)": 100,
                    "Статус": "🟢 Сдано",
                },
                {
                    "Веха": "M3: Пилот, Release 2.0 (AI Triage + UI), Защита",
                    "Срок": "Нед. 15",
                    "Готовность (%)": 100,
                    "Статус": "🟢 Сдано",
                },
            ]
        )
        st.dataframe(ms_df, use_container_width=True, hide_index=True)

        st.subheader("Бюджет и освоение (CAPEX + OPEX, KZT)")
        budget_df = pd.DataFrame(
            {
                "Статья": ["CAPEX (Разработка)", "OPEX (Инфраструктура 12м)", "Итого Год 1"],
                "План (KZT)": [410000, 105500, 515500],
                "Факт Нед. 14 (KZT)": [395000, 50000, 445000],
            }
        ).set_index("Статья")
        st.bar_chart(budget_df)

    with c_right:
        st.subheader("Статус внешних зависимостей (EXT-01..EXT-05)")
        deps_df = pd.DataFrame(
            [
                {
                    "ID": "EXT-01",
                    "Зависимость": "Согласование шаблона договора №107 (Юристы)",
                    "Статус": "🟡 План Б активен (шаблон 2025)",
                },
                {
                    "ID": "EXT-02",
                    "Зависимость": "Выделение VPS и praktika.enu.kz (ДИТ ЕНУ)",
                    "Статус": "🟡 План Б (PS.kz VPS 5k ₸/мес)",
                },
                {
                    "ID": "EXT-03",
                    "Зависимость": "Аудит ПДн по Закону РК № 94-V",
                    "Статус": "🟢 Соблюдено (маски + локал. хостинг)",
                },
                {
                    "ID": "EXT-04",
                    "Зависимость": "Архив баз практики и бланк приказа",
                    "Статус": "🟢 Выполнено (7 баз предзагружено)",
                },
                {
                    "ID": "EXT-05",
                    "Зависимость": "API Госреестра юрлиц eGov (БИН)",
                    "Статус": "🟢 Заменен на алгоритм КГД РК",
                },
            ]
        )
        st.dataframe(deps_df, use_container_width=True, hide_index=True)
        st.info(
            "Юнит-экономика: прямая выгода = 1 792 ₸/студент. Точка полной окупаемости (BEP) = 244 студента при потоке ФИТ 250+ человек."
        )

with tab2:
    c_l, c_r = st.columns(2)
    with c_l:
        st.subheader("Метрики потока (Cycle Time / Lead Time по задачам)")
        st.bar_chart(flow_df.set_index("issue_id")[["cycle_time_days", "lead_time_days"]])
        s1_ct = flow_df[flow_df["sprint"] == 1]["cycle_time_days"].mean()
        s2_ct = flow_df[flow_df["sprint"] == 2]["cycle_time_days"].mean()
        st.success(
            f"Средний Cycle Time снизился с **{s1_ct:.2f} дн.** (Спринт 1) до **{s2_ct:.2f} дн.** (Спринт 2) — ускорение на **48%**!"
        )

    with c_r:
        st.subheader("Инженерные метрики DORA")
        m = dora_data["metrics"]
        dora_tbl = pd.DataFrame(
            [
                {
                    "Метрика": "Deployment Frequency",
                    "Факт": f"{m['deployment_frequency']['value']} деплоя/нед",
                    "Уровень": "High",
                },
                {
                    "Метрика": "Lead Time for Changes",
                    "Факт": f"{m['lead_time_for_changes']['value_hours']} ч ({m['lead_time_for_changes']['value_days']} дн)",
                    "Уровень": "High",
                },
                {
                    "Метрика": "Change Failure Rate",
                    "Факт": f"{m['change_failure_rate']['value_percent']}%",
                    "Уровень": "High",
                },
                {
                    "Метрика": "MTTR (Восстановление)",
                    "Факт": f"{m['time_to_restore_service']['value_minutes']} мин",
                    "Уровень": "High",
                },
            ]
        )
        st.dataframe(dora_tbl, use_container_width=True, hide_index=True)
        st.success(
            f"CI/CD блокер (`CI-FIX-01`) полностью закрыт: в репозитории `{gh_facts['repo']}` "
            "все 4 джоба GitHub Actions (`Ruff`, `Gitleaks & Trivy`, `Pytest >=80%`, `Docker Build`) проходят успешно."
        )

with tab3:
    st.subheader("Приоритизация портфеля инициатив по WSJF (Cost of Delay / Job Size)")
    wsjf_rows = [
        {
            "ID": "INIT-01",
            "Инициатива": "Починка CI/CD и BackgroundTasks для DOCX",
            "UBV": 8,
            "TC": 13,
            "RR/OE": 13,
            "Size": 3,
        },
        {
            "ID": "INIT-02",
            "Инициатива": "AI Practice Triage + PII-Redactor (ADR-002)",
            "UBV": 13,
            "TC": 8,
            "RR/OE": 8,
            "Size": 3,
        },
        {
            "ID": "INIT-03",
            "Инициатива": "Миграция на PostgreSQL 16 + S3 бэкапы",
            "UBV": 5,
            "TC": 8,
            "RR/OE": 13,
            "Size": 3,
        },
        {
            "ID": "INIT-04",
            "Инициатива": "Telegram-бот оповещений студентов (US-16)",
            "UBV": 8,
            "TC": 8,
            "RR/OE": 5,
            "Size": 5,
        },
        {
            "ID": "INIT-05",
            "Инициатива": "Дашборд покрытия практикой для деканата (US-17)",
            "UBV": 8,
            "TC": 5,
            "RR/OE": 3,
            "Size": 5,
        },
        {
            "ID": "INIT-06",
            "Инициатива": "Интеграция eGov Open Data по БИН (EXT-05)",
            "UBV": 5,
            "TC": 3,
            "RR/OE": 5,
            "Size": 5,
        },
        {
            "ID": "INIT-07",
            "Инициатива": "Модуль отзывов менторов компаний-партнеров",
            "UBV": 5,
            "TC": 2,
            "RR/OE": 3,
            "Size": 5,
        },
        {
            "ID": "INIT-08",
            "Инициатива": "Импорт групп из Platonus REST API (US-18)",
            "UBV": 8,
            "TC": 3,
            "RR/OE": 3,
            "Size": 8,
        },
        {
            "ID": "INIT-09",
            "Инициатива": "Расширенный ЛК с архивом за 4 курса (US-15)",
            "UBV": 5,
            "TC": 2,
            "RR/OE": 2,
            "Size": 8,
        },
        {
            "ID": "INIT-10",
            "Инициатива": "Нативное мобильное приложение iOS / Android",
            "UBV": 3,
            "TC": 1,
            "RR/OE": 1,
            "Size": 20,
        },
    ]
    wdf = pd.DataFrame(wsjf_rows)
    wdf["CoD"] = wdf["UBV"] + wdf["TC"] + wdf["RR/OE"]
    wdf["WSJF"] = (wdf["CoD"] / wdf["Size"]).round(2)
    wdf["Ранг"] = wdf["WSJF"].rank(ascending=False, method="min").astype(int)
    wdf = wdf.sort_values("Ранг")
    st.dataframe(wdf, use_container_width=True, hide_index=True)
    st.bar_chart(wdf.set_index("ID")["WSJF"])

with tab4:
    st.subheader("Топ-5 критических рисков проекта (RAID-лог)")
    risks_df = pd.DataFrame(
        [
            {
                "ID": "CI-FIX",
                "Риск": "Падение GitHub Actions CI (отсутствовал httpx)",
                "Исходный": 20,
                "Остаточный": 2,
                "Статус": "🟢 Закрыт (4/4 CI jobs pass)",
            },
            {
                "ID": "R-01",
                "Риск": "Задержка согласования шаблона договора юристом",
                "Исходный": 20,
                "Остаточный": 8,
                "Статус": "🟡 План Б (Форма 2025)",
            },
            {
                "ID": "R-03",
                "Риск": "Пик 250+ студентов и блокировка SQLite",
                "Исходный": 15,
                "Остаточный": 9,
                "Статус": "🟡 В плане (INIT-01/03)",
            },
            {
                "ID": "R-02",
                "Риск": "Перебор ИИН в публичном трекере",
                "Исходный": 16,
                "Остаточный": 4,
                "Статус": "🟢 Закрыт (SlowAPI + маски)",
            },
            {
                "ID": "R-04",
                "Риск": "Ошибки группировки приказа деканата DOCX",
                "Исходный": 15,
                "Остаточный": 4,
                "Статус": "🟢 Закрыт (100% pytest)",
            },
        ]
    )
    st.dataframe(risks_df, use_container_width=True, hide_index=True)
