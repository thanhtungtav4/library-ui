// Kiểm tra tương tác nha-khoa-03 bằng jsdom (dùng khi không có Chromium cho Playwright).
// Chạy: NODE_PATH=/tmp/jsdomtest/node_modules node scripts/qa-dom.mjs
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const { JSDOM } = require("jsdom");

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const dist = join(root, "dist");

const jsParts = ["header", "manifesto", "carousel", "reasons", "tabs", "profile", "reveal"].map((m) =>
  readFileSync(join(dist, "assets/js/modules", m + ".js"), "utf8").replace(/export function/g, "function"));
const mainJs = readFileSync(join(dist, "assets/js/main.js"), "utf8").replace(/import .*?\n/g, "");
const bundle = jsParts.join("\n") + "\n" + mainJs;

let passed = 0, failed = 0;
function check(name, ok, detail = "") {
  console.log((ok ? "PASS " : "FAIL ") + name + (detail ? " — " + detail : ""));
  ok ? passed++ : failed++;
}

function loadPage(file) {
  const html = readFileSync(join(dist, file), "utf8");
  const dom = new JSDOM(html, { url: "http://localhost/" + file, runScripts: "outside-only", pretendToBeVisual: true });
  const { window } = dom;
  window.matchMedia = (q) => ({ matches: false, media: q, addEventListener() {} });
  window.IntersectionObserver = class {
    constructor(cb) { this.cb = cb; }
    observe(el) { this.cb([{ isIntersecting: true, target: el }]); }
    unobserve() {} disconnect() {}
  };
  window.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
  window.HTMLDialogElement.prototype.close = function () { this.open = false; };
  window.HTMLElement.prototype.scrollIntoView = function () {};
  let rafCb = null;
  window.requestAnimationFrame = (cb) => { rafCb = cb; return 1; };
  window.__runRaf = (t) => { const cb = rafCb; rafCb = null; if (cb) cb(t); };
  Object.defineProperty(window, "innerHeight", { value: 900, configurable: true });
  Object.defineProperty(window.document.documentElement, "scrollHeight", { value: 9000, configurable: true });
  const errors = [];
  window.addEventListener("error", (e) => errors.push(e.message));
  window.eval(bundle);
  return { window, document: window.document, errors };
}

function scrollTo(window, y) {
  Object.defineProperty(window, "scrollY", { value: y, configurable: true });
  window.dispatchEvent(new window.Event("scroll"));
}

// ---------- Trang chủ ----------
{
  const { window, document, errors } = loadPage("index.html");

  scrollTo(window, 0);
  const w0 = parseFloat(document.querySelector(".js-nav-progress i").style.width) || 0;
  scrollTo(window, 4500);
  const w1 = parseFloat(document.querySelector(".js-nav-progress i").style.width) || 0;
  check("Thanh tiến trình menu dài ra khi cuộn", w1 > w0 + 30, `${w0}% → ${w1}%`);

  const words = document.querySelectorAll(".js-manifesto .w");
  const manifesto = document.querySelector(".js-manifesto");
  manifesto.getBoundingClientRect = () => ({ top: 100, height: 300 });
  scrollTo(window, 2000);
  const lit = document.querySelectorAll(".js-manifesto .w.is-lit").length;
  check("Tuyên ngôn sáng dần từng từ", lit >= 8, `${lit}/${words.length} từ`);

  // Carousel: tua rAF tới tương lai để qua slide
  const track = document.querySelector(".p-carousel__track");
  document.querySelectorAll(".p-carousel__slide").forEach((s) => {
    s.getBoundingClientRect = () => ({ width: 1000 });
  });
  track.getBoundingClientRect = () => ({ width: 1400 });
  const t0 = track.style.transform;
  window.__runRaf(performance.now() + 6000);
  const t1 = track.style.transform;
  check("Carousel tự chuyển slide", t0 !== t1, `${t0} → ${t1}`);
  document.querySelector(".js-carousel-toggle").click();
  const t2 = track.style.transform;
  window.__runRaf(performance.now() + 20000);
  check("Nút pause dừng carousel", track.style.transform === t2);

  document.querySelector(".p-arc__btn--4").click();
  const visible = [...document.querySelectorAll(".p-reason:not([hidden]) h3")].map((e) => e.textContent.trim());
  check("Bấm số trên vòng cung chuyển lý do", visible.length === 1 && visible[0].includes("điện ảnh"), visible.join());

  document.querySelector(".js-portfolio-more").click();
  check("Portfolio Xem thêm hiện ca bổ sung", document.querySelector(".js-portfolio-grid").classList.contains("is-open"));

  document.querySelector("[data-tab-btn='tham-my']").click();
  check("Tab bảng giá chuyển nhóm", !document.querySelector("[data-tab-panel='tham-my']").hidden
    && document.querySelector("[data-tab-panel='chan-doan']").hidden);

  document.querySelector("[data-tab-btn='admin']").click();
  check("Tab đội ngũ hành chính", !document.querySelector("[data-tab-panel='admin']").hidden);

  document.querySelector(".js-member-open").click();
  const prof = document.querySelector(".js-profile");
  check("Overlay hồ sơ mở đúng người", prof.open && document.querySelector(".js-profile-name").textContent.includes("Thanh Hà"));
  document.querySelector(".js-profile-close").click();
  check("Overlay hồ sơ đóng", !prof.open);

  document.querySelector(".p-hero .js-demo-open").click();
  check("Dialog demo video mở", document.querySelector(".js-demo").open);
  document.querySelector(".js-demo .js-demo-close").click();
  check("Dialog demo đóng", !document.querySelector(".js-demo").open);

  const faq = document.querySelectorAll(".c-faq details");
  check("FAQ có accordion 2 cấp, mở sẵn câu đầu", faq.length === 8 && faq[0].open, `${faq.length} câu`);

  check("Trang chủ 0 lỗi JS", errors.length === 0, errors.join("; "));
}

// ---------- Trang đặt lịch ----------
{
  const { document, errors } = loadPage("dat-lich.html");
  const radios = document.querySelectorAll("input[name='service']");
  radios[1].checked = true;
  const form = document.querySelector(".js-booking-form");
  form.dispatchEvent(new document.defaultView.Event("submit", { bubbles: true, cancelable: true }));
  const thanks = document.querySelector(".js-thanks");
  check("Form đặt lịch mở dialog cảm ơn đúng dịch vụ",
    thanks.open && document.querySelector(".js-thanks-service").textContent.includes("Vệ sinh"));
  check("Trang đặt lịch 0 lỗi JS", errors.length === 0, errors.join("; "));
}

// ---------- Trang chi tiết ----------
{
  const { window, document, errors } = loadPage("dich-vu-chi-tiet.html");
  const wrap = document.querySelector(".js-vprogress-wrap");
  wrap.getBoundingClientRect = () => ({ top: -400, height: 1600 });
  scrollTo(window, 1200);
  const h = parseFloat(document.querySelector(".js-vprogress i").style.height) || 0;
  check("Thanh tiến trình dọc trang chi tiết chạy", h > 10, h + "%");
  check("Trang chi tiết 0 lỗi JS", errors.length === 0, errors.join("; "));
}

// ---------- Các trang còn lại: JS chạy không lỗi ----------
for (const page of ["bang-gia.html", "doi-ngu.html"]) {
  const { errors } = loadPage(page);
  check(page + " 0 lỗi JS", errors.length === 0, errors.join("; "));
}

console.log(`\n${passed}/${passed + failed} PASS`);
process.exit(failed ? 1 : 0);
