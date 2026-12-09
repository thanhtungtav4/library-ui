#!/usr/bin/env python3
"""Generate sub-pages reusing the chrome (header/search/menu + footer/floats/dialog) from index.html."""
import re
import pathlib

SRC = pathlib.Path(__file__).resolve().parent.parent / "src"
index = (SRC / "index.html").read_text(encoding="utf-8")

head_end = index.index("</head>") + len("</head>")
header_end = index.index("<main>") + len("<main>")
footer_start = index.index("<footer")
HEAD = index[:head_end]
HEADER = index[head_end:header_end]
FOOTER = index[footer_start:]


def chrome(title, desc, main, current=None):
    head = HEAD.replace(
        "<title>NOVAMOTOR — Dầu nhớt & phụ gia công nghệ Đức | Nhớt ô tô, xe máy</title>",
        f"<title>{title}</title>",
    ).replace(
        'content="NOVAMOTOR (thương hiệu mẫu) — dầu nhớt, phụ gia và sản phẩm chăm sóc xe công nghệ Đức: nhớt ô tô, xe máy, xe tải, hệ thống đại lý toàn quốc."',
        f'content="{desc}"',
    )
    header = HEADER
    if current:
        header = header.replace(
            f'<li><a href="{current[0]}">{current[1]}</a></li>',
            f'<li><a href="{current[0]}" aria-current="page">{current[1]}</a></li>',
            1,
        )
    return head + header + main + "\n</main>\n" + FOOTER


def product_card(img, name, price, badge=False, contact=False):
    b = '<span class="c-badge-new">Mới</span>' if badge else ""
    p = '<p class="c-product__price c-product__price--contact">Liên hệ</p>' if contact else f'<p class="c-product__price">{price}</p>'
    return (
        f'<article class="c-product">{b}<div class="c-product__media">'
        f'<img src="assets/images/{img}" alt="{name}" width="800" height="800" loading="lazy"></div>'
        f'<h3 class="c-product__name"><a href="san-pham.html">{name}</a></h3>{p}</article>'
    )


def icon(kind):
    paths = {
        "petrol": '<path d="M4 20V6a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v14M4 20h10M14 9h2.5A1.5 1.5 0 0 1 18 10.5V16a2 2 0 0 0 4 0V9.8a2 2 0 0 0-.6-1.4L19 6M7 8h4v4H7z"/>',
        "diesel": '<path d="M12 3c3 4 6 7.2 6 10.5A6 6 0 0 1 6 13.5C6 10.2 9 7 12 3Z"/>',
        "truck": '<path d="M2 7h11v9H2zM13 10h4l3 3v3h-7z"/><circle cx="6.5" cy="17.5" r="1.8"/><circle cx="16.5" cy="17.5" r="1.8"/>',
        "bike": '<circle cx="5.5" cy="16.5" r="3.2"/><circle cx="18.5" cy="16.5" r="3.2"/><path d="M5.5 16.5 9 9h5l4.5 7.5M9 9 8 5.5H5.5M14 9l-1.8 5"/>',
        "scooter": '<circle cx="6" cy="17" r="3"/><circle cx="18" cy="17" r="3"/><path d="M6 17 8.5 10h6L18 17M8.5 10 7 6H4.5M15 10l1-4h3"/>',
        "care": '<circle cx="10" cy="10" r="3.2"/><path d="M10 3.5v2.4M10 14.1v2.4M3.5 10h2.4M14.1 10h2.4M5.4 5.4l1.7 1.7M12.9 12.9l1.7 1.7M14.6 5.4l-1.7 1.7M7.1 12.9l-1.7 1.7"/>',
        "pin": '<path d="M12 21s-7-5.6-7-11a7 7 0 0 1 14 0c0 5.4-7 11-7 11Z"/><circle cx="12" cy="10" r="2.6"/>',
        "clock": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3.5 2"/>',
        "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/>',
        "phone": '<path d="M5 4h4l2 5-2.5 1.5a12 12 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2Z"/>',
    }
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true">{paths[kind]}</svg>'


