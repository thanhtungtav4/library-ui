export function initReasons() {
  const root = document.querySelector(".js-reasons");
  if (!root) return;
  const btns = [...root.querySelectorAll(".p-arc__btn")];
  const panels = [...root.querySelectorAll(".p-reason")];
  let current = 0, autoTimer = null, seen = false;

  function show(i) {
    current = i;
    btns.forEach((b, j) => {
      b.classList.toggle("is-active", j === i);
      b.setAttribute("aria-selected", j === i ? "true" : "false");
    });
    panels.forEach((p, j) => { p.hidden = j !== i; });
  }
  btns.forEach((b, i) => b.addEventListener("click", () => { stopAuto(); show(i); }));

  function stopAuto() { if (autoTimer) { clearInterval(autoTimer); autoTimer = null; } }
  const io = new IntersectionObserver((entries) => {
    for (const e of entries) {
      if (e.isIntersecting && !seen) {
        seen = true;
        if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
          let steps = 0;
          autoTimer = setInterval(() => {
            show((current + 1) % btns.length);
            if (++steps >= btns.length - 1) stopAuto();
          }, 2600);
        }
      }
    }
  }, { threshold: 0.35 });
  io.observe(root);
  show(0);
}
