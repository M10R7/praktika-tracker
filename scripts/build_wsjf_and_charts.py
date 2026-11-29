"""
Генератор таблицы приоритизации портфеля WSJF (Excel с живыми формулами)
и визуализаций дашборда руководителя проекта для ЛЗ 14.

Автор: Сәбитов Азамат (гр. АЖ-47, ФИТ ЕНУ им. Л.Н. Гумилева, г. Астана)
"""

import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import openpyxl
import pandas as pd
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

sys.stdout.reconfigure(encoding="utf-8")
plt.rcParams["font.sans-serif"] = "DejaVu Sans"

BASE_DIR = Path(__file__).resolve().parent.parent
PORTFOLIO_DIR = BASE_DIR / "docs" / "portfolio"
PORTFOLIO_DIR.mkdir(parents=True, exist_ok=True)

# Портфель из 10 инициатив развития экосистемы «Практика-Трекер» ФИТ ЕНУ (шкала Фибоначчи: 1,2,3,5,8,13,20)
INITIATIVES = [
    (
        "INIT-01",
        "Починка CI/CD пайплайна и фоновая очередь DOCX (CI-FIX-01 + TECH-TASK-41)",
        8,
        13,
        13,
        3,
        "Операционная надежность",
    ),
    (
        "INIT-02",
        "Модуль «AI Practice Triage» + PII-Redactor (AI-01, ADR-002)",
        13,
        8,
        8,
        3,
        "ИИ и автоматизация",
    ),
    (
        "INIT-03",
        "Миграция БД на PostgreSQL 16 + S3 авто-бэкапы (TECH-TASK-42 + SEC-03)",
        5,
        8,
        13,
        3,
        "Инфраструктура и ИБ",
    ),
    (
        "INIT-04",
        "Telegram-бот уведомлений студентов о смене статуса (US-16)",
        8,
        8,
        5,
        5,
        "UX и коммуникации",
    ),
    (
        "INIT-05",
        "Аналитический дашборд покрытия практикой для замдекана (US-17)",
        8,
        5,
        3,
        5,
        "Аналитика деканата",
    ),
    (
        "INIT-06",
        "Интеграция eGov Open Data для автозаполнения ТОО по БИН (EXT-05)",
        5,
        3,
        5,
        5,
        "Внешние интеграции",
    ),
    (
        "INIT-07",
        "Модуль сбора оценок и отзывов от менторов компаний-партнеров",
        5,
        2,
        3,
        5,
        "Партнерский контур",
    ),
    (
        "INIT-08",
        "Импорт академических групп из Platonus REST API (US-18)",
        8,
        3,
        3,
        8,
        "Университетская ERP",
    ),
    (
        "INIT-09",
        "Расширенный ЛК студента с архивом практик за 4 курса (US-15)",
        5,
        2,
        2,
        8,
        "Личный кабинет v2",
    ),
    (
        "INIT-10",
        "Нативное мобильное приложение iOS / Android (отдельный клиент)",
        3,
        1,
        1,
        20,
        "Мобильная разработка",
    ),
]


