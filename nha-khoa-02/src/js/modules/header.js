export function initHeader() {
  const menu = document.querySelector(".js-mmenu");
  const open = document.querySelector(".js-mmenu-open");
  if (!menu || !open) return;
  open.addEventListener("click", () => menu.showModal());
  menu.querySelector(".js-mmenu-close")?.addEventListener("click", () => menu.close());
  menu.addEventListener("click", (e) => { if (e.target === menu) menu.close(); });
}
