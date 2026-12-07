# Sinh các trang con từ chrome (announce + header + dialog + footer) của index.html,
# đồng thời sửa link điều hướng trong index/shop trỏ đúng trang con.
import re, pathlib

SRC = pathlib.Path(__file__).resolve().parent.parent / "src"
index = (SRC / "index.html").read_text(encoding="utf-8")

def fix_links(h: str) -> str:
    repl = [
        ('<li><a href="shop.html">Bộ sưu tập</a></li>', '<li><a href="lookbook.html">Bộ sưu tập</a></li>'),
        ('<li><a href="#cau-chuyen">Về chúng tôi</a></li>', '<li><a href="ve-chung-toi.html">Về chúng tôi</a></li>'),
        ('<li><a href="#cau-chuyen">Về chúng tôi</a></li>', '<li><a href="ve-chung-toi.html">Về chúng tôi</a></li>'),
        ('<a href="shop.html">Giỏ<span', '<a href="gio-hang.html">Giỏ<span'),
        ('<li><a href="#">Trợ giúp</a></li>', '<li><a href="ho-tro.html">Trợ giúp</a></li>'),
        ('<li><a href="#">Đổi trả</a></li>', '<li><a href="ho-tro.html">Đổi trả</a></li>'),
        ('<li><a href="#">Theo dõi đơn hàng</a></li>', '<li><a href="gio-hang.html">Theo dõi đơn hàng</a></li>'),
        ('<li><a href="#">Câu hỏi thường gặp</a></li>', '<li><a href="ho-tro.html">Câu hỏi thường gặp</a></li>'),
        ('<li><a href="#">Email</a></li>', '<li><a href="lien-he.html">Email</a></li>'),
        ('<li><a href="#">Zalo</a></li>', '<li><a href="lien-he.html">Zalo</a></li>'),
        ('<li><a href="#">Messenger</a></li>', '<li><a href="lien-he.html">Messenger</a></li>'),
        ('<li><a href="#cau-chuyen">Chúng tôi là ai?</a></li>', '<li><a href="ve-chung-toi.html">Chúng tôi là ai?</a></li>'),
        ('<li><a href="#">Địa chỉ cửa hàng</a></li>', '<li><a href="lien-he.html">Địa chỉ cửa hàng</a></li>'),
        ('<li><a href="#">Tuyển dụng</a></li>', '<li><a href="ve-chung-toi.html">Tuyển dụng</a></li>'),
        ('<li><a href="#">Hướng dẫn bảo quản</a></li>', '<li><a href="ho-tro.html">Hướng dẫn bảo quản</a></li>'),
        ('<li><a href="#">Cam kết của chúng tôi</a></li>', '<li><a href="ve-chung-toi.html">Cam kết của chúng tôi</a></li>'),
    ]
    for a, b in repl:
        h = h.replace(a, b)
    return h

# Tách chrome từ index
start = index.index('<div class="p-announce">')
end_header = index.index('</dialog>', index.index('data-menu-dialog')) + len('</dialog>')
header_block = index[start:end_header]
footer_start = index.index('<footer class="l-footer">')
footer_block = index[footer_start:index.index('</body>')]
header_block, footer_block = fix_links(header_block), fix_links(footer_block)

CSS_LINKS = """  <!-- CSS:BEGIN (build.mjs thay khối này bằng 1 file style.css khi build dist) -->
  <link rel="stylesheet" href="css/foundation/_order.css">
  <link rel="stylesheet" href="css/foundation/_reset.css">
  <link rel="stylesheet" href="css/foundation/_tokens.css">
  <link rel="stylesheet" href="css/foundation/_fonts.css">
  <link rel="stylesheet" href="css/foundation/_base.css">
  <link rel="stylesheet" href="css/layout/_l-header.css">
  <link rel="stylesheet" href="css/layout/_l-footer.css">
  <link rel="stylesheet" href="css/object/component/_c-components.css">
  <link rel="stylesheet" href="css/object/project/_p-home.css">
  <link rel="stylesheet" href="css/object/project/_p-shop.css">
  <link rel="stylesheet" href="css/object/project/_p-pages.css">
  <link rel="stylesheet" href="css/object/utility/_u-utilities.css">
  <!-- CSS:END -->"""

def page(title: str, desc: str, main: str) -> str:
    return f"""<!doctype html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:type" content="website">
{CSS_LINKS}
  <script type="module" src="js/main.js"></script>
</head>
<body>
  <a class="u-skip-link" href="#main">Bỏ qua tới nội dung chính</a>

{header_block}

{main}

{footer_block}
</body>
</html>
"""

