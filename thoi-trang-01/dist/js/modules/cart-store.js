// Chỉ lưu sản phẩm demo trong phiên của tab; không lưu thông tin khách.
const key = "atelier-an-demo-cart-v1";
const identity = (item) => JSON.stringify([item.name, item.color, item.size]);

export const formatPrice = (value) => value.toLocaleString("vi-VN") + "₫";
export const itemId = identity;

export function readCart() {
  try {
    const parsed = JSON.parse(sessionStorage.getItem(key) || "[]");
    return Array.isArray(parsed) ? parsed.filter((item) => item &&
      typeof item.name === "string" && typeof item.color === "string" &&
      typeof item.size === "string" && /^assets\/images\/[\w.-]+$/.test(item.image) &&
      Number.isSafeInteger(item.price) && item.price > 0 &&
      Number.isInteger(item.qty) && item.qty >= 1 && item.qty <= 9) : [];
  } catch {
    return [];
  }
}

export function saveCart(items) {
  try {
    sessionStorage.setItem(key, JSON.stringify(items));
    return true;
  } catch {
    return false;
  }
}

export function addItem(item) {
  const items = readCart();
  const match = items.find((entry) => identity(entry) === identity(item));
  if (match && match.qty >= 9) return "Tối đa 9 sản phẩm";
  if (match) match.qty = Math.min(9, match.qty + item.qty);
  else items.push(item);
  return saveCart(items) ? "" : "Không lưu được giỏ";
}

export function renderBag(root, items = readCart()) {
  const qty = items.reduce((total, item) => total + item.qty, 0);
  root.querySelectorAll("[data-bag-count]").forEach((node) => {
    node.textContent = qty ? ` (${qty})` : "";
  });
}
