# Garage 26 · Dầu nhớt 02

Mẫu **bán lẻ** độc lập với NOVAMOTOR (dau-nhot-01, nhà phân phối). Tông olive than, kem, hổ phách; vector chai và tem kỹ thuật tự dựng. Tham khảo cách phân nhóm và trình bày dung tích của Liqui Moly Việt Nam, không dùng ảnh, logo hay nội dung của hãng.

- 7 trang: trang chủ, cửa hàng, 4 trang chi tiết và giỏ demo.
- Bộ lọc theo loại xe, độ nhớt, tên; thay dung tích cập nhật giá.
- Giỏ lưu cục bộ theo từng sản phẩm + dung tích; thêm, đổi số lượng, xóa và tính tạm tính. Xác nhận thử không gửi đơn, không thu thông tin cá nhân, không thanh toán.
- Dữ liệu, giá và thông số chỉ minh họa. Khi chuyển sang WooCommerce, ánh xạ mã sản phẩm và biến thể, xác thực giá/tồn kho ở server, kết nối chính sách giao hàng. Chỉ bỏ `noindex` khi mẫu được chuyển thành site kinh doanh thực.

## Chạy cục bộ

Từ gốc repository:

```bash
python3 dau-nhot-02/build.py
python3 qa/qa_check.py dau-nhot-02
python3 -m http.server 8312
# Mở http://localhost:8312/dau-nhot-02/dist/
# Có Playwright/Pillow: python3 dau-nhot-02/docs/smoke.py http://localhost:8312
```

Không thêm hoặc chạy GitHub Actions.

## Kết quả QA local

- Checker kho: **100/100**. 7 trang có title, description, một H1 và `noindex, follow`; các liên kết nội bộ và XML của ảnh SVG đã được kiểm.
- Chromium tại 1440 px và 375 px: từ thẻ gallery → lọc tên/loại xe/độ nhớt → đổi dung tích → thêm 2 biến thể → đổi số lượng/tải lại → xóa → giỏ rỗng. Xác nhận đơn demo không phát request. Không tràn ngang ở trang chủ/giỏ, không lỗi JS hoặc HTTP trong luồng thử. Danh sách 4 sản phẩm vẫn đọc được khi tắt JS.
- Lighthouse 12.8.2 mobile mặc định, trang chủ local: Performance/Accessibility/Best Practices **100/100/100**, LCP **1,2 s**, CLS **0**. SEO **63** chỉ do chủ động `noindex`. Đây là số đo lab, không phải dữ liệu người dùng thật. Chưa đo Safari vật lý hoặc W3C validator.
