#!/usr/bin/env python3
"""Sinh 4 trang con dùng chung chrome (header/menu + footer/dialog) từ index.html."""
import pathlib

SRC = pathlib.Path(__file__).resolve().parent.parent / "src"
index = (SRC / "index.html").read_text(encoding="utf-8")

head_end = index.index("</head>") + len("</head>")
header_end = index.index("<main>") + len("<main>")
footer_start = index.index("<footer")
HEAD = index[:head_end]
HEADER = index[head_end:header_end]
FOOTER = index[footer_start:]

INDEX_TITLE = "TRỤC Studio — Studio làm mới cách nhìn | Nhận diện, Web, Đồ họa, Phim"
INDEX_DESC = "TRỤC Studio (thương hiệu mẫu) — studio sáng tạo tối giản: nhận diện thương hiệu, website, đồ họa và phim. Xem dự án theo ba chế độ Chữ, Hình, Người."


def chrome(title, desc, main, current=None, body_class=""):
    head = HEAD.replace(INDEX_TITLE, title).replace(INDEX_DESC, desc)
    header = HEADER
    if body_class:
        header = header.replace("<body>", f'<body class="{body_class}">', 1)
    if current and current != "index.html":
        header = header.replace(
            '<li><a href="index.html" aria-current="page">Dự án</a></li>',
            '<li><a href="index.html">Dự án</a></li>', 1)
        header = header.replace(
            f'<li><a href="{current}">',
            f'<li><a href="{current}" aria-current="page">', 1)
    return head + header + main + "\n</main>\n\n" + FOOTER


def tile(img, name, client, w=900, h=1050):
    return (
        f'<a class="p-tile p-tile--v" href="du-an-chi-tiet.html">'
        f'<img src="assets/images/{img}" alt="{name}" width="{w}" height="{h}" loading="lazy">'
        f'<span class="p-tile__cap"><span class="p-tile__name">{name}</span>'
        f'<span class="p-tile__client">{client}</span></span></a>'
    )


