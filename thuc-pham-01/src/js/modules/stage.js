export function initStage() {
  const stage = document.querySelector(".js-stage");
  const blocks = document.querySelectorAll(".p-block[data-img]");
  if (!stage || !blocks.length) return;
  const imgs = [...stage.querySelectorAll("img")];
  const show = (key) => {
    imgs.forEach((img) => img.classList.toggle("is-active", img.dataset.img === key));
  };
  const io = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) show(entry.target.dataset.img);
      });
    },
    { rootMargin: "-45% 0px -45% 0px" }
  );
  blocks.forEach((b) => io.observe(b));
}