# ---------------------------------------------------------------- danh-muc
tiles_engine = "".join(
    f'<a class="p-tile" href="danh-sach.html"><span class="p-tile__icon">{icon(k)}</span><h3>{t}</h3><p>{d}</p></a>'
    for k, t, d in [
        ("petrol", "Động cơ máy xăng", "Nhớt tổng hợp cho xe hơi máy xăng đời mới"),
        ("diesel", "Động cơ máy dầu", "Bảo vệ DPF, tiết kiệm nhiên liệu cho máy dầu"),
        ("truck", "Xe tải — máy dầu", "Chịu tải nặng, chu kỳ thay dài cho xe thương mại"),
        ("bike", "Xe số — côn tay", "Sang số mượt, mát máy cho xe số và côn tay"),
        ("scooter", "Xe tay ga", "Êm ái, tiết kiệm xăng cho tay ga đô thị"),
        ("care", "Phụ gia & chăm sóc xe", "Phụ gia, dầu hộp số, nước mát, sản phẩm dịch vụ"),
    ]
)
tiles_series = "".join(
    f'<a class="p-tile" href="danh-sach.html"><span class="p-tile__icon">{icon("care")}</span><h3>{t}</h3><p>{d}</p></a>'
    for t, d in [
        ("APEX Touring Series", "Dòng cao cấp cho ô tô — công nghệ Ester thế hệ mới"),
        ("VELOCE Racing Series", "Dòng hiệu năng cho xe thể thao và mô tô phân khối lớn"),
        ("ENDURO 4T Series", "Dòng bền bỉ cho xe máy phổ thông và dịch vụ giao hàng"),
    ]
)
danh_muc = f"""
<section class="p-banner">
  <h1>Dầu nhờn — phụ gia &amp; chăm sóc xe NOVAMOTOR</h1>
  <p>Chọn nhanh theo loại động cơ hoặc theo dòng sản phẩm — mọi sản phẩm đều có bảng thông số (TDS) và hướng dẫn chọn đúng cấp nhớt cho xe của bạn.</p>
</section>
<section class="c-section">
  <div class="c-wrap" data-tabs>
    <div class="c-tabs" role="tablist" aria-label="Cách chọn danh mục">
      <button type="button" role="tab" data-tab-btn="engine" aria-selected="true">Theo động cơ</button>
      <button type="button" role="tab" data-tab-btn="series" aria-selected="false">Theo dòng sản phẩm</button>
    </div>
    <div data-tab-panel="engine"><div class="p-tiles">{tiles_engine}</div></div>
    <div data-tab-panel="series" hidden><div class="p-tiles">{tiles_series}</div>
    <p class="c-more-row"><a href="danh-sach.html">Xem tất cả sản phẩm →</a></p></div>
  </div>
</section>
"""
(SRC / "danh-muc.html").write_text(
    chrome("Danh mục sản phẩm — NOVAMOTOR", "Danh mục dầu nhớt, phụ gia và chăm sóc xe NOVAMOTOR: chọn theo động cơ hoặc theo dòng sản phẩm.", danh_muc),
    encoding="utf-8",
)

