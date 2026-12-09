const DATA = [
  { keys: ["camry", "toyota"], text: "Xe của bạn dùng NOVAMOTOR 5W30 APEX Touring (máy xăng) — dung tích 4L, thay mỗi 10.000 km." },
  { keys: ["vision", "honda"], text: "Xe của bạn dùng NOVAMOTOR VELOCE Scooter 4T 10W30 — dung tích 0.8L cho xe tay ga Honda." },
  { keys: ["exciter", "yamaha"], text: "Xe của bạn dùng NOVAMOTOR ENDURO 4T 10W40 — dung tích 1L cho xe số/côn tay." },
  { keys: ["fortuner", "diesel", "may dau"], text: "Xe của bạn dùng NOVAMOTOR 5W30 APEX Diesel — dành cho động cơ dầu có bộ lọc DPF." },
];

export function initFinder() {
  const input = document.querySelector(".js-finder-input");
  const out = document.querySelector(".js-finder-results");
  if (!input || !out) return;
  const norm = (s) => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/đ/g, "d");
  input.addEventListener("input", () => {
    const v = norm(input.value.trim());
    if (v.length < 2) { out.innerHTML = ""; return; }
    const hit = DATA.find((d) => d.keys.some((k) => v.includes(k)));
    out.innerHTML = hit
      ? `<div class="p-dealer"><h3>Gợi ý cho xe của bạn</h3><p>${hit.text}</p><p class="u-mt"><a class="c-btn c-btn--blue" href="san-pham.html">Xem sản phẩm gợi ý</a></p></div>`
      : `<div class="p-dealer"><h3>Chưa có gợi ý tự động</h3><p>Dữ liệu demo mới có vài dòng xe phổ biến. Gọi hotline 1900 1234 để được tư vấn đúng loại nhớt cho xe của bạn.</p></div>`;
  });
}
