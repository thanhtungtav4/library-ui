export function initReveal() {
  const items = document.querySelectorAll(".u-reveal");
  if (!items.length) return;
  const io = new IntersectionObserver((entries) => {
    for (const e of entries) {
      if (e.isIntersecting) {
        e.target.classList.add("is-in");
        io.unobserve(e.target);
      }
    }
  }, { threshold: 0.12 });
  items.forEach((el) => io.observe(el));
}

export function initPortfolio() {
  const grid = document.querySelector(".js-portfolio-grid");
  const btn = document.querySelector(".js-portfolio-more");
  if (!grid || !btn) return;
  btn.addEventListener("click", () => {
    const open = grid.classList.toggle("is-open");
    btn.textContent = open ? "Thu gọn" : "Xem thêm ca điều trị";
  });
}

export function initVProgress() {
  const wrap = document.querySelector(".js-vprogress-wrap");
  const fill = document.querySelector(".js-vprogress i");
  if (!wrap || !fill) return;
  function onScroll() {
    const r = wrap.getBoundingClientRect();
    const total = r.height - innerHeight * 0.6;
    const done = Math.min(1, Math.max(0, (innerHeight * 0.6 - r.top) / Math.max(total, 1)));
    fill.style.height = done * 100 + "%";
  }
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();
}