def product_card(img, alt, name, price, colors, badge=""):
    sw = "".join(f'<span class="c-swatch c-swatch--{c}"></span>' for c in colors)
    b = f'<span class="c-product__badge">{badge}</span>' if badge else ""
    return f"""<li class="c-product">
          <div class="c-product__media"><a href="san-pham.html"><img src="assets/images/{img}" alt="{alt}" width="1100" height="1650" loading="lazy" decoding="async"></a>{b}</div>
          <h3 class="c-product__name"><a href="san-pham.html">{name}</a></h3>
          <p class="c-product__price">{price}</p>
          <p class="c-product__colors">{sw} +{len(colors)} màu</p>
          <button type="button" class="c-product__add" data-add-bag>Thêm vào giỏ</button>
        </li>"""

# ---------- TRANG CHI TIẾT SẢN PHẨM ----------
related = "\n        ".join([
    product_card("black-dress.jpg", "Váy midi đen thanh lịch", "Váy midi đen", "1.890.000₫", ["ink", "earth"], "Mới"),
    product_card("editorial-coat.jpg", "Áo khoác dạ dài màu camel", "Áo khoác dạ camel", "3.490.000₫", ["camel", "ink"]),
    product_card("leather-bag.jpg", "Túi xách da nâu quai trên", "Túi da nâu quai trên", "2.790.000₫", ["earth", "ink"], "Sắp về"),
    product_card("scarf.jpg", "Khăn lụa họa tiết đất nung", "Khăn lụa đất nung", "690.000₫", ["earth", "red"]),
])
main_product = f"""<main id="main">
    <nav class="p-breadcrumb" aria-label="Đường dẫn">
      <a href="index.html">Trang chủ</a> / <a href="shop.html">Áo len</a> / <span aria-current="page">Áo len cổ tròn đỏ</span>
    </nav>
    <div class="p-product-detail">
      <div class="p-gallery">
        <div class="p-gallery__main"><img data-gallery-main src="assets/images/hero-main.jpg" alt="Áo len cổ tròn đỏ — ảnh chính" width="1100" height="1650" fetchpriority="high" decoding="async"></div>
        <div class="p-gallery__thumbs">
          <button type="button" class="is-active" data-gallery-thumb="assets/images/hero-main.jpg" aria-label="Xem ảnh 1"><img src="assets/images/hero-main.jpg" alt="" width="1100" height="1650" loading="lazy" decoding="async"></button>
          <button type="button" data-gallery-thumb="assets/images/scarf.jpg" aria-label="Xem ảnh chất liệu"><img src="assets/images/scarf.jpg" alt="" width="1100" height="1650" loading="lazy" decoding="async"></button>
          <button type="button" data-gallery-thumb="assets/images/jewelry.jpg" aria-label="Xem ảnh phối đồ"><img src="assets/images/jewelry.jpg" alt="" width="1100" height="1650" loading="lazy" decoding="async"></button>
        </div>
      </div>
      <div class="p-buy">
        <h1>Áo len cổ tròn đỏ</h1>
        <p class="p-buy__price">1.290.000₫</p>
        <p class="p-buy__rating">★ 4,9 · 32 đánh giá · Đã bán 180+</p>
        <div class="p-buy__group">
          <p class="p-buy__label">Màu sắc</p>
          <div class="p-options" data-option-group>
            <button type="button" class="p-option p-option--swatch c-swatch--red is-active" aria-label="Màu đỏ"></button>
            <button type="button" class="p-option p-option--swatch c-swatch--cobalt" aria-label="Màu xanh cobalt"></button>
            <button type="button" class="p-option p-option--swatch c-swatch--forest" aria-label="Màu xanh lá đậm"></button>
          </div>
        </div>
        <div class="p-buy__group">
          <p class="p-buy__label">Kích cỡ</p>
          <div class="p-options" data-option-group>
            <button type="button" class="p-option">S</button>
            <button type="button" class="p-option is-active">M</button>
            <button type="button" class="p-option">L</button>
          </div>
        </div>
        <div class="p-buy__group">
          <p class="p-buy__label">Số lượng</p>
          <div class="p-qty">
            <button type="button" data-qty-minus aria-label="Giảm số lượng">−</button>
            <output data-qty-out aria-live="polite">1</output>
            <button type="button" data-qty-plus aria-label="Tăng số lượng">+</button>
          </div>
        </div>
        <div class="p-buy__actions">
          <button type="button" class="c-button" data-add-bag>Thêm vào giỏ</button>
          <a class="c-button" href="gio-hang.html">Mua ngay</a>
        </div>
        <ul class="p-buy__usp">
          <li>✓ Đổi trả trong 30 ngày, miễn phí đổi size</li>
          <li>✓ Giao hàng 2–4 ngày làm việc toàn quốc</li>
          <li>✓ Thanh toán COD hoặc chuyển khoản</li>
        </ul>
        <div class="p-accordions">
          <details open>
            <summary>Mô tả sản phẩm</summary>
            <p>Áo len dệt kim họa tiết vặn thừng, phom suông nhẹ, cổ tròn. Thiết kế tại xưởng của Atelier An, hoàn thiện thủ công từng đường viền. Mặc cùng quần da hoặc chân váy đều hợp.</p>
          </details>
          <details>
            <summary>Chất liệu &amp; bảo quản</summary>
            <p>52% len, 48% acrylic. Giặt tay nước lạnh, phơi ngang, không vắt mạnh. Tránh treo móc lâu ngày để giữ phom.</p>
          </details>
          <details>
            <summary>Vận chuyển &amp; đổi trả</summary>
            <p>Giao 2–4 ngày làm việc; miễn phí cho đơn từ 2.000.000₫. Đổi trả trong 30 ngày nếu sản phẩm còn nguyên tem, chưa qua sử dụng.</p>
          </details>
        </div>
      </div>
    </div>
    <section class="p-related" aria-labelledby="related-title">
      <h2 id="related-title">Có thể bạn cũng thích</h2>
      <ul>
        {related}
      </ul>
    </section>
  </main>"""

