// SỔ ĐĂNG KÝ MẪU — nguồn dữ liệu duy nhất của gallery.
// Thêm mẫu mới = thêm 1 mục vào mảng dưới đây (và điền TEMPLATE.md trong thư mục mẫu).
// Các mã ngành: "nha-khoa" | "shop" | "dich-vu" | "thuc-pham" | "doanh-nghiep"

window.TEMPLATE_CATEGORIES = [
  { id: "nha-khoa",    name: "Nha khoa / Spa / Thẩm mỹ",        desc: "Trang giới thiệu dịch vụ, bảng giá, đặt lịch hẹn." },
  { id: "shop",        name: "Shop bán lẻ / WooCommerce",       desc: "Cửa hàng có giỏ hàng, danh mục và trang sản phẩm." },
  { id: "dich-vu",     name: "Dịch vụ địa phương",              desc: "Bảng hiệu, camera, sửa chữa — cần khách gọi và nhắn nhanh." },
  { id: "thuc-pham",   name: "Thực phẩm / Đặc sản / Quà tặng",  desc: "Shop đặc sản, set quà, câu chuyện thương hiệu." },
  { id: "doanh-nghiep", name: "Doanh nghiệp / Landing page",    desc: "Trang giới thiệu công ty và landing page chạy quảng cáo." }
];

