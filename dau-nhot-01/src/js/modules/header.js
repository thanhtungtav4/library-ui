export function initHeader() {
  const menu = document.querySelector(".js-mmenu");
  const open = document.querySelector(".js-mmenu-open");
  if (menu && open) {
    open.addEventListener("click", () => menu.showModal());
    menu.querySelector(".js-mmenu-close")?.addEventListener("click", () => menu.close());
    menu.addEventListener("click", (e) => { if (e.target === menu) menu.close(); });
  }
  const over = document.querySelector(".js-searchover");
  if (over) {
    document.querySelector(".js-search-open")?.addEventListener("click", () => {
      over.classList.add("is-open");
      over.querySelector("input")?.focus();
    });
    over.querySelector(".js-search-close")?.addEventListener("click", () => over.classList.remove("is-open"));
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") over.classList.remove("is-open"); });
    over.querySelector("form")?.addEventListener("submit", (e) => {
      e.preventDefault();
      const q = over.querySelector("input")?.value.trim();
      window.location.href = "danh-sach.html" + (q ? "#" + encodeURIComponent(q) : "");
    });
  }
  const top = document.querySelector(".js-top");
  top?.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));
}