# ---------------------------------------------------------------- danh-sach
listing_cards = "".join([
    product_card("oil-car.jpg", "NOVAMOTOR APEX Touring 5W30 GT2 4L", "1.650.000₫", badge=True),
    product_card("oil-car.jpg", "NOVAMOTOR APEX RS 0W30 Fully Synthetic 1L", "1.050.000₫"),
    product_card("oil-car.jpg", "NOVAMOTOR APEX RS 0W40 Porsche A40 1L", "1.290.000₫"),
    product_card("oil-car.jpg", "NOVAMOTOR APEX XP-Turbo 5W30 4L", "1.420.000₫"),
    product_card("oil-car.jpg", "NOVAMOTOR APEX Touring 5W30 1L", "", contact=True),
    product_card("oil-car.jpg", "NOVAMOTOR APEX Touring 5W40 4L", "1.380.000₫"),
    product_card("oil-truck.jpg", "NOVAMOTOR APEX Diesel 5W30 5L", "1.290.000₫"),
    product_card("oil-car.jpg", "NOVAMOTOR ECO Touring 10W40 4L", "890.000₫"),
    product_card("oil-car.jpg", "NOVAMOTOR APEX Touring 0W20 Hybrid 4L", "1.590.000₫", badge=True),
])
danh_sach = f"""
<section class="c-section">
  <div class="c-wrap">
    <p class="p-crumb"><a href="index.html">Trang chủ</a> › <a href="danh-muc.html">Sản phẩm</a> › Dầu nhớt ô tô — xe tải › Động cơ máy xăng</p>
    <div class="p-listing">
      <aside class="p-side">
        <h2>Danh mục sản phẩm</h2>
        <ul>
          <li><a href="danh-sach.html" aria-current="page">Dầu nhớt ô tô — xe tải</a>
            <ul>
              <li><a href="danh-sach.html" aria-current="page">Động cơ máy xăng</a></li>
              <li><a href="danh-sach.html">Động cơ máy dầu</a></li>
              <li><a href="danh-sach.html">Xe tải — máy dầu</a></li>
            </ul>
          </li>
          <li><a href="danh-sach.html">Dầu nhớt mô tô — xe máy</a></li>
          <li><a href="danh-sach.html">Phụ gia — phụ trợ</a></li>
          <li><a href="danh-sach.html">Dầu truyền động / hộp số</a></li>
          <li><a href="danh-sach.html">Dầu thắng</a></li>
          <li><a href="danh-sach.html">Nước làm mát</a></li>
          <li><a href="danh-sach.html">Sản phẩm dịch vụ</a></li>
        </ul>
      </aside>
      <div>
        <h1 class="p-listing-title">Dầu nhớt ô tô — Động cơ máy xăng</h1>
        <div class="p-filters">
          <select aria-label="Lọc theo dòng sản phẩm"><option>Dòng sản phẩm</option><option>APEX Touring</option><option>APEX RS</option><option>ECO Touring</option></select>
          <select aria-label="Lọc theo dung tích"><option>Dung tích</option><option>1L</option><option>4L</option><option>5L</option></select>
          <select aria-label="Sắp xếp"><option>Sắp xếp</option><option>Giá tăng dần</option><option>Giá giảm dần</option><option>Mới nhất</option></select>
        </div>
        <div class="p-grid3">{listing_cards}</div>
        <nav class="p-pager" aria-label="Phân trang"><span aria-current="page">1</span><a href="danh-sach.html">2</a><a href="danh-sach.html" aria-label="Trang sau">›</a></nav>
      </div>
    </div>
  </div>
</section>
"""
(SRC / "danh-sach.html").write_text(
    chrome("Dầu nhớt ô tô — động cơ máy xăng — NOVAMOTOR", "Danh sách dầu nhớt ô tô máy xăng NOVAMOTOR: APEX Touring, APEX RS, ECO Touring — giá tham khảo và thông số đầy đủ.", danh_sach),
    encoding="utf-8",
)

