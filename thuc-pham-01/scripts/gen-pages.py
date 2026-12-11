#!/usr/bin/env python3
"""Generate sub-pages reusing the chrome (topstrip/header/drawers + dialogs) from index.html."""
import pathlib

SRC = pathlib.Path(__file__).resolve().parent.parent / "src"
index = (SRC / "index.html").read_text(encoding="utf-8")

head_end = index.index("</head>") + len("</head>")
header_end = index.index("<main>") + len("<main>")
tail_start = index.index('<dialog class="c-dialog js-book-dialog"')
HEAD = index[:head_end]
HEADER = index[head_end:header_end]
TAIL = index[tail_start:]

FOOTER = """
<footer class="l-footer">
  <p class="l-footer__logo">MÙA ✳</p>
  <nav aria-label="Trang con">
    <a href="index.html">Trang chủ</a>
    <a href="thuc-don.html">Thực đơn</a>
    <a href="dat-ban.html">Đặt bàn</a>
    <a href="ve-nha-hang.html">Về nhà hàng</a>
    <a href="lien-he.html">Liên hệ</a>
  </nav>
  <p>12 Đường Mẫu, Phường Bến Nghé, Quận 1, TP. Hồ Chí Minh<br>
  MÙA — giao diện mẫu thuộc kho giao diện. Nội dung là dữ liệu mẫu.</p>
</footer>
"""


def chrome(title, desc, main):
    head = HEAD.replace(
        "<title>MÙA — Nhà hàng bếp theo mùa tại TP.HCM</title>",
        f"<title>{title}</title>",
    ).replace(
        'content="MÙA (nhà hàng mẫu) — bếp theo mùa tại TP.HCM: thực đơn set trưa và tối thay đổi theo chợ mỗi ngày, đặt bàn trước 21 ngày, ghép rượu theo món."',
        f'content="{desc}"',
    )
    header = HEADER
    for anchor in ("gioi-thieu", "thuc-don", "lien-he-dat-ban", "gio-mo-cua", "doi-tac"):
        header = header.replace(f'href="#{anchor}"', f'href="index.html#{anchor}"')
    return head + header + main + "\n</main>\n" + FOOTER + TAIL


def menu_rows(rows):
    items = "".join(
        f'<li><span class="c-menu__name">{n}</span><span class="c-menu__price">{p}</span></li>'
        for n, p in rows
    )
    return f'<ul class="c-menu">{items}</ul>'


# ---------------------------------------------------------------- thuc-don
thuc_don = f"""
<section class="p-page">
  <div class="p-narrow">
    <p class="c-mark" aria-hidden="true">✳</p>
    <h1 class="c-sectitle">Thực đơn</h1>
    <p>Thực đơn dưới đây là một ngày mẫu của mùa này. Bếp viết lại thực đơn mỗi sáng tuỳ chợ; cấu trúc set và mức giá giữ nguyên quanh năm.</p>

    <div class="p-menu-group">
      <h2 class="c-grouptitle">Bữa trưa</h2>
      {menu_rows([
        ("Set 5 món — rau vườn, cá theo ngày, thịt, cơm niêu, tráng miệng", "850.000"),
        ("Ghép rượu theo món (4 ly)", "600.000"),
        ("Ghép trà & nước lên men không cồn", "350.000"),
      ])}
    </div>

    <div class="p-menu-group">
      <h2 class="c-grouptitle">Bữa tối</h2>
      {menu_rows([
        ("Set 7 món — khai vị, hai món rau, hải sản, thịt, cơm, tráng miệng", "1.350.000"),
        ("Ghép rượu theo món (6 ly)", "750.000"),
        ("Ghép trà & nước lên men không cồn", "450.000"),
      ])}
    </div>

    <img class="p-page__img" src="assets/images/mon-xanh.jpg" alt="Rau xanh theo mùa trên đĩa gốm tối" width="900" height="1125" loading="lazy">

    <div class="p-menu-group">
      <h2 class="c-grouptitle">Món lẻ tại quầy</h2>
      {menu_rows([
        ("Bánh mì nướng than, bơ muối tre", "120.000"),
        ("Trứng ngâm nước mắm, hành phi", "150.000"),
        ("Gỏi rau vườn, đậu phộng rang", "180.000"),
        ("Cháo trắng, cá kho tộ nhỏ", "220.000"),
        ("Kem dừa sáp, muối ớt xanh", "160.000"),
      ])}
    </div>

    <p>Ăn chay, không gluten hoặc dị ứng: báo khi đặt bàn, bếp chuẩn bị set riêng cùng mức giá. Giá chưa gồm 5% phí phục vụ.</p>
    <p class="u-center u-mt"><button class="c-btn c-btn--black js-open-book" type="button">Đặt bàn</button></p>
  </div>
</section>
"""
(SRC / "thuc-don.html").write_text(
    chrome("Thực đơn — MÙA", "Thực đơn MÙA (mẫu): set trưa 5 món 850.000, set tối 7 món 1.350.000, ghép rượu theo món và món lẻ tại quầy.", thuc_don),
    encoding="utf-8",
)

