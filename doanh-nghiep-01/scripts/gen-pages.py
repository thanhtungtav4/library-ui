#!/usr/bin/env python3
"""Generate sub-pages reusing chrome (menu/header/footer/dialog) from index.html."""
import pathlib
import re

SRC = pathlib.Path(__file__).resolve().parent.parent / "src"
index = (SRC / "index.html").read_text(encoding="utf-8")

head_end = index.index("</head>") + len("</head>")
main_start = index.index("<main>")
footer_start = index.index("<footer")
HEAD = index[:head_end]
CHROME = index[head_end:main_start]
FOOTER = index[footer_start:]

# Sub-pages: no splash, no filter panel; filter button becomes a link to the feed.
CHROME = re.sub(r'<div class="l-splash".*?</div>\n', "", CHROME, flags=re.S)
CHROME = re.sub(r'<aside class="l-filter".*?</aside>\n', "", CHROME, flags=re.S)
CHROME = CHROME.replace(
    """<button class="l-filter-btn js-filter-open" type="button" aria-label="Lọc dự án" aria-expanded="false">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 5h16l-6.2 7.2V19l-3.6 2v-8.8Z"/></svg>
    </button>""",
    """<a class="l-filter-btn" href="index.html" aria-label="Về danh sách dự án để lọc">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 5h16l-6.2 7.2V19l-3.6 2v-8.8Z"/></svg>
    </a>""",
)


def chrome(title, desc, main, current=None):
    head = HEAD.replace(
        "<title>KIẾN MỞ — Studio kiến trúc | Dự án kiến trúc, nội thất, cảnh quan</title>",
        f"<title>{title}</title>",
    ).replace(
        'content="KIẾN MỞ (studio mẫu) — kiến trúc, nội thất, cảnh quan, quy hoạch và sản phẩm: bảo tàng, trường học, nhà ở, hạ tầng khắp Việt Nam."',
        f'content="{desc}"',
    )
    top = CHROME.replace('<a href="index.html" aria-current="page">Dự án</a>', '<a href="index.html">Dự án</a>')
    if current:
        top = top.replace(
            f'<a href="{current[0]}">{current[1]}</a>',
            f'<a href="{current[0]}" aria-current="page">{current[1]}</a>',
            1,
        )
    return head + top + "<main>\n" + main + "\n</main>\n" + FOOTER


WAVE_ICON = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M2 9c3.3-3 6.7-3 10 0s6.7 3 10 0v2.6c-3.3 3-6.7 3-10 0s-6.7-3-10 0Z"/><path d="M4 14h2v6H4zm5 0h2v6H9zm5 0h2v6h-2zm5 0h2v6h-2z"/></svg>'


def iso_box(x, y, w, d, h, top_cls, left_cls, right_cls):
    """Simple axonometric box: (x,y) is the top-front corner anchor."""
    dx, dy = d * 0.5, -d * 0.28
    top = f"{x},{y} {x + w},{y} {x + w + dx},{y + dy} {x + dx},{y + dy}"
    left = f"{x},{y} {x + w},{y} {x + w},{y + h} {x},{y + h}"
    right = f"{x + w},{y} {x + w + dx},{y + dy} {x + w + dx},{y + dy + h} {x + w},{y + h}"
    return (
        f'<polygon class="{left_cls} dg-stroke" points="{left}"/>'
        f'<polygon class="{right_cls} dg-stroke" points="{right}"/>'
        f'<polygon class="{top_cls} dg-stroke" points="{top}"/>'
    )


def diagram_svg(inner):
    return f'<svg viewBox="0 0 640 360" role="img" aria-label="Sơ đồ ý tưởng dự án">{inner}</svg>'


