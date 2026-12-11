import { initDrawers } from "./modules/drawers.js";
import { initStage } from "./modules/stage.js";

initDrawers();
initStage();

const bookDialog = document.querySelector(".js-book-dialog");
const thanks = document.querySelector(".js-thanks");

document.querySelectorAll(".js-open-book").forEach((btn) => {
  btn.addEventListener("click", () => bookDialog?.showModal());
});

document.querySelectorAll("form.js-book").forEach((form) => {
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    if (bookDialog?.open) bookDialog.close();
    thanks?.showModal();
    form.reset();
  });
});

document.querySelectorAll(".c-dialog").forEach((dialog) => {
  dialog.querySelectorAll(".js-dialog-close").forEach((b) =>
    b.addEventListener("click", () => dialog.close())
  );
  dialog.addEventListener("click", (e) => { if (e.target === dialog) dialog.close(); });
});