# ---------- LOOKBOOK ----------
looks = [
    ("editorial-coat.jpg", "Look 01 — Phố cổ", "Áo khoác dạ camel, quần suông be", ""),
    ("hero-main.jpg", "Look 02 — Len đỏ", "Áo len vặn thừng, quần da nâu", ""),
    ("black-dress.jpg", "Look 03 — Tối giản", "Váy midi đen, giày mũi nhọn", ""),
    ("atelier.jpg", "Trong xưởng may", "Nơi mỗi thiết kế được hoàn thiện thủ công", "p-look--wide"),
    ("scarf.jpg", "Look 04 — Khăn lụa", "Khăn lụa đất nung phối áo trắng", ""),
    ("jewelry.jpg", "Look 05 — Trang sức vàng", "Dây chuyền và khuyên tai vàng mảnh", ""),
    ("shoes.jpg", "Look 06 — Giày da", "Giày mũi nhọn da đen", ""),
]
look_html = "\n      ".join(
    f'<article class="p-look {cls}"><figure><img src="assets/images/{img}" alt="{cap}" width="1100" height="1650" loading="lazy" decoding="async"><figcaption><strong>{cap}</strong><span>{sub}</span></figcaption></figure></article>'
    for img, cap, sub, cls in looks)
main_lookbook = f"""<main id="main">
    <section class="p-page-head" aria-labelledby="lb-title">
      <p class="c-eyebrow">Thu Đông 2026</p>
      <h1 id="lb-title">Lookbook</h1>
      <p>Những cách phối đồ từ bộ sưu tập mới — chụp tại xưởng và trên phố, với người mẫu thật của mùa này.</p>
    </section>
    <div class="p-lookbook">
      {look_html}
    </div>
    <section class="p-story">
      <p class="p-story__text">Thấy một set đồ ưng ý?</p>
      <a class="c-button" href="shop.html">Mua theo look</a>
    </section>
  </main>"""