steps = [
    (
        diagram_svg(
            '<rect class="dg-water" x="0" y="268" width="640" height="92"/>'
            + iso_box(90, 190, 90, 60, 60, "dg-fill-grey", "dg-fill-white", "dg-fill-grey")
            + iso_box(230, 170, 70, 55, 80, "dg-fill-grey", "dg-fill-white", "dg-fill-grey")
            + iso_box(420, 195, 110, 60, 55, "dg-fill-grey", "dg-fill-white", "dg-fill-grey")
            + '<line class="dg-line" x1="60" y1="300" x2="580" y2="300"/>'
            + '<circle class="dg-fill-green dg-stroke" cx="360" cy="230" r="16"/>'
            + '<circle class="dg-fill-green dg-stroke" cx="150" cy="150" r="12"/>'
        ),
        "<b>Hiện trạng —</b> khu đất nằm giữa phố cổ và bãi bồi sông Hồng, cao độ thấp hơn mặt đê 4 m, cây xanh hiện hữu giữ lại làm trục cảnh quan.",
    ),
    (
        diagram_svg(
            '<rect class="dg-water" x="0" y="268" width="640" height="92"/>'
            + iso_box(180, 200, 260, 90, 50, "dg-fill-yellow", "dg-fill-white", "dg-fill-grey")
            + '<path class="dg-fill-blue dg-stroke" d="M150 205 C 240 130, 400 130, 490 205 L 490 222 C 400 152, 240 152, 150 222 Z"/>'
        ),
        "<b>Ý tưởng —</b> một mái sóng duy nhất phủ toàn bộ chương trình, gợi mặt nước sông Hồng mùa lũ và tạo bóng mát cho quảng trường bên dưới.",
    ),
    (
        diagram_svg(
            '<rect class="dg-fill-white dg-stroke" x="110" y="60" width="420" height="240"/>'
            '<rect class="dg-fill-yellow dg-stroke" x="140" y="90" width="160" height="110"/>'
            '<rect class="dg-fill-pink dg-stroke" x="320" y="90" width="180" height="80"/>'
            '<rect class="dg-fill-blue dg-stroke" x="320" y="190" width="180" height="80"/>'
            '<rect class="dg-fill-green dg-stroke" x="140" y="220" width="160" height="50"/>'
            '<line class="dg-line" x1="110" y1="330" x2="530" y2="330"/>'
        ),
        "<b>Mặt bằng —</b> trưng bày thường trực (vàng) bao quanh sảnh trung tâm; giáo dục và hội thảo (hồng, xanh) mở thẳng ra quảng trường sông.",
    ),
    (
        diagram_svg(
            '<path class="dg-fill-blue dg-stroke" d="M70 190 C 220 90, 420 90, 570 190 L 570 208 C 420 116, 220 116, 70 208 Z"/>'
            '<rect class="dg-fill-white dg-stroke" x="130" y="208" width="16" height="92"/>'
            '<rect class="dg-fill-white dg-stroke" x="312" y="190" width="16" height="110"/>'
            '<rect class="dg-fill-white dg-stroke" x="494" y="208" width="16" height="92"/>'
            '<rect class="dg-fill-yellow dg-stroke" x="170" y="240" width="120" height="60"/>'
            '<rect class="dg-fill-pink dg-stroke" x="350" y="240" width="120" height="60"/>'
            '<line class="dg-line" x1="40" y1="300" x2="600" y2="300"/>'
        ),
        "<b>Mặt cắt —</b> mái cong nâng cao ở giữa lấy sáng gián tiếp cho sảnh; hai đầu mái hạ thấp che mưa nắng cho lối vào và hiên cà phê.",
    ),
    (
        diagram_svg(
            "".join(
                f'<line class="dg-line" x1="{x}" y1="300" x2="{x + 60}" y2="130"/>' for x in range(90, 520, 55)
            )
            + '<path class="dg-line" d="M70 200 C 220 100, 420 100, 570 200"/>'
            + '<rect class="dg-fill-grey dg-stroke" x="90" y="296" width="460" height="10"/>'
        ),
        "<b>Kết cấu —</b> lưới vỏ mỏng bê tông cốt sợi nhịp 36 m, cột nghiêng theo hướng lực; toàn bộ mái đúc tại chỗ theo ván khuôn cong tái sử dụng.",
    ),
    (
        diagram_svg(
            '<rect class="dg-water" x="0" y="250" width="640" height="110"/>'
            '<rect class="dg-fill-green dg-stroke" x="0" y="218" width="640" height="34"/>'
            + "".join(
                f'<circle class="dg-fill-green dg-stroke" cx="{x}" cy="205" r="17"/><rect class="dg-fill-grey" x="{x - 2}" y="218" width="4" height="16"/>'
                for x in (90, 190, 300, 420, 530)
            )
            + iso_box(230, 150, 180, 60, 42, "dg-fill-yellow", "dg-fill-white", "dg-fill-grey")
        ),
        "<b>Cảnh quan —</b> bãi bồi trở thành công viên ngập nước theo mùa; bậc thang đá dẫn xuống mặt sông, cây bản địa trồng theo cao độ lũ.",
    ),
]

