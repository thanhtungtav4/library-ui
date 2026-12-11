import { initHeader } from "./modules/header.js";
import { initReviews } from "./modules/reviews.js";
import { initFilter } from "./modules/filter.js";
import { initDetail } from "./modules/detail.js";
import { initRooms } from "./modules/rooms.js";
import { initCart } from "./modules/cart.js";

initHeader();
initReviews();
initFilter();
initDetail();
initRooms();
initCart();

const dialog = document.querySelector(".js-dialog");
if (dialog) {
  dialog.querySelectorAll(".js-dialog-close").forEach((b) =>
    b.addEventListener("click", () => dialog.close()));
  document.querySelectorAll(".js-dialog-open").forEach((b) =>
    b.addEventListener("click", () => dialog.showModal()));
}
