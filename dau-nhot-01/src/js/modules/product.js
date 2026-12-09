export function initProduct() {
  const main = document.querySelector(".js-detail-main");
  if (main) {
    const thumbs = [...document.querySelectorAll(".p-detail__thumbs button")];
    thumbs.forEach((btn) => {
      btn.addEventListener("click", () => {
        main.src = btn.dataset.src;
        thumbs.forEach((b) => b.setAttribute("aria-current", b === btn ? "true" : "false"));
      });
    });
  }
  const pills = [...document.querySelectorAll(".js-pills button")];
  pills.forEach((btn) => {
    btn.addEventListener("click", () => {
      pills.forEach((b) => b.setAttribute("aria-pressed", b === btn ? "true" : "false"));
      const price = document.querySelector(".js-price");
      if (price && btn.dataset.price) price.textContent = btn.dataset.price;
    });
  });
}
