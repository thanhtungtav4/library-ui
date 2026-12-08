export function initPrices() {
  const select = document.querySelector(".js-price-filter");
  if (!select) return;
  const tables = [...document.querySelectorAll(".js-ptable")];
  select.addEventListener("change", () => {
    const v = select.value;
    tables.forEach((t) => { t.hidden = !!v && t.dataset.cat !== v; });
  });
}
