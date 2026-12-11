export function initAccordions() {
  document.querySelectorAll(".p-partner > button").forEach((btn) => {
    btn.addEventListener("click", () => {
      const panel = btn.parentElement.querySelector(".p-partner__panel");
      const open = btn.getAttribute("aria-expanded") === "true";
      btn.setAttribute("aria-expanded", String(!open));
      panel.hidden = open;
    });
  });

  document.querySelectorAll(".js-readmore").forEach((btn) => {
    btn.addEventListener("click", () => {
      const more = document.getElementById(btn.getAttribute("aria-controls"));
      if (!more) return;
      const open = btn.getAttribute("aria-expanded") === "true";
      btn.setAttribute("aria-expanded", String(!open));
      more.hidden = open;
      btn.textContent = open ? "+ Đọc thêm" : "− Thu gọn";
    });
  });
}
