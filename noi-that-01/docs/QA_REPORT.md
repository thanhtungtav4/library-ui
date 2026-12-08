# Báo cáo QA · Nếp Mộc · 08/12/2026

- Baseline repo: `main` tại `b8a073ba9456b9a3fb5d01c85c89dea651cb6d9b`.
- Build tái lập: `node noi-that-01/scripts/build.mjs`; HTML tĩnh, CSS/JS và ảnh WebP tự host.
- `qa_check.py`: 100/100 cho 4 trang. CSS 2,2 KB gzip, JS 0,6 KB gzip, HTML nặng nhất 1,8 KB gzip. Ảnh hero desktop 131.176 byte và mobile 35.034 byte.
- Audit SEO cục bộ: 4 trang, 0 lỗi theo `audit-seo-vanilla` ở chế độ preview, prefix `/library-ui/noi-that-01/dist/`. Tất cả trang có `noindex, follow`. Không canonical về site tham khảo, không schema kinh doanh thật.
- Chromium 375 × 812 và 1440 × 900: mở card từ gallery, tải ảnh, lọc dự án bằng bàn phím, xem công trình, đi tới hẹn tư vấn, form trống bị chặn và form hợp lệ không phát request. Kiểm từng trang không tràn ngang, không lỗi JS/HTTP trong smoke test. Khi tắt JS, danh mục và điều hướng còn dùng được.
- Lighthouse 13.7.0, một lượt local, preset mobile mặc định, trang chủ: Performance 100, Accessibility 100, Best Practices 100, SEO 63 vì `noindex` chủ đích (chỉ audit `is-crawlable` không đạt). LCP lab 1,80 s; CLS 0; TBT 0 ms. Không phải điểm production hay dữ liệu CrUX/INP thực.
- Chưa kiểm: W3C Validator, Safari trên thiết bị thật, trang live sau merge. Không có kiểm tra/gửi yêu cầu tới đầu mối thật, không GitHub Actions.
