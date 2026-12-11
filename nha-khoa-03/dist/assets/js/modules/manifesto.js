export function initManifesto() {
  const text = document.querySelector(".js-manifesto");
  if (!text) return;
  const words = [...text.querySelectorAll(".w")];
  const imgs = [...document.querySelectorAll(".js-parallax")];
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduced) {
    words.forEach((w) => w.classList.add("is-lit"));
    return;
  }
  function onScroll() {
    const r = text.getBoundingClientRect();
    const progress = Math.min(1, Math.max(0, (innerHeight * 0.92 - r.top) / (innerHeight * 0.75)));
    const lit = Math.round(progress * words.length);
    words.forEach((w, i) => w.classList.toggle("is-lit", i < lit));
    imgs.forEach((img) => {
      const speed = parseFloat(img.dataset.parallax || "0.06");
      const offset = (r.top - innerHeight / 2) * speed;
      img.style.transform = `translateY(${offset.toFixed(1)}px)`;
    });
  }
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();
}