# ---------------------------------------------------------------- dat-ban
dat_ban = """
<section class="p-page">
  <div class="p-narrow">
    <p class="c-mark" aria-hidden="true">✳</p>
    <h1 class="c-sectitle">Đặt bàn</h1>
    <p>Chúng tôi mở đặt bàn vào 10h sáng hằng ngày, cho 21 ngày tiếp theo. Mỗi buổi phục vụ tối đa 24 khách; bàn từ 5 khách trở lên vui lòng viết thư tới <a class="c-ulink" href="mailto:datban@mua.example">datban@mua.example</a>.</p>
    <p>Huỷ bàn miễn phí trước 24 giờ. Đến trễ quá 15 phút, bàn sẽ được nhường cho khách trong danh sách chờ.</p>
    <form class="js-book u-mt">
      <div class="c-form-grid">
        <div class="c-field"><label for="db-date">Ngày</label><input id="db-date" name="date" type="date" required></div>
        <div class="c-field"><label for="db-time">Giờ</label>
          <select id="db-time" name="time" required>
            <option value="">Chọn giờ</option>
            <option>12h15</option><option>12h45</option><option>13h15</option>
            <option>19h30</option><option>20h00</option><option>20h30</option>
          </select>
        </div>
        <div class="c-field"><label for="db-guests">Số khách</label>
          <select id="db-guests" name="guests" required>
            <option value="">Chọn số khách</option>
            <option>1 khách</option><option>2 khách</option><option>3 khách</option><option>4 khách</option>
          </select>
        </div>
        <div class="c-field"><label for="db-name">Tên</label><input id="db-name" name="name" type="text" required autocomplete="name"></div>
      </div>
      <div class="c-field"><label for="db-phone">Số điện thoại</label><input id="db-phone" name="phone" type="tel" required autocomplete="tel"></div>
      <div class="c-field"><label for="db-note">Ghi chú (dị ứng, ăn chay, dịp đặc biệt…)</label><textarea id="db-note" name="note"></textarea></div>
      <button class="c-btn c-btn--black c-btn--wide" type="submit">Gửi yêu cầu đặt bàn</button>
    </form>
    <p class="p-gift">Tặng một bữa tối tại MÙA — <a class="c-ulink" href="dat-ban.html">thẻ quà tặng</a> có giá trị 12 tháng.</p>
  </div>
</section>
"""
(SRC / "dat-ban.html").write_text(
    chrome("Đặt bàn — MÙA", "Đặt bàn tại MÙA (mẫu): mở đặt bàn 10h hằng ngày cho 21 ngày tới, tối đa 24 khách mỗi buổi, huỷ miễn phí trước 24 giờ.", dat_ban),
    encoding="utf-8",
)