def build_wsjf_excel():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "WSJF Portfolio"

    headers = [
        "ID",
        "Наименование инициативы",
        "Ценность бизнеса\n(UBV)",
        "Срочность\n(TC)",
        "Снижение риска /\nВозможности (RR/OE)",
        "Стоимость задержки\n(CoD)",
        "Размер работы\n(Job Size)",
        "WSJF\n(CoD / Size)",
        "Ранг\n(RANK)",
        "Домен",
    ]
    ws.append(headers)

    header_fill = PatternFill("solid", fgColor="0F172A")
    header_font = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
    top3_fill = PatternFill("solid", fgColor="ECFDF5")
    low_fill = PatternFill("solid", fgColor="FEF2F2")
    thin = Side(border_style="thin", color="CBD5E1")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    for col_idx in range(1, len(headers) + 1):
        c = ws.cell(row=1, column=col_idx)
        c.fill = header_fill
        c.font = header_font
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = border
    ws.row_dimensions[1].height = 30

    for idx, (iid, title, ubv, tc, rr, size, domain) in enumerate(INITIATIVES, start=2):
        cod_formula = f"=C{idx}+D{idx}+E{idx}"
        wsjf_formula = f"=F{idx}/G{idx}"
        rank_formula = f"=RANK(H{idx},$H$2:$H$11)"
        ws.append([iid, title, ubv, tc, rr, cod_formula, size, wsjf_formula, rank_formula, domain])

        row_fill = top3_fill if idx <= 4 else (low_fill if idx >= 10 else None)
        for col_idx in range(1, len(headers) + 1):
            c = ws.cell(row=idx, column=col_idx)
            c.font = Font(name="Calibri", size=10, bold=(col_idx in (1, 8, 9)))
            c.border = border
            if row_fill:
                c.fill = row_fill
            if col_idx in (1, 3, 4, 5, 6, 7, 8, 9):
                c.alignment = Alignment(horizontal="center", vertical="center")
            else:
                c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        ws.cell(row=idx, column=8).number_format = "0.00"
        ws.row_dimensions[idx].height = 24

    col_widths = [11, 52, 14, 12, 16, 15, 13, 13, 10, 22]
    for i, w in enumerate(col_widths, start=1):
        ws.column_dimensions[openpyxl.utils.get_column_letter(i)].width = w

    out_repo = PORTFOLIO_DIR / "wsjf_portfolio.xlsx"
    out_root = BASE_DIR.parent / "WSJF_Портфель_Практика_Трекер.xlsx"
    wb.save(out_repo)
    wb.save(out_root)
    print(f"Saved Excel WSJF workbook -> {out_repo} and {out_root}")