steps_html = "\n".join(
    f'<div class="p-diagram__step"{" hidden" if i else ""}>{svg}<p class="p-diagram__caption">{cap}</p></div>'
    for i, (svg, cap) in enumerate(steps)
)

# Reuse 4 feed cards for "Dự án khác" straight from index.html markup.
feed_cards = re.findall(r'<a class="c-project".*?</a>', index, flags=re.S)
related = "\n        ".join(feed_cards[1:5])

detail = f"""
<figure class="p-hero">
  <img src="assets/images/bao-tang.jpg" alt="Bảo tàng Sông Hồng với mái cong như sóng nước bên bờ sông" width="1200" height="900">
</figure>
<div class="p-detail-head">
  <div class="p-detail-head__row">
    <span class="c-icon">{WAVE_ICON}</span>
    <div>
      <h1>Bảo tàng Sông Hồng</h1>
      <p class="p-detail-head__loc">Hà Nội, Việt Nam</p>
    </div>
  </div>
  <dl class="p-meta">
    <div><dt>Chủ đầu tư</dt><dd>UBND Thành phố (mẫu)</dd></div>
    <div><dt>Loại hình</dt><dd>Văn hoá</dd></div>
    <div><dt>Quy mô</dt><dd>18.500 m²</dd></div>
    <div><dt>Trạng thái</dt><dd>Thi tuyển — giải nhất</dd></div>
  </dl>
</div>
<div class="p-body">
  <p class="p-lead">Một mái sóng phủ lên bãi bồi sông Hồng: bảo tàng như một đoạn đê mềm, nơi thành phố bước xuống chạm vào dòng sông đã nuôi dưỡng nó suốt nghìn năm.</p>
  <p>Thay vì một khối hộp đặt cạnh sông, dự án kéo dài mặt đê thành quảng trường công cộng và đặt toàn bộ chương trình trưng bày dưới một mái cong duy nhất. Khách tham quan đi từ phố cổ, qua hiên mát, vào sảnh sáng gián tiếp, rồi kết thúc hành trình trên bậc thang đá nhìn ra mặt nước.</p>
  <figure>
    <img src="assets/images/cong-vien.jpg" alt="Công viên bãi bồi và đường dạo ven sông" width="1200" height="900" loading="lazy">
    <figcaption>Quảng trường bãi bồi — công viên ngập nước theo mùa</figcaption>
  </figure>
</div>
<figure class="p-quote">
  <blockquote>“Chúng tôi không xây một bảo tàng cạnh sông Hồng. Chúng tôi xây một cách để Hà Nội quay mặt lại với dòng sông của mình.”</blockquote>
  <figcaption>Nguyễn Kiến Mở — Đối tác sáng lập (nhân vật mẫu)</figcaption>
</figure>
<section class="p-diagram js-diagram" aria-label="Sơ đồ ý tưởng theo bước">
  <div class="p-diagram__stage">
    {steps_html}
  </div>
  <div class="p-diagram__nav">
    <button class="js-diagram-prev" type="button" aria-label="Bước trước">←</button>
    <span class="p-diagram__count js-diagram-count">01 / 06</span>
    <button class="js-diagram-next" type="button" aria-label="Bước sau">→</button>
  </div>
</section>
<div class="p-body">
  <p>Chương trình gồm 6.000 m² trưng bày thường trực, 1.200 m² trưng bày chuyên đề, thư viện — lưu trữ, hội trường 400 chỗ và không gian giáo dục cho học sinh. Mái vỏ mỏng bê tông cốt sợi nhịp 36 m cho phép mặt bằng hoàn toàn tự do bên dưới, để các đợt trưng bày thay đổi mà không cần cải tạo kết cấu.</p>
  <div class="p-more" id="detail-more" hidden>
    <p>Vật liệu ưu tiên nguồn địa phương: đá ong, gạch nung Bát Tràng cho tường bao, gỗ tái chế từ nhà xưởng cũ cho nội thất sảnh. Hệ thống thu nước mưa trên mái cấp cho tưới cảnh quan và hồ điều hoà bãi bồi; pin mặt trời màng mỏng tích hợp trên sườn mái phía nam.</p>
    <p>Phương án đạt giải nhất cuộc thi tuyển kiến trúc (kịch bản mẫu) và đang ở giai đoạn thiết kế cơ sở. Mọi số liệu, tên chủ đầu tư và giải thưởng trong trang này đều là dữ liệu mẫu của giao diện.</p>
  </div>
  <button class="c-readmore js-readmore" type="button" aria-expanded="false" aria-controls="detail-more">+ Đọc thêm</button>
</div>
<div class="p-credits">
  <dl>
    <div><dt>Đối tác</dt><dd>Nguyễn Kiến Mở<br>Trần Thu Hà</dd></div>
    <div><dt>Chủ trì dự án</dt><dd>Phạm Đức Anh</dd></div>
    <div><dt>Đội ngũ</dt><dd>Lê Minh Tuấn<br>Vũ Khánh Linh<br>Đỗ Hoàng Nam<br>Bùi Thanh Trúc</dd></div>
    <div><dt>Cộng tác</dt><dd>Kết cấu: Studio Mẫu<br>Cảnh quan: Xanh Mẫu<br>Ánh sáng: Sáng Mẫu</dd></div>
  </dl>
</div>
<h2 class="p-section-title u-mt">Dự án khác</h2>
<section class="p-feed" aria-label="Dự án khác">
        {related}
</section>
"""
# section title needs page padding
detail = detail.replace(
    '<h2 class="p-section-title u-mt">Dự án khác</h2>',
    '<div class="p-page"><h2 class="p-section-title">Dự án khác</h2></div>',
)
(SRC / "du-an-chi-tiet.html").write_text(
    chrome(
        "Bảo tàng Sông Hồng — KIẾN MỞ",
        "Bảo tàng Sông Hồng tại Hà Nội (dự án mẫu): mái sóng phủ bãi bồi, quảng trường công viên ngập nước, sơ đồ ý tưởng 6 bước.",
        detail,
    ),
    encoding="utf-8",
)