# ---------- VỀ CHÚNG TÔI ----------
main_about = """<main id="main">
    <section class="p-page-head" aria-labelledby="about-title">
      <p class="c-eyebrow">Câu chuyện</p>
      <h1 id="about-title">Về chúng tôi</h1>
      <p>Atelier An là thương hiệu mẫu trong giao diện này — phần nội dung dưới đây là văn bản mẫu để khách thay bằng câu chuyện thật của mình.</p>
    </section>
    <div class="p-about-hero"><img src="assets/images/atelier.jpg" alt="Đôi tay người thợ đang may trong xưởng" width="1100" height="733" fetchpriority="high" decoding="async"></div>
    <div class="p-split">
      <div>
        <h2>Bắt đầu từ một xưởng may nhỏ</h2>
        <p>Năm 2018, chúng tôi bắt đầu với 3 thợ may và một niềm tin đơn giản: quần áo đẹp phải bền, và người mặc phải thấy mình trong đó — không chạy theo mùa vụ chóng vánh.</p>
        <p>Mỗi thiết kế đều được dựng mẫu, mặc thử và chỉnh sửa ngay tại xưởng trước khi đưa vào sản xuất số lượng nhỏ. Sản xuất ít giúp chúng tôi giữ chất lượng và giảm tồn kho lãng phí.</p>
        <p>Hôm nay, Atelier An có 2 cửa hàng và một xưởng may riêng, nhưng quy trình vẫn như ngày đầu: chậm, kỹ và tử tế.</p>
      </div>
      <img src="assets/images/editorial-coat.jpg" alt="Người mẫu mặc áo khoác camel trên phố" width="1100" height="2200" loading="lazy" decoding="async">
    </div>
    <section class="p-values" aria-labelledby="values-title">
      <h2 id="values-title">Ba điều chúng tôi giữ</h2>
      <div class="p-values__grid">
        <article class="p-value"><h3>Chất liệu tử tế</h3><p>Ưu tiên sợi tự nhiên và nhà cung cấp công bố rõ nguồn gốc. Mỗi chất liệu đều có ghi chú bảo quản đi kèm sản phẩm.</p></article>
        <article class="p-value"><h3>May đo tỉ mỉ</h3><p>Đường may kiểm tra hai lượt trước khi đóng gói. Lỗi chỉ thừa, bung nút được sửa miễn phí trọn đời sản phẩm.</p></article>
        <article class="p-value"><h3>Bền lâu theo năm tháng</h3><p>Thiết kế vượt mùa vụ, phom cơ bản dễ phối lại. Chúng tôi nhận sửa chữa để đồ được mặc lâu hơn thay vì bỏ đi.</p></article>
      </div>
    </section>
    <div class="p-numbers">
      <p class="p-number"><strong>2018</strong><span>Năm thành lập</span></p>
      <p class="p-number"><strong>2</strong><span>Cửa hàng</span></p>
      <p class="p-number"><strong>40+</strong><span>Thợ may &amp; nghệ nhân</span></p>
      <p class="p-number"><strong>25.000+</strong><span>Khách hàng thân thiết</span></p>
    </div>
  </main>"""

# ---------- LIÊN HỆ ----------
main_contact = """<main id="main">
    <section class="p-page-head" aria-labelledby="contact-title">
      <p class="c-eyebrow">Chúng tôi luôn lắng nghe</p>
      <h1 id="contact-title">Liên hệ</h1>
      <p>Ghé cửa hàng, gọi điện hoặc để lại lời nhắn — chúng tôi trả lời trong giờ làm việc.</p>
    </section>
    <div class="p-contact">
      <div class="p-contact__info">
        <h2>Thông tin cửa hàng</h2>
        <ul>
          <li><strong>Địa chỉ</strong>123 Đường Mẫu, Phường Bến Nghé, Quận 1, TP. Hồ Chí Minh (địa chỉ mẫu)</li>
          <li><strong>Giờ mở cửa</strong>Thứ 2 – Chủ nhật: 9:00 – 21:00</li>
          <li><strong>Điện thoại / Zalo</strong>0900 000 000 (số mẫu)</li>
          <li><strong>Email</strong>xinchao@atelieran.example</li>
        </ul>
        <div class="p-map" role="img" aria-label="Vị trí bản đồ sẽ được nhúng khi tích hợp">Bản đồ Google Maps sẽ được nhúng tại đây khi tích hợp cho khách</div>
      </div>
      <div class="p-contact__form">
        <h2>Gửi lời nhắn</h2>
        <form class="p-form" action="#" method="get">
          <div><label for="ct-name">Họ tên *</label><input id="ct-name" name="name" type="text" required autocomplete="name"></div>
          <div><label for="ct-email">Email *</label><input id="ct-email" name="email" type="email" required autocomplete="email"></div>
          <div><label for="ct-msg">Nội dung *</label><textarea id="ct-msg" name="message" rows="5" required></textarea></div>
          <button type="button" class="c-button" data-dialog-open="thanks-dialog">Gửi lời nhắn</button>
        </form>
      </div>
    </div>
    <dialog class="c-dialog" id="thanks-dialog" aria-labelledby="thanks-title">
      <div class="c-dialog__inner">
        <button type="button" class="c-dialog__close" data-dialog-close aria-label="Đóng">✕</button>
        <h2 id="thanks-title">Cảm ơn bạn!</h2>
        <p>Đây là biểu mẫu mẫu trong giao diện. Khi tích hợp cho khách, lời nhắn sẽ được gửi về email/Zalo của cửa hàng.</p>
      </div>
    </dialog>
  </main>"""

