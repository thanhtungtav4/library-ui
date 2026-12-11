export function initCarousel() {
  const root = document.querySelector(".js-carousel");
  if (!root) return;
  const track = root.querySelector(".p-carousel__track");
  const slides = [...root.querySelectorAll(".p-carousel__slide")];
  const ticks = [...root.querySelectorAll(".p-carousel__ticks i")];
  const toggle = root.querySelector(".js-carousel-toggle");
  const DURATION = 5200;
  let index = 0, playing = true, start = performance.now(), raf;

  function go(i) {
    index = (i + slides.length) % slides.length;
    const slideW = slides[0].getBoundingClientRect().width;
    const gap = track.getBoundingClientRect().width * 0.025;
    track.style.transform = `translateX(${-(slideW + gap) * index}px)`;
    ticks.forEach((t, j) => {
      t.classList.toggle("is-done", j < index);
      t.querySelector("b").style.transform = j === index ? "scaleX(0)" : "";
    });
    start = performance.now();
  }
  function frame(now) {
    if (playing) {
      const p = Math.min(1, (now - start) / DURATION);
      const fill = ticks[index] && ticks[index].querySelector("b");
      if (fill) fill.style.transform = `scaleX(${p})`;
      if (p >= 1) go(index + 1);
    }
    raf = requestAnimationFrame(frame);
  }
  if (toggle) {
    toggle.addEventListener("click", () => {
      playing = !playing;
      toggle.setAttribute("aria-label", playing ? "Tạm dừng trình chiếu" : "Tiếp tục trình chiếu");
      toggle.querySelector(".js-icon-pause").hidden = !playing;
      toggle.querySelector(".js-icon-play").hidden = playing;
      if (playing) start = performance.now();
    });
  }
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) playing = false;
  go(0);
  raf = requestAnimationFrame(frame);
  addEventListener("resize", () => go(index));
}
