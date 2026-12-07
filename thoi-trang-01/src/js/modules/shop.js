// Trang danh mục: lọc theo chip + thêm vào giỏ (đếm trên icon Bag, lưu trong phiên).
export function initShop(root) {
  const bagCount = root.querySelector("[data-bag-count]");
  const renderBag = () => {
    const n = Number(sessionStorage.getItem("bag-count") || 0);
    if (bagCount) bagCount.textContent = n > 0 ? ` (${n})` : "";
  };
  root.querySelectorAll("[data-add-bag]").forEach((btn) => {
    btn.addEventListener("click", () => {
      sessionStorage.setItem("bag-count", String(Number(sessionStorage.getItem("bag-count") || 0) + 1));
      renderBag();
      const original = btn.textContent;
      btn.textContent = "Đã thêm ✓";
      setTimeout(() => { btn.textContent = original; }, 1200);
    });
  });
  renderBag();

  const chips = root.querySelectorAll("[data-filter-chip]");
  const cards = root.querySelectorAll("[data-product]");
  chips.forEach((chip) => {
    chip.addEventListener("click", () => {
      chips.forEach((c) => c.classList.toggle("is-active", c === chip));
      const f = chip.getAttribute("data-filter-chip");
      cards.forEach((card) => {
        card.hidden = f !== "all" && card.getAttribute("data-product") !== f;
      });
    });
  });
}
