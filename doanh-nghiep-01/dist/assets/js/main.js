import { initHeader } from "./modules/header.js";
import { initFilter } from "./modules/filter.js";
import { initDiagram } from "./modules/diagram.js";
import { initAccordions } from "./modules/accordion.js";

initHeader();
initFilter();
initDiagram();
initAccordions();

// Splash fades via CSS; remove it from the DOM afterwards.
const splash = document.querySelector(".l-splash");
if (splash) setTimeout(() => splash.remove(), 1900);

const thanks = document.querySelector(".js-thanks");
if (thanks) {
  thanks.querySelectorAll(".js-thanks-close").forEach((b) =>
    b.addEventListener("click", () => thanks.close())
  );
  document.querySelectorAll("form.js-lead").forEach((form) => {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      thanks.showModal();
      form.reset();
    });
  });
}
