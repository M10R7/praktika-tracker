/**
 * Client utilities & Complete Bilingual i18n (RU / KZ) for Praktika-Tracker (v4.2)
 * Author: Сәбитов Азамат (гр. АЖ-47)
 */

// --- Current Language Helper ---
function getLang() {
  return localStorage.getItem("praktika_lang") || "ru";
}

// --- Complete RU / KZ Translation Dictionary ---
const translations = {
  ru: {
    // Global Shell & Sidebar
    brand_sub: "ФИТ ЕНУ · 2026",
    user_meta_sub: "АЖ-47 · ЕНУ Астана",
    search_placeholder: "Перейти к разделу или ИИН...",
    nav_group_practice: "Практика",
    nav_group_dean: "Режим куратора",
    nav_group_services: "Справка",
    nav_home: "Обзор",
    nav_apply: "Подать заявление",
    nav_tracker: "Статус и отчёт",
    nav_companies: "Базы практики",
    nav_coordinator: "Очередь заявок",
    nav_orders: "Приказы деканата",
    nav_audit: "Журнал аудита",
    nav_assistant: "Консультант",
    nav_api: "Swagger API",
    role_student: "Студент",
    role_coordinator: "Куратор",
    title_collapse_sidebar: "Свернуть панель",
    title_expand_sidebar: "Развернуть панель",
    title_toggle_theme: "Переключить тему (Светлая / Тёмная)",

    // Command Palette (Ctrl+K)
    cmdk_placeholder: "Перейти к разделу или введите 12 цифр ИИН...",
    cmdk_group_pages: "Разделы",
    cmdk_group_students: "Записи студентов",
    cmdk_overview: "Обзор практики",
    cmdk_apply: "Подать заявление (Форма № 107)",
    cmdk_tracker: "Статус по ИИН и печатный отчёт",
    cmdk_companies: "Реестр аккредитованных баз (БИН)",
    cmdk_coordinator: "Режим куратора и приказы DOCX",
    cmdk_demo_1: "Сәбитов Азамат · Kaspi Bank",
    cmdk_demo_2: "Касымов Бахтияр · Казахтелеком",
    cmdk_demo_3: "Жолдасов Нурлан · На проверке",
    cmdk_docs: "OpenAPI Swagger",

    // Status Labels
    st_draft: "Черновик",
    st_under_review: "На проверке",
    st_approved: "Согласовано",
    st_in_order: "В приказе",
    st_rejected: "Отклонено",
    st_completed: "Завершено",

    // Common UI & Breadcrumbs
    crumb_home: "Обзор",
    common_all: "Все",
    common_check: "Проверить",
    common_cancel: "Отмена",
    common_close: "Закрыть",
    common_reset: "Сбросить",
    common_loading: "Загрузка...",
    common_open_all: "Открыть всё",
    common_ok: "Понятно",
    common_docx: "Договор DOCX",
    common_download_docx: "Скачать договор (DOCX)",
    common_download_short: "Скачать DOCX",
    common_mentor_link: "Ссылка для ментора",
    common_mentor_link_zero: "Ссылка ментору (Zero-Login)",
    common_to_tracker: "В трекер",
    common_approve: "Одобрить",
    common_rework: "На доработку",
    common_new: "новый",
    common_students_short: "студ.",
    common_bin_prefix: "БИН",
    common_iin_prefix: "ИИН",
    common_bin_verified: "БИН КГД РК",

    // ContextView Drawer
    drawer_eyebrow_default: "ContextView · Детали заявки",
    drawer_student: "Обучающийся",
    drawer_iin: "ИИН",
    drawer_group: "Группа",
    drawer_company: "Организация",
    drawer_bin: "БИН КГД РК",
    drawer_period: "Период",
    drawer_mentor: "Руководитель",
    drawer_rejection_label: "Причина отклонения:",
    drawer_audit_title: "История согласования (SEC-02)",
    drawer_audit_empty: "Записей аудита пока нет.",
    drawer_status_transition: "Переход статуса",

    // Home Page (index.html)
    page_overview_title: "Обзор практики",
    page_overview_sub: "Производственная практика · 10 недель · ФИТ ЕНУ им. Л.Н. Гумилева",
    btn_submit_app: "Подать заявление",
    kpi_enrolled_quota: "Оформлено / квота",
    kpi_remaining_quota: "Осталось до квоты",
    kpi_submitted_prefix: "подано заявок:",
    kpi_of_cohort: "из {n} студентов потока",
    kpi_plan_completion: "Выполнение плана",
    kpi_week_progress: "приказов деканата: {n}",
    kpi_approval: "Согласование",
    kpi_waiting_curator: "ожидают решения куратора",
    kpi_queue_clear: "очередь разобрана",
    kpi_bases: "Аккредитованные базы",
    kpi_bin_verified_sub: "БИН КГД МФ РК проверен",
    funnel_title: "Воронка статусов потока (Live БД)",
    funnel_total_label: "Всего заявок: {n}",
    dist_title: "Распределение по базам и группам (Live БД)",
    dist_sub: "Реальные агрегаты SQL GROUP BY из /api/v1/stats — обновляются при каждой заявке",
    dist_companies_head: "Топ баз практики (заявки)",
    dist_groups_head: "Академические группы (студенты)",
    dist_empty: "Нет данных в базе",
    triage_mode_llm: "Живой LLM API",
    triage_mode_local: "Локальный Fallback",
    coord_btn_complete: "Завершить",
    toast_completed: "Практика переведена в финальный статус «Завершено»",
    stages_title: "Этапы практики (10 недель)",
    stages_weeks_val: "6 / 10 нед.",
    stages_s1: "Адаптация и договоры",
    stages_s2: "Основной этап",
    stages_s3: "Приказ и защита",
    heatmap_title: "Тепловая карта активности потока",
    heatmap_sub: "Регулярность подачи заявлений, согласований и записей аудита по дням",
    heatmap_less: "Меньше",
    heatmap_more: "Больше",
    day_mon: "Пн",
    day_wed: "Ср",
    day_fri: "Пт",
    day_sun: "Вс",
    heatmap_week: "Неделя",
    heatmap_no_records: "Нет записей",
    heatmap_events: "Активность: {n} событий",
    quick_iin_title: "Быстрая проверка по ИИН",
    quick_iin_sub: "Статус заявления, договор DOCX и печатный лист отчёта",
    quick_iin_link: "Трекер",
    quick_iin_placeholder: "12 цифр ИИН (030514500012)",
    deadlines_title: "Контрольные сроки · ФИТ ЕНУ",
    dl_1_k: "Приём заявлений и БИН",
    dl_2_k: "Начало практики (4 курс)",
    dl_3_k: "Сдача сканов и приказ",
    dl_4_k: "Типовой договор",
    dl_4_v: "МОН РК № 107",
    dl_5_k: "Защита ПДн",
    dl_5_v: "Закон РК № 94-V",
    registry_title: "Журнал заявлений потока",
    registry_sub: "Нажмите на любую строку, чтобы открыть панель деталей ContextView и ссылку для ментора",
    th_app_num: "№ Заявки",
    th_student: "Обучающийся",
    th_group: "Группа",
    th_company: "База практики",
    th_company_bin: "База практики (БИН)",
    th_period: "Период",
    th_status: "Статус",
    th_actions: "Действия",
    empty_registry: "Нет заявлений в выбранном статусе",

    // Apply Page (apply.html)
    apply_crumb: "Подать заявление",
    apply_title: "Заявление на производственную практику",
    apply_sub: "Проверка ИИН и БИН по алгоритму КГД МФ РК · Автоформирование договора Формы № 107",
    apply_fill_demo: "Заполнить образец",
    apply_sec1: "1. Данные обучающегося",
    apply_required_hint: "Обязательные поля *",
    apply_fullname: "ФИО полностью",
    apply_fullname_ph: "Сәбитов Азамат Ерланович",
    apply_iin: "ИИН (12 цифр)",
    apply_email: "Электронная почта",
    apply_phone: "Мобильный телефон",
    apply_group: "Академическая группа",
    apply_group_aj47: "АЖ-47 (Информационные системы)",
    apply_group_is41: "ИС-41 (Информационные системы)",
    apply_group_vt42: "ВТиПО-42 (Вычислительная техника)",
    apply_group_ib43: "ИБ-43 (Информационная безопасность)",
    apply_specialty: "Образовательная программа",
    apply_sec2: "2. База практики (Предприятие)",
    apply_company_mode_label: "Выбор организации",
    apply_mode_partner: "Из реестра партнеров",
    apply_mode_custom: "Ввести свою организацию",
    apply_partner_label: "Организация-партнер",
    apply_partner_default: "-- Выберите организацию из реестра --",
    apply_bin: "БИН организации (12 цифр)",
    apply_bin_ph: "12 цифр БИН",
    apply_company_name: "Наименование организации",
    apply_company_address: "Юридический адрес",
    apply_company_address_ph: "г. Астана, ...",
    apply_mentor: "Руководитель от предприятия",
    apply_mentor_ph: "ФИО ментора",
    apply_sec3: "3. Сроки и параметры практики",
    apply_practice_type: "Вид практики",
    apply_type_prod: "Производственная практика",
    apply_type_pre: "Преддипломная практика",
    apply_supervisor: "Руководитель от кафедры",
    apply_start_date: "Дата начала",
    apply_end_date: "Дата окончания",
    apply_terms: "Подтверждаю достоверность сведений и даю согласие на обработку персональных данных согласно Закону РК № 94-V.",
    apply_submit: "Отправить заявление",
    apply_submitting: "Отправка...",
    chk_title: "Проверка заполнения",
    chk_1_t: "Профиль и ИИН студента",
    chk_1_s: "12 цифр, контрольный разряд",
    chk_2_t: "База практики и БИН КГД",
    chk_2_s: "Реестр партнеров или ввод БИН",
    chk_3_t: "Период и ментор",
    chk_3_s: "Дата начала < даты окончания",
    chk_4_t: "Согласие № 94-V",
    chk_4_s: "Обработка ПДн по закону РК",
    chk_order_title: "Порядок прохождения",
    chk_step_1: "Присваивается регистрационный код ПР-2026-FIT-XXXX.",
    chk_step_2: "Куратор проверяет БИН и утверждает базу.",
    chk_step_3: "Готовый договор DOCX доступен в разделе «Статус и отчёт».",
    modal_success_title: "Заявление зарегистрировано",
    modal_success_desc: "Заявка поступила в очередь куратора практики кафедры ФИТ ЕНУ.",
    modal_success_num_label: "Регистрационный номер",
    modal_success_go: "Открыть в трекере",

    // Tracker Page (tracker.html)
    tracker_crumb: "Статус и отчёт",
    tracker_title: "Статус заявления, договор и печатный отчёт",
    tracker_sub: "Проверка этапов практики по ИИН (маскирование SEC-01), выгрузка DOCX и печать листа подтверждения (Track → Report)",
    tracker_law_tag: "Закон РК № 94-V",
    tracker_iin_ph: "Введите 12 цифр ИИН (например: 030514500012)",
    tracker_samples_label: "Записи потока:",
    tracker_passport_org: "НАО «ЕНУ им. Л.Н. Гумилева» · ФИТ · Лист статуса практики",
    tracker_updated: "Обновлено:",
    step_1: "Подача заявки",
    step_2: "Проверка БИН",
    step_3: "Согласование",
    step_4: "Договор DOCX",
    step_5: "Приказ декана",
    tracker_rejected_head: "Заявление отклонено координатором",
    tracker_kv_student: "Обучающийся (SEC-01 маскирование)",
    tracker_kv_iin: "ИИН",
    tracker_kv_company: "База практики",
    tracker_kv_type: "Вид практики",
    tracker_sign_coord: "Координатор практики кафедры ФИТ ЕНУ:",
    tracker_sign_coord_line: "Самбетбаева М. А. / Подпись",
    tracker_sign_mentor: "Руководитель от базы практики:",
    tracker_sign_mentor_line: "ФИО / Подпись / М.П.",
    tracker_upload_scan: "Загрузить скан с печатью",
    tracker_print_pdf: "Печать / PDF отчёт",
    tracker_not_found_title: "Заявление не найдено",
    tracker_not_found_desc: "Проверьте 12-значный ИИН или подайте новое заявление.",
    triage_title: "Консультант по практике (RU / KZ)",
    triage_sub: "Классификация вопросов по договорам, БИН и сканам · автоматическое скрытие ИИН и телефонов (ADR-002)",
    triage_ph: "Опишите вопрос на русском или казахском языке...",
    triage_btn: "Разобрать",
    triage_analyzing: "Анализ...",
    triage_samples_label: "Типовые запросы:",
    triage_q1: "ЭЦП и печать (KZ + тест ИИН)",
    triage_q2: "PDF скан 14 МБ",
    triage_q3: "Ошибка БИН",
    triage_q4: "Академическая мобильность",
    triage_pii_head: "PII-Redactor скрыл персональные данные до обработки:",
    scan_modal_title: "Загрузка скана подписанного договора",
    scan_modal_desc: "Прикрепите скан или фото договора с подписью и печатью предприятия (PDF, PNG, JPG, до 10 МБ).",
    scan_modal_btn: "Загрузить файл",
    scan_modal_uploading: "Загрузка...",

    // Coordinator Page (coordinator.html)
    coord_crumb: "Режим куратора",
    coord_title: "Когортная панель координатора",
    coord_sub: "Очередь заявок ФИТ ЕНУ, выпуск сводного приказа DOCX, Zero-Login ссылки менторам и аудит SEC-02",
    coord_btn_order: "Сформировать приказ",
    coord_btn_csv: "Экспорт CSV",
    coord_kpi_total: "Всего заявлений",
    coord_kpi_total_sub: "реестр ФИТ · 2026–2027",
    coord_kpi_review: "На проверке",
    coord_kpi_review_sub: "требуют решения куратора",
    coord_kpi_done: "Согласовано / В приказе",
    coord_kpi_breakdown: "договоры: {a} · приказ: {o}",
    coord_kpi_rejected: "Отклонено / Доработка",
    coord_kpi_rejected_sub: "с обязательной причиной US-06",
    coord_tab_queue: "Очередь заявлений",
    coord_tab_orders: "Приказы деканата",
    coord_tab_audit: "Журнал аудита (SEC-02)",
    filter_status_label: "Статус",
    filter_status_all: "Все статусы",
    filter_group_label: "Группа",
    filter_group_all: "Все группы",
    filter_search_label: "Поиск (ФИО, ИИН, компания)",
    filter_search_ph: "Введите фамилию, ИИН или организацию...",
    coord_empty_queue: "Заявления не найдены",
    orders_title: "Реестр приказов деканата",
    orders_sub: "Сформированные сводные приказы по факультету информационных технологий",
    orders_new_btn: "Новый приказ",
    orders_th_num: "Номер",
    orders_th_date: "Дата",
    orders_th_year: "Учебный год",
    orders_th_fac: "Факультет",
    orders_th_count: "Студентов",
    orders_th_created: "Создан",
    orders_th_doc: "Документ",
    orders_empty: "Приказы еще не формировались",
    audit_title: "Журнал аудита переходов (SEC-02)",
    audit_sub: "Неизменяемая история всех согласований с фиксацией инициатора и IP-адреса",
    audit_th_time: "Время",
    audit_th_app: "Заявление",
    audit_th_trans: "Переход",
    audit_th_actor: "Инициатор",
    audit_th_ip: "IP-адрес",
    audit_th_comment: "Комментарий",
    audit_empty: "Журнал аудита пуст",
    reject_modal_title: "Отклонение / возврат на доработку (US-06)",
    reject_modal_label: "Причина отклонения",
    reject_modal_ph: "Укажите основание возврата...",
    reject_modal_hint: "Отобразится студенту в трекере и сохранится в журнале аудита SEC-02.",
    reject_modal_btn: "Подтвердить отклонение",
    order_modal_title: "Сводный приказ деканата (DOCX)",
    order_modal_desc: "Согласованные студенты ФИТ ЕНУ будут автоматически сгруппированы по базам практики в алфавитном порядке.",
    order_modal_num: "Номер приказа",
    order_modal_date: "Дата приказа",
    order_modal_year: "Учебный год",
    order_modal_btn: "Сгенерировать DOCX приказ",
    order_modal_gen: "Генерация приказа...",
    unassigned_modal_title: "Приказ сформирован · Нераспределенные студенты",
    unassigned_modal_desc: "Следующие обучающиеся не вошли в приказ, так как не имеют согласованной базы практики:",

    // Companies Page (companies.html)
    comp_crumb: "Базы практики",
    comp_title: "Аккредитованные базы практики ФИТ ЕНУ",
    comp_sub: "Реестр организаций-партнеров с верифицированным БИН по алгоритму КГД МФ РК",
    comp_add_btn: "Добавить организацию",
    comp_search_ph: "Поиск по названию компании или 12-значному БИН...",
    comp_filter_partners: "Только партнеры кафедры",
    comp_filter_all: "Все организации реестра",
    comp_empty: "Организации не найдены",
    comp_apply_btn: "Подать в эту организацию",
    comp_modal_title: "Регистрация базы практики",
    comp_modal_bin: "БИН организации (12 цифр)",
    comp_modal_name: "Полное наименование",
    comp_modal_form: "Форма",
    comp_modal_addr: "Юридический адрес",
    comp_modal_person: "Контактное лицо (HR / Ментор)",
    comp_modal_person_ph: "ФИО контактного лица",
    comp_modal_phone: "Контактный телефон",
    comp_modal_btn: "Зарегистрировать компанию",
    comp_modal_checking: "Проверка...",

    // Validation & Toast Messages
    val_bin_len: "БИН должен состоять из 12 цифр",
    val_bin_digits: "БИН должен содержать только цифры",
    val_bin_ok: "БИН подтвержден по алгоритму КГД МФ РК",
    val_bin_bad_ctrl: "Несовпадение контрольного разряда БИН",
    val_iin_len: "ИИН должен состоять из 12 цифр",
    val_iin_digits: "ИИН должен содержать только цифры",
    val_iin_ok: "ИИН корректен",
    val_iin_bad_ctrl: "Несовпадение контрольного разряда ИИН",
    toast_demo_filled: "Образец заявления заполнен (4 / 4)",
    toast_mentor_copied: "Ссылка для ментора ({app}) скопирована",
    toast_bin_copied: "БИН {bin} скопирован",
    toast_status_updated: "Статус заявления обновлен",
    toast_rejected: "Заявление отклонено с фиксацией причины",
    toast_scan_uploaded: "Скан подписанного договора загружен",
    toast_company_added: "Компания {name} зарегистрирована",
  },

  kz: {
    // Global Shell & Sidebar
    brand_sub: "АТФ ЕҰУ · 2026",
    user_meta_sub: "АЖ-47 · ЕҰУ Астана",
    search_placeholder: "Бөлімге немесе ЖСН-ге өту...",
    nav_group_practice: "Практика",
    nav_group_dean: "Куратор режимі",
    nav_group_services: "Анықтама",
    nav_home: "Шолу",
    nav_apply: "Өтініш беру",
    nav_tracker: "Мәртебе және есеп",
    nav_companies: "Тәжірибе базалары",
    nav_coordinator: "Өтініштер кезегі",
    nav_orders: "Декан бұйрықтары",
    nav_audit: "Аудит журналы",
    nav_assistant: "Кеңесші",
    nav_api: "Swagger API",
    role_student: "Студент",
    role_coordinator: "Куратор",
    title_collapse_sidebar: "Панельді жию",
    title_expand_sidebar: "Панельді ашу",
    title_toggle_theme: "Тақырыпты ауыстыру (Ашық / Күңгірт)",

    // Command Palette (Ctrl+K)
    cmdk_placeholder: "Бөлімге өтіңіз немесе 12 таңбалы ЖСН енгізіңіз...",
    cmdk_group_pages: "Бөлімдер",
    cmdk_group_students: "Студенттер жазбалары",
    cmdk_overview: "Практика шолуы",
    cmdk_apply: "Өтініш беру (№ 107 нысан)",
    cmdk_tracker: "ЖСН бойынша мәртебе және баспа есебі",
    cmdk_companies: "Аккредиттелген базалар тізілімі (БСН)",
    cmdk_coordinator: "Куратор режимі және DOCX бұйрықтары",
    cmdk_demo_1: "Сәбитов Азамат · Kaspi Bank",
    cmdk_demo_2: "Касымов Бахтияр · Қазақтелеком",
    cmdk_demo_3: "Жолдасов Нурлан · Тексеруде",
    cmdk_docs: "OpenAPI Swagger",

    // Status Labels
    st_draft: "Жоба",
    st_under_review: "Тексеруде",
    st_approved: "Келісілді",
    st_in_order: "Бұйрықта",
    st_rejected: "Қабылданбады",
    st_completed: "Аяқталды",

    // Common UI & Breadcrumbs
    crumb_home: "Шолу",
    common_all: "Барлығы",
    common_check: "Тексеру",
    common_cancel: "Болдырмау",
    common_close: "Жабу",
    common_reset: "Тазарту",
    common_loading: "Жүктелуде...",
    common_open_all: "Барлығын ашу",
    common_ok: "Түсінікті",
    common_docx: "DOCX шарты",
    common_download_docx: "Шартты жүктеу (DOCX)",
    common_download_short: "DOCX жүктеу",
    common_mentor_link: "Менторға сілтеме",
    common_mentor_link_zero: "Менторға сілтеме (Zero-Login)",
    common_to_tracker: "Трекерге өту",
    common_approve: "Мақұлдау",
    common_rework: "Пысықтауға қайтару",
    common_new: "жаңа",
    common_students_short: "студ.",
    common_bin_prefix: "БСН",
    common_iin_prefix: "ЖСН",
    common_bin_verified: "ҚР МКК БСН",

    // ContextView Drawer
    drawer_eyebrow_default: "ContextView · Өтініш мәліметтері",
    drawer_student: "Білім алушы",
    drawer_iin: "ЖСН",
    drawer_group: "Топ",
    drawer_company: "Ұйым",
    drawer_bin: "ҚР МКК БСН",
    drawer_period: "Кезеңі",
    drawer_mentor: "Жетекші (ментор)",
    drawer_rejection_label: "Қабылдамау себебі:",
    drawer_audit_title: "Келісу тарихы (SEC-02)",
    drawer_audit_empty: "Аудит жазбалары әлі жоқ.",
    drawer_status_transition: "Мәртебе ауысуы",

    // Home Page (index.html)
    page_overview_title: "Практика шолуы",
    page_overview_sub: "Өндірістік практика · 10 апта · Л.Н. Гумилев атындағы ЕҰУ АТФ",
    btn_submit_app: "Өтініш беру",
    kpi_enrolled_quota: "Рәсімделді / квота",
    kpi_remaining_quota: "Квотаға дейін қалды",
    kpi_submitted_prefix: "берілген өтініштер:",
    kpi_of_cohort: "ағындағы {n} студенттен",
    kpi_plan_completion: "Жоспардың орындалуы",
    kpi_week_progress: "декан бұйрықтары: {n}",
    kpi_approval: "Келісу кезегі",
    kpi_waiting_curator: "куратор шешімін күтуде",
    kpi_queue_clear: "кезек толық қаралды",
    kpi_bases: "Аккредиттелген базалар",
    kpi_bin_verified_sub: "ҚР ҚМ МКК БСН тексерілген",
    funnel_title: "Ағын мәртебелерінің күйі (Live ДҚ)",
    funnel_total_label: "Барлық өтініштер: {n}",
    dist_title: "Тәжірибе базалары мен топтар бойынша бөлу (Live ДҚ)",
    dist_sub: "/api/v1/stats нақты SQL GROUP BY деректері — әр өтінішпен бірге жаңарады",
    dist_companies_head: "Тәжірибе базалары (өтініштер)",
    dist_groups_head: "Академиялық топтар (студенттер)",
    dist_empty: "Дерекқорда мәлімет жоқ",
    triage_mode_llm: "Тікелей LLM API",
    triage_mode_local: "Локалды Fallback",
    coord_btn_complete: "Аяқтау",
    toast_completed: "Практика «Аяқталды» соңғы мәртебесіне ауыстырылды",
    stages_title: "Практика кезеңдері (10 апта)",
    stages_weeks_val: "6 / 10 апта",
    stages_s1: "Бейімделу және шарттар",
    stages_s2: "Негізгі кезең",
    stages_s3: "Бұйрық және қорғау",
    heatmap_title: "Ағын белсенділігінің жылу картасы",
    heatmap_sub: "Өтініш беру, келісу және аудит жазбаларының күндер бойынша жүйелілігі",
    heatmap_less: "Аз",
    heatmap_more: "Көп",
    day_mon: "Дс",
    day_wed: "Ср",
    day_fri: "Жм",
    day_sun: "Жк",
    heatmap_week: "Апта",
    heatmap_no_records: "Жазба жоқ",
    heatmap_events: "Белсенділік: {n} оқиға",
    quick_iin_title: "ЖСН бойынша жылдам тексеру",
    quick_iin_sub: "Өтініш мәртебесі, DOCX шарты және баспа есебі",
    quick_iin_link: "Трекер",
    quick_iin_placeholder: "12 таңбалы ЖСН (030514500012)",
    deadlines_title: "Бақылау мерзімдері · ЕҰУ АТФ",
    dl_1_k: "Өтініштер мен БСН қабылдау",
    dl_2_k: "Практиканың басталуы (4 курс)",
    dl_3_k: "Сканер тапсыру және бұйрық",
    dl_4_k: "Үлгілік шарт",
    dl_4_v: "ҚР БҒМ № 107",
    dl_5_k: "Дербес деректерді қорғау",
    dl_5_v: "ҚР № 94-V Заңы",
    registry_title: "Ағын өтініштерінің журналы",
    registry_sub: "ContextView панелін және ментор сілтемесін ашу үшін кез келген жолды басыңыз",
    th_app_num: "Өтініш №",
    th_student: "Білім алушы",
    th_group: "Топ",
    th_company: "Тәжірибе базасы",
    th_company_bin: "Тәжірибе базасы (БСН)",
    th_period: "Кезеңі",
    th_status: "Мәртебесі",
    th_actions: "Әрекеттер",
    empty_registry: "Таңдалған мәртебеде өтініштер жоқ",

    // Apply Page (apply.html)
    apply_crumb: "Өтініш беру",
    apply_title: "Өндірістік практикаға өтініш беру",
    apply_sub: "ҚР МКК алгоритмі бойынша ЖСН/БСН тексеру · № 107 нысанды шартты автоматты қалыптастыру",
    apply_fill_demo: "Үлгіні толтыру",
    apply_sec1: "1. Білім алушының деректері",
    apply_required_hint: "Міндетті өрістер *",
    apply_fullname: "Толық аты-жөні",
    apply_fullname_ph: "Сәбитов Азамат Ерланұлы",
    apply_iin: "ЖСН (12 таңба)",
    apply_email: "Электрондық пошта",
    apply_phone: "Ұялы телефон",
    apply_group: "Академиялық топ",
    apply_group_aj47: "АЖ-47 (Ақпараттық жүйелер)",
    apply_group_is41: "ИС-41 (Ақпараттық жүйелер)",
    apply_group_vt42: "ВТиПО-42 (Есептеу техникасы және БҚ)",
    apply_group_ib43: "ИБ-43 (Ақпараттық қауіпсіздік)",
    apply_specialty: "Білім беру бағдарламасы",
    apply_sec2: "2. Тәжірибе базасы (Кәсіпорын)",
    apply_company_mode_label: "Ұйымды таңдау тәсілі",
    apply_mode_partner: "Серіктестер тізілімінен",
    apply_mode_custom: "Өз ұйымымды енгізу",
    apply_partner_label: "Серіктес ұйым",
    apply_partner_default: "-- Тізілімнен ұйымды таңдаңыз --",
    apply_bin: "Ұйымның БСН (12 таңба)",
    apply_bin_ph: "12 таңбалы БСН",
    apply_company_name: "Ұйымның атауы",
    apply_company_address: "Заңды мекенжайы",
    apply_company_address_ph: "Астана қ., ...",
    apply_mentor: "Кәсіпорыннан жетекші (ментор)",
    apply_mentor_ph: "Ментордың аты-жөні",
    apply_sec3: "3. Практика мерзімдері мен параметрлері",
    apply_practice_type: "Практика түрі",
    apply_type_prod: "Өндірістік практика",
    apply_type_pre: "Диплом алды практика",
    apply_supervisor: "Кафедрадан жетекші",
    apply_start_date: "Басталу күні",
    apply_end_date: "Аяқталу күні",
    apply_terms: "Енгізілген мәліметтердің дұрыстығын растаймын және ҚР № 94-V Заңына сәйкес дербес деректерді өңдеуге келісім беремін.",
    apply_submit: "Өтінішті жіберу",
    apply_submitting: "Жіберілуде...",
    chk_title: "Толтыруды тексеру",
    chk_1_t: "Студент профилі және ЖСН",
    chk_1_s: "12 таңба, бақылау разряды",
    chk_2_t: "Тәжірибе базасы және БСН",
    chk_2_s: "Серіктестер тізілімі немесе БСН енгізу",
    chk_3_t: "Мерзімі және ментор",
    chk_3_s: "Басталу күні < аяқталу күні",
    chk_4_t: "№ 94-V Заң келісімі",
    chk_4_s: "Дербес деректерді өңдеу",
    chk_order_title: "Қарау тәртібі",
    chk_step_1: "Өтінішке ПР-2026-FIT-XXXX тіркеу нөмірі беріледі.",
    chk_step_2: "Куратор БСН-ді тексеріп, базаны бекітеді.",
    chk_step_3: "Дайын DOCX шарты «Мәртебе және есеп» бөлімінде қолжетімді.",
    modal_success_title: "Өтініш сәтті тіркелді",
    modal_success_desc: "Өтінішіңіз ЕҰУ АТФ кафедрасының практика үйлестірушісіне жолданды.",
    modal_success_num_label: "Тіркеу нөмірі",
    modal_success_go: "Трекерде ашу",

    // Tracker Page (tracker.html)
    tracker_crumb: "Мәртебе және есеп",
    tracker_title: "Өтініш мәртебесі, шарт және баспа есебі",
    tracker_sub: "ЖСН бойынша кезеңдерді бақылау (SEC-01 бүркемелеу), DOCX жүктеу және растау парағын басып шығару (Track → Report)",
    tracker_law_tag: "ҚР № 94-V Заңы",
    tracker_iin_ph: "12 таңбалы ЖСН енгізіңіз (мысалы: 030514500012)",
    tracker_samples_label: "Ағын жазбалары:",
    tracker_passport_org: "«Л.Н. Гумилев атындағы ЕҰУ» КеАҚ · АТФ · Практика мәртебесі парағы",
    tracker_updated: "Жаңартылды:",
    step_1: "Өтініш беру",
    step_2: "БСН тексеру",
    step_3: "Келісу",
    step_4: "DOCX шарты",
    step_5: "Декан бұйрығы",
    tracker_rejected_head: "Өтініш үйлестірушімен қабылданбады",
    tracker_kv_student: "Білім алушы (SEC-01 бүркемелеу)",
    tracker_kv_iin: "ЖСН",
    tracker_kv_company: "Тәжірибе базасы",
    tracker_kv_type: "Практика түрі",
    tracker_sign_coord: "ЕҰУ АТФ кафедрасының практика үйлестірушісі:",
    tracker_sign_coord_line: "Самбетбаева М. А. / Қолы",
    tracker_sign_mentor: "Тәжірибе базасынан жетекші:",
    tracker_sign_mentor_line: "Аты-жөні / Қолы / М.О.",
    tracker_upload_scan: "Мөрлі сканерді жүктеу",
    tracker_print_pdf: "Басып шығару / PDF есеп",
    tracker_not_found_title: "Өтініш табылмады",
    tracker_not_found_desc: "12 таңбалы ЖСН дұрыстығын тексеріңіз немесе жаңа өтініш беріңіз.",
    triage_title: "Практика бойынша кеңесші (RU / KZ)",
    triage_sub: "Шарттар, БСН және сканерлер бойынша сұрақтарды жіктеу · ЖСН мен телефондарды автоматты жасыру (ADR-002)",
    triage_ph: "Сұрағыңызды қазақ немесе орыс тілінде жазыңыз...",
    triage_btn: "Талдау",
    triage_analyzing: "Талдануда...",
    triage_samples_label: "Жиі сұрақтар:",
    triage_q1: "ЭЦҚ және мөр (KZ + ЖСН тесті)",
    triage_q2: "PDF сканер 14 МБ",
    triage_q3: "БСН қатесі",
    triage_q4: "Академиялық ұтқырлық",
    triage_pii_head: "PII-Redactor талдауға дейін дербес деректерді жасырды:",
    scan_modal_title: "Қол қойылған шарт сканерін жүктеу",
    scan_modal_desc: "Кәсіпорынның қолы мен мөрі бар шарттың сканерін немесе анық суретін тіркеңіз (PDF, PNG, JPG, 10 МБ дейін).",
    scan_modal_btn: "Файлды жүктеу",
    scan_modal_uploading: "Жүктелуде...",

    // Coordinator Page (coordinator.html)
    coord_crumb: "Куратор режимі",
    coord_title: "Үйлестірушінің когорттық панелі",
    coord_sub: "ЕҰУ АТФ өтініштер кезегі, деканның жиынтық DOCX бұйрығын жасау, менторларға Zero-Login сілтемелер және SEC-02 аудиті",
    coord_btn_order: "Бұйрық қалыптастыру",
    coord_btn_csv: "CSV экспорттау",
    coord_kpi_total: "Барлық өтініштер",
    coord_kpi_total_sub: "АТФ тізілімі · 2026–2027",
    coord_kpi_review: "Тексеруде",
    coord_kpi_review_sub: "куратор шешімін талап етеді",
    coord_kpi_done: "Келісілді / Бұйрықта",
    coord_kpi_breakdown: "шарттар: {a} · бұйрық: {o}",
    coord_kpi_rejected: "Қабылданбады / Пысықтау",
    coord_kpi_rejected_sub: "міндетті себебімен US-06",
    coord_tab_queue: "Өтініштер кезегі",
    coord_tab_orders: "Декан бұйрықтары",
    coord_tab_audit: "Аудит журналы (SEC-02)",
    filter_status_label: "Мәртебесі",
    filter_status_all: "Барлық мәртебелер",
    filter_group_label: "Топ",
    filter_group_all: "Барлық топтар",
    filter_search_label: "Іздеу (Аты-жөні, ЖСН, ұйым)",
    filter_search_ph: "Тегін, ЖСН немесе ұйым атауын енгізіңіз...",
    coord_empty_queue: "Өтініштер табылмады",
    orders_title: "Декан бұйрықтарының тізілімі",
    orders_sub: "Ақпараттық технологиялар факультеті бойынша қалыптастырылған жиынтық бұйрықтар",
    orders_new_btn: "Жаңа бұйрық",
    orders_th_num: "Нөмірі",
    orders_th_date: "Күні",
    orders_th_year: "Оқу жылы",
    orders_th_fac: "Факультет",
    orders_th_count: "Студенттер",
    orders_th_created: "Жасалған",
    orders_th_doc: "Құжат",
    orders_empty: "Бұйрықтар әлі қалыптастырылмаған",
    audit_title: "Мәртебе ауысуларының аудит журналы (SEC-02)",
    audit_sub: "Бастамашы мен IP-мекенжайды тіркейтін өзгермейтін тарих",
    audit_th_time: "Уақыты",
    audit_th_app: "Өтініш",
    audit_th_trans: "Ауысу",
    audit_th_actor: "Бастамашы",
    audit_th_ip: "IP-мекенжай",
    audit_th_comment: "Түсініктеме",
    audit_empty: "Аудит журналы бос",
    reject_modal_title: "Қабылдамау / пысықтауға қайтару (US-06)",
    reject_modal_label: "Қабылдамау себебі",
    reject_modal_ph: "Қайтару негіздемесін көрсетіңіз...",
    reject_modal_hint: "Студентке трекерде көрінеді және SEC-02 аудит журналында сақталады.",
    reject_modal_btn: "Қабылдамауды растау",
    order_modal_title: "Деканның жиынтық бұйрығы (DOCX)",
    order_modal_desc: "Келісілген ЕҰУ АТФ студенттері тәжірибе базалары бойынша әліпби ретімен автоматты топтастырылады.",
    order_modal_num: "Бұйрық нөмірі",
    order_modal_date: "Бұйрық күні",
    order_modal_year: "Оқу жылы",
    order_modal_btn: "DOCX бұйрығын жасау",
    order_modal_gen: "Бұйрық жасалуда...",
    unassigned_modal_title: "Бұйрық жасалды · Бөлінбеген студенттер",
    unassigned_modal_desc: "Келесі білім алушылар келісілген тәжірибе базасы болмағандықтан бұйрыққа енген жоқ:",

    // Companies Page (companies.html)
    comp_crumb: "Тәжірибе базалары",
    comp_title: "ЕҰУ АТФ аккредиттелген тәжірибе базалары",
    comp_sub: "ҚР ҚМ МКК алгоритмі бойынша БСН расталған серіктес ұйымдар тізілімі",
    comp_add_btn: "Ұйым қосу",
    comp_search_ph: "Ұйым атауы немесе 12 таңбалы БСН бойынша іздеу...",
    comp_filter_partners: "Тек кафедра серіктестері",
    comp_filter_all: "Тізілімдегі барлық ұйымдар",
    comp_empty: "Ұйымдар табылмады",
    comp_apply_btn: "Осы ұйымға өтініш беру",
    comp_modal_title: "Тәжірибе базасын тіркеу",
    comp_modal_bin: "Ұйымның БСН (12 таңба)",
    comp_modal_name: "Толық атауы",
    comp_modal_form: "Нысаны",
    comp_modal_addr: "Заңды мекенжайы",
    comp_modal_person: "Байланыс тұлғасы (HR / Ментор)",
    comp_modal_person_ph: "Байланыс тұлғасының аты-жөні",
    comp_modal_phone: "Байланыс телефоны",
    comp_modal_btn: "Ұйымды тіркеу",
    comp_modal_checking: "Тексерілуде...",

    // Validation & Toast Messages
    val_bin_len: "БСН дәл 12 цифрдан тұруы тиіс",
    val_bin_digits: "БСН тек цифрлардан тұруы тиіс",
    val_bin_ok: "БСН ҚР ҚМ МКК алгоритмімен расталды",
    val_bin_bad_ctrl: "БСН бақылау разряды сәйкес келмейді",
    val_iin_len: "ЖСН дәл 12 цифрдан тұруы тиіс",
    val_iin_digits: "ЖСН тек цифрлардан тұруы тиіс",
    val_iin_ok: "ЖСН дұрыс",
    val_iin_bad_ctrl: "ЖСН бақылау разряды сәйкес келмейді",
    toast_demo_filled: "Өтініш үлгісі толтырылды (4 / 4)",
    toast_mentor_copied: "Ментор сілтемесі ({app}) көшірілді",
    toast_bin_copied: "БСН {bin} көшірілді",
    toast_status_updated: "Өтініш мәртебесі жаңартылды",
    toast_rejected: "Өтініш себебі тіркеліп қабылданбады",
    toast_scan_uploaded: "Қол қойылған шарт сканері жүктелді",
    toast_company_added: "{name} ұйымы тіркелді",
  }
};

