export function initTabs() {
  document.querySelectorAll("[data-tabs]").forEach((root) => {
    const btns = [...root.querySelectorAll("[data-tab-btn]")];
    const panels = [...root.querySelectorAll("[data-tab-panel]")];
    btns.forEach((btn) => {
      btn.addEventListener("click", () => {
        btns.forEach((b) => b.setAttribute("aria-selected", b === btn ? "true" : "false"));
        panels.forEach((p) => { p.hidden = p.dataset.tabPanel !== btn.dataset.tabBtn; });
      });
    });
  });
}
