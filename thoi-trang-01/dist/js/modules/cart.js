import { formatPrice, itemId, readCart, renderBag, saveCart } from "./cart-store.js";

export function initCart(root) {
  const FREE_SHIP = 2_000_000;
  const list = root.querySelector("[data-cart-list]");
  const template = root.querySelector("[data-cart-template]");
  const wrap = root.querySelector("[data-cart-wrap]");
  const empty = root.querySelector("[data-cart-empty]");
  if (!list || !template || !wrap || !empty) return;
  let items = readCart();

  const tally = () => {
    const subtotal = items.reduce((total, item) => total + item.price * item.qty, 0);
    const shipping = subtotal && subtotal < FREE_SHIP ? 30_000 : 0;
    root.querySelector("[data-subtotal]").textContent = formatPrice(subtotal);
    root.querySelector("[data-ship]").textContent = shipping ? formatPrice(shipping) : "Miễn phí";
    root.querySelector("[data-grand-total]").textContent = formatPrice(subtotal + shipping);
    root.querySelector("[data-ship-note]").textContent = shipping
      ? `Mua thêm ${formatPrice(FREE_SHIP - subtotal)} để được miễn phí giao hàng.`
      : "Đơn của bạn được miễn phí giao hàng.";
    wrap.hidden = items.length === 0;
    empty.hidden = items.length > 0;
    renderBag(root, items);
  };

  items.forEach((item) => {
    const row = template.content.firstElementChild.cloneNode(true);
    const image = row.querySelector("img");
    image.src = item.image;
    image.alt = item.name;
    row.querySelector("[data-cart-name]").textContent = item.name;
    row.querySelector("[data-cart-meta]").textContent = [
      item.color, item.size && `Size: ${item.size}`, formatPrice(item.price),
    ].filter(Boolean).join(" · ");
    const output = row.querySelector("[data-cart-qty]");
    const total = row.querySelector("[data-line-total]");
    const updateRow = () => {
      output.textContent = item.qty;
      total.textContent = formatPrice(item.price * item.qty);
    };
    const change = (delta) => {
      item.qty = Math.max(1, Math.min(9, item.qty + delta));
      saveCart(items);
      updateRow();
      tally();
    };
    row.querySelector("[data-cart-plus]").addEventListener("click", () => change(1));
    row.querySelector("[data-cart-minus]").addEventListener("click", () => change(-1));
    row.querySelector("[data-cart-remove]").addEventListener("click", () => {
      items = items.filter((entry) => itemId(entry) !== itemId(item));
      saveCart(items);
      row.remove();
      tally();
      (list.querySelector("[data-cart-remove]") || empty.querySelector("a"))?.focus();
    });
    updateRow();
    list.append(row);
  });
  tally();
}