# ---------------------------------------------------------------- san-pham
related = "".join([
    product_card("oil-car.jpg", "NOVAMOTOR APEX Touring 5W30 GT2 1L", "", contact=True),
    product_card("oil-car.jpg", "NOVAMOTOR APEX XP-Turbo 5W30 4L", "1.420.000₫"),
    product_card("oil-truck.jpg", "NOVAMOTOR APEX Diesel Touring 5W30 4L", "1.190.000₫"),
    product_card("oil-car.jpg", "NOVAMOTOR APEX XP-Turbo 5W40 1L", "390.000₫"),
    product_card("oil-car.jpg", "NOVAMOTOR APEX RS 0W30 1L", "1.050.000₫"),
])
san_pham = f"""
<section class="c-section">
  <div class="c-wrap">
    <p class="p-crumb"><a href="index.html">Trang chủ</a> › <a href="danh-muc.html">Dầu nhớt ô tô — xe tải</a> › <a href="danh-sach.html">Động cơ máy xăng</a> › NOVAMOTOR APEX Touring 5W30 GT2 4L</p>
    <div class="p-detail">
      <div>
        <div class="p-detail__main"><img class="js-detail-main" src="assets/images/oil-car.jpg" alt="Chai NOVAMOTOR APEX Touring 5W30 GT2 4L" width="800" height="800"></div>
        <div class="p-detail__thumbs">
          <button type="button" data-src="assets/images/oil-car.jpg" aria-current="true" aria-label="Ảnh 1"><img src="assets/images/oil-car.jpg" alt="" width="800" height="800" loading="lazy"></button>
          <button type="button" data-src="assets/images/garage.jpg" aria-current="false" aria-label="Ảnh 2"><img src="assets/images/garage.jpg" alt="" width="1400" height="665" loading="lazy"></button>
          <button type="button" data-src="assets/images/additives.jpg" aria-current="false" aria-label="Ảnh 3"><img src="assets/images/additives.jpg" alt="" width="800" height="800" loading="lazy"></button>
        </div>
      </div>
      <div>
        <h1>NOVAMOTOR APEX Touring 5W30 GT2 Grand Edition 4L</h1>
        <p class="p-detail__price js-price">1.650.000₫</p>
        <p class="p-detail__short">Dầu động cơ tổng hợp toàn phần đạt chuẩn API SQ Resource-Conserving / ILSAC GF-7A, công nghệ Ester thế hệ mới — bảo vệ động cơ xăng đời mới, kể cả xe hybrid và tăng áp.</p>
        <ul class="p-detail__specs">
          <li>Dầu động cơ cho xe ô tô</li>
          <li>Fully Synthetic — tổng hợp toàn phần</li>
          <li>API SQ / ILSAC GF-7A</li>
          <li>SAE 5W30 — chỉ số độ nhớt 186</li>
          <li>ACEA A5/B5, C2, C3</li>
          <li>Công nghệ Ester Core+</li>
          <li>Dung tích 4L</li>
        </ul>
        <p class="p-detail__label">Dung tích</p>
        <div class="c-pills js-pills">
          <button type="button" aria-pressed="false" data-price="490.000₫">1L</button>
          <button type="button" aria-pressed="true" data-price="1.650.000₫">4L</button>
        </div>
        <div class="p-detail__meta">
          <p><b>Mã sản phẩm:</b> 4001234567890 (mẫu)</p>
          <p><b>Danh mục:</b> Động cơ máy xăng, Động cơ máy dầu</p>
          <p><b>Dòng sản phẩm:</b> APEX Touring (GT Series)</p>
        </div>
        <a class="c-btn c-btn--blue" href="san-pham.html">Xem TDS sản phẩm ↓</a>
        <div class="p-detail__market">
          <h3>Mua lẻ tại website và các sàn TMĐT</h3>
          <div class="c-market">
            <a class="c-market__own" href="lien-he.html">Cửa hàng chính hãng</a>
            <a class="c-market__shopee" href="lien-he.html">Shopee Store</a>
            <a class="c-market__lazada" href="lien-he.html">Lazada Store</a>
            <a class="c-market__tiktok" href="lien-he.html">TikTok Shop</a>
          </div>
        </div>
      </div>
    </div>

    <div class="p-ptabs" data-tabs>
      <div class="p-ptabs__bar" role="tablist" aria-label="Thông tin sản phẩm">
        <button type="button" role="tab" data-tab-btn="desc" aria-selected="true">Mô tả</button>
        <button type="button" role="tab" data-tab-btn="specs" aria-selected="false">Thông tin bổ sung</button>
      </div>
      <div class="p-ptabs__panel" data-tab-panel="desc">
        <p>APEX Touring 5W30 GT2 dùng dầu gốc nhóm III+/IV kết hợp Ester Core+ giúp màng dầu bền ở nhiệt độ cao, giảm ma sát khi khởi động lạnh và kéo dài chu kỳ thay nhớt tới 10.000 km trong điều kiện vận hành thông thường.</p>
        <p>Phù hợp: xe xăng Toyota, Honda, Mazda, Kia, Hyundai đời 2015 trở lên; xe hybrid; xe tăng áp phun xăng trực tiếp (GDI/T-GDI) cần chuẩn ILSAC GF-7A chống LSPI.</p>
      </div>
      <div class="p-ptabs__panel" data-tab-panel="specs" hidden>
        <table class="c-specs">
          <tr><th scope="row">Dung tích</th><td>4L</td></tr>
          <tr><th scope="row">Cấp độ nhớt (SAE)</th><td>5W30</td></tr>
          <tr><th scope="row">Chuẩn hiệu năng</th><td>API SQ, ILSAC GF-7A, ACEA A5/B5 — C2 — C3</td></tr>
          <tr><th scope="row">Chỉ số độ nhớt</th><td>186</td></tr>
          <tr><th scope="row">Xuất xứ</th><td>Nhập khẩu Đức (thông tin mẫu)</td></tr>
        </table>
      </div>
    </div>

    <h2 class="c-h2 u-mt">Sản phẩm tương tự</h2>
    <div class="c-carousel js-carousel">
      <button class="c-carousel__btn c-carousel__btn--prev js-car-prev" type="button" aria-label="Cuộn trái">‹</button>
      <div class="c-carousel__track">{related}</div>
      <button class="c-carousel__btn c-carousel__btn--next js-car-next" type="button" aria-label="Cuộn phải">›</button>
    </div>
  </div>
</section>
"""
(SRC / "san-pham.html").write_text(
    chrome("NOVAMOTOR APEX Touring 5W30 GT2 4L — NOVAMOTOR", "Chi tiết dầu nhớt NOVAMOTOR APEX Touring 5W30 GT2 4L: thông số API SQ, ILSAC GF-7A, công nghệ Ester Core+, mua tại các sàn TMĐT.", san_pham),
    encoding="utf-8",
)

