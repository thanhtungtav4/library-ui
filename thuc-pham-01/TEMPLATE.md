# Mẫu thuc-pham-01 — MÙA (Nhà hàng bếp theo mùa)

- **Ngành:** thuc-pham (nhà hàng fine dining / bếp theo mùa)
- **Cảm hứng bố cục:** septime-charonne.fr (one-page typographic, recon trong `docs/research/RECON-SEPTIME.md`) — chỉ học bố cục & hệ thống thị giác; thương hiệu MÙA, nội dung, giá, địa chỉ, danh sách đối tác đều là dữ liệu mẫu viết mới. Logo dùng dấu ✳, không dùng dấu X của bản gốc.
- **Trạng thái:** ready

## Hệ thống thiết kế
- Đơn sắc: nền trắng `#fff`, chữ đen `#111`, drawer `#F1F2F0`; góc vuông hoàn toàn, không bóng đổ, không gradient.
- Một họ chữ monospace cho mọi thứ: **IBM Plex Mono** tự host (400/500 + italic 400, subset vietnamese + latin). Tiêu đề mục 13px HOA giãn 0.26em căn giữa; nhóm 26px; body 13.5–14px/1.75–1.9; link drawer 24px.
- Dấu ✳ lớn (~88px) mở đầu mỗi mục, không đường kẻ phân mục.
- Dải trên cố định 46px + header fixed (hamburger mảnh trái; cặp ô dính nhau ĐẶT BÀN trắng + EN đen phải), hai drawer trái/phải 420px.

## Trang (5)
`index` (one-page: hero 100vh ảnh tối + thẻ trắng logo MÙA ✳ + thẻ thông báo; lưới bất đối xứng chữ 34% / ảnh sticky 66% crossfade theo mục; Giới thiệu → Thực đơn set trưa/tối giá số trần → Liên hệ & đặt bàn → Giờ mở cửa → khối tên đối tác; **không footer** như bản gốc) · `thuc-don` (set + ghép rượu/trà + món lẻ tại quầy) · `dat-ban` (form ngày/giờ/số khách + dialog cảm ơn) · `ve-nha-hang` (câu chuyện bếp trưởng, ít ảnh nhiều chữ) · `lien-he` (địa chỉ, giờ, email, khung bản đồ giữ chỗ). Trang con có footer tối giản cùng hệ.

## Tích hợp CMS sau này
- Đặt bàn → hệ thống đặt bàn thật (giữ quy tắc mở 10h / 21 ngày / tối đa 24 khách làm cấu hình); form demo nối endpoint hoặc plugin đặt bàn.
- Thực đơn → dữ liệu quản trị (set + giá + ghép rượu) để bếp sửa mỗi sáng không cần sửa HTML.
- Khối đối tác → danh sách quản trị (tên + link), render thành đoạn văn typographic như hiện tại.
- Liên hệ → nhúng bản đồ thật thay khung giữ chỗ; thẻ quà tặng → trang bán thẻ/voucher.
- Ảnh AI mẫu → ảnh thật của nhà hàng (hero tối, món, nội thất) giữ đúng tông đơn sắc/tối.

## Dữ liệu mẫu cần thay khi tích hợp
Toàn bộ: tên nhà hàng, địa chỉ, email, giá set/ghép rượu, giờ mở cửa, thông báo nghỉ lễ, ~50 tên đối tác, 5 ảnh AI (không chữ/logo).

## QA/QC
- Tự động (`qa/qa_check.py thuc-pham-01`): **100/100 — Đạt** (11/12/2026). CSS 14.654 bytes raw / 3.658 gzip; JS 2.144 raw / 721 gzip; HTML lớn nhất 11.917 raw / 3.748 gzip; ảnh trang chủ lớn nhất 135 KB.
- Kiểm tra tĩnh bổ sung: `node --check` cả 3 file JS đạt; mỗi trang đúng 1 `<h1>`; không link nội bộ hỏng (kể cả neo mục).
- **Tương tác (qa-interact.py, Playwright): ALL PASS 10/10** — header căn giữa dọc, drawer trái/phải, dialog đặt bàn + cảm ơn, crossfade ảnh sticky, menu mobile, 0 lỗi JS. preview-pc/sp + card-384/768.webp đã tạo (11/12/2026).
- Lighthouse: chưa đo. W3C validator: chưa có kết quả chính thức.