function t(key, vars = {}) {
  const lang = getLang();
  let str = (translations[lang] && translations[lang][key]) || translations.ru[key] || key;
  Object.keys(vars).forEach(k => {
    str = str.replace(new RegExp(`\\{${k}\\}`, "g"), vars[k]);
  });
  return str;
}

// --- Lucide Icons Refresh Helper ---
function refreshIcons() {
  if (window.lucide && typeof window.lucide.createIcons === "function") {
    window.lucide.createIcons();
  }
}

// --- Notification Toast Helper ---
function showToast(message, type = "success") {
  const container = document.getElementById("toast-container");
  if (!container) return;

  const isErr = type === "error";
  const isWarn = type === "warning";
  const borderColor = isErr ? "var(--st-rejected-bd)" : (isWarn ? "var(--st-review-bd)" : "var(--st-approved-bd)");
  const bg = isErr ? "var(--st-rejected-bg)" : (isWarn ? "var(--st-review-bg)" : "var(--st-approved-bg)");
  const ink = isErr ? "var(--st-rejected-ink)" : (isWarn ? "var(--st-review-ink)" : "var(--st-approved-ink)");

  const toastEl = document.createElement("div");
  toastEl.className = "toast show mb-2";
  toastEl.style.cssText = `background: ${bg}; color: ${ink}; border: 1px solid ${borderColor}; border-radius: 8px; box-shadow: var(--shadow-overlay);`;
  toastEl.setAttribute("role", "alert");

  toastEl.innerHTML = `
    <div class="d-flex align-items-center justify-content-between px-3 py-2 gap-3" style="font-size: 13px; font-weight: 500;">
      <span>${message}</span>
      <button type="button" class="btn-close" style="font-size: 10px;" onclick="this.closest('.toast').remove()" aria-label="Close"></button>
    </div>
  `;

  container.appendChild(toastEl);
  setTimeout(() => toastEl.remove(), 3800);
}

