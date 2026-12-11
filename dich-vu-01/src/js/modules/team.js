export function initTeam() {
  const rail = document.querySelector(".js-rail");
  if (!rail) return;
  const people = [...document.querySelectorAll(".p-person")];
  rail.querySelectorAll("button").forEach((btn) => {
    btn.addEventListener("click", () => {
      rail.querySelectorAll("button").forEach((b) =>
        b.setAttribute("aria-pressed", String(b === btn)));
      const group = btn.dataset.group;
      people.forEach((p) => {
        p.classList.toggle("u-hide", !(group === "all" || p.dataset.group === group));
      });
    });
  });
}
