# QA — thoi-trang-01 (đo ngày 05/12/2026 trên bản dist local)

## Đã kiểm chứng

- HTTP 200 cho /, /shop.html, assets/style.css, js/main.js và toàn bộ ảnh/font trên server local.
- HTML tĩnh: mỗi trang đúng 1 h1; không ID trùng; không inline style; không inline event handler; 1 header/main/footer.
- Ảnh sản phẩm đo bằng trình duyệt thật: 326×434 px (đúng tỉ lệ 3:4) sau khi sửa lỗi thuộc tính height ghi đè aspect-ratio (đã thêm `img { height: auto }` vào base).
- Tương tác (kiểm bằng trình duyệt tự động): mega menu mở khi hover "Cửa hàng"; đóng thanh thông báo được và nhớ trong phiên; lọc chip "Váy" còn đúng 2 sản phẩm; nút "Thêm vào giỏ" tăng số trên icon Giỏ thành (1); menu mobile mở bằng `<dialog>` ở 375px.
- Chụp preview thật: preview-pc.png (1440), preview-sp.png (375), preview-shop.png (1440) — đã xem lại bằng mắt, hero/danh mục/sản phẩm hiển thị đúng.
- W3C validator: đã thử cả validator.w3.org/nu và validator.nu từ máy này — cả hai đều không truy cập được (hết thời gian chờ), nên chưa có kết quả validator chính thức. HTML đã qua kiểm tra tĩnh (cấu trúc, ID, thuộc tính) và render thật bằng trình duyệt; khi có môi trường truy cập được validator sẽ chạy bù.

## Ngân sách (so với chuẩn skill)

- CSS gộp: ~20,8 KB thô / ~3,9 KB gzip (ngân sách ≤ 40 KB gzip) ✓
- JS: ~4,0 KB thô (ngân sách ≤ 15 KB gzip) ✓
- HTML: index ~15 KB, shop ~15 KB thô (ngân sách ≤ 50 KB gzip) ✓
- Ảnh LCP (hero-main.jpg): 210 KB — vượt nhẹ mốc 150 KB của skill; ảnh gốc là ảnh mẫu AI 1100×1650, khi thay ảnh thật của khách cần nén xuống ≤150 KB (đã ghi vào TEMPLATE.md).
- Font tự host: 16 file woff2 subset vietnamese+latin, tổng 298 KB trên đĩa; trình duyệt chỉ tải weight/subset dùng trên trang (~6 file, ~110 KB), font-display: swap.

## Chưa đo

- Lighthouse thật (môi trường máy này không chạy được Lighthouse với mạng ngoài đầy đủ): các mốc LCP/CLS/INP là ước tính theo ngân sách, chưa phải số đo Lighthouse.
- Bố cục 375px của trang chủ đã chụp và xem; trang danh mục ở 375 chưa chụp riêng (grid chuyển 2 cột theo CSS).
