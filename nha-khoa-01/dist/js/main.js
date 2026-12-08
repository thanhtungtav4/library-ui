// Bootstrap: chỉ nạp module khi phần tử tương ứng có mặt trên trang.
import { initHeader } from "./modules/header.js";
import { initCase } from "./modules/case.js";

initHeader(document);
if (document.querySelector("[data-carousel]")) initCase(document);

// Dialog dùng chung (thông báo sau khi gửi form mẫu).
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