# ---------------------------------------------------------------- gioi-thieu
sectors = [
    ("Kiến trúc", "Công trình văn hoá, giáo dục, nhà ở và hạ tầng — mỗi dự án bắt đầu bằng một sơ đồ đơn giản ai cũng đọc được, rồi mới thành hình khối.", "bao-tang.jpg", "Bảo tàng Sông Hồng với mái cong bên bờ sông"),
    ("Nội thất", "Không gian làm việc, học tập và lưu trú nơi cầu thang, ánh sáng và cây xanh là vật liệu chính — ít đồ đạc hơn, nhiều trải nghiệm hơn.", "noi-that.jpg", "Nội thất văn phòng với cầu thang điêu khắc"),
    ("Cảnh quan", "Công viên, bờ sông và sân trường như hạ tầng sống: giữ nước mưa, hạ nhiệt và mở chỗ chơi cho cộng đồng quanh năm.", "cong-vien.jpg", "Công viên ven sông với vườn mưa"),
    ("Quy hoạch", "Khu ở và chợ — làng trong phố: quy hoạch bắt đầu từ thói quen sống có sẵn, không áp một lưới đường trừu tượng lên cộng đồng.", "lang-trong-pho.jpg", "Khu ở quanh sân làng xanh ở Huế"),
    ("Sản phẩm", "Đồ nội thất và vật dụng từ vật liệu bản địa — tre, mây, gỗ tái chế — thiết kế để sửa được, dùng lâu và sản xuất tại xưởng địa phương.", "ghe-tre.jpg", "Ghế tre uốn thủ công"),
]
sectors_html = "\n".join(
    f'<div class="p-sector"><div><h2>{t}</h2><p>{d}</p></div>'
    f'<img src="assets/images/{img}" alt="{alt}" width="1200" height="900" loading="lazy"></div>'
    for t, d, img, alt in sectors
)
about = f"""
<section class="p-page">
  <h1>Kiến trúc mở cho đời sống Việt</h1>
  <p class="p-lead">KIẾN MỞ là studio mẫu gồm kiến trúc sư, nhà quy hoạch, thiết kế cảnh quan và nội thất tại TP.HCM, Hà Nội và Đà Nẵng. Chúng tôi tin một công trình tốt phải giải thích được bằng một sơ đồ vẽ trên khăn giấy — và phải làm cho đời sống quanh nó tốt hơn một cách đo được.</p>
  <div class="p-sectors">
    {sectors_html}
  </div>
  <h2 class="p-section-title" id="ben-vung">Bền vững &amp; quy trình</h2>
  <p class="p-lead">Mỗi dự án đều qua ba vòng kiểm tra: sơ đồ ý tưởng công khai với cộng đồng, mô hình năng lượng ở giai đoạn cơ sở, và đo lường sau khi đưa vào sử dụng một năm.</p>
  <p class="u-mt">Ưu tiên của studio: giữ lại cây và công trình hiện hữu khi có thể, vật liệu địa phương sửa chữa được, thông gió và chiếu sáng tự nhiên trước khi dùng máy, và không gian công cộng thật sự mở — không hàng rào, không giờ đóng cửa vô lý. (Nội dung giới thiệu là văn bản mẫu.)</p>
</section>
"""
(SRC / "gioi-thieu.html").write_text(
    chrome(
        "Giới thiệu — KIẾN MỞ",
        "Giới thiệu studio kiến trúc KIẾN MỞ (mẫu): 5 lĩnh vực kiến trúc, nội thất, cảnh quan, quy hoạch, sản phẩm và cam kết bền vững.",
        about,
        current=("gioi-thieu.html", "Giới thiệu"),
    ),
    encoding="utf-8",
)

