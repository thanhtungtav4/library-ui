export function initDoctors() {
  const form = document.querySelector(".js-doc-filter");
  if (!form) return;
  const region = form.querySelector("[name=region]");
  const name = form.querySelector("[name=name]");
  const cards = [...document.querySelectorAll(".js-doc-card")];
  const empty = document.querySelector(".js-doc-empty");
  const norm = (s) => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/đ/g, "d");
  const apply = () => {
    const r = region.value;
    const q = norm(name.value.trim());
    let visible = 0;
    cards.forEach((card) => {
      const okR = !r || card.dataset.region === r;
      const okN = !q || norm(card.dataset.name).includes(q);
      card.hidden = !(okR && okN);
      if (!card.hidden) visible++;
    });
    if (empty) empty.hidden = visible !== 0;
  };
  form.addEventListener("submit", (e) => { e.preventDefault(); apply(); });
  region.addEventListener("change", apply);
  name.addEventListener("input", apply);
}
