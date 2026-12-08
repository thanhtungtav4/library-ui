import { addItem, renderBag } from "./cart-store.js";

const priceOf = (node) => Number(node?.textContent.replace(/\D/g, "") || 0);

function selectedItem(button) {
  const detail = button.closest("[data-cart-detail]");
  if (detail) {
    return {
      name: detail.querySelector("h1").textContent.trim(),
      price: Number(detail.dataset.price),
      image: detail.dataset.image,
      color: detail.querySelector('[data-option-group="color"] .is-active')?.ariaLabel || "",
      size: detail.querySelector('[data-option-group="size"] .is-active')?.textContent.trim() || "",
      qty: Number(detail.querySelector("[data-qty-out]").textContent),
    };
  }
  const card = button.closest(".c-product");
  if (!card) return null;
  return {
    name: card.querySelector(".c-product__name").textContent.trim(),
    price: priceOf(card.querySelector(".c-product__price")),
    image: card.querySelector("img").getAttribute("src"),
    color: "", size: "", qty: 1,
  };
}

export function initShop(root) {
  root.querySelectorAll("[data-add-bag], [data-buy-now]").forEach((button) => {
    const label = button.textContent;
    let timer;
    button.addEventListener("click", (event) => {
      const item = selectedItem(button);
      if (!item || !item.price) return;
      if (button.matches("[data-buy-now]")) event.preventDefault();
      const error = addItem(item);
      renderBag(root);
      if (!error && button.matches("[data-buy-now]")) {
        location.assign(button.href);
        return;
      }
      button.textContent = error || "Đã thêm ✓";
      clearTimeout(timer);
      timer = setTimeout(() => { button.textContent = label; }, 1200);
    });
  });
  renderBag(root);
  const chips = root.querySelectorAll("[data-filter-chip]");
  const cards = root.querySelectorAll("[data-product]");
  chips.forEach((chip) => {
    chip.addEventListener("click", () => {
      chips.forEach((node) => node.classList.toggle("is-active", node === chip));
      const filter = chip.dataset.filterChip;
      cards.forEach((card) => { card.hidden = filter !== "all" && card.dataset.product !== filter; });
    });
  });
}
