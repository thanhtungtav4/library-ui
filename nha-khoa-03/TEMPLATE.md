# TEMPLATE — RÊU Dental Studio

- **Slug:** `nha-khoa-03`
- **Tên mẫu:** RÊU Dental Studio — studio nha khoa thẩm mỹ xanh rêu/mint
- **Ngành:** nha-khoa
- **Tông màu:** tối (xanh rêu gần đen #031A10) + mint nhạt #DCEBD8, xô thơm #7FA79B, vàng đồng #B98A4A
- **Có shop / WooCommerce:** không (đặt lịch + bảng giá)
- **Các trang đã làm:** `index.html` (trang chủ one-page neo menu), `dich-vu-chi-tiet.html` (veneer),
  `bang-gia.html`, `doi-ngu.html`, `dat-lich.html` (màn xô thơm chọn dịch vụ + form)
- **Các section:** header fixed + thanh tiến trình menu/scrollspy, hero chia đôi dải ảnh núi duotone +
  thẻ video, tuyên ngôn sáng từng từ, carousel studio tự chạy, 6 lý do vòng cung, dải CTA đồng mức +
  marquee, portfolio khe 2px, dịch vụ thẻ chồng ranh giới nền + danh sách hàng tối, đội ngũ so le +
  overlay hồ sơ, bảng giá 4 tab, FAQ 2 cấp, bản đồ minh họa, footer chữ khổng lồ mask vân đá
- **Nguồn cảm hứng:** https://lavadental.lv (chỉ lấy bố cục/ý tưởng, đã thiết kế lại thương hiệu,
  nội dung, giá, bác sĩ — xem `docs/research/RECON-LAVA.md`)
- **Ảnh preview:** `preview-pc.png` (1440×900), `preview-sp.png` (375×812), `card-384.webp`, `card-768.webp` — screenshot thật bằng Playwright (11/12/2026).
- **Đường dẫn preview:** `nha-khoa-03/dist/index.html`
- **Hiệu năng (đo trên dist/):** CSS 41.752 B thô / ~8,1 KB gzip; JS modules nhỏ (tổng < 15 KB gzip);
  ảnh trang chủ lớn nhất ≤ 150 KB. Lighthouse: **chưa đo**. Validator HTML5: **chưa đo**
  (kiểm tra cấu trúc bằng QA tự động của kho).
- **QA:** `qa/qa_check.py nha-khoa-03` = **100/100 — Đạt** (11/12/2026).
  Tương tác: `scripts/qa-interact.py` (Playwright, cổng 8746) **19/19 PASS** — thanh tiến trình
  menu + scrollspy, tuyên ngôn sáng từng từ, carousel chạy/pause, vòng cung lý do, portfolio xem
  thêm, tab giá/đội ngũ, FAQ, overlay hồ sơ, dialog demo, form đặt lịch, tiến trình dọc trang chi
  tiết, menu mobile, không tràn ngang mobile (đã sửa thẻ dịch vụ rộng 4:1 ép tràn 848px ở 375px
  bằng aspect-ratio 4/3 dưới 820px), 0 lỗi JS. `scripts/qa-dom.mjs` (jsdom) 20/20 PASS bổ trợ.
- **Ghi chú tích hợp admin:**
  - Dịch vụ 01–10 + trang chi tiết → custom post type "Dịch vụ" (số thứ tự, ảnh duotone, nội dung, FAQ riêng).
  - Bảng giá 4 nhóm → một dataset giá dùng chung cho section trang chủ và trang `bang-gia.html`.
  - Portfolio → gallery ca điều trị; **bắt buộc thay ảnh AI mẫu bằng ảnh ca thật + văn bản đồng ý bệnh nhân**.
  - Đội ngũ + overlay hồ sơ → post type "Bác sĩ/Nhân sự" (ảnh nền xô thơm thống nhất, tiểu sử).
  - Form đặt lịch → plugin đặt lịch/CF7 + đồng bộ lịch phòng khám; 2 thẻ radio là 2 dịch vụ buổi đầu.
  - Video hero/CTA → nhúng video thật; bản đồ SVG → Google Maps embed; marquee/đồng mức giữ nguyên CSS/SVG.
  - Toàn bộ giá (chẩn đoán 2.800.000đ, vệ sinh từ 1.100.000đ, veneer từ 6.500.000đ/răng,
    implant từ 18.900.000đ), hotline, địa chỉ, tên bác sĩ là **dữ liệu mẫu** phải thay khi tích hợp.
  - Ảnh: 16 ảnh AI sinh mới cho mẫu này (núi/sông, bác sĩ, phòng khám, nụ cười, chân dung nền xô thơm,
    vân đá) + tái sử dụng ảnh mẫu từ nha-khoa-01/02 (lab sứ, veneer, implant, cặp trước–sau…).
    Tất cả là ảnh mẫu bố cục, thay bằng ảnh thật của khách khi tích hợp.
- **Trạng thái:** sẵn sàng cho khách chọn (chờ chụp lại preview thật + chạy qa-interact Playwright khi có Chromium)
