# Recon shiftbrain.com — ghi chép khảo sát (chỉ quan sát)

- Ngày khảo sát: 11/12/2026 (agent chính ủy quyền browser recon, viewport desktop 1920×959).
- Phạm vi: trang chủ (= Works index), 3 chế độ xem Text/Visual/Human, case chi tiết, About, Workflow, Contact. Không gửi form, không tạo tài khoản.
- Mục đích: học bố cục/hệ thống thị giác để dựng mẫu nguyên bản dich-vu-01 (TRỤC Studio). Không sao chép thương hiệu, nội dung, ảnh hay logo của SHIFTBRAIN.

## Hệ thống thị giác
- Màu khung: trắng #FFF, đen than #0D0D0D, xám nhạt #D8D8D5 (Human mode), chữ phụ #9A9A9A, chữ mờ/bộ lọc #C9C9C9, hairline #E5E5E5 / #2A2A2A trên đen. Màu nhấn gần như không có — màu đến từ ảnh dự án. Điểm đỏ duy nhất: chấm bắt buộc trên nhãn form Contact.
- Typography: sans hình học mảnh (headline weight 200–300), Title Case; headline trang chủ 60–64px, Contact ~92px, case ~88px, "SIGHT RENEWAL" ~104–112px giãn chữ rất rộng; nav/body 16px; caption dự án 24–28px weight 300; nhãn section xám 16px không hoa.
- Kỷ luật lưới: lề ngoài 48px, gutter ~28px, khoảng trắng dọc section 160–320px, bất đối xứng headline trái / văn bản cột phải.

## Trang chủ
- Loader đen: logo "S" viền mảnh ở giữa, wordmark mảnh giãn chữ quét ngang rồi lộ nội dung.
- Header fixed trong suốt, mix-blend-mode: difference (trắng trên đen, đen trên trắng, cam trên xanh case). Logo trái cách mép 48px; menu lệch trái bắt đầu ~x=528px (Work, About, Workflow, Case Study, Contact); active gạch chân ngắn ~20px lệch trái; phải là chọn ngôn ngữ.
- Hero trắng trống: headline 2 dòng mảnh ở lề trái, không mô tả/CTA. Bộ lọc dọc cột phải cùng hàng hero (All, Branding, Web, Graphic, Movie, Others), active đen, còn lại xám rất nhạt, không pill.
- Mosaic dự án: hàng đầu 3 ô dọc ~6:7, hàng sau mosaic không đều (ô ngang 2 cột, ô dọc 1 cột). Ảnh cover góc vuông tuyệt đối, không bóng/viền. Thường không caption; hover phủ đen 35–45% + caption góc dưới-trái (tên dự án trắng 24–28px, khách hàng 15–16px xám nhạt).
- Không section About/Services/Clients trên trang chủ; thân trang là hero ngắn + lưới dự án dài.
- Footer trắng, khoảng trắng trên rất lớn: 2 cột địa chỉ Tokyo/Amsterdam ở trái; hàng cuối Privacy Policy trái, mạng xã hội phải.

## Ba chế độ xem (đặc trưng nhất)
- Pill cố định đáy giữa: trắng bo tròn, viền xám nhạt, bóng nhẹ, cao ~44px, TEXT | VISUAL | HUMAN hoa 11–12px tracking rộng; active nền đen chữ trắng; ẩn khi tới footer.
- Visual (mặc định): nền trắng, mosaic ảnh.
- Text: toàn trang đảo nền đen #0A0A0A; bảng Project | Date | Outputs | Role | Overview, hairline #2A2A2A, padding dọc 28–36px, không thumbnail.
- Human: nền xám nhạt, sân khấu 5 dự án chọn lọc, nền đổi màu theo dự án, người thật cắt nền nửa trái, ảnh dự án nửa phải, tên dự án lớn gạch chân góc dưới-trái, bộ đếm (1/5), modal giới thiệu nút × vòng mảnh.

## Trang phụ
- Case: hero tràn màn hình màu thương hiệu dự án, tiêu đề trắng mảnh ~88px ở 1/3 chiều cao; hàng meta đáy hero Client/Role/Date + "Launch Site" gạch chân góc dưới-phải; media ngang inset 48px; section Overview → Insight → Idea (nhãn xám, headline mảnh trái, văn bản cột phải); Project team; Related Projects 3 ô; "All Works" căn giữa ~32px gạch chân.
- About: nền đen, vệt aurora mờ cố định giữa, chữ SIGHT RENEWAL giãn rộng cố định sau nội dung, hai đầu mờ gradient mask; showreel media ~80%; Our Team rail lọc trái (nhóm + số lượng, active chấm tròn) + lưới 4 cột chân dung 4:3; Awards bảng Year/Project/Awards; Company Profile bảng định nghĩa, khách hàng là text ngăn "/"; "Join Our Team" chữ mảnh rất lớn.
- Workflow: nền đen, headline ~64px trái + đoạn cột phải, ảnh văn phòng ngang inset 48px, 5 bước Scope/Research/Strategy/Identity/Communication kèm thời lượng, mô tả và hạng mục ngăn "/".
- Contact: nền trắng, headline mảnh ~92px inset trái; nút tròn đen đặc ~250px chứa chữ "Workflow"; rail trái nhãn Contact + email lớn ~40px gạch chân + Social "Tên : handle"; form cột phải: nhãn 18px + chấm đỏ bắt buộc, ô nhập cao ~68px viền #CCC góc vuông, Send disabled tới khi hợp lệ.

## Áp dụng vào mẫu dich-vu-01
- Thương hiệu, dự án, khách hàng, nội dung: viết mới hoàn toàn (TRỤC Studio, dự án mẫu Việt Nam).
- Chế độ Người: thay người thật cắt nền bằng silhouette SVG đơn sắc.
- Loader rút gọn ~1s, tôn trọng prefers-reduced-motion.
- Font: Be Vietnam Pro 300/400 tự host (subset vietnamese + latin) thay sans hình học gốc để đủ dấu tiếng Việt.