// --- Client-side BIN Validation (KGD RK Algorithm) ---
function validateBinLocal(binStr) {
  if (!binStr || typeof binStr !== "string") return { valid: false, message: t("val_bin_len") };
  const clean = binStr.trim();
  if (clean.length !== 12) return { valid: false, message: t("val_bin_len") };
  if (!/^\d{12}$/.test(clean)) return { valid: false, message: t("val_bin_digits") };

  const digits = clean.split("").map(Number);
  const w1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11];
  let s1 = digits.slice(0, 11).reduce((acc, d, i) => acc + d * w1[i], 0) % 11;
  let control = s1;

  if (s1 === 10) {
    const w2 = [3, 4, 5, 6, 7, 8, 9, 10, 11, 1, 2];
    let s2 = digits.slice(0, 11).reduce((acc, d, i) => acc + d * w2[i], 0) % 11;
    if (s2 < 10) control = s2;
    else return { valid: false, message: t("val_bin_bad_ctrl") };
  }

  if (control !== digits[11]) {
    return { valid: false, message: `${t("val_bin_bad_ctrl")} (${control} != ${digits[11]})` };
  }
  return { valid: true, message: t("val_bin_ok") };
}

// --- Client-side IIN Validation ---
function validateIinLocal(iinStr) {
  if (!iinStr || typeof iinStr !== "string") return { valid: false, message: t("val_iin_len") };
  const clean = iinStr.trim();
  if (clean.length !== 12) return { valid: false, message: t("val_iin_len") };
  if (!/^\d{12}$/.test(clean)) return { valid: false, message: t("val_iin_digits") };

  const digits = clean.split("").map(Number);
  const w1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11];
  let s1 = digits.slice(0, 11).reduce((acc, d, i) => acc + d * w1[i], 0) % 11;
  let control = s1;

  if (s1 === 10) {
    const w2 = [3, 4, 5, 6, 7, 8, 9, 10, 11, 1, 2];
    let s2 = digits.slice(0, 11).reduce((acc, d, i) => acc + d * w2[i], 0) % 11;
    if (s2 < 10) control = s2;
    else return { valid: false, message: t("val_iin_bad_ctrl") };
  }

  if (control !== digits[11]) {
    return { valid: false, message: `${t("val_iin_bad_ctrl")} (${control} != ${digits[11]})` };
  }
  return { valid: true, message: t("val_iin_ok") };
}

