const fmt = (n) => n.toLocaleString("vi-VN") + "₫";

export function initCart() {
  const list = document.querySelector(".js-cart-list");
  if (!list) return;
  const items = [...list.querySelectorAll(".p-cart__item")];
  const subEl = document.querySelector(".js-subtotal");
  const shipEl = document.querySelector(".js-shipping");
  const totalEl = document.querySelector(".js-total");
  const emptyEl = document.querySelector(".js-cart-empty");

  const render = () => {
    let subtotal = 0;
    let alive = 0;
    items.forEach((item) => {
      if (item.hidden) return;
      alive++;
      const qty = Number(item.querySelector("output").textContent);
      const line = qty * Number(item.dataset.price);
      item.querySelector(".p-cart__line").textContent = fmt(line);
      subtotal += line;
    });
    const shipping = subtotal === 0 ? 0 : subtotal >= 500000 ? 0 : 40000;
    subEl.textContent = fmt(subtotal);
    shipEl.textContent = shipping === 0 ? "Miễn phí" : fmt(shipping);
    totalEl.textContent = fmt(subtotal + shipping);
    if (emptyEl) emptyEl.hidden = alive !== 0;
  };

  items.forEach((item) => {
    const out = item.querySelector("output");
    item.querySelector(".js-qty-minus").addEventListener("click", () => {
      out.textContent = Math.max(1, Number(out.textContent) - 1);
      render();
    });
    item.querySelector(".js-qty-plus").addEventListener("click", () => {
      out.textContent = Number(out.textContent) + 1;
      render();
    });
    item.querySelector(".js-remove").addEventListener("click", () => {
      item.hidden = true;
      render();
    });
  });
  render();
}