# ---------------------------------------------------------------- dai-ly
dealers = [
    ("hcm", "GARAGE MINH PHÁT", "45 Đường Mẫu, Phường Thảo Điền, TP. Hồ Chí Minh", "090 123 45 67"),
    ("hcm", "AUTO CARE SÀI GÒN", "78 Đường Mẫu, Phường Tăng Nhơn Phú, TP. Hồ Chí Minh", "091 234 56 78"),
    ("hcm", "GARAGE TÂN BÌNH", "12 Đường Mẫu, Phường 4, Quận Tân Bình, TP. Hồ Chí Minh", "092 345 67 89"),
    ("hn", "88AUTO HÀ NỘI", "18 Đường Mẫu, Phường Khương Mai, Hà Nội", "093 456 78 90"),
    ("hn", "GARAGE LONG BIÊN", "66 Đường Mẫu, Quận Long Biên, Hà Nội", "094 567 89 01"),
    ("dn", "AUTO ĐÀ NẴNG", "9 Đường Mẫu, Quận Hải Châu, Đà Nẵng", "095 678 90 12"),
]
dealer_cards = "".join(
    f'<article class="p-dealer js-dealer" data-province="{p}"><h3>{n}</h3><p>📍 {a}</p><p>📞 {ph}</p></article>'
    for p, n, a, ph in dealers
)
dai_ly = f"""
<section class="p-banner">
  <h1>Hệ thống đại lý</h1>
  <p>Mạng lưới gara và cửa hàng uỷ quyền NOVAMOTOR trên toàn quốc — thay nhớt chính hãng, tư vấn đúng chủng loại.</p>
</section>
<section class="c-section">
  <div class="c-wrap">
    <form class="p-dealer-filter js-dealer-filter">
      <select name="province" aria-label="Tỉnh / thành phố">
        <option value="">Tỉnh/Thành phố</option>
        <option value="hcm">TP. Hồ Chí Minh</option>
        <option value="hn">Hà Nội</option>
        <option value="dn">Đà Nẵng</option>
      </select>
      <input type="text" name="q" placeholder="Tìm đại lý…" aria-label="Tìm đại lý">
      <button class="c-btn c-btn--blue" type="submit">Tìm kiếm</button>
    </form>
    <h2 class="c-h2">Danh sách <span class="js-dealer-count">{len(dealers)}</span> đại lý tiêu biểu</h2>
    <div class="p-dealers">{dealer_cards}</div>
    <p class="u-center u-mt u-note">Dữ liệu đại lý là thông tin mẫu — khi tích hợp, danh sách đầy đủ sẽ đồng bộ từ hệ thống quản lý đại lý.</p>
  </div>
</section>
"""
(SRC / "dai-ly.html").write_text(
    chrome("Hệ thống đại lý — NOVAMOTOR", "Danh sách đại lý uỷ quyền NOVAMOTOR toàn quốc: lọc theo tỉnh thành, địa chỉ và số điện thoại gara đối tác.", dai_ly, current=("dai-ly.html", "Hệ thống đại lý")),
    encoding="utf-8",
)

