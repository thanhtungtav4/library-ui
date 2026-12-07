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
    previewUrl: "thoi-trang-01/dist/index.html",
    perf: "CSS 3,9 KB gzip · JS 4 KB · ảnh hero 210 KB",
    status: "ready" // "ready" = sẵn sàng cho khách chọn | "building" = đang dựng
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
