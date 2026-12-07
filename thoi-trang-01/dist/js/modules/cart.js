// Trang giỏ hàng: tăng/giảm số lượng, xoá dòng, tính lại tổng (định dạng VND).
const fmt = (n) => n.toLocaleString("vi-VN") + "₫";
export function initCart(root) {
  const FREE_SHIP = 2000000, SHIP = 30000;
  const recalc = () => {
    let subtotal = 0;
    root.querySelectorAll("[data-cart-item]").forEach((item) => {
      const price = Number(item.getAttribute("data-price"));
      const qty = Number(item.querySelector("[data-cart-qty]").textContent);
      const line = price * qty;
      item.querySelector("[data-line-total]").textContent = fmt(line);
      subtotal += line;
    });
    const ship = subtotal === 0 || subtotal >= FREE_SHIP ? 0 : SHIP;
    const set = (sel, v) => { const el = root.querySelector(sel); if (el) el.textContent = v; };
    set("[data-subtotal]", fmt(subtotal));
    set("[data-ship]", ship === 0 ? "Miễn phí" : fmt(ship));
    set("[data-grand-total]", fmt(subtotal + ship));
    const note = root.querySelector("[data-ship-note]");
    if (note) note.textContent = subtotal >= FREE_SHIP
      ? "Đơn của bạn được miễn phí giao hàng."
      : `Mua thêm ${fmt(FREE_SHIP - subtotal)} để được miễn phí giao hàng.`;
    const empty = root.querySelector("[data-cart-empty]");
    const wrap = root.querySelector("[data-cart-wrap]");
    if (empty && wrap) { const has = root.querySelectorAll("[data-cart-item]").length > 0; empty.hidden = has; wrap.hidden = !has; }
  };
  root.querySelectorAll("[data-cart-item]").forEach((item) => {
    const out = item.querySelector("[data-cart-qty]");
    item.querySelector("[data-cart-plus]")?.addEventListener("click", () => { out.textContent = Math.min(9, Number(out.textContent) + 1); recalc(); });
    item.querySelector("[data-cart-minus]")?.addEventListener("click", () => { out.textContent = Math.max(1, Number(out.textContent) - 1); recalc(); });
    item.querySelector("[data-cart-remove]")?.addEventListener("click", () => { item.remove(); recalc(); });
  });
  recalc();
}
