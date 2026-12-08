export function initGallery() {
  const main = document.querySelector(".js-svc-main");
  if (!main) return;
  const thumbs = [...document.querySelectorAll(".p-svc__thumbs button")];
  thumbs.forEach((btn) => {
    btn.addEventListener("click", () => {
      main.src = btn.dataset.src;
      thumbs.forEach((b) => b.setAttribute("aria-current", b === btn ? "true" : "false"));
    });
  });
}
