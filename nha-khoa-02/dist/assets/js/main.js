import { initHeader } from "./modules/header.js";
import { initSlider } from "./modules/slider.js";
import { initCarousels } from "./modules/carousel.js";
import { initDoctors } from "./modules/doctors.js";
import { initPromo } from "./modules/promo.js";
import { initPrices } from "./modules/prices.js";
import { initGallery } from "./modules/gallery.js";

initHeader();
initSlider();
initCarousels();
initDoctors();
initPromo();
initPrices();
initGallery();

const thanks = document.querySelector(".js-thanks");
if (thanks) {
  thanks.querySelector(".js-thanks-close")?.addEventListener("click", () => thanks.close());
  document.querySelectorAll("form.js-lead").forEach((form) => {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      document.querySelector(".js-promo")?.close();
      thanks.showModal();
      form.reset();
    });
  });
}
document.querySelectorAll(".js-search").forEach((form) => {
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const q = form.querySelector("input")?.value.trim();
    window.location.href = "bang-gia.html" + (q ? "#" + encodeURIComponent(q) : "");
  });
});
