# Kho Giao Diện (library-ui)

Kho giao diện HTML thuần: mỗi website một thư mục ở gốc repo, `index.html` ở gốc là
trang tổng (gallery) để khách xem và chọn mẫu. Mỗi mẫu dựng theo skill
`clone-website-vanilla` (bản Việt hoá); khi khách chốt mẫu, tích hợp admin/CMS
(WordPress / Laravel / admin tự code) vào đúng mẫu đó.

Repo GitHub: https://github.com/thanhtungtav4/library-ui

Publish giữ cả `dist/` và tài nguyên ảnh/font. Ảnh thẻ gallery dùng
`card-384.webp` và `card-768.webp`; hai bản cùng tỉ lệ 16:10. Giữ ảnh preview
gốc để duyệt thiết kế. Nút “Chọn mẫu này” mở bản nháp email với tên và mã mẫu.
Giỏ thời trang và form trong mẫu chỉ để trải nghiệm, không gửi đơn/lịch hẹn thật.

## Chạy xem gallery

```bash
cd library-ui
python3 -m http.server 8000
# mở http://localhost:8000
```

Không mở bằng `file://` (JS module và đường dẫn preview cần HTTP).

## Cấu trúc

```
library-ui/
  index.html                  # INDEX TỔNG — gallery cho khách chọn mẫu
  assets/
    css/style.css             # FLOCSS rút gọn: tokens / base / layout / component / project / utility
    js/templates.js           # SỔ ĐĂNG KÝ MẪU — thêm mẫu mới là thêm 1 mục ở đây
    js/main.js                # lọc theo ngành, tìm kiếm, dialog chi tiết (vanilla JS)
  _mau/                       # khung thư mục mẫu chuẩn — copy để bắt đầu mẫu mới
    TEMPLATE.md               # phiếu mô tả mẫu (điền đầy đủ trước khi lên gallery)
    src/  dist/  docs/        # theo chuẩn clone-website-vanilla
  thoi-trang-01/              # WEBSITE 1 — Atelier An (Parisian Boutique), 8 trang
  <slug-cua-mau>/             # mỗi website tiếp theo một thư mục như vậy
```

## QA chạy cục bộ

Không dùng GitHub Actions cho QA. Chạy build, checker và smoke test trên máy đang làm việc theo [QA checklist](qa/QA-CHECKLIST.md), rồi ghi kết quả vào PR.

## Thêm một website mới

1. Copy `_mau/` thành `<slug>/` ở gốc (slug dạng `nganh-so`, ví dụ `nha-khoa-01`).
2. Dựng mẫu theo skill `clone-website-vanilla`: recon site mẫu → spec từng section → dựng → đo QA.
3. Chụp preview desktop và mobile. Cắt ảnh thẻ 16:10 và xuất WebP 384/768 px; khai báo `cardSmall` và `cardLarge` trong registry.
4. Điền `<slug>/TEMPLATE.md`.
5. Thêm 1 mục vào mảng `window.TEMPLATES` trong `assets/js/templates.js` (có mục ví dụ đã comment sẵn).
6. Mở lại gallery, kiểm tra card hiện đúng, nút Preview mở được `dist/` của mẫu.
7. **QA/QC bắt buộc:** chạy `python3 qa/qa_check.py <slug>` — mẫu chỉ được ghi "sẵn sàng"
   khi đạt ≥ 90 điểm, cộng lớp kiểm thủ công
   trong `qa/QA-CHECKLIST.md` (xem preview bằng mắt, bấm thử tương tác bằng trình duyệt thật).

## Ngành trong kho

| Mã ngành | Tên hiển thị |
|---|---|
| `nha-khoa` | Nha khoa / Spa / Thẩm mỹ |
| `shop` | Shop bán lẻ / WooCommerce |
| `dich-vu` | Dịch vụ địa phương |
| `thuc-pham` | Thực phẩm / Đặc sản / Quà tặng |
| `doanh-nghiep` | Doanh nghiệp / Landing page |