# ---------------------------------------------------------------- case chi tiết
case_main = """
<section class="p-casehero">
  <h1>Website Khách sạn Sông Trăng</h1>
  <dl class="p-casemeta">
    <div><dt>Khách hàng</dt><dd>Khách sạn Sông Trăng</dd></div>
    <div><dt>Vai trò</dt><dd>Thiết kế, Phát triển</dd></div>
    <div><dt>Năm</dt><dd>2025</dd></div>
    <a class="p-casemeta__launch c-ulink" href="lien-he.html">Xem website</a>
  </dl>
</section>

<figure class="p-media">
  <img src="assets/images/case-media-1.jpg" alt="Khách sạn Sông Trăng bên sông lúc chạng vạng, đèn phòng ấm" width="1600" height="900">
  <figcaption>Ảnh mẫu — mặt tiền khách sạn nhìn từ sông lúc giờ xanh.</figcaption>
</figure>

<section class="p-casesec">
  <div>
    <p class="c-label">Tổng quan</p>
    <h2>Đặt phòng theo nhịp con nước</h2>
  </div>
  <div class="p-casesec__body">
    <p>Khách sạn Sông Trăng nằm bên một khúc sông mà mực nước thay đổi theo giờ. Trải nghiệm đẹp nhất của khách — ăn sáng trên boong khi nước lên, chèo thuyền lúc nước ròng — trước đây chỉ nhân viên lễ tân mới biết. Website cũ bán phòng như mọi khách sạn khác; phần đặc biệt nhất lại không ai nhìn thấy.</p>
    <p>Chúng tôi xây lại toàn bộ hành trình đặt phòng quanh lịch con nước: mỗi ngày hiển thị hai khung giờ đẹp nhất, phòng được gợi ý theo hướng nhìn ra sông vào đúng thời điểm nước lên.</p>
  </div>
</section>

<figure class="p-media">
  <img src="assets/images/case-media-2.jpg" alt="Không gian sảnh khách sạn tối giản với vật liệu đất và tre" width="1600" height="900" loading="lazy">
  <figcaption>Ảnh mẫu — sảnh đón khách, vật liệu địa phương và khoảng trắng lớn.</figcaption>
</figure>

<section class="p-casesec">
  <div>
    <p class="c-label">Nhận định</p>
    <h2>Khách không thiếu lựa chọn, khách thiếu lý do</h2>
  </div>
  <div class="p-casesec__body">
    <p>Phân tích 400 lượt đặt phòng qua sàn trung gian cho thấy khách chọn Sông Trăng vì ảnh hoàng hôn, nhưng hủy phòng khi không chắc thời tiết và con nước. Vấn đề không nằm ở giá — nằm ở sự không chắc chắn.</p>
    <p>Nếu website trả lời được câu hỏi “ngày tôi đến, sông sẽ thế nào”, khách sẽ đặt trực tiếp thay vì chờ sàn giảm giá.</p>
  </div>
</section>

<section class="p-casesec">
  <div>
    <p class="c-label">Ý tưởng</p>
    <h2>Một lịch, hai nhịp</h2>
  </div>
  <div class="p-casesec__body">
    <p>Trang chủ mở đầu bằng mặt sông thật theo giờ hiện tại và đường cong con nước của ngày hôm nay. Chọn ngày đến, đường cong đổi theo; chọn phòng, website cho biết từ ban công phòng đó sẽ thấy nước lên lúc mấy giờ.</p>
    <p>Toàn bộ giao diện giữ đúng tinh thần của khách sạn: chữ mảnh, khoảng trắng rộng, một màu xanh sông duy nhất. Đặt phòng rút còn ba bước, không tài khoản, không mã giảm giá gây nhiễu.</p>
  </div>
</section>

<section class="p-team-list">
  <p class="c-label">Đội dự án</p>
  <dl>
    <div class="p-team-list__row"><dt>Giám đốc sáng tạo</dt><dd>Trần Quốc Trục</dd></div>
    <div class="p-team-list__row"><dt>Thiết kế giao diện</dt><dd>Lê Minh Anh</dd></div>
    <div class="p-team-list__row"><dt>Phát triển</dt><dd>Phạm Đức Huy</dd></div>
    <div class="p-team-list__row"><dt>Nhiếp ảnh</dt><dd>Nguyễn Thu Hằng</dd></div>
    <div class="p-team-list__row"><dt>Quản lý dự án</dt><dd>Vũ Khánh Linh</dd></div>
  </dl>
</section>

<section class="p-related">
  <p class="c-label">Dự án liên quan</p>
  <div class="p-related__grid">
    """ + tile("p-cafe.jpg", "Nhận diện Cà phê Gác Mái", "Cà phê Gác Mái") + """
    """ + tile("p-tea.jpg", "Bao bì Trà Shan Tuyết", "Trà Shan Tuyết") + """
    """ + tile("p-light.jpg", "Lễ hội Ánh sáng Sông Hàn", "Sở Văn hóa mẫu") + """
  </div>
</section>

<p class="p-allworks"><a class="c-ulink" href="index.html">Tất cả dự án</a></p>
"""


# ---------------------------------------------------------------- về studio
def person(img, name, role, group):
    return (
        f'<article class="p-person" data-group="{group}">'
        f'<img src="assets/images/{img}" alt="Chân dung mẫu — {name}" width="800" height="600" loading="lazy">'
        f'<h3>{name}</h3><p>{role}</p></article>'
    )


