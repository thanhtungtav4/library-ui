// Gallery kho giao diện — vanilla JS, không framework.
// Dữ liệu từ templates.js (window.TEMPLATES / window.TEMPLATE_CATEGORIES).

const templates = Array.isArray(window.TEMPLATES) ? window.TEMPLATES : [];
const categories = Array.isArray(window.TEMPLATE_CATEGORIES) ? window.TEMPLATE_CATEGORIES : [];

const state = { filter: "all", query: "" };

const cardGrid = document.querySelector("[data-card-grid]");
const catGrid = document.querySelector("[data-cat-grid]");
const emptyMsg = document.querySelector("[data-empty]");
const dialog = document.querySelector("[data-dialog]");

const categoryName = (id) => (categories.find((c) => c.id === id) || {}).name || id;
const countByCategory = (id) => templates.filter((t) => t.category === id && t.status === "ready").length;

function renderCategories() {
  if (!catGrid) return;
  catGrid.innerHTML = categories.map((c) => {
    const n = countByCategory(c.id);
    return `<li class="c-cat-card">
      <h3>${c.name}</h3>
      <p>${c.desc}</p>
      <p class="c-cat-card__count">${n > 0 ? n + " mẫu sẵn sàng" : "Đang dựng mẫu đầu tiên"}</p>
      <button type="button" class="c-button" data-cat-jump="${c.id}">Xem mẫu ngành này</button>
    </li>`;
  }).join("");
  catGrid.querySelectorAll("[data-cat-jump]").forEach((btn) => {
    btn.addEventListener("click", () => {
      setFilter(btn.getAttribute("data-cat-jump"));
      document.querySelector("#mau")?.scrollIntoView({ behavior: "smooth" });
    });
  });
}

function matches(t) {
  if (state.filter !== "all" && t.category !== state.filter) return false;
  if (!state.query) return true;
  const hay = [t.name, t.tone, categoryName(t.category), ...(t.pages || []), ...(t.sections || [])]
    .join(" ").toLocaleLowerCase("vi");
  return hay.includes(state.query.toLocaleLowerCase("vi"));
}

const chooseUrl = (t) => {
  const subject = encodeURIComponent(`Tư vấn website: ${t.slug}`);
  const body = encodeURIComponent(`Chào Tùng, mình quan tâm mẫu ${t.name} (${t.slug}).\r\n\r\nNhu cầu của mình: `);
  return `mailto:contact@nttung.dev?subject=${subject}&body=${body}`;
};

function cardImage(t) {
  const small = t.cardSmall;
  const large = t.cardLarge;
  if (small && large) {
    return `<img src="${large}" srcset="${small} 384w, ${large} 768w"
      sizes="(max-width: 600px) calc(100vw - 32px), 380px"
      alt="" width="768" height="480" loading="lazy" decoding="async">`;
  }
  return t.previewPc
    ? `<img src="${t.previewPc}" alt="" width="1440" height="900" loading="lazy" decoding="async">`
    : '<span class="c-card__thumb-empty">Chưa có ảnh preview</span>';
}

function renderCards() {
  if (!cardGrid) return;
  const list = templates.filter((t) => t.status === "ready" && matches(t));
  cardGrid.innerHTML = list.map((t) => `<li class="c-card">
    <a class="c-card__thumb" href="${t.previewUrl}" aria-label="Xem preview ${t.name}">
      ${cardImage(t)}
    </a>
    <div class="c-card__body">
      <h3>${t.name}</h3>
      <p class="c-card__meta">${categoryName(t.category)} · ${t.tone}${t.hasShop ? " · Có shop" : ""}</p>
      <p class="c-card__perf">${t.perf || ""}</p>
      <p class="c-card__actions">
        <a class="c-button c-button--primary" href="${t.previewUrl}">Xem preview</a>
        <button type="button" class="c-button" data-detail="${t.slug}">Chi tiết</button>
        <a class="c-button" href="${chooseUrl(t)}">Chọn mẫu này</a>
      </p>
    </div>
  </li>`).join("");
  if (emptyMsg) emptyMsg.hidden = list.length > 0;
  cardGrid.querySelectorAll("[data-detail]").forEach((btn) => {
    btn.addEventListener("click", () => openDetail(btn.getAttribute("data-detail")));
  });
}

function openDetail(slug) {
  const t = templates.find((x) => x.slug === slug);
  if (!t || !dialog) return;
  dialog.querySelector("[data-dialog-title]").textContent = t.name;
  dialog.querySelector("[data-dialog-meta]").textContent =
    `${categoryName(t.category)} · ${t.tone}${t.hasShop ? " · Có shop / WooCommerce" : ""}`;
  dialog.querySelector("[data-dialog-pages]").textContent = (t.pages || []).join(", ") || "—";
  dialog.querySelector("[data-dialog-sections]").textContent = (t.sections || []).join(", ") || "—";
  dialog.querySelector("[data-dialog-perf]").textContent = t.perf || "—";
  dialog.querySelector("[data-dialog-preview]").setAttribute("href", t.previewUrl);
  dialog.querySelector("[data-dialog-choose]").setAttribute("href", chooseUrl(t));
  if (typeof dialog.showModal === "function") dialog.showModal();
}

function setFilter(id) {
  state.filter = id;
  document.querySelectorAll("[data-filter-btn]").forEach((b) => {
    b.classList.toggle("is-active", b.getAttribute("data-filter-btn") === id);
  });
  renderCards();
}

document.querySelectorAll("[data-filter-btn]").forEach((btn) => {
  btn.addEventListener("click", () => setFilter(btn.getAttribute("data-filter-btn")));
});

document.querySelector("[data-search]")?.addEventListener("input", (e) => {
  state.query = e.target.value.trim();
  renderCards();
});

const statTotal = document.querySelector('[data-stat="total"]');
if (statTotal) statTotal.textContent = String(templates.filter((t) => t.status === "ready").length);
const statCats = document.querySelector('[data-stat="categories"]');
if (statCats) statCats.textContent = String(categories.length);

renderCategories();
renderCards();
