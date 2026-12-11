export function initHeader() {
  // Mega menu: click to open, one panel at a time
  const btns = [...document.querySelectorAll(".js-mega-btn")];
  const panels = [...document.querySelectorAll(".l-mega")];
  const closeAll = () => {
    panels.forEach((p) => p.classList.remove("is-open"));
    btns.forEach((b) => b.setAttribute("aria-expanded", "false"));
  };
  btns.forEach((btn) => {
    btn.addEventListener("click", (e) => {
      e.stopPropagation();
      const panel = document.getElementById(btn.dataset.mega);
      const wasOpen = panel?.classList.contains("is-open");
      closeAll();
      if (panel && !wasOpen) {
        panel.classList.add("is-open");
        btn.setAttribute("aria-expanded", "true");
      }
    });
  });
  document.addEventListener("click", (e) => {
    if (!e.target.closest(".l-mega")) closeAll();
  });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeAll(); });

  // Mobile menu
  const menu = document.querySelector(".js-mmenu");
  const open = document.querySelector(".js-mmenu-open");
  if (menu && open) {
    open.addEventListener("click", () => menu.showModal());
    menu.querySelector(".js-mmenu-close")?.addEventListener("click", () => menu.close());
    menu.addEventListener("click", (e) => { if (e.target === menu) menu.close(); });
  }

  // Search overlay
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
      window.location.href = "mau-son.html";
    });
  }
}
