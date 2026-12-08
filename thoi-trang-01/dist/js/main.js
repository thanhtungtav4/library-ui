// Bootstrap: chỉ nạp module khi phần tử tương ứng có mặt trên trang.
import { initHeader } from "./modules/header.js";
import { initAnnounce } from "./modules/announce.js";
import { initShop } from "./modules/shop.js";
import { initProduct } from "./modules/product.js";
import { initCart } from "./modules/cart.js";

initAnnounce(document);
initHeader(document);
initShop(document);
if (document.querySelector("[data-gallery-main]")) initProduct(document);
if (document.querySelector("[data-cart-item]") || document.querySelector("[data-cart-wrap]")) initCart(document);

// Dialog dùng chung (video editorial, thông báo): mọi nút [data-dialog-open] mở dialog theo id.
document.querySelectorAll("[data-dialog-open]").forEach((btn) => {
  const dlg = document.getElementById(btn.getAttribute("data-dialog-open"));
  btn.addEventListener("click", () => dlg?.showModal());
  dlg?.querySelector("[data-dialog-close]")?.addEventListener("click", () => dlg.close());
});

// Native submit validation runs first. Demo inputs never leave this page.
document.querySelectorAll("[data-demo-form]").forEach((form) => {
  const dialog = document.getElementById(form.dataset.demoForm);
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    form.reset();
    dialog?.showModal();
  });
  dialog?.querySelector("[data-dialog-close]")?.addEventListener("click", () => dialog.close());
});
