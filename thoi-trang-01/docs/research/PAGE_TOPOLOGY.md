# PAGE TOPOLOGY — thoi-trang-01 (Parisian Boutique)

Thương hiệu mẫu (thiết kế lại, không dùng tên/nội dung Sézane): **ATELIER AN** — boutique thời trang nữ, tiếng Việt.

## Trang chủ (index.html)

1. `p-announce` — thanh thông báo kem, đóng được (JS module announce)
2. `l-header` — logo serif, nav chính, tiện ích; smart sticky; mega menu cho "Cửa hàng"; menu mobile bằng `<dialog>`
3. `p-hero` — chia đôi: panel ảnh lớn (link) + lưới 3×3 (ảnh + panel đen giữa)
4. `p-categories` — lưới 10 ô danh mục, 5 cột desktop / 2 cột mobile, ô ảnh và ô panel màu xen kẽ
5. `p-editorial` — ảnh toàn chiều rộng + nút play mở `<dialog>` (chỗ đặt video khi tích hợp thật)
6. `p-story` — nhãn + câu chuyện ngắn + link khám phá
7. `l-footer` — 4 cột link (accordion mobile bằng `<details>`), newsletter (Email* + Điện thoại), dòng quốc gia/ngôn ngữ; nút back-to-top

## Trang danh mục (shop.html)

1. `l-header` như trên
2. `p-shop-head` — tiêu đề "Hàng mới về" + chip lọc danh mục (JS filter)
3. `p-products` — lưới thẻ sản phẩm `c-product`: ảnh 3:4, badge, tên, giá, "+N màu" + chấm màu, nút "Thêm vào giỏ" (cộng số trên icon Bag)
4. `l-footer` như trên

## Component dùng lại (c-)

- `c-button`, `c-chip`, `c-product`, `c-dialog` (menu mobile, video), `c-swatch`

## LCP

Ảnh hero trái (`hero-main.jpg`, fetchpriority="high", không lazy). Mọi ảnh dưới màn hình đầu: lazy + width/height.

## Thay thế HTML5 gốc

Menu mobile + video → `<dialog>`; footer accordion mobile → `<details>`; FAQ không có ở mẫu này; slider: không dùng (bản gốc không có carousel ở trang chủ).
