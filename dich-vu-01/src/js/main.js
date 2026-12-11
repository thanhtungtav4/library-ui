import { initLoader } from "./modules/loader.js";
import { initHeader } from "./modules/header.js";
import { initModes } from "./modules/modes.js";
import { initTeam } from "./modules/team.js";
import { initContact } from "./modules/contact.js";

initLoader();
initHeader();
initModes();
initTeam();
initContact();

document.querySelectorAll(".js-dialog-close").forEach((b) =>
  b.addEventListener("click", () => b.closest("dialog")?.close()));

const thanks = document.querySelector(".js-thanks");
if (thanks) {
  document.querySelectorAll(".js-lead-open").forEach((b) =>
    b.addEventListener("click", () => thanks.showModal()));
  thanks.querySelectorAll(".js-thanks-close").forEach((b) =>
    b.addEventListener("click", () => thanks.close()));
  document.querySelectorAll("form.js-lead").forEach((form) => {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      thanks.showModal();
      form.reset();
      form.dispatchEvent(new Event("input", { bubbles: true }));
    });
  });
}
