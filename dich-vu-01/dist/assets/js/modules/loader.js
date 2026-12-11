export function initLoader() {
  const loader = document.querySelector(".js-loader");
  if (!loader) return;
  const done = () => loader.classList.add("is-done");
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    done();
    return;
  }
  window.setTimeout(done, 1150);
}