# ---------------------------------------------------------------- tin-tuc
articles = [
    ("08", "Th12", "Sự kiện", "NOVAMOTOR tại Motorsport Zone 2026 — trải nghiệm công nghệ Ester thế hệ mới", "event.jpg", "Gian hàng NOVAMOTOR mang tới khu trải nghiệm thay nhớt trực tiếp, kiểm tra nhớt cũ miễn phí và ra mắt dòng APEX Edition 2026."),
    ("04", "Th12", "Sự kiện", "Khai trương thêm 5 đại lý uỷ quyền tại miền Trung", "garage.jpg", "Hệ thống đại lý NOVAMOTOR mở rộng thêm 5 điểm tại Đà Nẵng, Huế và Quảng Nam, kèm chương trình kiểm tra xe miễn phí tháng khai trương."),
    ("28", "Th11", "Kiến thức", "Phụ gia 50ml và 250ml khác nhau thế nào? Chọn sao cho đúng xe", "additives.jpg", "Dung tích phụ gia quyết định bởi dung tích bình nhiên liệu và mục đích sử dụng — bài viết hướng dẫn cách chọn đúng cho từng dòng xe."),
]
article_html = "".join(
    f'''<article class="p-article">
      <span class="p-article__badge">{d}<small>{m}</small></span>
      <p class="p-article__cat">{c}</p>
      <h2><a href="tin-tuc.html">{t}</a></h2>
      <div class="p-article__row"><img src="assets/images/{img}" alt="{t}" width="800" height="800" loading="lazy">
      <div><p>{e}</p><a class="c-btn c-btn--outline" href="tin-tuc.html">Tiếp tục đọc →</a></div></div>
    </article>'''
    for d, m, c, t, img, e in articles
)
tin_tuc = f"""
<section class="p-banner">
  <h1>Tin tức</h1>
  <p>Sự kiện, kiến thức chọn nhớt và cập nhật từ hệ thống NOVAMOTOR.</p>
</section>
<section class="c-section c-section--soft">
  <div class="c-wrap">
    <div class="p-news-layout">
      <div>{article_html}
        <nav class="p-pager" aria-label="Phân trang tin"><span aria-current="page">1</span><a href="tin-tuc.html">2</a><a href="tin-tuc.html">3</a><a href="tin-tuc.html" aria-label="Trang sau">›</a></nav>
      </div>
      <aside class="p-news-side">
        <div class="p-side"><h2>Tìm kiếm</h2>
          <form class="js-lead"><label class="u-visually-hidden" for="news-q">Từ khoá</label>
          <input id="news-q" type="search" placeholder="Tìm bài viết…">
          </form>
        </div>
        <div class="p-side"><h2>Chuyên mục</h2>
          <ul><li><a href="tin-tuc.html">Kiến thức</a></li><li><a href="tin-tuc.html">Sự kiện</a></li></ul>
        </div>
        <div class="p-side"><h2>Bài viết gần đây</h2>
          <ul class="p-recent">
            <li><a href="tin-tuc.html">NOVAMOTOR tại Motorsport Zone 2026</a><span>08/12/2026</span></li>
            <li><a href="tin-tuc.html">Khai trương 5 đại lý miền Trung</a><span>04/12/2026</span></li>
            <li><a href="tin-tuc.html">Phụ gia 50ml và 250ml khác nhau thế nào?</a><span>28/11/2026</span></li>
            <li><a href="tin-tuc.html">5W30 hay 0W20? Đọc thông số nhớt trong 3 phút</a><span>27/11/2026</span></li>
          </ul>
        </div>
      </aside>
    </div>
  </div>
</section>
"""
(SRC / "tin-tuc.html").write_text(
    chrome("Tin tức — NOVAMOTOR", "Tin tức và kiến thức dầu nhớt NOVAMOTOR: sự kiện triển lãm, hướng dẫn chọn nhớt, cập nhật hệ thống đại lý.", tin_tuc, current=("tin-tuc.html", "Tin tức")),
    encoding="utf-8",
)