// --- Localized Status Label Helper ---
function getStatusLabelRu(status) {
  const key = `st_${status}`;
  return translations[getLang()]?.[key] || translations.ru[key] || status;
}

// --- Theme Switcher (Swiss Light <-> Linear 2026 Warm Dark) ---
function syncThemeIcon(theme) {
  const btn = document.getElementById("theme-toggle-btn");
  if (!btn) return;
  const iconName = theme === "dark" ? "sun" : "moon";
  btn.innerHTML = `<i data-lucide="${iconName}" class="icon" id="theme-toggle-icon"></i>`;
  refreshIcons();
}

function toggleTheme() {
  const current = document.documentElement.getAttribute("data-theme") || "light";
  const next = current === "dark" ? "light" : "dark";
  document.documentElement.setAttribute("data-theme", next);
  localStorage.setItem("praktika_theme", next);
  syncThemeIcon(next);
}

// --- Sidebar Collapse (248px <-> 64px) & Mobile Drawer ---
function toggleCollapseSidebar() {
  const collapsed = document.body.classList.toggle("sidebar-collapsed");
  localStorage.setItem("praktika_sidebar_collapsed", collapsed ? "1" : "0");
  const expandBtn = document.getElementById("expand-sidebar-btn");
  if (expandBtn) expandBtn.classList.toggle("d-none", !collapsed);
}