# ---------- HỖ TRỢ / FAQ ----------
faqs = [
    ("Đổi trả như thế nào?", "Trong 30 ngày kể từ khi nhận hàng, bạn được đổi size hoặc trả hàng nếu sản phẩm còn nguyên tem, chưa qua sử dụng và còn hóa đơn. Đổi size được miễn phí vận chuyển hai chiều."),
    ("Thời gian giao hàng bao lâu?", "Nội thành TP. Hồ Chí Minh: 1–2 ngày làm việc. Các tỉnh khác: 2–4 ngày làm việc. Đơn từ 2.000.000₫ được miễn phí giao hàng toàn quốc."),
    ("Làm sao chọn đúng size?", "Mỗi trang sản phẩm có bảng size theo số đo cơ thể. Nếu phân vân giữa hai size, hãy chọn size lớn hơn cho đồ len và size vừa cho đồ dạ. Đội ngũ tư vấn qua Zalo sẽ giúp bạn đối chiếu số đo."),
    ("Có những hình thức thanh toán nào?", "COD khi nhận hàng, chuyển khoản ngân hàng, hoặc thẻ qua cổng thanh toán khi tích hợp. Mọi giao dịch đều có hóa đơn điện tử gửi qua email."),
    ("Bảo quản đồ len và đồ da ra sao?", "Đồ len: giặt tay nước lạnh, phơi ngang, cất gấp thay vì treo. Đồ da: tránh ẩm, dùng kem dưỡng da 2–3 lần mỗi năm, cất nơi thoáng kèm túi vải."),
    ("Có nhận may đo riêng không?", "Có, với một số mẫu cơ bản tại cửa hàng Quận 1. Thời gian may đo từ 7–10 ngày. Vui lòng đặt lịch trước qua trang Liên hệ."),
]
faq_html = "\n      ".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)
main_faq = f"""<main id="main">
    <section class="p-page-head" aria-labelledby="faq-title">
      <p class="c-eyebrow">Hỗ trợ</p>
      <h1 id="faq-title">Câu hỏi thường gặp</h1>
      <p>Chưa thấy câu trả lời bạn cần? Nhắn cho chúng tôi qua trang <a href="lien-he.html">Liên hệ</a>.</p>
    </section>
    <div class="p-faq">
      {faq_html}
    </div>
  </main>"""

