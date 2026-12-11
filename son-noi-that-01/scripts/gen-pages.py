#!/usr/bin/env python3
"""Generate sub-pages reusing the chrome (utility/header/mega/delivery/search/menu + footer/dialog) from index.html."""
import pathlib

SRC = pathlib.Path(__file__).resolve().parent.parent / "src"
index = (SRC / "index.html").read_text(encoding="utf-8")

head_end = index.index("</head>") + len("</head>")
header_end = index.index("<main>") + len("<main>")
footer_start = index.index("<footer")
HEAD = index[:head_end]
HEADER = index[head_end:header_end]
FOOTER = index[footer_start:]


def chrome(title, desc, main, current=None, tint=False):
    head = HEAD.replace(
        "<title>MÀU NHÀ — Sơn &amp; giấy dán tường cao cấp | 96 màu kể chuyện Việt</title>",
        f"<title>{title}</title>",
    ).replace(
        'content="MÀU NHÀ (thương hiệu mẫu) — sơn và giấy dán tường cao cấp với 96 màu lấy cảm hứng từ đời sống Việt: đặt lon mẫu thử, tư vấn màu, giao hàng toàn quốc."',
        f'content="{desc}"',
    )
    header = HEADER
    if tint:
        header = header.replace("<body>", '<body class="p-tint">', 1)
        # Trang chi tiết màu: bỏ dải giao hàng để vùng đầu trang nhuộm liền một màu
        start = header.index('<div class="l-delivery">')
        end = header.index("</div>", start) + len("</div>")
        header = header[:start] + header[end:]
    if current:
        header = header.replace(
            f'<li><a href="{current[0]}">{current[1]}</a></li>',
            f'<li><a href="{current[0]}" aria-current="page">{current[1]}</a></li>',
            1,
        )
    return head + header + main + "\n</main>\n" + FOOTER


# name, number, hex, group, collection
COLORS = [
    ("Trắng Vôi Cổ", "01", "#E9E2D2", "trang", "co-dien"),
    ("Trắng Sữa Bắp", "02", "#F2EBDD", "trang", "hien-dai"),
    ("Kem Nắng Sớm", "03", "#EFE3CC", "trang", "mua"),
    ("Be Cát Sông Hồng", "04", "#DCC7A8", "trang", "co-dien"),
    ("Trắng Ngọc Trai", "05", "#F4F1E8", "trang", "hien-dai"),
    ("Hồng Phấn Hoa Đào", "11", "#E3B7AC", "do", "mua"),
    ("Đỏ Gạch Bát Tràng", "12", "#B4654A", "do", "co-dien"),
    ("Đỏ Son Mái Ngói", "13", "#9E4A38", "do", "co-dien"),
    ("Hồng Đất Phù Sa", "14", "#C08A72", "do", "hien-dai"),
    ("Vàng Nghệ Chợ Quê", "21", "#D9A441", "vang", "co-dien"),
    ("Vàng Mật Ong Rừng", "22", "#C98F2E", "vang", "mua"),
    ("Vàng Rơm Mùa Gặt", "23", "#E3C878", "vang", "mua"),
    ("Xanh Rêu Sân Đình", "31", "#7C8B6F", "xanh-la", "co-dien"),
    ("Xanh Lá Chuối Non", "32", "#9DB08A", "xanh-la", "mua"),
    ("Xanh Rừng Cúc Phương", "33", "#3E5648", "xanh-la", "hien-dai"),
    ("Xanh Ngọc Hồ Gươm", "34", "#5E7D74", "xanh-la", "hien-dai"),
    ("Xanh Dương Sông Lam", "41", "#6E8CA8", "xanh-duong", "hien-dai"),
    ("Xanh Chàm Thổ Cẩm", "42", "#3E5A78", "xanh-duong", "co-dien"),
    ("Xanh Xám Mưa Phùn", "43", "#8FA3AD", "xanh-duong", "hien-dai"),
    ("Xám Tro Bếp", "51", "#8A8D8B", "xam", "hien-dai"),
    ("Xám Đá Ong", "52", "#6B6F6E", "xam", "co-dien"),
    ("Xám Khói Lam Chiều", "53", "#A8B0B2", "xam", "mua"),
    ("Đen Than Củi", "61", "#2B2D2C", "den", "hien-dai"),
    ("Nâu Đất Đỏ Bazan", "62", "#6E4A3A", "den", "co-dien"),
]

