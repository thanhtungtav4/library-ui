export function initFilter() {
  const feed = document.querySelector(".js-feed");
  if (!feed) return;
  const cards = [...feed.querySelectorAll(".c-project")];
  const empty = document.querySelector(".js-feed-empty");
  const count = document.querySelector(".js-filter-count");
  const search = document.querySelector(".js-filter-search");
  const sectorBtns = [...document.querySelectorAll(".l-filter__sector")];
  const subBtns = [...document.querySelectorAll(".l-filter__sub")];
  const subsWrap = document.querySelector(".l-filter__subs");

  let sector = "tat-ca";
  let type = "tat-ca";

  const norm = (s) =>
    s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/đ/g, "d");

  const apply = () => {
    const q = norm((search?.value || "").trim());
    let visible = 0;
    cards.forEach((card) => {
      const okSector = sector === "tat-ca" || card.dataset.sector === sector;
      const okType = type === "tat-ca" || card.dataset.type === type;
      const okSearch = !q || norm(card.dataset.search || "").includes(q);
      card.hidden = !(okSector && okType && okSearch);
      if (!card.hidden) visible++;
    });
    if (empty) empty.hidden = visible !== 0;
    if (count) count.textContent = visible + " dự án";
  };

  sectorBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      sector = btn.dataset.sector;
      if (sector !== "kien-truc") type = "tat-ca";
      sectorBtns.forEach((b) => {
        const active = b === btn;
        b.classList.toggle("is-active", active);
        if (b.dataset.sector === "kien-truc") b.setAttribute("aria-expanded", String(active));
      });
      subBtns.forEach((b) => b.classList.toggle("is-active", b.dataset.type === type));
      if (subsWrap) subsWrap.hidden = sector !== "kien-truc";
      apply();
    });
  });

  subBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      type = btn.dataset.type;
      subBtns.forEach((b) => b.classList.toggle("is-active", b === btn));
      apply();
    });
  });

  search?.addEventListener("input", apply);
  apply();
}
