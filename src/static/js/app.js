/**
 * Client utilities for Praktika-Tracker (DESIGN.md v4.0)
 * Author: Сәбитов Азамат (гр. АЖ-47)
 */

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
  setTimeout(() => {
    toastEl.remove();
  }, 3800);
}

// --- Client-side BIN Validation (KGD RK Algorithm) ---
function validateBinLocal(binStr) {
  if (!binStr || typeof binStr !== "string") return { valid: false, message: "БИН должен быть строкой" };
  const clean = binStr.trim();
  if (clean.length !== 12) return { valid: false, message: "Длина БИН должна быть ровно 12 цифр" };
  if (!/^\d{12}$/.test(clean)) return { valid: false, message: "БИН должен содержать только цифры" };

  const digits = clean.split("").map(Number);
  const w1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11];
  let s1 = digits.slice(0, 11).reduce((acc, d, i) => acc + d * w1[i], 0) % 11;
  let control = s1;

  if (s1 === 10) {
    const w2 = [3, 4, 5, 6, 7, 8, 9, 10, 11, 1, 2];
    let s2 = digits.slice(0, 11).reduce((acc, d, i) => acc + d * w2[i], 0) % 11;
    if (s2 < 10) {
      control = s2;
    } else {
      return { valid: false, message: "Контрольный разряд не формируется по правилам КГД РК" };
    }
  }

  if (control !== digits[11]) {
    return { valid: false, message: `Несовпадение контрольного разряда: ожидалось ${control}, указано ${digits[11]}` };
  }
  return { valid: true, message: "БИН подтвержден по алгоритму КГД МФ РК" };
}

// --- Client-side IIN Validation ---
function validateIinLocal(iinStr) {
  if (!iinStr || typeof iinStr !== "string") return { valid: false, message: "ИИН должен быть строкой" };
  const clean = iinStr.trim();
  if (clean.length !== 12) return { valid: false, message: "Длина ИИН должна быть ровно 12 цифр" };
  if (!/^\d{12}$/.test(clean)) return { valid: false, message: "ИИН должен содержать только цифры" };

  const digits = clean.split("").map(Number);
  const w1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11];
  let s1 = digits.slice(0, 11).reduce((acc, d, i) => acc + d * w1[i], 0) % 11;
  let control = s1;

  if (s1 === 10) {
    const w2 = [3, 4, 5, 6, 7, 8, 9, 10, 11, 1, 2];
    let s2 = digits.slice(0, 11).reduce((acc, d, i) => acc + d * w2[i], 0) % 11;
    if (s2 < 10) {
      control = s2;
    } else {
      return { valid: false, message: "Контрольный разряд не формируется по алгоритму" };
    }
  }

  if (control !== digits[11]) {
    return { valid: false, message: `Несовпадение контрольного разряда: ожидалось ${control}, указано ${digits[11]}` };
  }
  return { valid: true, message: "ИИН корректен" };
}

// --- Shared Status Label Helper ---
function getStatusLabelRu(status) {
  const map = {
    draft: "Черновик",
    under_review: "На проверке",
    approved: "Согласовано",
    in_order: "В приказе",
    rejected: "Отклонено",
    completed: "Завершено",
  };
  return map[status] || status;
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

  document.getElementById("drawer-eyebrow").textContent = eyebrow || "ContextView · Заявка";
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
      showToast(`Ссылка для ментора (${appNumber}) скопирована`, "success");
    });
  } else {
    showToast(`Ссылка: ${url}`, "success");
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

// --- Language Switcher (RU / KZ) ---
const translations = {
  ru: {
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
    page_overview_title: "Обзор практики",
    page_overview_sub: "Производственная практика · 10 недель · ФИТ ЕНУ им. Л.Н. Гумилева",
  },
  kz: {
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
    page_overview_title: "Практика шолуы",
    page_overview_sub: "Өндірістік практика · 10 апта · Л.Н. Гумилев атындағы ЕҰУ АТФ",
  }
};

function setLanguage(lang) {
  localStorage.setItem("praktika_lang", lang);
  document.querySelectorAll("[data-i18n]").forEach(el => {
    const key = el.getAttribute("data-i18n");
    if (translations[lang] && translations[lang][key]) {
      el.textContent = translations[lang][key];
    }
  });
  const btnKz = document.getElementById("lang-kz");
  const btnRu = document.getElementById("lang-ru");
  if (btnKz && btnRu) {
    btnKz.classList.toggle("active", lang === "kz");
    btnRu.classList.toggle("active", lang !== "kz");
  }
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

  const savedLang = localStorage.getItem("praktika_lang") || "ru";
  setLanguage(savedLang);
  refreshIcons();
  loadShellBadges();
});