swatches = "".join(
    f'<a class="c-swatch" href="chi-tiet-mau.html" data-group="{g}" data-collection="{c}">'
    f'<span class="c-swatch__chip sw-{n}"></span>'
    f'<span class="c-swatch__name">{name}</span>'
    f'<span class="c-swatch__meta">Số {n} · {hx}</span></a>'
    for name, n, hx, g, c in COLORS
)

chips = "".join(
    f'<button class="c-chip" type="button" data-group="{g}" aria-pressed="false">'
    f'<span class="c-chip__dot dot-{g}"></span>{label}</button>'
    for g, label in [
        ("trang", "Trắng"), ("do", "Đỏ & hồng"), ("vang", "Vàng"),
        ("xanh-la", "Xanh lá"), ("xanh-duong", "Xanh dương"),
        ("xam", "Xám"), ("den", "Đen & nâu"),
    ]
)

# ---------------------------------------------------------------- mau-son
mau_son = f"""
<section class="c-section">
  <div class="c-wrap">
    <p class="c-crumb"><a href="index.html">Trang chủ</a> › Sơn › Bảng màu</p>
    <div class="p-list-head">
      <h1>Bảng màu sơn</h1>
      <p>96 màu lấy cảm hứng từ đời sống Việt — từ trắng vôi cổ đến đỏ gạch Bát Tràng. Đặt lon mẫu thử 100ml để xem màu thật trên tường nhà bạn trước khi quyết định.</p>
    </div>
    <div class="p-toolbar">
      <button class="c-btn c-btn--outline c-btn--sm js-filter-open" type="button">Bộ lọc</button>
      <div class="p-toolbar__right">
        <span class="js-count">Hiển thị 24/96 màu</span>
        <label class="u-visually-hidden" for="sort">Sắp xếp</label>
        <select id="sort"><option>Sắp xếp: Nổi bật</option><option>Tên A–Z</option><option>Số hiệu tăng dần</option></select>
      </div>
    </div>
    <div class="p-swatch-grid js-swatch-grid">{swatches}</div>
    <p class="p-empty js-empty" hidden>Không có màu nào khớp bộ lọc — thử xoá bớt điều kiện nhé.</p>
  </div>
</section>

<div class="c-drawer__scrim js-drawer-scrim"></div>
<aside class="c-drawer js-drawer" aria-label="Bộ lọc màu">
  <div class="c-drawer__head">
    <h2>Bộ lọc</h2>
    <button class="c-drawer__close js-drawer-close" type="button" aria-label="Đóng bộ lọc">×</button>
  </div>
  <div class="c-drawer__body">
    <details class="c-acc" open>
      <summary>Màu</summary>
      <div class="c-acc__body"><div class="c-chips">{chips}</div></div>
    </details>
    <details class="c-acc" open>
      <summary>Bộ sưu tập</summary>
      <div class="c-acc__body">
        <label><input type="checkbox" name="collection" value="co-dien"> Cổ điển Việt</label>
        <label><input type="checkbox" name="collection" value="hien-dai"> Hiện đại</label>
        <label><input type="checkbox" name="collection" value="mua"> Theo mùa</label>
      </div>
    </details>
    <details class="c-acc">
      <summary>Bề mặt</summary>
      <div class="c-acc__body">
        <label><input type="checkbox" name="finish" value="mo-sau"> Mờ sâu</label>
        <label><input type="checkbox" name="finish" value="nhung-mo"> Nhung mờ</label>
        <label><input type="checkbox" name="finish" value="bong-nhe"> Bóng nhẹ</label>
      </div>
    </details>
    <details class="c-acc">
      <summary>Phòng</summary>
      <div class="c-acc__body">
        <label><input type="checkbox" name="room" value="khach"> Phòng khách</label>
        <label><input type="checkbox" name="room" value="ngu"> Phòng ngủ</label>
        <label><input type="checkbox" name="room" value="bep"> Phòng bếp</label>
        <label><input type="checkbox" name="room" value="tam"> Phòng tắm</label>
      </div>
    </details>
  </div>
  <div class="c-drawer__foot">
    <button class="c-btn c-btn--outline js-filter-clear" type="button">Xoá tất cả</button>
    <button class="c-btn c-btn--slate js-filter-apply" type="button">Xem kết quả</button>
  </div>
</aside>
"""
(SRC / "mau-son.html").write_text(
    chrome("Bảng màu sơn 96 sắc — MÀU NHÀ", "Bảng màu sơn MÀU NHÀ: 96 màu kể chuyện Việt, lọc theo nhóm màu và bộ sưu tập, đặt lon mẫu thử 100ml.", mau_son, current=("mau-son.html", "Mẫu thử")),
    encoding="utf-8",
)


