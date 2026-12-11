const STAGE_PROJECTS = [
  { img: "assets/images/p-hotel.jpg", title: "Website Khách sạn Sông Trăng" },
  { img: "assets/images/p-cafe.jpg", title: "Nhận diện Cà phê Gác Mái" },
  { img: "assets/images/p-mekong.jpg", title: "Phim tài liệu Mùa Nước Nổi" },
  { img: "assets/images/p-light.jpg", title: "Lễ hội Ánh sáng Sông Hàn" },
  { img: "assets/images/p-silk.jpg", title: "Nhận diện Thời trang Lụa Việt" },
];

export function initModes() {
  const pill = document.querySelector(".js-modepill");
  if (!pill) return;

  // Lọc hạng mục — áp dụng cho cả mosaic (Hình) và bảng (Chữ)
  const tiles = [...document.querySelectorAll(".p-tile")];
  const rows = [...document.querySelectorAll(".p-textlist tbody tr")];
  const empty = document.querySelector(".js-empty");
  document.querySelectorAll(".p-filter button").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".p-filter button").forEach((b) =>
        b.setAttribute("aria-pressed", String(b === btn)));
      const cat = btn.dataset.filter;
      let visible = 0;
      tiles.forEach((t) => {
        const show = cat === "all" || t.dataset.cat === cat;
        t.classList.toggle("u-hide", !show);
        if (show) visible += 1;
      });
      rows.forEach((r) => {
        r.classList.toggle("u-hide", !(cat === "all" || r.dataset.cat === cat));
      });
      if (empty) empty.classList.toggle("u-hide", visible > 0);
    });
  });

  // Sân khấu chế độ Người
  const stage = document.querySelector(".js-stage");
  const stageImg = document.querySelector(".js-stage-img");
  const stageTitle = document.querySelector(".js-stage-title");
  const stageCount = document.querySelector(".js-stage-count");
  let stageIdx = 0;
  const showStage = (i) => {
    stageIdx = (i + STAGE_PROJECTS.length) % STAGE_PROJECTS.length;
    const p = STAGE_PROJECTS[stageIdx];
    stage.dataset.stage = String(stageIdx);
    stageImg.src = p.img;
    stageImg.alt = p.title;
    stageTitle.textContent = p.title;
    stageCount.textContent = `(${stageIdx + 1}/${STAGE_PROJECTS.length})`;
    stageImg.style.animation = "none";
    void stageImg.offsetWidth;
    stageImg.style.animation = "";
  };
  document.querySelector(".js-stage-prev")?.addEventListener("click", () => showStage(stageIdx - 1));
  document.querySelector(".js-stage-next")?.addEventListener("click", () => showStage(stageIdx + 1));

  // Chuyển chế độ xem
  const humanDialog = document.querySelector(".js-human-dialog");
  let humanSeen = false;
  pill.querySelectorAll("button").forEach((btn) => {
    btn.addEventListener("click", () => {
      pill.querySelectorAll("button").forEach((b) =>
        b.setAttribute("aria-pressed", String(b === btn)));
      document.body.classList.remove("mode-text", "mode-human");
      if (btn.dataset.mode === "text") document.body.classList.add("mode-text");
      if (btn.dataset.mode === "human") {
        document.body.classList.add("mode-human");
        showStage(stageIdx);
        window.scrollTo({ top: 0, behavior: "smooth" });
        if (!humanSeen && humanDialog) {
          humanSeen = true;
          humanDialog.showModal();
        }
      }
    });
  });

  // Ẩn pill khi tới footer
  const footer = document.querySelector(".l-footer");
  if (footer && "IntersectionObserver" in window) {
    new IntersectionObserver(
      (entries) => entries.forEach((e) => pill.classList.toggle("is-hidden", e.isIntersecting)),
      { rootMargin: "0px 0px -40% 0px" },
    ).observe(footer);
  }
}
