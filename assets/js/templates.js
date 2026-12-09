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
    slug: "dau-nhot-02",
    name: "Dầu nhớt 02 — Garage 26 (Bán lẻ)",
    category: "shop",
    tone: "Olive than · hổ phách · tem kỹ thuật",
    hasShop: true,
    pages: ["Trang chủ", "Cửa hàng", "4 trang sản phẩm", "Giỏ hàng demo"],
    sections: ["lọc loại xe và độ nhớt", "tìm theo tên", "chọn dung tích đổi giá", "giỏ cộng tiền và nhớ khi tải lại", "thử xác nhận không gửi đơn"],
    previewPc: "dau-nhot-02/preview-pc.webp",
    cardSmall: "dau-nhot-02/card-384.webp",
    cardLarge: "dau-nhot-02/card-768.webp",
    previewUrl: "dau-nhot-02/dist/index.html",
    perf: "QA 100/100 · giỏ demo đã thử trên desktop và mobile",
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