def pair_item(cls, name, hx):
    return (f'<a class="p-pair__item" href="chi-tiet-mau.html"><span class="p-pair__chip {cls}"></span>'
            f'<p>{name} <span>{hx}</span></p></a>')


# ---------------------------------------------------------------- chi-tiet-mau
chi_tiet = f"""
<section class="p-tint-hero">
  <div class="c-wrap c-section">
    <p class="c-crumb"><a href="index.html">Trang chủ</a> › <a href="mau-son.html">Sơn</a> › Đỏ &amp; hồng › Đỏ Gạch Bát Tràng</p>
    <div class="p-tint-hero__grid">
      <div>
        <h1>Đỏ Gạch Bát Tràng</h1>
        <p class="p-tint-hero__no">Số 12 · #B4654A</p>
        <p class="p-tint-hero__desc">Sắc đất nung ấm lấy từ những viên gạch làng gốm Bát Tràng — đủ sâu để làm điểm nhấn, đủ dịu để sơn cả căn phòng. Dưới nắng chiều, màu chuyển sang tông mật ong rất riêng.</p>
        <p class="p-tint-hero__desc">Hợp với gỗ tự nhiên, mây tre và ánh sáng vàng. Tránh dùng trong phòng thiếu sáng nếu bạn muốn cảm giác thoáng đãng.</p>
        <a class="c-link" href="cam-hung.html">Đọc thêm câu chuyện màu</a>
      </div>
      <div class="p-order">
        <h2>Đặt hàng</h2>
        <label for="finish">Bề mặt</label>
        <select id="finish">
          <option>Mờ sâu — cho tường phòng khách, phòng ngủ</option>
          <option>Nhung mờ — dễ lau chùi, hợp hành lang</option>
          <option>Bóng nhẹ — cho gỗ, cửa, bếp</option>
        </select>
        <label>Dung tích</label>
        <div class="p-sizes js-sizes">
          <button type="button" aria-pressed="true" data-price="99000">Mẫu thử 100ml<small>99.000₫</small></button>
          <button type="button" aria-pressed="false" data-price="459000">1L<small>459.000₫</small></button>
          <button type="button" aria-pressed="false" data-price="999000">2.5L<small>999.000₫</small></button>
          <button type="button" aria-pressed="false" data-price="1799000">5L<small>1.799.000₫</small></button>
        </div>
        <p class="p-order__price"><span>Tổng cộng</span><b class="js-price">99.000₫</b></p>
        <button class="c-btn c-btn--slate js-dialog-open" type="button">Thêm vào giỏ</button>
        <p class="p-order__note">Miễn phí giao hàng từ 500.000₫ · Đổi trả lon chưa mở trong 30 ngày</p>
      </div>
    </div>
  </div>
</section>

<section class="c-section">
  <div class="c-wrap">
    <h2 class="p-h2">Đỏ Gạch trong không gian thật</h2>
    <p class="p-lede">Cùng một màu, bốn cách ánh sáng kể chuyện khác nhau.</p>
    <div class="p-gallery">
      <div class="p-gallery__main"><img class="js-gallery-main" src="assets/images/gallery-dat-nung.jpg" alt="Góc phòng khách tường Đỏ Gạch Bát Tràng" width="1200" height="1500"></div>
      <div class="p-gallery__thumbs">
        <button type="button" data-src="assets/images/gallery-dat-nung.jpg" aria-current="true" aria-label="Ảnh 1"><img src="assets/images/gallery-dat-nung.jpg" alt="" width="1200" height="1500" loading="lazy"></button>
        <button type="button" data-src="assets/images/hero.jpg" aria-current="false" aria-label="Ảnh 2"><img src="assets/images/hero.jpg" alt="" width="1600" height="1200" loading="lazy"></button>
        <button type="button" data-src="assets/images/mua-thu.jpg" aria-current="false" aria-label="Ảnh 3"><img src="assets/images/mua-thu.jpg" alt="" width="900" height="1125" loading="lazy"></button>
        <button type="button" data-src="assets/images/phong-vang.jpg" aria-current="false" aria-label="Ảnh 4"><img src="assets/images/phong-vang.jpg" alt="" width="1000" height="1250" loading="lazy"></button>
      </div>
    </div>
  </div>
</section>

<section class="c-section c-section--paper">
  <div class="c-wrap">
    <div class="p-split">
      <div class="p-split__media"><span class="c-swatch__chip sw-01"></span></div>
      <div>
        <p class="p-eyebrow">Trắng bổ trợ</p>
        <h2>Trắng Vôi Cổ — Số 01</h2>
        <p>Trần, phào chỉ và cửa sơn Trắng Vôi Cổ sẽ làm Đỏ Gạch Bát Tràng sáng và sạch hơn, đồng thời giữ trọn hơi ấm của sắc đất nung.</p>
        <a class="c-btn c-btn--slate" href="chi-tiet-mau.html">Mua ngay</a>
      </div>
    </div>
  </div>
</section>

<section class="c-section">
  <div class="c-wrap">
    <h2 class="p-h2">Phối màu gợi ý</h2>
    <p class="p-lede">Hai công thức phối màu được chuyên gia MÀU NHÀ kiểm chứng trong không gian thật.</p>
    <div class="p-pair">
      <h3>Ấm áp truyền thống</h3>
      <div class="p-pair__strip">
        {pair_item("sw-12", "Đỏ Gạch Bát Tràng", "#B4654A")}
        {pair_item("sw-01", "Trắng Vôi Cổ", "#E9E2D2")}
        {pair_item("sw-31", "Xanh Rêu Sân Đình", "#7C8B6F")}
      </div>
    </div>
    <div class="p-pair">
      <h3>Tương phản hiện đại</h3>
      <div class="p-pair__strip">
        {pair_item("sw-12", "Đỏ Gạch Bát Tràng", "#B4654A")}
        {pair_item("sw-42", "Xanh Chàm Thổ Cẩm", "#3E5A78")}
        {pair_item("sw-23", "Vàng Rơm Mùa Gặt", "#E3C878")}
      </div>
    </div>

    <h2 class="p-h2 u-mt">So sánh màu</h2>
    <p class="p-lede">Đặt các sắc đỏ cạnh nhau để thấy khác biệt trước khi đặt mẫu thử.</p>
    <div class="p-compare">
      <a class="c-swatch p-compare__item" href="chi-tiet-mau.html"><span class="c-swatch__chip sw-12"></span><span class="c-swatch__name">Đỏ Gạch Bát Tràng</span><span class="c-swatch__meta">Số 12</span></a>
      <a class="c-swatch p-compare__item" href="chi-tiet-mau.html"><span class="c-swatch__chip sw-13"></span><span class="c-swatch__name">Đỏ Son Mái Ngói</span><span class="c-swatch__meta">Số 13</span></a>
      <a class="c-swatch p-compare__item" href="chi-tiet-mau.html"><span class="c-swatch__chip sw-14"></span><span class="c-swatch__name">Hồng Đất Phù Sa</span><span class="c-swatch__meta">Số 14</span></a>
      <button class="p-compare__add js-dialog-open" type="button">+ Thêm màu để so sánh</button>
    </div>
  </div>
</section>
"""
(SRC / "chi-tiet-mau.html").write_text(
    chrome("Đỏ Gạch Bát Tràng — Số 12 | MÀU NHÀ", "Sơn Đỏ Gạch Bát Tràng Số 12 của MÀU NHÀ: chọn bề mặt và dung tích, xem phối màu gợi ý, đặt lon mẫu thử 99.000₫.", chi_tiet, tint=True),
    encoding="utf-8",
)

