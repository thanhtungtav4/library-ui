import { initHeader } from "./modules/header.js";
import { initSlider } from "./modules/slider.js";
import { initCarousels } from "./modules/carousel.js";
import { initTabs } from "./modules/tabs.js";
import { initProduct } from "./modules/product.js";
import { initDealers } from "./modules/dealers.js";
import { initFinder } from "./modules/finder.js";

initHeader();
initSlider();
initCarousels();
initTabs();
initProduct();
initDealers();
initFinder();

const thanks = document.querySelector(".js-thanks");
if (thanks) {
  thanks.querySelectorAll(".js-thanks-close").forEach((b) => b.addEventListener("click", () => thanks.close()));
  document.querySelectorAll("form.js-lead").forEach((form) => {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      thanks.showModal();
      form.reset();
    });
  });
}