function toggleMobileSidebar(forceState) {
  const sidebar = document.getElementById("app-sidebar");
  const backdrop = document.getElementById("sidebar-backdrop");
  if (!sidebar || !backdrop) return;
  const open = typeof forceState === "boolean" ? forceState : !sidebar.classList.contains("mobile-open");
  sidebar.classList.toggle("mobile-open", open);
  backdrop.classList.toggle("mobile-open", open);
}

// --- ContextView Slide-Over Drawer (Attio / Stripe Pattern) ---
function openContextDrawer({ eyebrow, title, bodyHtml, footHtml }) {
  const drawer = document.getElementById("context-drawer");
  const backdrop = document.getElementById("drawer-backdrop");
  if (!drawer || !backdrop) return;

  document.getElementById("drawer-eyebrow").textContent = eyebrow || t("drawer_eyebrow_default");
  document.getElementById("drawer-title").textContent = title || "";
  document.getElementById("drawer-body").innerHTML = bodyHtml || "";
  document.getElementById("drawer-foot").innerHTML = footHtml || "";

  drawer.classList.add("open");
  drawer.setAttribute("aria-hidden", "false");
  backdrop.classList.add("open");
  refreshIcons();
}

function closeContextDrawer() {
  const drawer = document.getElementById("context-drawer");
  const backdrop = document.getElementById("drawer-backdrop");
  if (!drawer || !backdrop) return;
  drawer.classList.remove("open");
  drawer.setAttribute("aria-hidden", "true");
  backdrop.classList.remove("open");
}

