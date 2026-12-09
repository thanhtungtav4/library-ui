# Mẫu dau-nhot-01 — NOVAMOTOR (Dầu nhớt & chăm sóc xe)

- **Ngành:** shop (catalogue sản phẩm kỹ thuật / nhà phân phối)
- **Cảm hứng bố cục:** voltronicvietnam.com (recon 09/12/2026, `docs/research/RECON-VOLTRONIC.md`) — chỉ học bố cục & hệ thống thị giác; thương hiệu NOVAMOTOR, dòng sản phẩm, giá, đại lý đều là dữ liệu mẫu viết mới.
- **Trạng thái:** ready

## Hệ thống thiết kế
- Royal blue `#1E30A6`, navy `#101E5E` (band lượn sóng scallop), giá đỏ `#E30613`, nền trắng / xám `#F5F6F7`.
- Font: Be Vietnam Pro tự host (vietnamese subset). H2 section: uppercase, bold, xanh, căn giữa.
- Card sản phẩm: ảnh vuông packshot, tên 2 dòng, giá đỏ; badge "Mới" tròn nhạt. Catalogue không giỏ hàng — trang chi tiết dẫn ra sàn TMĐT như site gốc.

## Trang (9)
`index` (hero slider chữ HTML, 5 ô danh mục icon line, carousel dòng APEX, band navy xe máy, xe hơi, phụ trợ, tin tức 1+4) · `danh-muc` (2 tab: theo động cơ / theo dòng) · `danh-sach` (sidebar cây + 3 select lọc + lưới 3 cột + phân trang) · `san-pham` (gallery + pill dung tích đổi giá, nút TDS, hàng nút sàn TMĐT, tab mô tả/thông số, sp tương tự) · `dai-ly` (lọc tỉnh + tìm kiếm chạy thật) · `tin-tuc` (badge ngày tròn + sidebar) · `gioi-thieu` (bài viết 1 cột) · `lien-he` (4 khối thông tin + khung bản đồ) · `lua-chon` (gợi ý nhớt theo tên xe, demo dữ liệu nhỏ).

## Tích hợp CMS sau này
- Sản phẩm → WooCommerce (không bật giỏ: ẩn add-to-cart, hiển thị nút sàn TMĐT như bản gốc) hoặc post type `product` + bảng giá.
- Đại lý → post type `dealer` có taxonomy tỉnh/thành; bộ lọc nối truy vấn thật.
- Trang lua-chon → nối dữ liệu tương thích xe ↔ sản phẩm (bản demo dùng bảng gợi ý tĩnh).
- Liên hệ → nhúng Google Maps thật thay khung giữ chỗ; nút TDS → file PDF thông số từng sản phẩm.

## Dữ liệu mẫu cần thay khi tích hợp
Toàn bộ: tên hãng/dòng sản phẩm/giá/mã SKU/đại lý/địa chỉ/hotline/bài viết và 8 ảnh AI (chai nhớt nhãn trống) — thay bằng packshot và thông tin thật của khách.

## QA/QC
- Tự động (`qa/qa_check.py dau-nhot-01`): **100/100 — Đạt** (09/12/2026). CSS build 31.541 bytes (~6 KB gzip), ảnh trang chủ lớn nhất 136 KB → sau khi thay banner sạch còn 70 KB.
- Tương tác (Playwright `scripts/qa-interact.py`): hero tự trượt, mega menu hover, overlay tìm kiếm, carousel cuộn, menu mobile, tab danh mục, gallery đổi ảnh, pill dung tích đổi giá (1L = 490.000₫), tab thông số, lọc đại lý HN còn 2, gợi ý xe Camry — **tất cả đạt, 0 lỗi JS**.
- Đã xem bằng mắt preview PC 1440 + SP 375. Banner hero đầu tiên bị AI nướng chữ thương hiệu lạ vào ảnh — đã sinh lại ảnh sạch (nhãn chai trống, không chữ) và kiểm chứng lại.
- Lighthouse: chưa đo trong môi trường này. W3C validator: chưa có kết quả chính thức.
