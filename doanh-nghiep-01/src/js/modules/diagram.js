export function initDiagram() {
  const root = document.querySelector(".js-diagram");
  if (!root) return;
  const steps = [...root.querySelectorAll(".p-diagram__step")];
  const counter = root.querySelector(".js-diagram-count");
  let i = 0;
  const pad = (n) => String(n).padStart(2, "0");
  const show = (n) => {
    i = (n + steps.length) % steps.length;
    steps.forEach((s, k) => { s.hidden = k !== i; });
    if (counter) counter.textContent = pad(i + 1) + " / " + pad(steps.length);
  };
  root.querySelector(".js-diagram-prev")?.addEventListener("click", () => show(i - 1));
  root.querySelector(".js-diagram-next")?.addEventListener("click", () => show(i + 1));
  show(0);
}
