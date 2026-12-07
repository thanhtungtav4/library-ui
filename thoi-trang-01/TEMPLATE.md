# TEMPLATE — Thời trang 01 — Parisian Boutique

> File mô tả mẫu cho gallery kho. Mỗi mẫu hoàn thành phải có file này, điền đầy đủ.
> Gallery đọc thông tin từ `assets/js/templates.js` — điền xong file này thì chép các trường tương ứng vào đó.

- **Slug:** `thoi-trang-01`
- **Tên mẫu:** Thời trang 01 — Parisian Boutique
- **Ngành:** shop
- **Tông màu:** sáng · ấm trung tính
- **Có shop / WooCommerce:** có
- **Các trang đã làm:** (chưa — dự kiến trang chủ, trang danh mục, lookbook)
- **Các section:** (dự kiến) announcement bar, hero bộ sưu tập, lưới sản phẩm mới, danh mục phụ kiện, lookbook, câu chuyện thương hiệu, newsletter, footer
- **Nguồn cảm hứng:** https://www.sezane.com (chỉ lấy bố cục/ý tưởng, đã thiết kế lại nội dung) — lý do chọn: xem `docs/research/CHON-SITE.md`
- **Ảnh preview:** `preview-pc.png` (1440), `preview-sp.png` (375) — đặt trong thư mục mẫu
- **Đường dẫn preview:** `templates/<slug>/dist/index.html`
- **Hiệu năng (đo trên dist/):** QA tự động 100/100 — Đạt (07/12/2026, qa/reports/thoi-trang-01.md).
- **Validator HTML5:** 0 lỗi (ngày đo: …)
- **Ghi chú tích hợp admin:** section nào map sang dữ liệu động nào (sản phẩm, bài viết, bảng giá…)
- **Trạng thái:** sẵn sàng cho khách chọn (hoàn thành 05/12/2026 — QA tại docs/research/PERF_BASELINE.md; còn chờ kết quả W3C validator)
- **Trang đã dựng (đủ bộ 8 trang, 07/12/2026):** Trang chủ (index.html), Danh mục (shop.html), Chi tiết sản phẩm (san-pham.html — gallery đổi ảnh, chọn màu/size, số lượng), Lookbook (lookbook.html), Về chúng tôi (ve-chung-toi.html), Liên hệ (lien-he.html — form + dialog cảm ơn), Hỗ trợ/FAQ (ho-tro.html — accordion details), Giỏ hàng (gio-hang.html — tăng/giảm/xoá dòng, tính lại tổng và phí ship theo ngưỡng miễn phí 2 triệu). Mọi link header/footer/menu đã trỏ đúng trang con. Tương tác đã kiểm bằng trình duyệt tự động (gallery, qty, giỏ tính tiền đúng số học).
- **Thương hiệu mẫu:** Atelier An (tên/nội dung mẫu, thay bằng thương hiệu của khách khi tích hợp)
- **Ảnh mẫu:** 4 ảnh AI tạo riêng cho mẫu (hero len đỏ, áo khoác camel, túi da, váy đen) — khi tích hợp thật phải thay bằng ảnh của khách; ảnh hero hiện 210 KB, cần nén ≤150 KB khi thay ảnh thật.
- **Tích hợp admin:** partials nằm trong src/ (css theo FLOCSS, js modules); header/footer dùng chung 2 trang; lưới sản phẩm map sang WooCommerce (thẻ c-product = vòng lặp sản phẩm, chip lọc = taxonomy, nút giỏ = add-to-cart).