about_main = """
<div class="p-aurora" aria-hidden="true"></div>
<p class="p-giantword" aria-hidden="true">LÀM MỚI CÁCH NHÌN</p>

<section class="p-about-hero">
  <h1>Về TRỤC Studio</h1>
  <div class="p-about-hero__body">
    <p>TRỤC là studio sáng tạo độc lập tại TP.HCM và Hà Nội. Chúng tôi tin rằng một thương hiệu mạnh bắt đầu từ việc nhìn lại: nhìn sản phẩm bằng mắt khách hàng, nhìn thị trường bằng mắt đối thủ, và nhìn chính mình bằng con mắt xa lạ nhất.</p>
    <p>Từ nhận diện, website, đồ họa tới phim, đội ngũ 24 người của studio giữ một nguyên tắc duy nhất — bỏ đi mọi thứ không cần thiết, cho tới khi chỉ còn lại điều không thể bỏ.</p>
  </div>
</section>

<section class="p-showreel">
  <p class="c-label">Showreel của studio</p>
  <div class="p-showreel__frame">
    <img src="assets/images/office.jpg" alt="Không gian làm việc tối giản của TRỤC Studio" width="1600" height="900" loading="lazy">
    <button class="p-showreel__play js-lead-open" type="button">Phát</button>
  </div>
</section>

<section class="p-people">
  <div>
    <h2>Đội ngũ</h2>
    <div class="p-rail js-rail" role="group" aria-label="Lọc đội ngũ theo nhóm">
      <button type="button" data-group="all" aria-pressed="true">Tất cả <sup>6</sup></button>
      <button type="button" data-group="dieu-hanh" aria-pressed="false">Điều hành <sup>2</sup></button>
      <button type="button" data-group="sang-tao" aria-pressed="false">Sáng tạo <sup>2</sup></button>
      <button type="button" data-group="san-xuat" aria-pressed="false">Sản xuất <sup>1</sup></button>
      <button type="button" data-group="ky-thuat" aria-pressed="false">Kỹ thuật <sup>1</sup></button>
    </div>
  </div>
  <div class="p-people__grid">
    """ + person("team-1.jpg", "Trần Quốc Trục", "Giám đốc sáng tạo", "dieu-hanh") + """
    """ + person("team-2.jpg", "Lê Minh Anh", "Giám đốc nghệ thuật", "sang-tao") + """
    """ + person("team-3.jpg", "Phạm Đức Huy", "Trưởng nhóm kỹ thuật", "ky-thuat") + """
    """ + person("team-4.jpg", "Vũ Khánh Linh", "Giám đốc sản xuất", "san-xuat") + """
    """ + person("team-5.jpg", "Đỗ Hoàng Nam", "Thiết kế chuyển động", "sang-tao") + """
    """ + person("team-6.jpg", "Nguyễn Thu Hằng", "Điều hành vận hành", "dieu-hanh") + """
  </div>
</section>

<section class="p-awards">
  <h2>Giải thưởng &amp; ghi nhận</h2>
  <table>
    <thead><tr><th scope="col">Năm</th><th scope="col">Dự án</th><th scope="col">Giải thưởng</th></tr></thead>
    <tbody>
      <tr><td>2025</td><td>Website Khách sạn Sông Trăng</td><td>Thiết kế web xuất sắc — giải mẫu</td></tr>
      <tr><td>2025</td><td>Nhận diện Cà phê Gác Mái</td><td>Nhận diện thương hiệu của năm — giải mẫu</td></tr>
      <tr><td>2024</td><td>Bao bì Trà Shan Tuyết</td><td>Bao bì bền vững — giải mẫu</td></tr>
      <tr><td>2024</td><td>Ứng dụng Chợ Sớm</td><td>Trải nghiệm người dùng — giải mẫu</td></tr>
      <tr><td>2023</td><td>Phim tài liệu Mùa Nước Nổi</td><td>Phim tài liệu hay nhất — giải mẫu</td></tr>
    </tbody>
  </table>
</section>

<section class="p-profile">
  <h2>Hồ sơ studio</h2>
  <dl>
    <div class="p-profile__row"><dt>Tên</dt><dd>Công ty TNHH TRỤC Studio (mẫu)</dd></div>
    <div class="p-profile__row"><dt>Email</dt><dd>hello@trucstudio.example</dd></div>
    <div class="p-profile__row"><dt>Thành lập</dt><dd>2016</dd></div>
    <div class="p-profile__row"><dt>Văn phòng</dt><dd>TP.HCM / Hà Nội</dd></div>
    <div class="p-profile__row"><dt>Khách hàng</dt><dd>Cà phê Gác Mái / Khách sạn Sông Trăng / Trà Shan Tuyết / Ngân hàng An Phát / Lụa Việt / Chợ Sớm / Nhà hàng Bếp Quê / Phố Mới Group / Thảo Mộc</dd></div>
  </dl>
</section>

<section class="p-join">
  <a class="c-ulink" href="lien-he.html">Gia nhập đội ngũ</a>
  <p>Chúng tôi luôn tìm người nhìn thế giới khác đi một chút. Gửi portfolio của bạn qua trang liên hệ.</p>
</section>
"""

