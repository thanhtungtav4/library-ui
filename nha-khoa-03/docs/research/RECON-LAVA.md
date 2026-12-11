# Recon — lavadental.lv (cảm hứng bố cục cho nha-khoa-03)

> Khảo sát quan sát thuần tuý (không gửi biểu mẫu, không đặt lịch), viewport desktop 1920×959.
> Chỉ học bố cục/hệ thống thị giác; thương hiệu RÊU, nội dung, giá, bác sĩ đều viết mới.

## Hệ thống thị giác
- Màu: xanh rêu gần đen `#031A10` (nền tối), mint nhạt `#DCEBD8` (nền section sáng — không trắng tinh),
  xô thơm `#7FA79B` (overlay hồ sơ, nền chân dung), vàng đồng `#B98A4A` (tiêu đề lý do, chấm giá),
  chữ kem `#F2F7EE`, chữ phụ `#5C7263`, nét đồng mức `#2E4A3A`.
- Typography: display serif chân loe (bản dựng: Noto Serif Display 500 + italic) sentence case,
  H1 56–60, H2 64–72, tuyên ngôn 72–96; thân sans nhân văn (Be Vietnam Pro) 18–22;
  nhãn HOA 11–14px tracking 0.08em. Lề hai bên rộng (~16,5% ở gốc; bản dựng khung 1290px),
  padding section 140–200px. Ảnh/thẻ vuông góc; chỉ thẻ video, thẻ CTA, nút pill (cao 60–64) bo góc.

## Trang chủ (theo thứ tự)
1. Header fixed trong suốt + gradient tối; logo núi trái, menu giữa 7 mục neo, chọn ngôn ngữ phải.
   **Thanh tiến trình 1px** ngay dưới menu chạy suốt chiều rộng menu, tô trắng theo cuộn + scrollspy.
2. Hero 100vh nền xanh đậm; dải ảnh núi/sông duotone ở phải ~19%; H1 3 dòng kem; thẻ video 16:9
   bo góc nổi giữa lệch phải + nút play tròn mint; đoạn phụ 28px + nút pill mint.
3. Tuyên ngôn chữ 72–96px căn giữa sáng dần từng từ theo cuộn, ảnh parallax hai bên.
4. Carousel ảnh studio: slide ~72% viewport, slide kề ló hai bên, tự chạy, play/pause + 6 vạch tiến trình.
5. 6 lý do trên vòng cung bán nguyệt: số active vòng mint đặc, tiêu đề vàng đồng, khối chữ căn giữa.
6. Dải CTA: panel xanh đậm họa tiết đường đồng mức, marquee chữ khổng lồ mờ, thẻ CTA video/chữ chồng giữa.
7. Portfolio nền mint: lưới 3 cột khe 2px, nhãn mint HOA góc dưới-trái, nút Xem thêm.
8. Dịch vụ: thẻ 01 rộng toàn khung 4:1 duotone; hàng 4 thẻ dọc 02–05 **chồng qua ranh giới nền** sáng/tối;
   danh sách hàng 06–10 trên nền tối (số – tên – mũi tên tròn). Hover zoom ảnh, mũi tên xoay ↗→→.
9. Đội ngũ: ảnh nhóm trái + chữ phải lệch trục, 2 tab pill, lưới 2 cột so le mạnh, chân dung nền xô thơm,
   bấm mở overlay hồ sơ toàn màn hình nền xô thơm.
10. Bảng giá: H2 2 dòng, 4 tab gạch chân, gói = chấm vàng đồng + tên ~48 + giá ~48 + gạch đầu dòng "–".
11. FAQ accordion 2 cấp (4 nhóm), mở sẵn nhóm đầu + câu đầu.
12. Liên hệ: bản đồ minh họa tông mint + địa chỉ/đỗ xe.
13. Footer xanh đậm: chữ thương hiệu khổng lồ mask vân đá sticky trái, cột thông tin cuộn phải.

## Trang phụ
- Dịch vụ chi tiết (veneer): hero cùng khung, mục ghim trái + thanh tiến trình dọc vàng đồng,
  chỉ định 01–04, khối giá khuyến mãi gạch ngang, quy trình 4 bước, câu chuyện bệnh nhân
  (Mục tiêu / Đã làm / Kết quả), ca lâm sàng, đánh giá, FAQ riêng.
- Đặt lịch: màn xô thơm toàn trang, chọn 1 trong 2 thẻ radio dịch vụ lớn + form → dialog cảm ơn.
- Bảng giá đầy đủ và đội ngũ đầy đủ tách thành trang riêng trong bản dựng (gốc là neo trang chủ).

## Rút gọn cho vanilla (khác gốc có chủ ý)
- Không Lenis/pin-scrub phức tạp: tuyên ngôn scrub opacity theo scroll thường; vòng cung không quay
  vật lý — bấm số hoặc tự chuyển khi cuộn tới; marquee CSS thuần; tôn trọng `prefers-reduced-motion`.
- Video là ảnh + dialog demo; bản đồ là SVG minh họa tự vẽ; logo núi và họa tiết đồng mức tự vẽ.
