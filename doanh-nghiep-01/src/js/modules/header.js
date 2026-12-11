export function initHeader() {
  const burger = document.querySelector(".js-menu-open");
  const menuClose = document.querySelector(".js-menu-close");
  const filterBtn = document.querySelector(".js-filter-open");
  const filterClose = document.querySelector(".js-filter-close");

  burger?.addEventListener("click", () => {
    document.body.classList.remove("is-filter-open");
    document.body.classList.toggle("is-menu-open");
    burger.setAttribute("aria-expanded", document.body.classList.contains("is-menu-open"));
  });
  menuClose?.addEventListener("click", () => {
    document.body.classList.remove("is-menu-open");
    burger?.setAttribute("aria-expanded", "false");
  });
  filterBtn?.addEventListener("click", () => {
    document.body.classList.remove("is-menu-open");
    document.body.classList.toggle("is-filter-open");
    filterBtn.setAttribute("aria-expanded", document.body.classList.contains("is-filter-open"));
    if (document.body.classList.contains("is-filter-open")) {
      document.querySelector(".js-filter-search")?.focus();
    }
  });
  filterClose?.addEventListener("click", () => {
    document.body.classList.remove("is-filter-open");
    filterBtn?.setAttribute("aria-expanded", "false");
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") document.body.classList.remove("is-menu-open", "is-filter-open");
  });

  document.querySelectorAll(".l-footer__acc > button").forEach((btn) => {
    btn.addEventListener("click", () => {
      const panel = btn.parentElement.querySelector(".l-footer__panel");
      const open = btn.getAttribute("aria-expanded") === "true";
      btn.setAttribute("aria-expanded", String(!open));
      panel.hidden = open;
    });
  });
  document.querySelector(".js-top")?.addEventListener("click", () => {
    window.scrollTo({ top: 0, behavior: "smooth" });
  });
}
