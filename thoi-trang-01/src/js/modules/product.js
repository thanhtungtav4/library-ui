// Trang chi tiết sản phẩm: đổi ảnh gallery, chọn màu/size, tăng giảm số lượng.
export function initProduct(root) {
  const mainImg = root.querySelector("[data-gallery-main]");
  root.querySelectorAll("[data-gallery-thumb]").forEach((btn) => {
    btn.addEventListener("click", () => {
      root.querySelectorAll("[data-gallery-thumb]").forEach((b) => b.classList.toggle("is-active", b === btn));
      if (mainImg) { mainImg.src = btn.getAttribute("data-gallery-thumb"); }
    });
  });
  root.querySelectorAll("[data-option-group]").forEach((group) => {
    group.querySelectorAll(".p-option").forEach((opt) => {
      opt.addEventListener("click", () => {
        group.querySelectorAll(".p-option").forEach((o) => o.classList.toggle("is-active", o === opt));
      });
    });
  });
  const qtyOut = root.querySelector("[data-qty-out]");
  let qty = 1;
  root.querySelector("[data-qty-plus]")?.addEventListener("click", () => { qty = Math.min(9, qty + 1); if (qtyOut) qtyOut.textContent = qty; });
  root.querySelector("[data-qty-minus]")?.addEventListener("click", () => { qty = Math.max(1, qty - 1); if (qtyOut) qtyOut.textContent = qty; });
}
