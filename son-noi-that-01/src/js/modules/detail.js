const fmt = (n) => n.toLocaleString("vi-VN") + "₫";

export function initDetail() {
  const priceEl = document.querySelector(".js-price");
  if (priceEl) {
    const sizes = [...document.querySelectorAll(".js-sizes button")];
    sizes.forEach((btn) => {
      btn.addEventListener("click", () => {
        sizes.forEach((b) => b.setAttribute("aria-pressed", b === btn ? "true" : "false"));
        priceEl.textContent = fmt(Number(btn.dataset.price));
      });
    });
  }
  const main = document.querySelector(".js-gallery-main");
  if (main) {
    const thumbs = [...document.querySelectorAll(".p-gallery__thumbs button")];
    thumbs.forEach((btn) => {
      btn.addEventListener("click", () => {
        main.src = btn.dataset.src;
        thumbs.forEach((b) => b.setAttribute("aria-current", b === btn ? "true" : "false"));
      });
    });
  }
}