# ---------------------------------------------------------------- quy trình
def step(no, name, time, desc, items):
    return f"""
  <article class="p-step">
    <p class="p-step__no">{no}</p>
    <div><h2>{name}</h2><p class="p-step__time">{time}</p></div>
    <div class="p-step__body"><p>{desc}</p><p class="p-step__items">{items}</p></div>
  </article>"""


flow_main = """
<section class="p-flow-hero">
  <h1>Quy trình làm việc</h1>
  <div class="p-flow-hero__body">
    <p>Mỗi dự án tại TRỤC đi qua năm chặng. Không chặng nào bị bỏ qua, không chặng nào kéo dài hơn cần thiết. Khách hàng nhìn thấy tiến độ ở mọi thời điểm — và chỉ phải quyết định ở những điểm thật sự quan trọng.</p>
  </div>
</section>

<figure class="p-media">
  <img src="assets/images/office.jpg" alt="Đội ngũ TRỤC Studio làm việc trong không gian tối giản" width="1600" height="900">
  <figcaption>Ảnh mẫu — văn phòng TRỤC Studio tại TP.HCM.</figcaption>
</figure>

<section class="p-steps">
""" + step("01", "Phạm vi", "1–2 tuần",
           "Chúng tôi cùng khách hàng xác định bài toán thật, ngân sách thật và thời hạn thật. Mọi thứ mơ hồ được viết thành văn bản trước khi bất kỳ bản vẽ nào bắt đầu.",
           "Hội thảo khởi động / Bản đồ mục tiêu / Phạm vi &amp; báo giá") \
  + step("02", "Nghiên cứu", "2–6 tuần",
           "Phỏng vấn khách hàng, quan sát đối thủ, đi tới nơi sản phẩm được dùng. Nghiên cứu tại TRỤC không phải báo cáo dày — là vài sự thật đủ sắc để đổi hướng dự án.",
           "Phỏng vấn sâu / Kiểm toán thương hiệu / Phân tích đối thủ") \
  + step("03", "Chiến lược", "3–6 tuần",
           "Từ sự thật, chúng tôi chốt một ý tưởng trung tâm duy nhất: thương hiệu sẽ được nhớ vì điều gì. Mọi quyết định thiết kế sau đó đều phải trả lời được cho ý tưởng này.",
           "Định vị / Kiến trúc thông điệp / Nguyên tắc thiết kế") \
  + step("04", "Nhận diện", "4–10 tuần",
           "Ý tưởng thành hình: logo, hệ chữ, màu sắc, chuyển động và giọng điệu. Chúng tôi trình bày ít phương án nhưng sâu, kèm bản mẫu thật ở kích thước thật.",
           "Hệ nhận diện / Hướng dẫn sử dụng / Mẫu ứng dụng") \
  + step("05", "Truyền thông", "Theo chiến dịch",
           "Nhận diện bước ra đời thực qua website, phim, bao bì và chiến dịch. Studio đồng hành trong lần ra mắt đầu tiên để giữ hệ thống không bị pha loãng.",
           "Website / Phim &amp; nội dung / Chiến dịch ra mắt") + """
</section>

<section class="p-related">
  <p class="c-label">Dự án liên quan</p>
  <div class="p-related__grid">
    """ + tile("p-hotel.jpg", "Website Khách sạn Sông Trăng", "Khách sạn Sông Trăng") + """
    """ + tile("p-app.jpg", "Ứng dụng Chợ Sớm", "Chợ Sớm", 1400, 800) + """
    """ + tile("p-bank.jpg", "Phim thương hiệu Ngân hàng An Phát", "Ngân hàng An Phát", 1400, 800) + """
  </div>
</section>

<section class="p-flow-cta">
  <a class="c-ulink" href="lien-he.html">Bắt đầu một dự án →</a>
</section>
"""

