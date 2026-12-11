# TEMPLATE — dich-vu-01 · TRỤC Studio

- **Slug:** `dich-vu-01`
- **Tên mẫu:** TRỤC Studio — studio sáng tạo tối giản
- **Ngành:** dich-vu
- **Tông màu:** trắng/đen/xám, màu đến từ ảnh dự án (chế độ Chữ đảo đen, chế độ Người xám nhạt)
- **Có shop / WooCommerce:** không
- **Các trang đã làm:** trang chủ (dự án + 3 chế độ xem), chi tiết dự án, về studio, quy trình, liên hệ
- **Các section:** loader, hero trống + bộ lọc, mosaic dự án, bảng chữ, sân khấu người, case hero màu thương hiệu, aurora + đội ngũ, 5 bước quy trình, form liên hệ
- **Nguồn cảm hứng:** shiftbrain.com (chỉ lấy bố cục/hệ thống thị giác, thương hiệu/nội dung/ảnh viết mới; recon tại `docs/research/RECON-SHIFTBRAIN.md`)
- **Ảnh preview:** `preview-pc.png` (1440), `preview-sp.png` (375), `card-384.webp`, `card-768.webp`
- **Đường dẫn preview:** `dich-vu-01/dist/index.html`
- **Hiệu năng:** QA tự động 100/100 (11/12/2026); Lighthouse chưa đo; ảnh trang chủ lớn nhất ≤140KB
- **Validator HTML5:** chưa đo (validator không truy cập được từ VM)
- **Trạng thái:** sẵn sàng cho khách chọn

## Thương hiệu & dữ liệu mẫu
TRỤC Studio — "Studio làm mới cách nhìn." Logo chữ T viền kép mảnh tự vẽ SVG. Mọi dự án, khách hàng, đội ngũ, địa chỉ, email trong mẫu là dữ liệu mẫu, phải thay bằng dữ liệu thật khi tích hợp. Ảnh dự án/chân dung là AI sinh (không chữ/logo) — thay bằng ảnh thật của khách; chân dung AI chỉ là mẫu bố cục.

## Hệ thiết kế
- Màu khung: trắng `#fff`, đen than `#0a0a0a`/`#0d0d0d`, xám nhạt `#d8d8d5` (chế độ Người), chữ phụ `#9a9a9a`, chữ mờ/bộ lọc `#c9c9c9`, hairline `#e5e5e5`/`#2a2a2a`. Điểm đỏ duy nhất: chấm bắt buộc trên nhãn form.
- Ba chế độ xem đổi màu toàn trang qua class trên `<body>` (`mode-text`, `mode-human`) + CSS variables (`--bg/--ink/--sub/--faint/--line`); trang tối dùng `is-dark`.
- Typography: Be Vietnam Pro tự host (300/400/500/600, subset vietnamese + latin); headline weight 200–300 Title Case; lề ngoài 48px desktop / 20px mobile, gutter 28/16px, khoảng trắng dọc section 160–320px.
- Header fixed trong suốt, `mix-blend-mode: difference` chữ trắng; menu lệch trái, active gạch chân ngắn 20px, nav căn giữa dọc giãn hết chiều cao header.
- Ảnh góc vuông tuyệt đối, không bóng/viền; caption dự án chỉ hiện khi hover/focus (mobile hiện sẵn gradient đáy).

## Trang (5)
1. `index.html` — loader đen ngắn, hero trắng trống + bộ lọc dọc cột phải (lọc thật), mosaic 12 dự án (3 ô dọc 6:7, ô ngang 2 cột xen kẽ), bảng danh sách chế độ Chữ, sân khấu chế độ Người (5 dự án, nền đổi màu, silhouette SVG, bộ đếm, modal giới thiệu), pill Chữ/Hình/Người cố định đáy giữa (ẩn ở footer).
2. `du-an-chi-tiet.html` — case Khách sạn Sông Trăng: hero tràn màn hình xanh dương, meta Khách hàng/Vai trò/Năm + Xem website, media 16:9, Tổng quan/Nhận định/Ý tưởng, đội dự án, dự án liên quan, Tất cả dự án.
3. `ve-studio.html` — nền đen + aurora mờ + chữ "LÀM MỚI CÁCH NHÌN" cố định sau nội dung; giới thiệu, showreel, đội ngũ rail lọc theo nhóm (lọc thật), giải thưởng, hồ sơ studio, Gia nhập đội ngũ.
4. `quy-trinh.html` — nền đen, 5 bước (Phạm vi/Nghiên cứu/Chiến lược/Nhận diện/Truyền thông) kèm thời lượng + hạng mục ngăn "/", dự án liên quan, kêu gọi liên hệ.
5. `lien-he.html` — headline mảnh lớn, nút tròn đen "Quy trình", rail email/mạng xã hội, form góc vuông chấm đỏ bắt buộc, nút Gửi disabled tới khi hợp lệ, dialog cảm ơn.

## Tương tác (vanilla JS module)
- `loader.js` fade loader ~1,15s, tắt ngay nếu `prefers-reduced-motion`. `header.js` menu mobile toàn màn hình. `modes.js` lọc hạng mục (cả mosaic + bảng chữ), chuyển 3 chế độ, sân khấu Người prev/next + đếm, modal lần đầu, ẩn pill ở footer. `team.js` lọc đội ngũ. `contact.js` validate form. Form demo tĩnh, submit mở dialog cảm ơn, không endpoint thật.

## Ghi chú tích hợp admin
- Dự án → custom post type `project` (hạng mục, năm, vai trò, tổng quan, màu hero case, ảnh bìa dọc/ngang, cờ chọn lọc chế độ Người + màu nền sân khấu). Mosaic, bảng Chữ, sân khấu Người cùng đọc một nguồn.
- Đội ngũ → post type `member` (nhóm, vai trò, chân dung). Giải thưởng/hồ sơ studio → repeater/trang tùy biến.
- Form liên hệ → form plugin (CF7/Fluent Forms) hoặc endpoint riêng; giữ validate client + chấm đỏ.
- Loader/pill chế độ/header difference giữ nguyên front-end.

## QA/QC
- Tự động: `python3 qa/qa_check.py dich-vu-01` — **100/100 Đạt** (11/12/2026).
- Tương tác: `scripts/qa-interact.py` (Playwright cổng 8747) — lọc, hover caption, 3 chế độ + sân khấu/đếm, lọc đội ngũ, validate form + dialog, menu mobile, 0 lỗi JS; `preview-pc.png`/`preview-sp.png` xem bằng mắt.
- Lighthouse chưa đo, W3C chưa đo — ghi trung thực.
- Bản xem nhanh: `preview-standalone/xem-*.html` (5 file).
