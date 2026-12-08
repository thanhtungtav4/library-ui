export function initSlider() {
  const hero = document.querySelector(".js-hero");
  if (!hero) return;
  const track = hero.querySelector(".p-hero__track");
  const slides = track.children.length;
  const dots = [...hero.querySelectorAll(".p-hero__dots button")];
  let i = 0;
  let timer;
  const go = (n) => {
    i = (n + slides) % slides;
    track.style.transform = `translateX(-${i * 100}%)`;
    dots.forEach((d, k) => d.setAttribute("aria-current", k === i ? "true" : "false"));
  };
  const auto = () => { timer = setInterval(() => go(i + 1), 6000); };
  hero.querySelector(".js-hero-prev")?.addEventListener("click", () => { go(i - 1); clearInterval(timer); auto(); });
  hero.querySelector(".js-hero-next")?.addEventListener("click", () => { go(i + 1); clearInterval(timer); auto(); });
  dots.forEach((d, k) => d.addEventListener("click", () => { go(k); clearInterval(timer); auto(); }));
  auto();
}