function copyMentorApprovalLink(appNumber, iin) {
  const url = `${window.location.origin}/tracker?iin=${encodeURIComponent(iin)}&ref=${encodeURIComponent(appNumber)}`;
  if (navigator.clipboard) {
    navigator.clipboard.writeText(url).then(() => {
      showToast(t("toast_mentor_copied", { app: appNumber }), "success");
    });
  } else {
    showToast(url, "success");
  }
}

// --- Command Palette (Ctrl+K / Cmd+K) ---
function openCommandPalette() {
  const el = document.getElementById("cmdkModal");
  if (!el) return;
  const modal = bootstrap.Modal.getOrCreateInstance(el);
  modal.toggle();
  setTimeout(() => document.getElementById("cmdk-input")?.focus(), 160);
}

function filterCmdk(val) {
  const q = val.trim().toLowerCase();
  const items = document.querySelectorAll("#cmdk-list .cmdk-item");
  items.forEach(item => {
    const hay = (item.textContent + " " + (item.dataset.search || "")).toLowerCase();
    item.style.display = (!q || hay.includes(q)) ? "flex" : "none";
  });
  if (/^\d{12}$/.test(q)) {
    window.location.href = `/tracker?iin=${q}`;
  }
}

document.addEventListener("keydown", (e) => {
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
    e.preventDefault();
    openCommandPalette();
  } else if (e.key === "Escape") {
    closeContextDrawer();
  }
});

