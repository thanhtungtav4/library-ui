// Bootstrap: chỉ nạp module khi phần tử tương ứng có mặt trên trang.
import { initHeader } from "./modules/header.js";
import { initAnnounce } from "./modules/announce.js";
import { initShop } from "./modules/shop.js";
import { initProduct } from "./modules/product.js";
import { initCart } from "./modules/cart.js";

initAnnounce(document);
initHeader(document);
if (document.querySelector("[data-product]") || document.querySelector("[data-add-bag]")) initShop(document);
if (document.querySelector("[data-gallery-main]")) initProduct(document);
if (document.querySelector("[data-cart-item]") || document.querySelector("[data-cart-wrap]")) initCart(document);

// Dialog dùng chung (video editorial, thông báo): mọi nút [data-dialog-open] mở dialog theo id.
document.querySelectorAll("[data-dialog-open]").forEach((btn) => {
  const dlg = document.getElementById(btn.getAttribute("data-dialog-open"));
  btn.addEventListener("click", () => dlg?.showModal());
  dlg?.querySelector("[data-dialog-close]")?.addEventListener("click", () => dlg.close());
});
