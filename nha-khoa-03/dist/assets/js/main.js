import { initHeader } from "./modules/header.js";
import { initManifesto } from "./modules/manifesto.js";
import { initCarousel } from "./modules/carousel.js";
import { initReasons } from "./modules/reasons.js";
import { initTabs } from "./modules/tabs.js";
import { initProfile } from "./modules/profile.js";
import { initReveal, initPortfolio, initVProgress } from "./modules/reveal.js";

initHeader();
initManifesto();
initCarousel();
initReasons();
initTabs();
initProfile();
initReveal();
initPortfolio();
initVProgress();

const demo = document.querySelector(".js-demo");
if (demo) {
  demo.querySelectorAll(".js-demo-close").forEach((b) => b.addEventListener("click", () => demo.close()));
  document.querySelectorAll(".js-demo-open").forEach((b) =>
    b.addEventListener("click", () => demo.showModal()));
}

const thanks = document.querySelector(".js-thanks");
if (thanks) {
  thanks.querySelectorAll(".js-thanks-close").forEach((b) => b.addEventListener("click", () => thanks.close()));
  document.querySelectorAll("form.js-booking-form").forEach((form) => {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const service = form.querySelector("input[name='service']:checked");
      const slot = thanks.querySelector(".js-thanks-service");
      if (service && slot) slot.textContent = service.value;
      thanks.showModal();
      form.reset();
    });
  });
}