// --- Full Reactive Language Switcher ---
function applyStaticTranslations(lang) {
  const dict = translations[lang] || translations.ru;
  document.documentElement.lang = lang === "kz" ? "kk" : "ru";

  document.querySelectorAll("[data-i18n]").forEach(el => {
    const key = el.getAttribute("data-i18n");
    if (dict[key] !== undefined) el.textContent = dict[key];
  });

  document.querySelectorAll("[data-i18n-placeholder]").forEach(el => {
    const key = el.getAttribute("data-i18n-placeholder");
    if (dict[key] !== undefined) el.placeholder = dict[key];
  });

  document.querySelectorAll("[data-i18n-title]").forEach(el => {
    const key = el.getAttribute("data-i18n-title");
    if (dict[key] !== undefined) el.title = dict[key];
  });

  // Update browser tab title dynamically from page H1
  const h1 = document.querySelector("main h1");
  if (h1 && h1.textContent.trim()) {
    const suffix = lang === "kz" ? "ПРАКТИКА-ТРЕКЕР · ЕҰУ АТФ" : "ПРАКТИКА-ТРЕКЕР · ФИТ ЕНУ";
    document.title = `${h1.textContent.trim()} | ${suffix}`;
  }
}

function setLanguage(lang) {
  const normalized = lang === "kz" ? "kz" : "ru";
  localStorage.setItem("praktika_lang", normalized);
  applyStaticTranslations(normalized);

  const btnKz = document.getElementById("lang-kz");
  const btnRu = document.getElementById("lang-ru");
  if (btnKz && btnRu) {
    btnKz.classList.toggle("active", normalized === "kz");
    btnRu.classList.toggle("active", normalized !== "kz");
  }

  window.dispatchEvent(new CustomEvent("languagechange", { detail: { lang: normalized } }));
}

async function loadShellBadges() {
  try {
    const res = await fetch("/api/v1/stats");
    if (!res.ok) return;
    const data = await res.json();
    const pending = data.under_review_count || 0;

    const sidePending = document.getElementById("sidebar-pending-count");
    const sideCompanies = document.getElementById("sidebar-companies-count");

    if (sidePending) {
      sidePending.textContent = pending;
      sidePending.classList.toggle("d-none", pending <= 0);
    }
    if (sideCompanies && typeof data.partner_companies === "number") {
      sideCompanies.textContent = data.partner_companies;
    }
  } catch (err) {
    // Non-blocking
  }
}

document.addEventListener("DOMContentLoaded", () => {
  const savedTheme = localStorage.getItem("praktika_theme") || "light";
  document.documentElement.setAttribute("data-theme", savedTheme);
  syncThemeIcon(savedTheme);

  if (localStorage.getItem("praktika_sidebar_collapsed") === "1") {
    document.body.classList.add("sidebar-collapsed");
    const expandBtn = document.getElementById("expand-sidebar-btn");
    if (expandBtn) expandBtn.classList.remove("d-none");
  }

  const savedLang = getLang();
  setLanguage(savedLang);
  refreshIcons();
  loadShellBadges();
});
