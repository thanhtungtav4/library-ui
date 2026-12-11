# Mẫu doanh-nghiep-01 — KIẾN MỞ (Studio kiến trúc)

- **Ngành:** doanh-nghiep (studio kiến trúc / portfolio dự án)
- **Cảm hứng bố cục:** big.dk (Bjarke Ingels Group) — chỉ học bố cục & hệ thống; thương hiệu KIẾN MỞ, 12 dự án, đội ngũ, tin tức đều là dữ liệu mẫu viết mới.
- **Trạng thái:** ready

## Hệ thống thiết kế
- Đơn sắc đen `#111` / xám `#8A8A8A` / kẻ `#E6E6E6` trên nền trắng; màu chỉ từ ảnh dự án và sơ đồ pastel (vàng `#F2D16B`, hồng `#E8A0A8`, xanh `#7FB3D5`, xanh lá `#A8C8A0`).
- Font Be Vietnam Pro tự host. Tiêu đề dự án sentence case 500; nhãn/địa điểm/menu IN HOA tracking rộng.
- Splash đen + logo khối trắng fade-out (chỉ trang chủ, tôn trọng `prefers-reduced-motion`, không chặn tương tác).
- Menu panel trắng trượt trái ĐẨY nội dung (push); panel lọc trượt phải đẩy feed — không overlay mờ, không tràn ngang mobile.

## Trang (6)
`index` (feed 12 dự án 2 cột, màn rất rộng 3 cột; card ảnh 4:3 + ô pictogram đen 40×40 tự vẽ SVG + tên + địa điểm IN HOA; panel lọc 5 ngành + mục con Kiến trúc 8 loại hình + tìm kiếm địa điểm/tên — chạy thật bằng JS, có trạng thái rỗng) · `du-an-chi-tiet` (hero, metadata IN HOA, lead, quote căn giữa, sơ đồ ý tưởng 6 bước pastel có đếm 01/06, "+ Đọc thêm", credits, nối feed dự án khác) · `gioi-thieu` (tuyên ngôn + 5 khối ngành + bền vững/quy trình) · `doi-ngu` (Partners accordion + danh sách theo văn phòng + tuyển dụng) · `tin-tuc` (feed ngày DD.MM.YYYY + H2 IN HOA + nguồn) · `lien-he` (văn phòng + email theo bộ phận + form demo mở dialog). Footer accordion chữ: Email / Văn phòng / Mạng xã hội / Pháp lý + Về đầu trang.

## Tích hợp CMS sau này
- Dự án → post type `project` + taxonomy ngành (5) và loại hình kiến trúc (8); pictogram là field icon SVG riêng từng dự án; bộ lọc nối truy vấn/tìm kiếm thật.
- Sơ đồ bước → repeater (ảnh/SVG + caption) trong trang chi tiết; credits → field nhóm.
- Đội ngũ → post type `partner` + taxonomy văn phòng; tin tức → post thường; form liên hệ → form plugin/CRM.

## Dữ liệu mẫu cần thay khi tích hợp
Toàn bộ: tên studio, 12 dự án (tên/địa điểm/chủ đầu tư/quy mô/giải thưởng), đội ngũ, văn phòng, email, tin tức và 12 ảnh AI render kiến trúc (không chữ/logo). Chân dung đối tác dùng khối chữ cái đầu đơn sắc thay ảnh mặt người AI — thay bằng ảnh thật của khách.

## QA/QC
- Tự động (`qa/qa_check.py doanh-nghiep-01`): **100/100 — Đạt**. CSS build 22.411 bytes; ảnh trang chủ lớn nhất 143 KB (≤150 KB).
- Tương tác (Playwright `scripts/qa-interact.py`): splash fade, menu push + không tràn ngang, lọc ngành/loại hình/tìm kiếm đúng số card + trạng thái rỗng, header sticky, sơ đồ chuyển bước 01/06 → 02/06, đọc thêm, accordion đội ngũ/footer, form liên hệ mở dialog — **19/19 đạt, 0 lỗi JS** (11/12/2026); đã xem preview PC 1440 + SP 375 + menu push + sơ đồ bước bằng mắt.
- Lighthouse: chưa đo trong môi trường này. W3C validator: chưa có kết quả chính thức.
