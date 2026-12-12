// Progressive enhancement: all projects remain visible before JS runs.
const filters = document.querySelector("[data-filters]");
if (filters) {
  const cards = [...document.querySelectorAll("[data-project]")];
  const count = document.querySelector("[data-count]");
  filters.hidden = false;
  filters.addEventListener("click", (event) => {
    const selected = event.target.closest("[data-filter]");
    if (!selected) return;
    const key = selected.dataset.filter;
    if (location.hash) history.replaceState(null, "", location.pathname + location.search);
    for (const button of filters.querySelectorAll("button")) button.setAttribute("aria-pressed", String(button === selected));
    for (const card of cards) card.hidden = key !== "all" && !card.dataset.project.split(" ").includes(key);
    count.textContent = `${cards.filter((card) => !card.hidden).length} công trình`;
  });
}

// Attach the handler before enabling this form. There is no endpoint and no names to submit.
const form = document.querySelector("[data-demo-form]");
if (form) {
  const result = document.querySelector("[data-demo-result]");
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    form.reset();
    result.hidden = false;
  });
  form.addEventListener("input", () => { result.hidden = true; });
  form.hidden = false;
}