# ---------------------------------------------------------------- cam-hung
rooms = [
    ("gallery-dat-nung.jpg", "Phòng khách tường Đỏ Gạch Bát Tràng", "Tường <b>Đỏ Gạch Bát Tràng</b> · Trần <b>Trắng Vôi Cổ</b> · Viền <b>Trắng Ngọc Trai</b>", 1200, 1500),
    ("phong-trung-tinh.jpg", "Phòng khách trung tính sáng", "Tường <b>Trắng Sữa Bắp</b> · Trần <b>Trắng Ngọc Trai</b> · Viền <b>Be Cát Sông Hồng</b>", 1200, 1500),
    ("phong-vang.jpg", "Phòng ăn vàng nghệ", "Tường <b>Vàng Nghệ Chợ Quê</b> · Trần <b>Kem Nắng Sớm</b> · Viền <b>Nâu Đất Đỏ Bazan</b>", 1000, 1250),
    ("phong-xanh-xam.jpg", "Phòng ngủ xanh xám", "Tường &amp; trần <b>Xanh Xám Mưa Phùn</b> · Viền <b>Trắng Vôi Cổ</b>", 1200, 1500),
]
room_html = "".join(
    f'<figure class="p-room"><img src="assets/images/{img}" alt="{alt}" width="{w}" height="{h}" loading="lazy">'
    f'<figcaption>{cap}</figcaption></figure>'
    for img, alt, cap, w, h in rooms
)
dots = "".join(
    f'<button type="button" aria-label="Tới ảnh {i+1}" aria-current="{"true" if i == 0 else "false"}"></button>'
    for i in range(len(rooms))
)
cam_hung = f"""
<section class="c-section">
  <div class="c-wrap">
    <p class="c-crumb"><a href="index.html">Trang chủ</a> › Cảm hứng › Phòng khách</p>
    <h1 class="p-h2">Cảm hứng phòng khách</h1>
    <p class="p-lede">Bốn phòng khách, bốn tâm trạng — vuốt để xem màu tường, trần và viền của từng không gian.</p>
  </div>
  <div class="p-rooms">
    <div class="p-rooms__track js-rooms-track">{room_html}</div>
    <div class="p-rooms__nav">
      <button class="c-arrow js-rooms-prev" type="button" aria-label="Ảnh trước">‹</button>
      <button class="c-arrow js-rooms-next" type="button" aria-label="Ảnh sau">›</button>
    </div>
    <div class="p-dots js-rooms-dots">{dots}</div>
  </div>
</section>

<section class="c-section c-section--paper">
  <div class="c-wrap">
    <div class="p-split">
      <div class="p-split__media"><img src="assets/images/mua-thu.jpg" alt="Hành lang hồng đất ấm" width="900" height="1125" loading="lazy"></div>
      <div>
        <p class="p-eyebrow">Hành lang</p>
        <h2>Ấn tượng đầu tiên bắt đầu từ hành lang</h2>
        <p>Hồng Đất Phù Sa biến lối vào hẹp thành một khoảng chuyển tiếp ấm áp, dẫn mắt vào phòng khách mà không cần tranh treo tường.</p>
        <a class="c-link" href="mau-son.html">Xem màu Hồng Đất Phù Sa</a>
      </div>
    </div>
  </div>
</section>

<section class="c-section">
  <div class="c-wrap">
    <div class="p-split p-split--flip">
      <div class="p-split__media"><img src="assets/images/mua-dong.jpg" alt="Phòng đọc xanh rừng sâu" width="900" height="1125" loading="lazy"></div>
      <div>
        <p class="p-eyebrow">Góc đọc sách</p>
        <h2>Xanh sâu cho những buổi tối dài</h2>
        <p>Sơn cả kệ sách cùng màu Xanh Rừng Cúc Phương với tường — thủ pháp khiến đồ nội thất "tan" vào nền, căn phòng trông rộng và tĩnh hơn.</p>
        <a class="c-link" href="mau-son.html">Xem màu Xanh Rừng</a>
      </div>
    </div>
  </div>
</section>
"""
(SRC / "cam-hung.html").write_text(
    chrome("Cảm hứng phòng khách — MÀU NHÀ", "Cảm hứng sơn phòng khách MÀU NHÀ: xem màu tường, trần, viền của từng không gian và cách phối màu theo phòng.", cam_hung),
    encoding="utf-8",
)

