export function initFilter() {
  const drawer = document.querySelector(".js-drawer");
  if (!drawer) return;
  const scrim = document.querySelector(".js-drawer-scrim");
  const grid = document.querySelector(".js-swatch-grid");
  const cards = [...grid.querySelectorAll(".c-swatch")];
  const count = document.querySelector(".js-count");
  const empty = document.querySelector(".js-empty");
  const chips = [...drawer.querySelectorAll(".c-chip")];
  const checks = [...drawer.querySelectorAll("input[name=collection]")];
  let group = "";

  const open = () => { drawer.classList.add("is-open"); scrim.classList.add("is-open"); };
  const close = () => { drawer.classList.remove("is-open"); scrim.classList.remove("is-open"); };
  document.querySelector(".js-filter-open")?.addEventListener("click", open);
  drawer.querySelector(".js-drawer-close")?.addEventListener("click", close);
  scrim.addEventListener("click", close);
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") close(); });

  const apply = () => {
    const collections = checks.filter((c) => c.checked).map((c) => c.value);
    let visible = 0;
    cards.forEach((card) => {
      const okGroup = !group || card.dataset.group === group;
      const okCol = !collections.length || collections.includes(card.dataset.collection);
      card.hidden = !(okGroup && okCol);
      if (!card.hidden) visible++;
    });
    if (count) count.textContent = `Hiển thị ${visible}/96 màu`;
    if (empty) empty.hidden = visible !== 0;
  };

  chips.forEach((chip) => {
    chip.addEventListener("click", () => {
      const was = chip.getAttribute("aria-pressed") === "true";
      chips.forEach((c) => c.setAttribute("aria-pressed", "false"));
      group = was ? "" : chip.dataset.group;
      if (!was) chip.setAttribute("aria-pressed", "true");
      apply();
    });
  });
  checks.forEach((c) => c.addEventListener("change", apply));
  drawer.querySelector(".js-filter-clear")?.addEventListener("click", () => {
    group = "";
    chips.forEach((c) => c.setAttribute("aria-pressed", "false"));
    checks.forEach((c) => { c.checked = false; });
    apply();
  });
  drawer.querySelector(".js-filter-apply")?.addEventListener("click", close);
  apply();
}