# ---------------------------------------------------------------- doi-ngu
partners = [
    ("NM", "Nguyễn Kiến Mở", "Đối tác sáng lập · TP.HCM", "Kiến trúc sư với 18 năm thực hành tại Việt Nam và Đan Mạch. Chủ trì các dự án văn hoá và hạ tầng của studio; tin rằng sơ đồ rõ ràng là một nửa của thiết kế tốt. (Tiểu sử mẫu.)"),
    ("TH", "Trần Thu Hà", "Đối tác · Hà Nội", "Phụ trách quy hoạch và cảnh quan. Nghiên cứu làng trong phố và không gian công cộng ven sông tại đồng bằng sông Hồng. (Tiểu sử mẫu.)"),
    ("DA", "Phạm Đức Anh", "Đối tác · TP.HCM", "Chủ trì thiết kế nhà ở và giáo dục. Quan tâm tới trường học như công viên của khu phố và nhà ở vừa túi tiền ở đô thị nóng ẩm. (Tiểu sử mẫu.)"),
    ("KL", "Vũ Khánh Linh", "Đối tác · Đà Nẵng", "Phụ trách nội thất và sản phẩm. Làm việc với xưởng tre, mây miền Trung để đưa vật liệu bản địa vào công trình đương đại. (Tiểu sử mẫu.)"),
]
partners_html = "\n".join(
    f'''<div class="p-partner">
      <button type="button" aria-expanded="false"><span class="p-partner__plus" aria-hidden="true">+</span><span class="p-partner__name">{name}</span><span class="p-partner__role">{role}</span></button>
      <div class="p-partner__panel" hidden>
        <div class="p-avatar" aria-hidden="true">{initials}</div>
        <p>{bio}</p>
      </div>
    </div>'''
    for initials, name, role, bio in partners
)
team = f"""
<section class="p-page">
  <h1>Đội ngũ</h1>
  <p class="p-lead">Bốn đối tác và khoảng 60 kiến trúc sư, kỹ sư, nhà thiết kế tại ba văn phòng. Chân dung dưới đây dùng khối chữ cái đầu — thay bằng ảnh thật khi tích hợp.</p>
  <h2 class="p-section-title">Đối tác</h2>
  {partners_html}
  <h2 class="p-section-title">Theo văn phòng</h2>
  <div class="p-offices">
    <div><h3>TP. Hồ Chí Minh</h3><ul><li>Nguyễn Kiến Mở</li><li>Phạm Đức Anh</li><li>Lê Minh Tuấn</li><li>Đỗ Hoàng Nam</li><li>+ 24 thành viên</li></ul></div>
    <div><h3>Hà Nội</h3><ul><li>Trần Thu Hà</li><li>Bùi Thanh Trúc</li><li>Hoàng Việt Anh</li><li>+ 15 thành viên</li></ul></div>
    <div><h3>Đà Nẵng</h3><ul><li>Vũ Khánh Linh</li><li>Ngô Phương Thảo</li><li>+ 9 thành viên</li></ul></div>
  </div>
  <h2 class="p-section-title" id="tuyen-dung">Tuyển dụng</h2>
  <p>Studio thường tuyển kiến trúc sư thiết kế, kiến trúc sư triển khai và thực tập sinh theo đợt dự án. Gửi portfolio (PDF dưới 10 MB) về <a href="lien-he.html">tuyendung@kienmo.example</a>. (Thông tin tuyển dụng mẫu.)</p>
</section>
"""
(SRC / "doi-ngu.html").write_text(
    chrome(
        "Đội ngũ — KIẾN MỞ",
        "Đội ngũ studio KIẾN MỞ (mẫu): đối tác tại TP.HCM, Hà Nội, Đà Nẵng và thông tin tuyển dụng.",
        team,
        current=("doi-ngu.html", "Đội ngũ"),
    ),
    encoding="utf-8",
)

