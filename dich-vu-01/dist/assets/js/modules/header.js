export function initHeader() {
  const menu = document.querySelector(".js-mmenu");
  const open = document.querySelector(".js-mmenu-open");
  const close = document.querySelector(".js-mmenu-close");
  if (!menu || !open || !close) return;
  const set = (isOpen) => {
    menu.classList.toggle("is-open", isOpen);
    menu.setAttribute("aria-hidden", String(!isOpen));
    document.body.style.overflow = isOpen ? "hidden" : "";
  };
  open.addEventListener("click", () => set(true));
  close.addEventListener("click", () => set(false));
  menu.querySelectorAll("a").forEach((a) => a.addEventListener("click", () => set(false)));
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") set(false);
  });
}
