export function initCarousels() {
  document.querySelectorAll(".js-car-prev, .js-car-next").forEach((btn) => {
    const scope = btn.closest("section") || document;
    const track = scope.querySelector(".c-carousel__track");
    if (!track) return;
    const dir = btn.classList.contains("js-car-prev") ? -1 : 1;
    btn.addEventListener("click", () => {
      const step = Math.min(track.clientWidth * 0.8, 640);
      track.scrollBy({ left: dir * step, behavior: "smooth" });
    });
  });
}
