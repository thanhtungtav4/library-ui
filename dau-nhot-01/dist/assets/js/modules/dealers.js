export function initDealers() {
  const form = document.querySelector(".js-dealer-filter");
  if (!form) return;
  const province = form.querySelector("[name=province]");
  const q = form.querySelector("[name=q]");
  const cards = [...document.querySelectorAll(".js-dealer")];
  const count = document.querySelector(".js-dealer-count");
  const norm = (s) => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/đ/g, "d");
  const apply = () => {
    const p = province.value;
    const query = norm(q.value.trim());
    let visible = 0;
    cards.forEach((card) => {
      const okP = !p || card.dataset.province === p;
      const okQ = !query || norm(card.textContent).includes(query);
      card.hidden = !(okP && okQ);
      if (!card.hidden) visible++;
    });
    if (count) count.textContent = visible;
  };
  form.addEventListener("submit", (e) => { e.preventDefault(); apply(); });
  province.addEventListener("change", apply);
  q.addEventListener("input", apply);
}
