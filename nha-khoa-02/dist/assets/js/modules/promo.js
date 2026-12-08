export function initPromo() {
  const promo = document.querySelector(".js-promo");
  if (!promo) return;
  promo.querySelector(".js-promo-close")?.addEventListener("click", () => promo.close());
  promo.addEventListener("click", (e) => { if (e.target === promo) promo.close(); });
  if (!sessionStorage.getItem("antam-promo")) {
    setTimeout(() => {
      if (!promo.open) { promo.showModal(); sessionStorage.setItem("antam-promo", "1"); }
    }, 5000);
  }
}
