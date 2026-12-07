// Header: ẩn khi cuộn xuống / hiện khi cuộn lên, mega menu, menu mobile (dialog), back-to-top.
export function initHeader(root) {
  const header = root.querySelector(".l-header");
  if (!header) return;

  let lastY = window.scrollY;
  const toTop = root.querySelector("[data-to-top]");
  window.addEventListener("scroll", () => {
    const y = window.scrollY;
    if (y > 140 && y > lastY + 4) header.classList.add("is-hidden");
    else if (y < lastY - 4 || y <= 140) header.classList.remove("is-hidden");
    lastY = y;
    if (toTop) toTop.classList.toggle("is-visible", y > 700);
  }, { passive: true });
  toTop?.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));

  // Mega menu: mở khi hover/focus vào mục có data-mega, đóng khi rời header
  const megaTrigger = header.querySelector("[data-mega-trigger]");
  if (megaTrigger) {
    const open = () => header.classList.add("has-mega");
    const close = () => header.classList.remove("has-mega");
    megaTrigger.addEventListener("mouseenter", open);
    megaTrigger.addEventListener("focus", open);
    megaTrigger.addEventListener("click", (e) => {
      if (window.matchMedia("(hover: none)").matches) { e.preventDefault(); header.classList.toggle("has-mega"); }
    });
    header.addEventListener("mouseleave", close);
    header.querySelector(".p-mega")?.addEventListener("mouseenter", open);
  }

  // Menu mobile bằng <dialog>
  const menuDialog = root.querySelector("[data-menu-dialog]");
  root.querySelector("[data-menu-open]")?.addEventListener("click", () => menuDialog?.showModal());
  menuDialog?.querySelector("[data-dialog-close]")?.addEventListener("click", () => menuDialog.close());
}