window.TEMPLATES = [
  {
    slug: "thoi-trang-01",
    name: "Thời trang 01 — Parisian Boutique",
    category: "shop",
    tone: "Sáng · ấm trung tính",
    hasShop: true,
    pages: ["Trang chủ", "Danh mục sản phẩm", "Chi tiết sản phẩm", "Lookbook", "Về chúng tôi", "Liên hệ", "Hỗ trợ / FAQ", "Giỏ hàng"],
    sections: ["announcement bar", "header + mega menu", "hero chia đôi + lưới 3x3", "lưới 10 danh mục", "editorial video", "câu chuyện thương hiệu", "footer + newsletter", "thẻ sản phẩm + lọc + giỏ", "gallery sản phẩm + chọn màu/size", "giỏ hàng tính tiền thật", "FAQ accordion", "form liên hệ"],
    previewPc: "thoi-trang-01/preview-pc.png",
    cardSmall: "thoi-trang-01/card-384.webp",
    cardLarge: "thoi-trang-01/card-768.webp",
    previewUrl: "thoi-trang-01/dist/index.html",
    perf: "QA 100/100 · CSS 3,9 KB gzip · JS 4 KB · ảnh hero 133 KB",
    status: "ready" // "ready" = sẵn sàng cho khách chọn | "building" = đang dựng
  },
  {
    slug: "nha-khoa-01",
    name: "Nha khoa 01 — Aesthetic Editorial",
    category: "nha-khoa",
    tone: "Kem ấm · đen trắng · editorial",
    hasShop: false,
    pages: ["Trang chủ", "Dịch vụ", "Chi tiết dịch vụ", "Thư viện nụ cười", "Case nụ cười", "Về chúng tôi", "Đặt lịch tư vấn", "Hỗ trợ / FAQ"],
    sections: ["hero toàn màn hình", "dropdown đen + menu phủ toàn màn", "3 giá trị cốt lõi", "thư viện trước/sau + carousel case", "quy trình 3 bước nền đen", "trích dẫn sáng lập", "lưới báo chí", "form đặt lịch 2 cơ sở", "FAQ accordion", "footer đen căn giữa"],
    previewPc: "nha-khoa-01/preview-pc.png",
    cardSmall: "nha-khoa-01/card-384.webp",
    cardLarge: "nha-khoa-01/card-768.webp",
    previewUrl: "nha-khoa-01/dist/index.html",
    perf: "QA 100/100 · CSS ~5 KB gzip · ảnh hero 135 KB",
    status: "ready" // "ready" = sẵn sàng cho khách chọn | "building" = đang dựng
  },
  {
    slug: "nha-khoa-02",
    name: "Nha khoa 02 — Chuỗi phòng khám thực dụng",
    category: "nha-khoa",
    tone: "Navy · xanh dương · giá đỏ sale",
    hasShop: false,
    pages: ["Trang chủ", "Ưu đãi", "Bảng giá", "Chi tiết dịch vụ", "Bác sĩ", "Đặt lịch", "Về chúng tôi", "Hỗ trợ / FAQ"],
    sections: ["header 2 hàng + tìm kiếm", "hero slider 3 slide", "dải icon nhanh 8 mục", "lưới 10 dịch vụ", "carousel giá + pill giảm %", "carousel bác sĩ / khách hàng / case", "bảng giá 5 nhóm có lọc", "form gọi lại 15 phút", "nút nổi gọi/Zalo/Messenger", "modal ưu đãi"],
    previewPc: "nha-khoa-02/preview-pc.png",
    cardSmall: "nha-khoa-02/card-384.webp",
    cardLarge: "nha-khoa-02/card-768.webp",
    previewUrl: "nha-khoa-02/dist/index.html",
    perf: "QA 100/100 · CSS ~6,1 KB gzip · ảnh hero 149 KB",
    status: "ready" // "ready" = sẵn sàng cho khách chọn | "building" = đang dựng
  },
  {
    slug: "dau-nhot-01",
    name: "Dầu nhớt 01 — Catalogue nhà phân phối",
    category: "shop",
    tone: "Royal blue · navy · giá đỏ",
    hasShop: true,
    pages: ["Trang chủ", "Danh mục", "Danh sách sản phẩm", "Chi tiết sản phẩm", "Hệ thống đại lý", "Tin tức", "Giới thiệu", "Liên hệ", "Lựa chọn sản phẩm"],
    sections: ["header + mega menu 4 cột", "hero slider chữ HTML", "5 ô danh mục icon line", "carousel dòng cao cấp", "band navy mép lượn sóng", "thẻ sản phẩm + badge Mới", "chi tiết: pill dung tích + nút sàn TMĐT + tab thông số", "lọc đại lý theo tỉnh", "tin tức badge ngày tròn", "footer xanh + stack nổi hotline/Zalo"],
    previewPc: "dau-nhot-01/preview-pc.png",
    cardSmall: "dau-nhot-01/card-384.webp",
    cardLarge: "dau-nhot-01/card-768.webp",
    previewUrl: "dau-nhot-01/dist/index.html",
    perf: "QA 100/100 · CSS ~6 KB gzip · ảnh hero 70 KB",
    status: "ready" // "ready" = sẵn sàng cho khách chọn | "building" = đang dựng
  },
  {
    slug: "nha-khoa-03",
    name: "Nha khoa 03 — Studio xanh rêu premium",
    category: "nha-khoa",
    tone: "Xanh rêu đậm · mint · vàng đồng",
    hasShop: false,
    pages: ["Trang chủ", "Chi tiết dịch vụ veneer", "Bảng giá", "Đội ngũ", "Đặt lịch"],
    sections: ["thanh tiến trình dưới menu + scrollspy", "hero dải ảnh núi duotone + thẻ video", "tuyên ngôn sáng từng từ", "carousel studio tự chạy", "vòng cung 6 lý do", "CTA đường đồng mức + marquee", "portfolio khe 2px + nhãn mint", "thẻ dịch vụ chồng ranh giới sáng/tối", "đội ngũ so le + overlay hồ sơ", "bảng giá 4 tab", "FAQ 2 cấp", "footer chữ khổng lồ mask vân đá"],
    previewPc: "nha-khoa-03/preview-pc.png",
    cardSmall: "nha-khoa-03/card-384.webp",
    cardLarge: "nha-khoa-03/card-768.webp",
    previewUrl: "nha-khoa-03/dist/index.html",
    perf: "QA 100/100 · CSS ~8,1 KB gzip · ảnh hero ≤150 KB",
    status: "ready"
  },
  {
    slug: "son-noi-that-01",
    name: "Sơn nội thất 01 — Bán màu bằng câu chuyện",
    category: "shop",
    tone: "Off-white ấm · xám đá phiến · màu sơn làm accent",
    hasShop: true,
    pages: ["Trang chủ", "Bảng màu sơn", "Chi tiết màu", "Cảm hứng phòng khách", "Tư vấn màu", "Giỏ hàng"],
    sections: ["utility bar + header serif + dải giao hàng sage", "mega menu 3 cột", "hero biên tập + 3 thẻ lối vào", "section ảnh/chữ lệch 60/40 xen kẽ", "lưới swatch 6 cột + drawer lọc thật", "chi tiết nhuộm hero theo màu sơn", "phối màu 3 swatch + trắng bổ trợ", "carousel phòng caption màu tường/trần/viền", "tư vấn màu 3 gói", "dải đánh giá tối", "footer + dải hoa văn giấy dán tường"],
    previewPc: "son-noi-that-01/preview-pc.png",
    cardSmall: "son-noi-that-01/card-384.webp",
    cardLarge: "son-noi-that-01/card-768.webp",
    previewUrl: "son-noi-that-01/dist/index.html",
    perf: "QA 100/100 · CSS ~7 KB gzip · ảnh hero 144 KB",
    status: "ready"
  },
  {
    slug: "dich-vu-01",
    name: "Dịch vụ 01 — Studio sáng tạo tối giản Nhật",
    category: "dich-vu",
    tone: "Trắng · đen than · xám nhạt",
    hasShop: false,
    pages: ["Trang chủ / Dự án", "Chi tiết dự án", "Về studio", "Quy trình", "Liên hệ"],
    sections: ["loader đen logo quét ngang", "header difference-blend tự đổi màu", "hero trắng trống + lọc dọc cột phải", "mosaic dự án caption chỉ hiện hover", "3 chế độ xem Chữ/Hình/Người", "case hero tràn màu thương hiệu + meta", "about đen aurora + chữ khổng lồ", "đội ngũ rail lọc", "quy trình 5 bước", "form liên hệ chấm đỏ + nút tròn đen"],
    previewPc: "dich-vu-01/preview-pc.png",
    cardSmall: "dich-vu-01/card-384.webp",
    cardLarge: "dich-vu-01/card-768.webp",
    previewUrl: "dich-vu-01/dist/index.html",
    perf: "QA 100/100 · CSS ~6,3 KB gzip · ảnh hero ≤140 KB",
    status: "ready"
  },
  {
    slug: "thuc-pham-01",
    name: "Thực phẩm 01 — Nhà hàng typographic một trang",
    category: "thuc-pham",
    tone: "Đơn sắc trắng đen · chữ máy chữ",
    hasShop: false,
    pages: ["Trang chủ một trang", "Thực đơn", "Đặt bàn", "Về nhà hàng", "Liên hệ"],
    sections: ["dải trang chính thức + hamburger/drawer 2 phía", "hero ảnh tối + thẻ trắng logo", "lưới chữ 34% / ảnh sticky crossfade 66%", "dấu sao mảnh phân mục", "set menu giá số trần không mô tả món", "quy tắc đặt bàn 21 ngày", "khối tên đối tác thành hình chữ", "không footer trang chủ"],
    previewPc: "thuc-pham-01/preview-pc.png",
    cardSmall: "thuc-pham-01/card-384.webp",
    cardLarge: "thuc-pham-01/card-768.webp",
    previewUrl: "thuc-pham-01/dist/index.html",
    perf: "QA 100/100 · CSS ~3,6 KB gzip · JS <1 KB · ảnh hero 135 KB",
    status: "ready"
  },
  {
    slug: "doanh-nghiep-01",
    name: "Doanh nghiệp 01 — Portfolio kiến trúc feed dự án",
    category: "doanh-nghiep",
    tone: "Đen trắng xám · sơ đồ pastel",
    hasShop: false,
    pages: ["Trang chủ / Feed dự án", "Chi tiết dự án", "Giới thiệu", "Đội ngũ", "Tin tức", "Liên hệ"],
    sections: ["splash đen logo khối fade-out", "trang chủ là feed dự án, không hero", "pictogram đen riêng từng dự án", "panel menu/lọc trượt đẩy nội dung", "lọc 2 cấp ngành + tìm kiếm địa điểm", "chi tiết metadata IN HOA + quote căn giữa", "sơ đồ pastel 6 bước có đếm", "credits + nối feed dự án khác", "footer accordion Email/Văn phòng/Pháp lý"],
    previewPc: "doanh-nghiep-01/preview-pc.png",
    cardSmall: "doanh-nghiep-01/card-384.webp",
    cardLarge: "doanh-nghiep-01/card-768.webp",
    previewUrl: "doanh-nghiep-01/dist/index.html",
    perf: "QA 100/100 · CSS ~6 KB gzip · ảnh hero 143 KB",
    status: "ready"
  },
  // Ví dụ một mục hoàn chỉnh (xoá comment để dùng khi có mẫu thật):
  // {
  //   slug: "nha-khoa-01",
  //   name: "Nha Khoa 01 — Sáng, tin cậy",
  //   category: "nha-khoa",
  //   tone: "Sáng · xanh dương",
  //   hasShop: false,
  //   pages: ["Trang chủ", "Dịch vụ", "Bảng giá", "Liên hệ"],
  //   sections: ["hero", "dịch vụ", "bảng giá", "đội ngũ", "đánh giá", "FAQ", "liên hệ"],
  //   previewPc: "templates/nha-khoa-01/preview-pc.png",
  //   previewUrl: "templates/nha-khoa-01/dist/index.html",
  //   perf: "Lighthouse 98 · LCP 1.4s · CLS 0.01",
  //   status: "ready" // "ready" = sẵn sàng cho khách chọn | "building" = đang dựng
  // }
];
