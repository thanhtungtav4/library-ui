# Nếp Mộc · Xưởng nội thất đặt riêng

- Slug: `noi-that-01`. Ngành: dịch vụ địa phương, xưởng mộc / nội thất.
- Trang: [Trang chủ](dist/index.html), [Công trình](dist/du-an.html), [Nhà Có Nắng](dist/nha-co-nang.html), [Hẹn tư vấn](dist/tu-van.html).
- Preview: [desktop](preview-pc.webp), [mobile](preview-sp.webp). Màu giấy ngà, ô liu, gỗ ấm; serif hệ thống, không tải font ngoài.
- [deVOL Kitchens](https://www.devolkitchens.com/pages/real-shaker-kitchen) chỉ là nguồn tham khảo cho cách kể dự án bằng ảnh và vật liệu. Nhận diện, ảnh AI, nội dung và công trình ở đây được tạo riêng để minh hoạ; không sử dụng tài sản hoặc copy của deVOL. Không trình bày đây là công trình thật.
- Form kiểm dữ liệu giả bằng HTML, không gửi, không lưu, không thu tên, điện thoại hay email. Khi gắn CMS, có thể map công trình sang CPT, loại công trình sang taxonomy, vật liệu sang custom fields và tích hợp form thật theo yêu cầu chủ site.
- QA chạy cục bộ; không thêm hoặc chạy GitHub Actions. Xem [báo cáo](docs/QA_REPORT.md).

Từ gốc repo:

```bash
node noi-that-01/scripts/build.mjs
python3 qa/qa_check.py noi-that-01
python3 -m http.server 8000
# Mở http://localhost:8000/noi-that-01/dist/index.html
```

Smoke test yêu cầu Playwright Python và Chromium đã cài. Chạy bằng
`python3 noi-that-01/scripts/smoke.py --base http://localhost:8000/`.
Có thể đặt `CHROMIUM_PATH` để dùng Chromium có sẵn.