def generate_wsjf_chart():
    rows = []
    for iid, title, ubv, tc, rr, size, _ in INITIATIVES:
        cod = ubv + tc + rr
        wsjf = cod / size
        short = title.split("(")[0].strip()
        if len(short) > 36:
            short = short[:33] + "..."
        rows.append({"id": iid, "label": f"{iid}: {short}", "cod": cod, "size": size, "wsjf": wsjf})
    df = pd.DataFrame(rows).sort_values("wsjf", ascending=True)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.0, 5.0), dpi=300)

    # Left: Horizontal Bar WSJF Ranking
    colors = ["#ef4444" if v < 1.5 else "#f59e0b" if v < 5.0 else "#10b981" for v in df["wsjf"]]
    bars = ax1.barh(df["label"], df["wsjf"], color=colors, edgecolor="#334155", alpha=0.9)
    ax1.set_xlim(0, 13.5)
    ax1.set_xlabel(
        "Индекс приоритета WSJF = Cost of Delay / Job Size", fontsize=9, fontweight="bold"
    )
    ax1.set_title(
        "Ранжирование портфеля из 10 инициатив по WSJF\n(Зеленый = ТОП-3 в Release 2.0)",
        fontsize=10.5,
        fontweight="bold",
    )
    ax1.grid(axis="x", linestyle="--", alpha=0.4)
    ax1.tick_params(axis="y", labelsize=8)

    for bar in bars:
        w = bar.get_width()
        ax1.text(
            w + 0.2,
            bar.get_y() + bar.get_height() / 2,
            f"{w:.2f}",
            va="center",
            fontsize=8.2,
            fontweight="bold",
            color="#0f172a",
        )

    # Right: Cost of Delay vs Job Size Bubble Matrix
    df_desc = df.sort_values("wsjf", ascending=False).reset_index(drop=True)
    custom_offsets = {
        "INIT-01": (1.2, 0.2),
        "INIT-02": (1.2, 0.2),
        "INIT-03": (1.2, -0.4),
        "INIT-04": (0.7, 0.8),
        "INIT-05": (0.7, 0.8),
        "INIT-06": (-4.5, 0.4),
        "INIT-07": (-4.5, -0.5),
        "INIT-08": (0.7, 0.8),
        "INIT-09": (0.7, -0.6),
        "INIT-10": (-3.5, 1.5),
    }
    for idx, r in df_desc.iterrows():
        col = "#10b981" if idx < 3 else "#f59e0b" if idx < 8 else "#ef4444"
        ax2.scatter(
            r["size"],
            r["cod"],
            s=max(90, r["wsjf"] * 38),
            color=col,
            alpha=0.85,
            edgecolor="#0f172a",
            linewidth=1.2,
            zorder=4,
        )
        dx, dy = custom_offsets.get(r["id"], (0.6, 0.6))
        ax2.text(
            r["size"] + dx,
            r["cod"] + dy,
            f"{r['id']} ({r['wsjf']:.2f})",
            fontsize=7.6,
            fontweight="bold",
            color="#0f172a",
            zorder=5,
        )

    # Highlight "Quick Wins / Top-3" zone
    ax2.axvspan(0, 4.5, ymin=0.58, ymax=1.0, color="#d1fae5", alpha=0.35, zorder=1)
    ax2.text(
        0.5,
        36.8,
        "ЗОНА ТОП-3 (Макс. CoD, малый Size)",
        fontsize=7.6,
        fontweight="bold",
        color="#065f46",
    )
    ax2.axvspan(12, 23, ymin=0.0, ymax=0.30, color="#fee2e2", alpha=0.35, zorder=1)
    ax2.text(12.8, 1.4, "ЗОНА ОТКАЗА (Низкий ROI)", fontsize=8, fontweight="bold", color="#991b1b")

    ax2.set_xlim(0, 24)
    ax2.set_ylim(0, 40)
    ax2.set_xlabel("Размер работы — Job Size (Фибоначчи)", fontsize=9, fontweight="bold")
    ax2.set_ylabel("Стоимость задержки — Cost of Delay (CoD)", fontsize=9, fontweight="bold")
    ax2.set_title(
        "Матрица «Стоимость задержки vs Размер»\n(Размер круга пропорционален WSJF)",
        fontsize=10.5,
        fontweight="bold",
    )
    ax2.grid(True, linestyle="--", alpha=0.4)

    plt.tight_layout()
    out_img = BASE_DIR.parent / "lz14_chart_wsjf_ranking.png"
    plt.savefig(out_img, bbox_inches="tight")
    plt.close()
    print(f"Saved WSJF chart -> {out_img}")