# ---------------------------------------------------------------- gioi-thieu
gioi_thieu = """
<section class="c-section">
  <div class="c-wrap">
    <article class="p-article-body">
      <img src="assets/images/garage.jpg" alt="Gara đối tác NOVAMOTOR tại Việt Nam" width="1400" height="665">
      <h1>Nguồn gốc nhớt NOVAMOTOR ở đâu? Có tốt không?</h1>
      <p>NOVAMOTOR là thương hiệu mẫu trong giao diện này, mô phỏng một hãng dầu nhớt châu Âu: thành lập tại Đức, chuyên về dầu động cơ tổng hợp, phụ gia và sản phẩm chăm sóc xe cho cả ô tô, xe tải và xe máy.</p>
      <h2>Một số sản phẩm tiêu biểu</h2>
      <ul>
        <li>APEX Touring — dầu ô tô tổng hợp toàn phần cho xe xăng và hybrid.</li>
        <li>ENDURO 4T — dầu xe máy bền bỉ cho xe số, côn tay và tay ga.</li>
        <li>Phụ gia G-Clean, E-Boost, Ceramic Shield — chăm sóc hệ thống nhiên liệu và động cơ.</li>
      </ul>
      <h2>Một số tiêu chí đánh giá dầu nhớt</h2>
      <p>Khi chọn nhớt, hãy đối chiếu ba nhóm tiêu chí: cấp độ nhớt SAE khuyến nghị trong sổ tay xe, chuẩn hiệu năng API/ACEA/ILSAC, và phê duyệt của hãng xe (OEM approvals) nếu xe còn bảo hành.</p>
      <h2>Công nghệ sản xuất</h2>
      <p>Công nghệ Ester Core+ (tên mẫu) kết hợp dầu gốc tổng hợp với ester giúp màng dầu ổn định ở nhiệt độ cao, giảm bay hơi và bảo vệ bề mặt kim loại khi khởi động lạnh — thời điểm động cơ mòn nhiều nhất.</p>
      <h2>Chất lượng nhớt</h2>
      <p>Một sản phẩm tốt cần công bố đầy đủ bảng thông số kỹ thuật (TDS): độ nhớt động học, chỉ số độ nhớt, điểm chớp cháy, tổng kiềm (TBN) — và nhà phân phối cần có hệ thống đại lý chính hãng để tránh hàng giả.</p>
    </article>
  </div>
</section>
"""
(SRC / "gioi-thieu.html").write_text(
    chrome("Giới thiệu — NOVAMOTOR", "Giới thiệu thương hiệu dầu nhớt NOVAMOTOR (mẫu): nguồn gốc, công nghệ Ester Core+ và tiêu chí đánh giá chất lượng nhớt.", gioi_thieu, current=("gioi-thieu.html", "Giới thiệu")),
    encoding="utf-8",
)

