# Mẫu son-noi-that-01 — MÀU NHÀ (Sơn & giấy dán tường)

- **Ngành:** shop (sơn nội thất / giấy dán tường / vật liệu hoàn thiện)
- **Cảm hứng bố cục:** farrow-ball.com (tóm tắt recon `docs/research/RECON-FARROW-BALL.md`) — chỉ học bố cục & hệ thống thị giác; thương hiệu MÀU NHÀ, tên màu, nội dung, giá đều viết mới.
- **Trạng thái:** ready

## Hệ thống thiết kế
- Nền off-white ấm `#F7F5F0`, chữ xám than `#2F3A40`, nút pill xám đá phiến `#3D4A52`, dải giao hàng sage `#93A8A4`, viền `#D9DDDA`. Accent đến từ màu sơn/ảnh phòng.
- Serif Noto Serif Display 500 (logo HOA tracking rộng, heading không bold) + Be Vietnam Pro (body/nav), tự host subset vietnamese+latin.
- Đặc trưng: mega menu click mở 3 cột, hero ảnh phòng + H1 serif trắng, thẻ lối vào ảnh dọc, section biên tập lệch 60/40 xen kẽ, dải đánh giá tối, footer sáng + dải hoa văn giấy dán tường tự vẽ SVG nguyên bản.
- Trang chi tiết màu nhuộm toàn vùng đầu trang (utility bar + header + hero) theo đúng màu sơn đang xem.

## Trang (6)
`index` (hero, 3 thẻ lối vào, 3 section biên tập, 3 card mùa, 4 card cảm hứng gồm bảng màu miễn phí, dải đánh giá 4.8/5 carousel) · `mau-son` (lưới 24/96 swatch 6 cột, drawer lọc trái chạy thật theo nhóm màu + bộ sưu tập) · `chi-tiet-mau` (hero nhuộm Đỏ Gạch Bát Tràng, card đặt hàng chọn bề mặt/dung tích đổi giá, gallery 1+4, trắng bổ trợ, 2 bộ phối màu, so sánh màu) · `cam-hung` (carousel phòng khách caption màu tường/trần/viền + section biên tập) · `tu-van-mau` (3 gói 499k/999k/999k, 3 bước, FAQ accordion) · `gio-hang` (tăng/giảm/xoá, miễn phí ship từ 500k, dialog thanh toán demo).

## Tích hợp CMS sau này (WooCommerce)
- Màu sơn → product variable (thuộc tính: bề mặt × dung tích), swatch là ảnh đại diện/hex trong meta; nhóm màu + bộ sưu tập → product category/attribute cho bộ lọc.
- Lon mẫu thử → variation riêng hoặc product đơn giản liên kết từ trang màu.
- Tư vấn màu → product đặt lịch (booking) hoặc form CF7 + thanh toán trước.
- Đánh giá → WooCommerce reviews hoặc plugin Trustpilot; giỏ hàng nối WooCommerce cart thật.

## Dữ liệu mẫu cần thay khi tích hợp
Toàn bộ: tên hãng, 24/96 tên màu + số hiệu + hex tự chế, giá (mẫu thử 99.000 / 1L 459.000 / 2.5L 999.000 / 5L 1.799.000), đánh giá, gói tư vấn và 12 ảnh AI nội thất — thay bằng bảng màu, giá và ảnh phòng thật của khách.

## QA/QC
- Tự động (`qa/qa_check.py son-noi-that-01`): **100/100 — Đạt**. CSS build 35.744 bytes, ảnh trang chủ lớn nhất 144 KB (hero).
- Tương tác (Playwright `scripts/qa-interact.py`, cổng 8744): header căn giữa dọc, mega menu mở/đóng Escape, overlay tìm kiếm, menu mobile, drawer lọc nhóm Đỏ còn 4/96 + xoá lọc về 24, chọn dung tích 2.5L giá 999.000₫, gallery đổi ảnh, dialog thêm giỏ, carousel phòng chuyển chấm, giỏ hàng tính tiền (1.197.000 → +1 mẫu thử 1.296.000 → xoá 2.5L còn 337.000 gồm ship 40.000) — kết quả chi tiết trong báo cáo bàn giao.
- Đã xem bằng mắt preview PC 1440 + SP 375.
- Lighthouse: chưa đo trong môi trường này. W3C validator: chưa có kết quả chính thức.