# ---------------------------------------------------------------- tu-van-mau
tu_van = """
<section class="c-section">
  <div class="c-wrap">
    <div class="p-split">
      <div>
        <p class="p-eyebrow">Tư vấn màu</p>
        <h1 class="p-h2">Chọn màu cùng chuyên gia</h1>
        <p>Một giờ với chuyên gia màu của MÀU NHÀ có thể tiết kiệm cho bạn nhiều tuần phân vân — và tránh được lần sơn lại tốn kém nhất: sơn sai màu.</p>
        <a class="c-btn c-btn--slate" href="#goi-tu-van">Xem các gói tư vấn</a>
      </div>
      <div class="p-split__media"><img src="assets/images/tu-van.jpg" alt="Chuyên gia tư vấn sắp xếp thẻ màu và mẫu vải" width="1200" height="1500"></div>
    </div>
  </div>
</section>

<section class="c-section c-section--paper" id="goi-tu-van">
  <div class="c-wrap">
    <h2 class="p-h2">Ba cách bắt đầu</h2>
    <p class="p-lede">Mọi gói đều kèm bảng màu giấy gửi tận nhà và bản tóm tắt phối màu sau buổi tư vấn.</p>
    <div class="p-plans">
      <article class="p-plan">
        <img src="assets/images/tu-van.jpg" alt="Tư vấn màu trực tuyến qua thẻ màu" width="1200" height="1500" loading="lazy">
        <div class="p-plan__body">
          <h3>Tư vấn Online</h3>
          <p class="p-plan__price">499.000₫ / 60 phút</p>
          <ul>
            <li>Video call cùng chuyên gia màu</li>
            <li>Xem trước ảnh phòng của bạn</li>
            <li>Bảng phối màu 3 phương án</li>
            <li>Hoàn phí khi mua sơn từ 5L</li>
          </ul>
          <button class="c-btn c-btn--slate js-dialog-open" type="button">Đặt lịch Online</button>
        </div>
      </article>
      <article class="p-plan">
        <img src="assets/images/gallery-dat-nung.jpg" alt="Tư vấn màu tại nhà trong phòng khách" width="1200" height="1500" loading="lazy">
        <div class="p-plan__body">
          <h3>Tư vấn Tại nhà</h3>
          <p class="p-plan__price">999.000₫ / 90 phút</p>
          <ul>
            <li>Chuyên gia đến tận nơi, đo sáng từng phòng</li>
            <li>Thử màu trực tiếp trên tường</li>
            <li>Kế hoạch màu cho toàn bộ nhà</li>
            <li>Hoàn phí khi mua sơn từ 10L</li>
          </ul>
          <button class="c-btn c-btn--slate js-dialog-open" type="button">Đặt lịch Tại nhà</button>
        </div>
      </article>
      <article class="p-plan">
        <img src="assets/images/the-son.jpg" alt="Thử sơn tại cửa hàng" width="900" height="1600" loading="lazy">
        <div class="p-plan__body">
          <h3>Tư vấn Tại cửa hàng</h3>
          <p class="p-plan__price">999.000₫ / 90 phút</p>
          <ul>
            <li>Phòng thử màu ánh sáng chuẩn</li>
            <li>So sánh trực tiếp 96 màu</li>
            <li>Mang về 3 lon mẫu thử miễn phí</li>
            <li>Hoàn phí khi mua sơn từ 10L</li>
          </ul>
          <button class="c-btn c-btn--slate js-dialog-open" type="button">Đặt lịch Tại cửa hàng</button>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="c-section">
  <div class="c-wrap">
    <h2 class="p-h2">Cách thức hoạt động</h2>
    <p class="p-lede">Ba bước đơn giản từ lúc đặt lịch đến khi cầm lon sơn đúng màu.</p>
    <div class="p-steps">
      <div class="p-step"><span class="p-step__no">01</span><h3>Chia sẻ không gian</h3><p>Gửi ảnh phòng, hướng nắng và phong cách bạn thích — hoặc để chuyên gia đến xem trực tiếp.</p></div>
      <div class="p-step"><span class="p-step__no">02</span><h3>Thử màu thật</h3><p>Nhận lon mẫu thử và sơn thử một mảng tường, quan sát màu qua các thời điểm trong ngày.</p></div>
      <div class="p-step"><span class="p-step__no">03</span><h3>Chốt &amp; thi công</h3><p>Chốt bảng phối màu cuối, MÀU NHÀ giao sơn tận nơi và giới thiệu đội thợ đối tác nếu bạn cần.</p></div>
    </div>
  </div>
</section>

<section class="c-section c-section--paper">
  <div class="c-wrap">
    <h2 class="p-h2 u-center">Câu hỏi thường gặp</h2>
    <div class="c-faq">
      <details class="c-acc"><summary>Phí tư vấn có được hoàn lại không?</summary><div class="c-acc__body"><p>Có. Phí tư vấn Online được hoàn khi bạn mua từ 5L sơn; gói Tại nhà và Tại cửa hàng hoàn khi mua từ 10L, áp dụng trong 60 ngày sau buổi tư vấn.</p></div></details>
      <details class="c-acc"><summary>Tôi cần chuẩn bị gì trước buổi tư vấn?</summary><div class="c-acc__body"><p>Ảnh chụp các phòng vào ban ngày, kích thước ước lượng và vài hình ảnh phong cách bạn yêu thích. Nếu tư vấn tại nhà, chỉ cần bạn có mặt — chuyên gia mang theo bảng màu lớn.</p></div></details>
      <details class="c-acc"><summary>Lon mẫu thử dùng được bao lâu?</summary><div class="c-acc__body"><p>Lon 100ml sơn thử được khoảng 1m² tường hai lớp — đủ để đánh giá màu thật dưới ánh sáng nhà bạn trong vài ngày.</p></div></details>
      <details class="c-acc"><summary>MÀU NHÀ có thi công sơn không?</summary><div class="c-acc__body"><p>MÀU NHÀ không trực tiếp thi công nhưng giới thiệu đội thợ đối tác đã được đào tạo về bề mặt sơn của hãng, kèm bảo hành thi công 12 tháng.</p></div></details>
    </div>
  </div>
</section>
"""
(SRC / "tu-van-mau.html").write_text(
    chrome("Tư vấn màu — MÀU NHÀ", "Dịch vụ tư vấn màu MÀU NHÀ: Online 499.000₫, tại nhà và tại cửa hàng 999.000₫, hoàn phí khi mua sơn.", tu_van, current=("tu-van-mau.html", "Tư vấn màu")),
    encoding="utf-8",
)