# ---------------------------------------------------------------- lien-he
lien_he = f"""
<section class="p-banner">
  <h1>Liên hệ</h1>
  <p>Kết nối với NOVAMOTOR Việt Nam để được tư vấn sản phẩm và chính sách đại lý.</p>
</section>
<section class="c-section">
  <div class="c-wrap">
    <div class="p-contact-grid">
      <div class="p-contact-block"><span class="p-contact-block__icon">{icon("pin")}</span><h3>Văn phòng đại diện</h3><p>Công ty TNHH NOVAMOTOR Việt Nam (mẫu)<br>123 Đường Mẫu, Phường Mẫu, TP. Hồ Chí Minh<br>Văn phòng: Tầng 2, Toà nhà Mẫu, Quận Mẫu</p></div>
      <div class="p-contact-block"><span class="p-contact-block__icon">{icon("clock")}</span><h3>Thời gian làm việc</h3><p>Thứ hai – Thứ sáu: 8:00 – 17:00<br>Thứ bảy: 8:00 – 12:00<br>Chủ nhật &amp; lễ: nghỉ</p></div>
      <div class="p-contact-block"><span class="p-contact-block__icon">{icon("mail")}</span><h3>Email</h3><p>kinhdoanh@novamotor.example<br>hotro@novamotor.example</p></div>
      <div class="p-contact-block"><span class="p-contact-block__icon">{icon("phone")}</span><h3>Hotline</h3><p>1900 1234<br>(miễn phí, 8:00 – 22:00 hằng ngày)</p></div>
    </div>
    <div class="p-map" role="img" aria-label="Vị trí bản đồ của NOVAMOTOR Việt Nam (khu vực mẫu)">
      <div><b>📍 NOVAMOTOR Việt Nam</b>123 Đường Mẫu, Phường Mẫu, TP. Hồ Chí Minh — khi tích hợp, vị trí này sẽ là bản đồ Google Maps nhúng thật.</div>
    </div>
  </div>
</section>
"""
(SRC / "lien-he.html").write_text(
    chrome("Liên hệ — NOVAMOTOR", "Liên hệ NOVAMOTOR Việt Nam (mẫu): địa chỉ văn phòng, giờ làm việc, email và hotline tư vấn sản phẩm, chính sách đại lý.", lien_he, current=("lien-he.html", "Liên hệ")),
    encoding="utf-8",
)

# ---------------------------------------------------------------- lua-chon
lua_chon = """
<section class="c-section">
  <div class="c-wrap">
    <div class="p-finder">
      <h1 class="c-h2">Lựa chọn sản phẩm cho xe của bạn</h1>
      <p>Nhập tên xe (ví dụ: Camry, Vision, Exciter, Fortuner) — hệ thống gợi ý loại nhớt phù hợp. Dữ liệu demo gồm vài dòng xe phổ biến.</p>
      <input class="js-finder-input" type="text" placeholder="Nhập tên xe (VD: Camry, Vision…)" aria-label="Nhập tên xe của bạn">
      <div class="p-finder__results js-finder-results" aria-live="polite"></div>
    </div>
  </div>
</section>
"""
(SRC / "lua-chon.html").write_text(
    chrome("Lựa chọn sản phẩm theo xe — NOVAMOTOR", "Nhập tên xe để được gợi ý dầu nhớt NOVAMOTOR phù hợp: Camry, Vision, Exciter, Fortuner và nhiều dòng xe khác.", lua_chon, current=("lua-chon.html", "Lựa chọn sản phẩm")),
    encoding="utf-8",
)

print("pages generated")
