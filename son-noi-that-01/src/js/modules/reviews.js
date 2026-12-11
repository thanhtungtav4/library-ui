export function initReviews() {
  const track = document.querySelector(".js-reviews-track");
  if (!track) return;
  const step = () => Math.min(track.clientWidth * 0.8, 760);
  document.querySelector(".js-reviews-prev")?.addEventListener("click", () =>
    track.scrollBy({ left: -step(), behavior: "smooth" }));
  document.querySelector(".js-reviews-next")?.addEventListener("click", () =>
    track.scrollBy({ left: step(), behavior: "smooth" }));
}
