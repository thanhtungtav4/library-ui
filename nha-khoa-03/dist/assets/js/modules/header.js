export function initHeader() {
  const header = document.querySelector(".l-header");
  const bar = document.querySelector(".js-nav-progress i");
  const links = [...document.querySelectorAll(".l-nav a[href*='#']")];
  const sections = links
    .map((a) => document.querySelector(a.getAttribute("href").split("#")[1] ? "#" + a.getAttribute("href").split("#")[1] : ""))
    .filter(Boolean);

  function onScroll() {
    const max = document.documentElement.scrollHeight - innerHeight;
    const ratio = max > 0 ? Math.min(1, scrollY / max) : 0;
    if (bar) bar.style.width = ratio * 100 + "%";
    if (header) header.classList.toggle("is-scrolled", scrollY > innerHeight * 0.72);
    let current = null;
    for (const s of sections) {
      if (s.getBoundingClientRect().top <= innerHeight * 0.45) current = s.id;
    }
    links.forEach((a) => a.classList.toggle("is-active", a.getAttribute("href").endsWith("#" + current)));
  }
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  const menu = document.querySelector(".js-mmenu");
  if (menu) {
    document.querySelectorAll(".js-mmenu-open").forEach((b) =>
      b.addEventListener("click", () => menu.showModal()));
    menu.querySelectorAll(".js-mmenu-close, nav a").forEach((el) =>
      el.addEventListener("click", () => menu.close()));
  }
}