# ---------------------------------------------------------------- liên hệ
contact_main = """
<section class="p-contact-hero">
  <h1>Làm mới<br>cách nhìn,<br>cùng nhau.</h1>
  <a class="p-circle-btn" href="quy-trinh.html">Quy trình</a>
</section>

<section class="p-contact">
  <div class="p-contact__rail">
    <p class="c-label">Liên hệ</p>
    <a class="p-contact__mail c-ulink" href="mailto:hello@trucstudio.example">hello@trucstudio.example</a>
    <p class="c-label">Mạng xã hội</p>
    <ul class="p-contact__social">
      <li><span>Facebook :</span> <a class="c-ulink" href="lien-he.html">trucstudio</a></li>
      <li><span>Instagram :</span> <a class="c-ulink" href="lien-he.html">truc.studio</a></li>
      <li><span>Behance :</span> <a class="c-ulink" href="lien-he.html">trucstudio</a></li>
      <li><span>LinkedIn :</span> <a class="c-ulink" href="lien-he.html">truc-studio</a></li>
    </ul>
  </div>
  <form class="js-contact-form js-lead" novalidate>
    <div class="c-field">
      <label for="f-topic">Chủ đề yêu cầu<span class="c-req" aria-hidden="true"></span></label>
      <select id="f-topic" name="topic" required>
        <option value="">Chọn chủ đề</option>
        <option>Nhận diện thương hiệu</option>
        <option>Website / Ứng dụng</option>
        <option>Đồ họa / Bao bì</option>
        <option>Phim / Nội dung</option>
        <option>Khác</option>
      </select>
    </div>
    <div class="c-field">
      <label for="f-name">Họ và tên<span class="c-req" aria-hidden="true"></span></label>
      <input id="f-name" name="name" type="text" placeholder="Nguyễn Văn A" autocomplete="name" required>
    </div>
    <div class="c-field">
      <label for="f-company">Tên công ty</label>
      <input id="f-company" name="company" type="text" placeholder="Công ty của bạn" autocomplete="organization">
    </div>
    <div class="c-field">
      <label for="f-email">Địa chỉ email<span class="c-req" aria-hidden="true"></span></label>
      <input id="f-email" name="email" type="email" placeholder="ban@congty.vn" autocomplete="email" required>
    </div>
    <div class="c-field">
      <label for="f-phone">Số điện thoại</label>
      <input id="f-phone" name="phone" type="tel" placeholder="09xx xxx xxx" autocomplete="tel">
    </div>
    <div class="c-field">
      <label for="f-detail">Nội dung yêu cầu<span class="c-req" aria-hidden="true"></span></label>
      <textarea id="f-detail" name="detail" placeholder="Kể cho studio nghe về dự án của bạn…" required></textarea>
    </div>
    <label class="c-check">
      <input type="checkbox" name="agree" required>
      <span>Tôi đồng ý với chính sách riêng tư và việc studio liên hệ lại về yêu cầu này.</span>
    </label>
    <button class="c-send js-send" type="submit" disabled>Gửi yêu cầu</button>
  </form>
</section>
"""

pages = {
    "du-an-chi-tiet.html": chrome(
        "Website Khách sạn Sông Trăng — Dự án | TRỤC Studio",
        "Case study mẫu: website đặt phòng theo nhịp con nước cho Khách sạn Sông Trăng — tổng quan, nhận định, ý tưởng và đội dự án của TRỤC Studio.",
        case_main, current="index.html"),
    "ve-studio.html": chrome(
        "Về studio — TRỤC Studio | Làm mới cách nhìn",
        "TRỤC Studio (thương hiệu mẫu): studio sáng tạo độc lập tại TP.HCM và Hà Nội — đội ngũ, giải thưởng, hồ sơ studio và cơ hội gia nhập.",
        about_main, current="ve-studio.html", body_class="is-dark"),
    "quy-trinh.html": chrome(
        "Quy trình làm việc — TRỤC Studio | Năm chặng, một ý tưởng",
        "Quy trình năm chặng của TRỤC Studio (mẫu): Phạm vi, Nghiên cứu, Chiến lược, Nhận diện, Truyền thông — kèm thời lượng và hạng mục bàn giao.",
        flow_main, current="quy-trinh.html", body_class="is-dark"),
    "lien-he.html": chrome(
        "Liên hệ — TRỤC Studio | Bắt đầu một dự án",
        "Liên hệ TRỤC Studio (mẫu) để bắt đầu dự án nhận diện, website, đồ họa hoặc phim. Email hello@trucstudio.example hoặc gửi biểu mẫu yêu cầu.",
        contact_main, current="lien-he.html"),
}

for name, html in pages.items():
    (SRC / name).write_text(html, encoding="utf-8")
    print("wrote", name, len(html), "bytes")
