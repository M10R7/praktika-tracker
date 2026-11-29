/**
 * Client utilities for SMART.ENU Praktika-Tracker
 * Author: Сәбитов Азамат (гр. АЖ-47)
 */

// --- Notification Toast Helper ---
function showToast(message, type = "success") {
  const container = document.getElementById("toast-container");
  if (!container) return;

  const bgClass = type === "error" ? "danger" : (type === "warning" ? "warning text-dark" : "success");
  const iconClass = type === "error" ? "bi-exclamation-triangle-fill" : "bi-check-circle-fill";

  const toastEl = document.createElement("div");
  toastEl.className = `toast align-items-center text-white bg-${bgClass} border-0 show shadow-lg mb-2`;
  toastEl.setAttribute("role", "alert");
  toastEl.setAttribute("aria-live", "assertive");
  toastEl.setAttribute("aria-atomic", "true");

  toastEl.innerHTML = `
    <div class="d-flex">
      <div class="toast-body" style="font-size: 13.5px;">
        <i class="bi ${iconClass} me-2"></i>
        ${message}
      </div>
      <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast" aria-label="Close"></button>
    </div>
  `;

  container.appendChild(toastEl);
  setTimeout(() => {
    toastEl.classList.remove("show");
    setTimeout(() => toastEl.remove(), 350);
  }, 4000);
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
  return { valid: true, message: "БИН корректен и подтвержден (КГД МФ РК)" };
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

// --- Theme Switcher (Dark SMART.ENU <-> Light Academic) ---
function applyThemeIcon(theme) {
  const icon = document.getElementById("theme-toggle-icon");
  if (!icon) return;
  icon.className = theme === "dark" ? "bi bi-sun" : "bi bi-moon";
}

function toggleTheme() {
  const current = document.documentElement.getAttribute("data-theme") || "dark";
  const next = current === "dark" ? "light" : "dark";
  document.documentElement.setAttribute("data-theme", next);
  localStorage.setItem("praktika_theme", next);
  applyThemeIcon(next);
}

// --- Mobile Sidebar Toggle ---
function toggleSidebar(forceState) {
  const sidebar = document.getElementById("enu-sidebar");
  const backdrop = document.getElementById("sidebar-backdrop");
  if (!sidebar || !backdrop) return;
  const open = typeof forceState === "boolean" ? forceState : !sidebar.classList.contains("open");
  sidebar.classList.toggle("open", open);
  backdrop.classList.toggle("open", open);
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
  }
});

// --- Language Switcher (RU / KZ) ---
const translations = {
  ru: {
    search_placeholder: "Найти документ, ИИН или раздел...",
    nav_group_practice: "Производственная практика",
    nav_group_dean: "Деканат и кафедра",
    nav_group_services: "Сервисы",
    nav_home: "Главная",
    nav_apply: "Подать заявление",
    nav_tracker: "Статус и договоры",
    nav_companies: "Базы практики",
    nav_coordinator: "Очередь заявок",
    nav_orders: "Приказы деканата",
    nav_audit: "Журнал аудита",
    nav_assistant: "Помощник по практике",
    nav_api: "Swagger API",
    greeting_title: "Добрый день, Азамат",
    attention_title: "Требует вашего внимания",
    attention_sub: "Важные задачи и документы по производственной практике",
    feed_title: "Заявления и события потока",
    calendar_title: "График практики ФИТ",
  },
  kz: {
    search_placeholder: "Құжатты, ЖСН немесе бөлімді іздеу...",
    nav_group_practice: "Өндірістік практика",
    nav_group_dean: "Деканат және кафедра",
    nav_group_services: "Сервистер",
    nav_home: "Басты бет",
    nav_apply: "Өтініш беру",
    nav_tracker: "Мәртебе және шарттар",
    nav_companies: "Тәжірибе базалары",
    nav_coordinator: "Өтініштер кезегі",
    nav_orders: "Декан бұйрықтары",
    nav_audit: "Аудит журналы",
    nav_assistant: "Практика көмекшісі",
    nav_api: "Swagger API",
    greeting_title: "Қайырлы күн, Азамат",
    attention_title: "Назарыңызды талап етеді",
    attention_sub: "Өндірістік практика бойынша маңызды тапсырмалар мен құжаттар",
    feed_title: "Ағымдағы өтініштер мен оқиғалар",
    calendar_title: "АТФ практика кестесі",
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

// --- Load Shared Shell Counters (Pending Badge & Companies Count) ---
async function loadShellBadges() {
  try {
    const res = await fetch("/api/v1/stats");
    if (!res.ok) return;
    const data = await res.json();
    const pending = data.under_review_count || 0;

    const topBadge = document.getElementById("topbar-pending-badge");
    const sidePending = document.getElementById("sidebar-pending-count");
    const sideCompanies = document.getElementById("sidebar-companies-count");

    if (topBadge) {
      topBadge.textContent = pending;
      topBadge.classList.toggle("d-none", pending <= 0);
    }
    if (sidePending) {
      sidePending.textContent = pending;
      sidePending.classList.toggle("d-none", pending <= 0);
    }
    if (sideCompanies && typeof data.partner_companies === "number") {
      sideCompanies.textContent = data.partner_companies;
    }
  } catch (err) {
    // Non-blocking badge sync
  }
}

document.addEventListener("DOMContentLoaded", () => {
  const savedTheme = localStorage.getItem("praktika_theme") || "dark";
  document.documentElement.setAttribute("data-theme", savedTheme);
  applyThemeIcon(savedTheme);

  const savedLang = localStorage.getItem("praktika_lang") || "ru";
  setLanguage(savedLang);
  loadShellBadges();
});