def generate_executive_dashboard_chart():
    # Read real project data
    flow_df = pd.read_csv(BASE_DIR / "docs" / "process" / "flow_metrics.csv")
    with open(BASE_DIR / "docs" / "ops" / "dora_metrics.json", encoding="utf-8") as f:
        dora = json.load(f)["metrics"]

    fig, axes = plt.subplots(2, 3, figsize=(14.0, 7.6), dpi=300)
    fig.suptitle(
        "ДАШБОРД РУКОВОДИТЕЛЯ ПРОЕКТА «ПРАКТИКА-ТРЕКЕР» (ФИТ ЕНУ, Неделя 14)",
        fontsize=13,
        fontweight="bold",
        color="#0f172a",
        y=0.98,
    )

    # Panel 1: Milestones Progress
    ax = axes[0, 0]
    ms = ["M0: Устав/Бэклог", "M1: Walking Skeleton", "M2: MVP 1.0", "M3: Финал и пилот"]
    pct = [100, 100, 100, 85]
    cols = ["#10b981", "#10b981", "#10b981", "#f59e0b"]
    bars = ax.barh(ms, pct, color=cols, edgecolor="#334155")
    ax.invert_yaxis()
    ax.set_xlim(0, 118)
    ax.set_title("1. Прогресс по вехам (Milestones)", fontsize=9.5, fontweight="bold")
    ax.grid(axis="x", linestyle="--", alpha=0.4)
    ax.tick_params(axis="y", labelsize=8)
    for b in bars:
        ax.text(
            b.get_width() + 2,
            b.get_y() + b.get_height() / 2,
            f"{int(b.get_width())}%",
            va="center",
            fontsize=8.5,
            fontweight="bold",
        )

    # Panel 2: Flow Metrics (Sprint 1 vs Sprint 2)
    ax = axes[0, 1]
    s1 = flow_df[flow_df["sprint"] == 1]
    s2 = flow_df[flow_df["sprint"] == 2]
    m_names = ["Cycle Time\n(дн)", "Lead Time\n(дн)", "Throughput\n(задач/спр)"]
    v_s1 = [s1["cycle_time_days"].mean(), s1["lead_time_days"].mean(), len(s1)]
    v_s2 = [s2["cycle_time_days"].mean(), s2["lead_time_days"].mean(), len(s2)]
    x = np.arange(3)
    w = 0.35
    b1 = ax.bar(x - w / 2, v_s1, w, label="Спринт 1", color="#94a3b8")
    b2 = ax.bar(x + w / 2, v_s2, w, label="Спринт 2", color="#0284c7")
    ax.set_xticks(x)
    ax.set_xticklabels(m_names, fontsize=8)
    ax.set_ylim(0, 7.5)
    ax.set_title("2. Метрики потока (Flow Metrics)", fontsize=9.5, fontweight="bold")
    ax.legend(fontsize=7.5)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    for b in list(b1) + list(b2):
        ax.text(
            b.get_x() + w / 2,
            b.get_height() + 0.15,
            f"{b.get_height():.1f}",
            ha="center",
            fontsize=7.5,
            fontweight="bold",
        )

    # Panel 3: DORA KPI Summary Card
    ax = axes[0, 2]
    ax.axis("off")
    ax.set_title("3. Метрики DORA (Класс: High Performer)", fontsize=9.5, fontweight="bold")
    dora_lines = [
        ("Deployment Frequency", f"{dora['deployment_frequency']['value']} деплоя/нед", "#10b981"),
        (
            "Lead Time for Changes",
            f"{dora['lead_time_for_changes']['value_hours']} ч (1.31 дн)",
            "#0284c7",
        ),
        (
            "Change Failure Rate",
            f"{dora['change_failure_rate']['value_percent']}% (норма ≤15%)",
            "#10b981",
        ),
        (
            "MTTR (Восстановление)",
            f"{dora['time_to_restore_service']['value_minutes']} мин (<1 ч)",
            "#0284c7",
        ),
        ("GitHub CI (факт)", "6/6 FAIL (Blocker)", "#ef4444"),
    ]
    for i, (k, v, c) in enumerate(dora_lines):
        y_pos = 0.85 - i * 0.19
        ax.text(
            0.02,
            y_pos,
            k + ":",
            fontsize=8.0,
            fontweight="bold",
            color="#334155",
            transform=ax.transAxes,
        )
        ax.text(
            0.98,
            y_pos,
            v,
            fontsize=8.0,
            fontweight="bold",
            color=c,
            ha="right",
            transform=ax.transAxes,
            bbox=dict(boxstyle="round,pad=0.2", facecolor="#f8fafc", edgecolor=c, alpha=0.9),
        )

    # Panel 4: Budget Plan vs Fact (KZT)
    ax = axes[1, 0]
    b_cats = ["CAPEX\n(Разработка)", "OPEX\n(Инфра 12м)", "ИТОГО\nГод 1"]
    b_plan = [410, 105.5, 515.5]
    b_fact = [395, 50.0, 445.0]  # На 14-й неделе (освоено 86.3%, экономия 15k на CAPEX)
    x = np.arange(3)
    p1 = ax.bar(x - w / 2, b_plan, w, label="План (тыс. ₸)", color="#cbd5e1", edgecolor="#475569")
    p2 = ax.bar(
        x + w / 2, b_fact, w, label="Факт Нед. 14 (тыс. ₸)", color="#10b981", edgecolor="#065f46"
    )
    ax.set_xticks(x)
    ax.set_xticklabels(b_cats, fontsize=8)
    ax.set_ylim(0, 620)
    ax.set_ylabel("тыс. KZT", fontsize=8)
    ax.set_title("4. Бюджет и освоение (BEP = 244 студ.)", fontsize=9.5, fontweight="bold")
    ax.legend(fontsize=7.3)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    for b in list(p1) + list(p2):
        ax.text(
            b.get_x() + w / 2,
            b.get_height() + 10,
            f"{b.get_height():.0f}k",
            ha="center",
            fontsize=7.5,
            fontweight="bold",
        )

    # Panel 5: Top-5 Risks (Initial vs Residual Rank)
    ax = axes[1, 1]
    r_ids = [
        "R-01: Шаблон №107",
        "R-02: Перебор ИИН",
        "R-03: Пик 250 студ.",
        "R-04: Приказ DOCX",
        "CI-FIX: Сбой CI",
    ]
    r_init = [20, 16, 15, 15, 20]
    r_curr = [8, 4, 9, 4, 16]
    y = np.arange(len(r_ids))
    ax.barh(y - 0.18, r_init, 0.34, label="Исходный ранг (P×I)", color="#fca5a5")
    ax.barh(y + 0.18, r_curr, 0.34, label="Текущий остаточный", color="#ef4444")
    ax.set_yticks(y)
    ax.set_yticklabels(r_ids, fontsize=7.8)
    ax.set_ylim(5.4, -0.6)
    ax.set_xlim(0, 24)
    ax.set_title("5. Топ-5 рисков (Снижение после мер)", fontsize=9.5, fontweight="bold")
    ax.legend(fontsize=7.0, loc="lower right", ncol=2)
    ax.grid(axis="x", linestyle="--", alpha=0.4)

    # Panel 6: External Dependencies Status
    ax = axes[1, 2]
    ax.axis("off")
    ax.set_title("6. Статус внешних зависимостей (EXT)", fontsize=9.5, fontweight="bold")
    deps = [
        ("EXT-01: Шаблон МОН №107", "План Б (2025)", "#f59e0b"),
        ("EXT-02: VPS / praktika.enu.kz", "План Б (PS.kz)", "#f59e0b"),
        ("EXT-03: Аудит ПДн (№94-V)", "Соблюдено", "#10b981"),
        ("EXT-04: Реестр баз ЕНУ", "Готово (7 баз)", "#10b981"),
        ("EXT-05: API eGov БИН", "Алгоритм КГД", "#10b981"),
    ]
    for i, (d_name, d_stat, c) in enumerate(deps):
        y_pos = 0.85 - i * 0.19
        ax.text(
            0.02,
            y_pos,
            d_name,
            fontsize=8.0,
            fontweight="bold",
            color="#334155",
            transform=ax.transAxes,
        )
        ax.text(
            0.98,
            y_pos,
            d_stat,
            fontsize=7.8,
            fontweight="bold",
            color="white",
            ha="right",
            transform=ax.transAxes,
            bbox=dict(boxstyle="round,pad=0.22", facecolor=c, edgecolor="none"),
        )

    plt.tight_layout(rect=[0, 0, 1, 0.94])
    out_img = BASE_DIR.parent / "lz14_chart_executive_dashboard.png"
    plt.savefig(out_img, bbox_inches="tight")
    plt.close()
    print(f"Saved Executive Dashboard chart -> {out_img}")


if __name__ == "__main__":
    build_wsjf_excel()
    generate_wsjf_chart()
    generate_executive_dashboard_chart()