# ---------------------------------------------------------------- gio-hang
gio_hang = """
<section class="c-section">
  <div class="c-wrap">
    <p class="c-crumb"><a href="index.html">Trang chủ</a> › Giỏ hàng</p>
    <h1 class="p-h2">Giỏ hàng của bạn</h1>
    <p class="p-lede">Kiểm tra lại màu, bề mặt và dung tích trước khi thanh toán.</p>
    <div class="p-cart">
      <div class="js-cart-list">
        <article class="p-cart__item" data-price="99000">
          <span class="p-cart__chip sw-12"></span>
          <div>
            <h3>Đỏ Gạch Bát Tràng — Số 12</h3>
            <p>Mờ sâu · Lon mẫu thử 100ml · 99.000₫</p>
            <span class="p-qty">
              <button class="js-qty-minus" type="button" aria-label="Giảm số lượng">−</button>
              <output aria-label="Số lượng">2</output>
              <button class="js-qty-plus" type="button" aria-label="Tăng số lượng">+</button>
            </span>
          </div>
          <div class="p-cart__side">
            <span class="p-cart__line">198.000₫</span>
            <button class="p-cart__remove js-remove" type="button">Xoá</button>
          </div>
        </article>
        <article class="p-cart__item" data-price="999000">
          <span class="p-cart__chip sw-01"></span>
          <div>
            <h3>Trắng Vôi Cổ — Số 01</h3>
            <p>Nhung mờ · 2.5L · 999.000₫</p>
            <span class="p-qty">
              <button class="js-qty-minus" type="button" aria-label="Giảm số lượng">−</button>
              <output aria-label="Số lượng">1</output>
              <button class="js-qty-plus" type="button" aria-label="Tăng số lượng">+</button>
            </span>
          </div>
          <div class="p-cart__side">
            <span class="p-cart__line">999.000₫</span>
            <button class="p-cart__remove js-remove" type="button">Xoá</button>
          </div>
        </article>
        <p class="p-empty js-cart-empty" hidden>Giỏ hàng đang trống — <a href="mau-son.html">khám phá bảng màu</a> để bắt đầu.</p>
      </div>
      <aside class="p-summary">
        <h2>Tóm tắt đơn hàng</h2>
        <dl>
          <div><dt>Tạm tính</dt><dd class="js-subtotal">1.197.000₫</dd></div>
          <div><dt>Giao hàng</dt><dd class="js-shipping">Miễn phí</dd></div>
          <div class="p-summary__total"><dt>Tổng cộng</dt><dd class="js-total">1.197.000₫</dd></div>
        </dl>
        <button class="c-btn c-btn--slate js-dialog-open" type="button">Thanh toán</button>
        <p class="p-summary__note">Miễn phí giao hàng cho đơn từ 500.000₫ · Đổi trả lon chưa mở trong 30 ngày</p>
      </aside>
    </div>
  </div>
</section>
"""
(SRC / "gio-hang.html").write_text(
    chrome("Giỏ hàng — MÀU NHÀ", "Giỏ hàng MÀU NHÀ: kiểm tra màu sơn, bề mặt, dung tích và tổng tiền trước khi thanh toán.", gio_hang),
    encoding="utf-8",
)

print("pages generated")