# ---------- GIỎ HÀNG ----------
main_cart = """<main id="main">
    <section class="p-page-head" aria-labelledby="cart-title">
      <p class="c-eyebrow">Đơn của bạn</p>
      <h1 id="cart-title">Giỏ hàng</h1>
    </section>
    <div class="p-cart-empty" data-cart-empty hidden>
      <p>Giỏ hàng đang trống.</p>
      <p><a class="c-button" href="shop.html">Tiếp tục mua sắm</a></p>
    </div>
    <div class="p-cart" data-cart-wrap>
      <div>
        <article class="p-cart-item" data-cart-item data-price="1290000">
          <img src="assets/images/hero-main.jpg" alt="Áo len cổ tròn đỏ" width="1100" height="1650" loading="lazy" decoding="async">
          <div>
            <h2>Áo len cổ tròn đỏ</h2>
            <p class="p-cart-item__meta">Màu: Đỏ · Size: M · 1.290.000₫</p>
            <div class="p-qty">
              <button type="button" data-cart-minus aria-label="Giảm số lượng">−</button>
              <output data-cart-qty aria-live="polite">1</output>
              <button type="button" data-cart-plus aria-label="Tăng số lượng">+</button>
            </div>
            <button type="button" class="p-cart-item__remove" data-cart-remove>Xoá</button>
          </div>
          <p class="p-cart-item__line-total" data-line-total>1.290.000₫</p>
        </article>
        <article class="p-cart-item" data-cart-item data-price="2790000">
          <img src="assets/images/leather-bag.jpg" alt="Túi da nâu quai trên" width="1100" height="2200" loading="lazy" decoding="async">
          <div>
            <h2>Túi da nâu quai trên</h2>
            <p class="p-cart-item__meta">Màu: Nâu · 2.790.000₫</p>
            <div class="p-qty">
              <button type="button" data-cart-minus aria-label="Giảm số lượng">−</button>
              <output data-cart-qty aria-live="polite">1</output>
              <button type="button" data-cart-plus aria-label="Tăng số lượng">+</button>
            </div>
            <button type="button" class="p-cart-item__remove" data-cart-remove>Xoá</button>
          </div>
          <p class="p-cart-item__line-total" data-line-total>2.790.000₫</p>
        </article>
        <p class="p-cart__note"><a href="shop.html">← Tiếp tục mua sắm</a></p>
      </div>
      <aside class="p-cart-summary" aria-labelledby="summary-title">
        <h2 id="summary-title">Tóm tắt đơn</h2>
        <dl>
          <div><dt>Tạm tính</dt><dd data-subtotal>4.080.000₫</dd></div>
          <div><dt>Giao hàng</dt><dd data-ship>Miễn phí</dd></div>
          <div class="p-cart-summary__total"><dt>Tổng cộng</dt><dd data-grand-total>4.080.000₫</dd></div>
        </dl>
        <p class="p-cart__note" data-ship-note>Đơn của bạn được miễn phí giao hàng.</p>
        <button type="button" class="c-button" data-dialog-open="checkout-dialog">Thanh toán</button>
        <p class="p-cart__note">Thanh toán COD hoặc chuyển khoản. Đổi trả 30 ngày.</p>
      </aside>
    </div>
    <dialog class="c-dialog" id="checkout-dialog" aria-labelledby="checkout-title">
      <div class="c-dialog__inner">
        <button type="button" class="c-dialog__close" data-dialog-close aria-label="Đóng">✕</button>
        <h2 id="checkout-title">Bước thanh toán</h2>
        <p>Đây là giao diện mẫu. Khi tích hợp cho khách, bước này nối sang trang thanh toán của WooCommerce hoặc cổng thanh toán đã chọn.</p>
      </div>
    </dialog>
  </main>"""

pages = {
    "san-pham.html": ("Áo len cổ tròn đỏ — Atelier An", "Áo len cổ tròn đỏ dệt kim vặn thừng, phom suông, may tại xưởng Atelier An.", main_product),
    "lookbook.html": ("Lookbook Thu Đông — Atelier An", "Lookbook bộ sưu tập Thu Đông: cách phối đồ len, dạ và da.", main_lookbook),
    "ve-chung-toi.html": ("Về chúng tôi — Atelier An", "Câu chuyện Atelier An: xưởng may nhỏ, chất liệu tử tế, thiết kế bền lâu.", main_about),
    "lien-he.html": ("Liên hệ — Atelier An", "Địa chỉ cửa hàng, giờ mở cửa và biểu mẫu liên hệ Atelier An.", main_contact),
    "ho-tro.html": ("Hỗ trợ & Câu hỏi thường gặp — Atelier An", "Đổi trả, vận chuyển, chọn size, thanh toán và bảo quản sản phẩm.", main_faq),
    "gio-hang.html": ("Giỏ hàng — Atelier An", "Giỏ hàng của bạn tại Atelier An.", main_cart),
}
for fname, (title, desc, main) in pages.items():
    (SRC / fname).write_text(page(title, desc, main), encoding="utf-8")
    print("wrote", fname)

# Sửa link trong index + shop, thêm link css _p-pages vào index (shop đã có qua gen? shop tự chứa khối css riêng)
for fname in ["index.html", "shop.html"]:
    p = SRC / fname
    h = fix_links(p.read_text(encoding="utf-8"))
    if "_p-pages.css" not in h:
        h = h.replace('<link rel="stylesheet" href="css/object/project/_p-shop.css">',
                      '<link rel="stylesheet" href="css/object/project/_p-shop.css">\n  <link rel="stylesheet" href="css/object/project/_p-pages.css">')
    if fname == "index.html":
        h = h.replace('<a class="c-text-link" href="shop.html">Khám phá</a>', '<a class="c-text-link" href="ve-chung-toi.html">Khám phá</a>')
    if fname == "shop.html":
        h = h.replace('<h2 class="c-product__name">', '<h2 class="c-product__name"><a href="san-pham.html">').replace('</h2>', '</a></h2>')
        # không bọc link cho h2 newsletter (có id riêng, không khớp mẫu trên) — kiểm tra an toàn
    p.write_text(h, encoding="utf-8")
    print("patched", fname)
