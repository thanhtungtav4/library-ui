export function initDrawers() {
  document.querySelectorAll("[data-open-drawer]").forEach((btn) => {
    const drawer = document.querySelector(btn.dataset.openDrawer);
    if (!drawer) return;
    btn.addEventListener("click", () => drawer.showModal());
  });
  document.querySelectorAll(".l-drawer").forEach((drawer) => {
    drawer.querySelector(".js-drawer-close")?.addEventListener("click", () => drawer.close());
    drawer.addEventListener("click", (e) => { if (e.target === drawer) drawer.close(); });
    drawer.querySelectorAll("a[href^='#']").forEach((a) => {
      a.addEventListener("click", () => drawer.close());
    });
  });
}
