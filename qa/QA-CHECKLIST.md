# QA/QC — Chuẩn kiểm tra mọi mẫu trong kho giao diện

Mỗi mẫu chỉ được đánh dấu **"sẵn sàng cho khách chọn"** khi đã qua QA theo chuẩn này.
Hai lớp kiểm tra:

1. **Tự động** — `qa_check.py` chấm điểm 0–100 từ `dist/` của mẫu (xem bảng dưới).
2. **Thủ công** — các mục máy không kiểm được, Ember thực hiện và ghi vào phiếu QA của mẫu.

## Lớp tự động (100 điểm)

| Nhóm | Điểm | Tiêu chí |
|---|---|---|
| HTML & ngữ nghĩa | 20 | Mỗi trang đúng 1 thẻ h1 (5) · Không trùng id (5) · Không style/handler inline (5) · Có `lang` + viewport (5) |
| Ngân sách hiệu năng | 30 | CSS gzip ≤ 40 KB (8) · JS gzip ≤ 15 KB (8) · Mỗi trang HTML gzip ≤ 50 KB (4) · Ảnh LCP (ảnh lớn nhất trang chủ) ≤ 150 KB (10) |
| Ảnh & media | 15 | Mọi `<img>` có `alt` (5) · Có `width`/`height` chống CLS (5) · Ảnh dưới màn hình đầu có `loading="lazy"` (5) |
| Liên kết & điều hướng | 15 | Mọi link nội bộ trỏ tới file có thật (10) · Mọi trang con tới được từ trang chủ (5) |
| SEO cơ bản | 10 | Mỗi trang có `<title>` riêng (5) · Có meta description (5) |
| JS | 10 | `node --check` qua mọi file JS (10) |

**Xếp loại:** ≥ 90 = Đạt · 75–89 = Đạt có lưu ý (chưa qua ngưỡng QA) · < 75 = Chưa đạt, sửa rồi chấm lại.

Ngân sách hiệu năng lấy từ skill `clone-website-vanilla` (LCP ≤ 2.0s, CLS ≤ 0.05, INP ≤ 100ms là mục tiêu môi trường thật; bản chấm tự động dùng ngân sách file làm đại diện đo được trong VM).

## Lớp thủ công (bắt buộc trước khi "sẵn sàng")

- [ ] Chụp preview PC 1440px và SP 375px, xem bằng mắt: không vỡ layout, không tràn chữ, ảnh đúng tỉ lệ.
- [ ] Kiểm tương tác bằng trình duyệt thật: menu/dropdown, dialog, lọc, giỏ hàng/form (tuỳ mẫu) — bấm thử mọi control chính.
- [ ] Kiểm link bằng mắt trên bản standalone/Pages sau khi đẩy: bấm qua mọi trang con.
- [ ] Nội dung: tiếng Việt tự viết, không sao chép chữ/ảnh/logo của site cảm hứng; ảnh mẫu ghi rõ cần thay bằng ảnh thật của khách.
- [ ] W3C Validator: chạy khi truy cập được validator.w3.org; nếu không tới được phải ghi "chưa đo" trong TEMPLATE.md, không được ghi 0 lỗi.
- [ ] Lighthouse: chỉ ghi số khi đã đo thật; không ước lượng thành số đo.

## Cách chạy

```bash
cd template-library
python3 qa/qa_check.py thoi-trang-01        # chấm 1 mẫu
python3 qa/qa_check.py --all                # chấm mọi mẫu trong kho
```

Phiếu điểm ghi vào `qa/reports/<slug>.md` (bản mới nhất) và in tóm tắt ra màn hình.
Kết quả QA phải được chép tóm tắt vào `TEMPLATE.md` của mẫu (điểm + xếp loại + lưu ý).

Chạy QA cục bộ, không tạo hoặc chạy GitHub Actions. Điểm ≥ 90 mới qua ngưỡng.
Chạy smoke test Chromium trên máy làm việc để kiểm luồng gallery,
thêm/sửa/xoá giỏ, và form demo không gửi dữ liệu:

```bash
python3 -m pip install playwright==1.58.0
python3 -m playwright install chromium
python3 qa/smoke.py
```
