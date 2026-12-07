// Carousel trước/sau cho trang case nụ cười: nút ‹ › + bộ đếm "1 / 2".
export function initCase(doc) {
  doc.querySelectorAll("[data-carousel]").forEach((root) => {
    const track = root.querySelector("[data-track]");
    const count = root.querySelector("[data-count]");
    const total = track.children.length;
    let i = 0;
    const render = () => {
      track.style.transform = `translateX(-${i * 100}%)`;
      if (count) count.textContent = `${i + 1} / ${total}`;
    };
    root.querySelector("[data-prev]")?.addEventListener("click", () => {
      i = (i - 1 + total) % total; render();
    });
    root.querySelector("[data-next]")?.addEventListener("click", () => {
      i = (i + 1) % total; render();
    });
    render();
  });
}