# ---------------------------------------------------------------- ve-nha-hang
ve_nha_hang = """
<section class="p-page">
  <div class="p-narrow">
    <p class="c-mark" aria-hidden="true">✳</p>
    <h1 class="c-sectitle">Về nhà hàng</h1>
    <p>MÙA bắt đầu từ một câu hỏi đơn giản: nếu chỉ nấu những gì chợ sáng nay có, bữa ăn sẽ thế nào? Bếp trưởng của chúng tôi — người từng đứng bếp ở hai nhà hàng tại Paris và một quán nhỏ ở Đà Lạt — chọn cách làm việc không thực đơn cố định, không kho đông lớn, không nguyên liệu trái mùa.</p>
    <img class="p-page__img p-page__img--bw" src="assets/images/noi-that-den.jpg" alt="Quầy bếp mở trong ảnh đen trắng" width="1200" height="900" loading="lazy">
    <p>Mỗi sáng, bếp đi chợ lúc 5h, viết thực đơn trên một tờ giấy, rồi nấu đúng tờ giấy đó. Rau hết mùa thì món biến mất. Cá không về thì set đổi. Sự không chắc chắn ấy là một phần của bữa ăn — và là lý do khách quay lại.</p>
    <p class="p-quote">“Mùa nào thức nấy không phải khẩu hiệu. Nó là lịch làm việc.”</p>
    <p>Không gian 24 chỗ ngồi được giữ tối giản có chủ ý: tường trắng, bàn gỗ, ghế đen, không nhạc nền lớn. Thứ duy nhất thay đổi theo ngày là ánh sáng và mùi bếp.</p>
    <img class="p-page__img" src="assets/images/noi-that-sang.jpg" alt="Không gian nhà hàng sáng với bàn gỗ và ghế đen" width="1200" height="900" loading="lazy">
    <p>Chúng tôi làm việc với khoảng năm mươi nông trại, nhà làm rượu và nghệ nhân nhỏ khắp Việt Nam — danh sách đầy đủ nằm ở cuối trang chủ. Khi một đối tác ngừng sản xuất, món ăn liên quan cũng ngừng theo.</p>
    <p class="u-center u-mt"><a class="c-btn c-btn--ghost" href="thuc-don.html">Xem thực đơn</a></p>
  </div>
</section>
"""
(SRC / "ve-nha-hang.html").write_text(
    chrome("Về nhà hàng — MÙA", "Câu chuyện MÙA (mẫu): bếp trưởng, triết lý nấu theo chợ mỗi sáng, không thực đơn cố định, 24 chỗ ngồi tại TP.HCM.", ve_nha_hang),
    encoding="utf-8",
)

# ---------------------------------------------------------------- lien-he
lien_he = """
<section class="p-page">
  <div class="p-narrow">
    <p class="c-mark" aria-hidden="true">✳</p>
    <h1 class="c-sectitle">Liên hệ</h1>
    <p class="p-contact-lines">
      <a class="c-ulink" href="#">12 Đường Mẫu, Phường Bến Nghé, Quận 1, TP. Hồ Chí Minh</a><br>
      thứ hai — thứ sáu · 12h15 – 14h00 và 19h30 – 23h00<br>
      nghỉ thứ bảy – chủ nhật
    </p>
    <p class="p-contact-lines u-mt">
      Đặt bàn: <a class="c-ulink" href="mailto:datban@mua.example">datban@mua.example</a><br>
      Báo chí: <a class="c-ulink" href="mailto:baochi@mua.example">baochi@mua.example</a><br>
      Tuyển dụng: <a class="c-ulink" href="mailto:tuyendung@mua.example">tuyendung@mua.example</a><br>
      <a class="c-ulink" href="#">Instagram</a>
    </p>
    <div class="p-map" role="img" aria-label="Vị trí bản đồ của nhà hàng MÙA (khu vực mẫu)">
      <div><b>MÙA ✳</b>12 Đường Mẫu, Phường Bến Nghé, Quận 1, TP. Hồ Chí Minh<br>Khi tích hợp, vị trí này sẽ là bản đồ nhúng thật.</div>
    </div>
    <p class="u-center u-mt"><button class="c-btn c-btn--black js-open-book" type="button">Đặt bàn</button></p>
  </div>
</section>
"""
(SRC / "lien-he.html").write_text(
    chrome("Liên hệ — MÙA", "Liên hệ nhà hàng MÙA (mẫu): địa chỉ Quận 1 TP.HCM, giờ mở cửa, email đặt bàn, báo chí và tuyển dụng.", lien_he),
    encoding="utf-8",
)

print("pages generated")
