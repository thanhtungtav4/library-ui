export function initRooms() {
  const track = document.querySelector(".js-rooms-track");
  if (!track) return;
  const slides = [...track.children];
  const dots = [...document.querySelectorAll(".js-rooms-dots button")];
  const go = (i) => {
    const idx = Math.max(0, Math.min(i, slides.length - 1));
    slides[idx].scrollIntoView({ behavior: "smooth", inline: "center", block: "nearest" });
    dots.forEach((d, k) => d.setAttribute("aria-current", k === idx ? "true" : "false"));
    return idx;
  };
  let cur = 0;
  document.querySelector(".js-rooms-prev")?.addEventListener("click", () => { cur = go(cur - 1); });
  document.querySelector(".js-rooms-next")?.addEventListener("click", () => { cur = go(cur + 1); });
  dots.forEach((d, k) => d.addEventListener("click", () => { cur = go(k); }));
}