# ---------------------------------------------------------------- tin-tuc
news = [
    ("08.12.2026", "Bảo tàng Sông Hồng đạt giải nhất thi tuyển kiến trúc", "Phương án mái sóng của KIẾN MỞ được hội đồng chọn nhờ quảng trường bãi bồi mở hoàn toàn cho công chúng và sơ đồ ý tưởng đọc được trong một phút. (Tin mẫu.)", "bao-tang.jpg", "Bảo tàng Sông Hồng với mái cong bên bờ sông", "kienmo.example"),
    ("24.11.2026", "Trường học Xanh khánh thành giai đoạn một tại Đà Lạt", "Sân trường bậc thang phủ cỏ mở cửa cho cả khu phố ngoài giờ học; học sinh tự trồng và chăm sóc vườn rau trên mái lớp học. (Tin mẫu.)", "truong-hoc.jpg", "Trường học bậc thang phủ cỏ xanh", "kienmo.example"),
    ("02.11.2026", "Ghế Tre Uốn vào bộ sưu tập thiết kế bền vững", "Sản phẩm tre uốn của studio được chọn trưng bày cùng các nhà thiết kế Đông Nam Á, nhấn mạnh khả năng sửa chữa tại xưởng địa phương. (Tin mẫu.)", "ghe-tre.jpg", "Ghế tre uốn thủ công", "tapchi-mau.example"),
    ("15.10.2026", "KIẾN MỞ mở văn phòng Đà Nẵng", "Văn phòng thứ ba tập trung vào cảnh quan ven biển và nội thất lưu trú miền Trung, do đối tác Vũ Khánh Linh phụ trách. (Tin mẫu.)", "nha-hat.jpg", "Nhà hát vỏ sò bên bờ biển", "kienmo.example"),
]
news_html = "\n".join(
    f'''<article class="p-news-item">
      <img src="assets/images/{img}" alt="{alt}" width="1200" height="900" loading="lazy">
      <div>
        <p class="p-news-item__date">{date}</p>
        <h2><a href="tin-tuc.html">{title}</a></h2>
        <p>{excerpt}</p>
        <p class="p-news-item__src">{src}</p>
      </div>
    </article>'''
    for date, title, excerpt, img, alt, src in news
)
news_page = f"""
<section class="p-page">
  <h1>Tin tức</h1>
  <div class="p-news">
    {news_html}
  </div>
</section>
"""
(SRC / "tin-tuc.html").write_text(
    chrome(
        "Tin tức — KIẾN MỞ",
        "Tin tức studio KIẾN MỞ (mẫu): giải thưởng, khánh thành dự án, sản phẩm và văn phòng mới.",
        news_page,
        current=("tin-tuc.html", "Tin tức"),
    ),
    encoding="utf-8",
)

