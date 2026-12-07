# Kho Giao Diện (library-ui)

Kho giao diện HTML thuần: mỗi website một thư mục ở gốc repo, `index.html` ở gốc là
trang tổng (gallery) để khách xem và chọn mẫu. Mỗi mẫu dựng theo skill
`clone-website-vanilla` (bản Việt hoá); khi khách chốt mẫu, tích hợp admin/CMS
(WordPress / Laravel / admin tự code) vào đúng mẫu đó.

Repo GitHub: https://github.com/thanhtungtav4/library-ui

Lưu ý: bản đẩy lên GitHub qua Muse chỉ gồm file văn bản (HTML/CSS/JS/tài liệu).
Ảnh (.jpg/.png) và font (.woff2) là file nhị phân, không đi qua kênh này — chúng vẫn
nằm ở bản local; khi cần bản đầy đủ trên GitHub, bổ sung các file nhị phân bằng git
thường (clone repo về máy rồi copy thư mục `src/assets/` và `dist/assets/` vào, commit, push).

## Chạy xem gallery

```bash
cd template-library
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

## Thêm một website mới

1. Copy `_mau/` thành `<slug>/` ở gốc (slug dạng `nganh-so`, ví dụ `nha-khoa-01`).
2. Dựng mẫu theo skill `clone-website-vanilla`: recon site mẫu → spec từng section → dựng → đo QA.
3. Chụp preview 1440 + 375, để vào thư mục mẫu (`preview-pc.png`, `preview-sp.png`).
4. Điền `<slug>/TEMPLATE.md`.
5. Thêm 1 mục vào mảng `window.TEMPLATES` trong `assets/js/templates.js` (có mục ví dụ đã comment sẵn).
6. Mở lại gallery, kiểm tra card hiện đúng, nút Preview mở được `dist/` của mẫu.
7. **QA/QC bắt buộc:** chạy `python3 qa/qa_check.py <slug>` — mẫu chỉ được ghi "sẵn sàng"
   khi đạt ≥ 90 điểm (hoặc 75–89 kèm lưu ý ghi rõ trong TEMPLATE.md), cộng lớp kiểm thủ công
   trong `qa/QA-CHECKLIST.md` (xem preview bằng mắt, bấm thử tương tác bằng trình duyệt thật).

## Ngành trong kho

| Mã ngành | Tên hiển thị |
|---|---|
| `nha-khoa` | Nha khoa / Spa / Thẩm mỹ |
| `shop` | Shop bán lẻ / WooCommerce |
| `dich-vu` | Dịch vụ địa phương |
| `thuc-pham` | Thực phẩm / Đặc sản / Quà tặng |
| `doanh-nghiep` | Doanh nghiệp / Landing page |
