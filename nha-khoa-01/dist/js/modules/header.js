// Menu phủ toàn màn hình (dialog gốc). Dropdown trên desktop chạy bằng CSS hover/focus.
export function initHeader(doc) {
  const menu = doc.querySelector("[data-menu]");
  if (!menu) return;
  doc.querySelectorAll("[data-menu-open]").forEach((btn) =>
    btn.addEventListener("click", () => menu.showModal()));
  menu.querySelectorAll("[data-menu-close]").forEach((btn) =>
    btn.addEventListener("click", () => menu.close()));
  // Bấm 1 link trong menu thì đóng menu (điều hướng cùng trang/phân trang con xử lý tự nhiên)
  menu.querySelectorAll("a").forEach((a) => a.addEventListener("click", () => menu.close()));
}