# ---------------------------------------------------------------- lien-he
contact = """
<section class="p-page">
  <h1>Liên hệ</h1>
  <p class="p-lead">Kể cho chúng tôi nghe về khu đất, chương trình và cộng đồng quanh dự án của bạn — studio phản hồi trong vài ngày làm việc.</p>
  <div class="p-contact-grid">
    <div>
      <h2>Văn phòng</h2>
      <ul>
        <li><span class="l-footer__label">TP. Hồ Chí Minh</span>12 Đường Mẫu, Quận 1<br>028 0000 0000 · hcm@kienmo.example</li>
        <li><span class="l-footer__label">Hà Nội</span>34 Phố Mẫu, Hoàn Kiếm<br>024 0000 0000 · hn@kienmo.example</li>
        <li><span class="l-footer__label">Đà Nẵng</span>56 Đường Mẫu, Hải Châu<br>0236 000 000 · dn@kienmo.example</li>
      </ul>
    </div>
    <div>
      <h2>Email theo bộ phận</h2>
      <ul>
        <li><span class="l-footer__label">Dự án mới</span>duan@kienmo.example</li>
        <li><span class="l-footer__label">Báo chí</span>baochi@kienmo.example</li>
        <li><span class="l-footer__label">Thuyết trình</span>thuyettrinh@kienmo.example</li>
        <li><span class="l-footer__label">Tuyển dụng</span>tuyendung@kienmo.example</li>
      </ul>
    </div>
  </div>
  <h2 class="p-section-title">Gửi yêu cầu dự án</h2>
  <form class="p-form js-lead">
    <label><span class="c-label">Họ tên</span><input type="text" name="name" required autocomplete="name"></label>
    <label><span class="c-label">Email</span><input type="email" name="email" required autocomplete="email"></label>
    <label><span class="c-label">Loại dự án</span>
      <select name="type">
        <option>Kiến trúc</option><option>Nội thất</option><option>Cảnh quan</option>
        <option>Quy hoạch</option><option>Sản phẩm</option><option>Khác</option>
      </select>
    </label>
    <label><span class="c-label">Nội dung</span><textarea name="message" rows="4" required></textarea></label>
    <div><button class="c-btn" type="submit">Gửi yêu cầu</button></div>
  </form>
</section>
"""
(SRC / "lien-he.html").write_text(
    chrome(
        "Liên hệ — KIẾN MỞ",
        "Liên hệ studio KIẾN MỞ (mẫu): văn phòng TP.HCM, Hà Nội, Đà Nẵng, email theo bộ phận và form gửi yêu cầu dự án.",
        contact,
        current=("lien-he.html", "Liên hệ"),
    ),
    encoding="utf-8",
)

print("pages generated")
