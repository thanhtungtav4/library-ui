# Sinh các trang con từ chrome (header + menu phủ + footer) của index.html.
import pathlib

SRC = pathlib.Path(__file__).resolve().parent.parent / "src"
index = (SRC / "index.html").read_text(encoding="utf-8")

start = index.index('<header class="l-header">')
end_header = index.index('</dialog>') + len('</dialog>')
header_block = index[start:end_header]
footer_start = index.index('<footer class="l-footer">')
footer_block = index[footer_start:index.index('</body>')]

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
  <link rel="stylesheet" href="css/object/project/_p-pages.css">
  <link rel="stylesheet" href="css/object/utility/_u-utilities.css">
  <!-- CSS:END -->"""

def page(title, desc, main, dark_head=False):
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

def cta_band(title="Sẵn sàng cho nụ cười của riêng bạn?", text="Đặt lịch tư vấn để bắt đầu bằng một cuộc trò chuyện — không áp lực, không cam kết."):
    return f"""<section class="c-section p-cta">
      <h2>{title}</h2>
      <p>{text}</p>
      <a class="c-link" href="dat-lich.html">Đặt lịch tư vấn</a>
    </section>"""

def faq(items):
    body = "\n      ".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)
    return f'<div class="c-faq">\n      {body}\n    </div>'

def tile(img, alt, cap):
    return f'<a class="c-tile" href="ca-nu-cuoi.html"><img src="assets/images/{img}" alt="{alt}" width="800" height="1200" loading="lazy" decoding="async"><span class="c-tile__cap">{cap}</span><span class="c-tile__pill">Xem câu chuyện</span></a>'

def pair_tile(img, alt, cap):
    return f'<a class="c-tile c-tile--pair" href="ca-nu-cuoi.html"><img src="assets/images/{img}" alt="{alt}" width="800" height="800" loading="lazy" decoding="async"><span class="c-tile__cap">{cap}</span><span class="c-tile__pill">Xem câu chuyện</span></a>'

# ---------- DỊCH VỤ (hub) ----------
services = [
    ("Dán sứ Veneer", "Mặt sứ mỏng chế tác thủ công, bảo tồn tối đa răng thật — dịch vụ được tìm kiếm nhiều nhất tại AURA."),
    ("Thiết kế nụ cười", "Phác thảo và mô phỏng nụ cười theo tỉ lệ gương mặt trước khi điều trị, duyệt thử rồi mới thực hiện."),
    ("Bọc răng sứ thẩm mỹ", "Phục hình toàn sứ cho răng hư tổn nhiều, đồng bộ màu và hình thể với răng thật kề bên."),
    ("Trồng răng Implant", "Phục hồi răng đã mất bằng trụ implant và mão sứ chế tác tại lab trong nhà."),
    ("Niềng răng trong suốt", "Khay niềng trong suốt tháo lắp linh hoạt, kín đáo cho người trưởng thành bận rộn."),
    ("Tẩy trắng răng", "Làm sáng răng bằng công nghệ ánh sáng lạnh, kiểm soát ê buốt, kết quả tự nhiên không trắng giả."),
    ("Điều trị cười hở lợi", "Cân chỉnh đường viền nướu bằng laser nhẹ nhàng, cho nụ cười hài hoà hơn."),
]
svc_rows = "\n      ".join(
    f'<a class="p-service" href="dich-vu-chi-tiet.html"><span><h2>{n}</h2><p>{d}</p></span><span class="c-link">Tìm hiểu thêm</span></a>'
    for n, d in services)
main_services = f"""<main id="main">
    <section class="p-head">
      <p class="c-eyebrow">Dịch vụ</p>
      <h1>NHA KHOA THẨM MỸ</h1>
      <p>Nha khoa thẩm mỹ vừa là nghệ thuật vừa là khoa học. Tại AURA, mỗi dịch vụ đều bắt đầu từ việc lắng nghe — và kết thúc bằng một nụ cười chỉ thuộc về bạn.</p>
    </section>
    <div class="p-fullimg"><img src="assets/images/veneer.jpg" alt="Những mặt sứ veneer thủ công trên mẫu hàm" width="900" height="1350" fetchpriority="high" decoding="async"></div>
    <section class="c-section">
      <div class="c-narrow"><h2>Tất cả dịch vụ thẩm mỹ</h2></div>
      <div class="p-services u-mt">
      {svc_rows}
      </div>
    </section>
    <section class="c-section u-pt0">
      <div class="c-narrow"><h2>Câu hỏi thường gặp</h2></div>
      <div class="u-mt">{faq([
        ("Nha khoa thẩm mỹ khác nha khoa tổng quát thế nào?", "Nha khoa tổng quát tập trung vào sức khoẻ và điều trị bệnh lý; nha khoa thẩm mỹ tập trung vào hình thể, màu sắc và sự hài hoà của nụ cười với gương mặt. Tại AURA, hai mảng luôn đi cùng nhau — đẹp phải đi đôi với khoẻ."),
        ("Điều trị có đau không?", "Hầu hết các thủ thuật thẩm mỹ đều nhẹ nhàng và có gây tê tại chỗ. Đội ngũ sẽ giải thích từng bước trước khi thực hiện để bạn hoàn toàn yên tâm."),
        ("Chi phí được tính thế nào?", "Sau buổi tư vấn và phân tích, bạn nhận kế hoạch điều trị cùng báo giá trọn gói bằng văn bản trước khi quyết định — không phát sinh bất ngờ."),
        ("Tôi ở xa, có tư vấn trước được không?", "Có. Bạn có thể gửi ảnh nụ cười qua trang Đặt lịch, bác sĩ sẽ phản hồi nhận định sơ bộ và gợi ý hướng điều trị trước buổi gặp trực tiếp."),
      ])}</div>
    </section>
    {cta_band()}
  </main>"""

# ---------- CHI TIẾT DỊCH VỤ: VENEER ----------
main_detail = f"""<main id="main">
    <section class="p-head">
      <p class="c-eyebrow">Dịch vụ</p>
      <h1>DÁN SỨ VENEER</h1>
      <p>Dịch vụ được lựa chọn nhiều nhất tại AURA. Mặt sứ mỏng như cánh hoa, chế tác riêng cho từng chiếc răng và từng gương mặt — bảo tồn tối đa răng thật của bạn.</p>
    </section>
    <section class="c-section u-pt0">
      <div class="c-wide p-split">
        <img src="assets/images/veneer.jpg" alt="Mặt sứ veneer thủ công trên mẫu hàm thạch cao" width="900" height="1350" fetchpriority="high" decoding="async">
        <div>
          <p class="c-eyebrow">Triết lý</p>
          <h2>Triết lý của chúng tôi về veneer</h2>
          <p>Một bộ veneer đẹp không phải là bộ veneer trắng nhất hay đều nhất — mà là bộ veneer khiến người khác không nhận ra bạn đã làm răng. Chúng tôi giữ lại những nét riêng rất nhỏ của răng thật: độ trong ở cạnh cắn, vân sứ mờ, sự không hoàn hảo có chủ đích.</p>
          <p>Mỗi thiết kế đều bắt đầu từ gương mặt của bạn: tỉ lệ vàng, đường cười, cách bạn nói và cười trong đời thường.</p>
        </div>
      </div>
    </section>
    <section class="c-section u-pt0">
      <div class="c-narrow"><h2>Một loại veneer cho mỗi nụ cười</h2></div>
      <div class="c-wide p-cards u-mt">
        <article class="p-card"><h3>Veneer không mài</h3><p>Siêu mỏng, dán trực tiếp lên răng mà gần như không cần mài — phù hợp răng thưa nhẹ, răng nhỏ hoặc muốn tăng thể tích ít.</p></article>
        <article class="p-card"><h3>Veneer sứ E.max</h3><p>Sứ thuỷ tinh cường lực, độ trong và độ bền cân bằng — lựa chọn phổ biến nhất cho hầu hết các ca thẩm mỹ.</p></article>
        <article class="p-card"><h3>Veneer thủ công Feldspathic</h3><p>Đắp lớp hoàn toàn bằng tay bởi nghệ nhân lab, tái tạo vân và độ sâu màu như răng thật — dành cho những yêu cầu khắt khe nhất.</p></article>
      </div>
    </section>
    <div class="p-fullimg"><img src="assets/images/hero.jpg" alt="Nghệ nhân đang vẽ tay mặt sứ trong xưởng chế tác" width="1600" height="1066" loading="lazy" decoding="async"></div>
    <section class="c-section">
      <div class="c-narrow"><h2>Điều gì làm veneer của AURA khác biệt?</h2></div>
      <div class="c-wide p-cards u-mt">
        <article class="p-card"><h3>Thiết kế cho gương mặt</h3><p>Không dùng mẫu răng có sẵn. Hình thể từng chiếc răng được vẽ theo tỉ lệ và cá tính của chính bạn.</p></article>
        <article class="p-card"><h3>Chế tác thủ công</h3><p>Lab nằm ngay trong phòng khám; nghệ nhân và bác sĩ trao đổi trực tiếp trên từng ca, chỉnh sửa đến từng phần mười milimét.</p></article>
        <article class="p-card"><h3>Tự nhiên trên hết</h3><p>Chúng tôi sẵn sàng từ chối một yêu cầu "trắng hơn nữa" nếu nó làm mất đi vẻ tự nhiên của bạn.</p></article>
      </div>
      <p class="u-center u-mt"><a class="c-link" href="nu-cuoi.html">Xem thư viện nụ cười</a></p>
    </section>
    <section class="c-section u-pt0">
      <div class="c-narrow"><h2>Câu hỏi về veneer</h2></div>
      <div class="u-mt">{faq([
        ("Veneer dùng được bao lâu?", "Với chăm sóc đúng cách, veneer sứ thường bền 10–15 năm hoặc hơn. AURA bảo hành và nhắc lịch kiểm tra định kỳ để phát hiện sớm mọi vấn đề."),
        ("Có phải mài răng nhiều không?", "Không. Veneer hiện đại chỉ cần sửa soạn tối thiểu trên bề mặt men, nhiều trường hợp không cần mài. Bác sĩ sẽ nói rõ mức độ can thiệp của ca của bạn ngay từ buổi tư vấn."),
        ("Quy trình mất mấy buổi hẹn?", "Thường 2–3 buổi: tư vấn & thiết kế, gắn thử để bạn duyệt, và gắn chính thức. Trong thời gian chờ lab, bạn được gắn răng tạm đúng hình dáng đã duyệt."),
        ("Veneer có bị đổi màu không?", "Sứ không thấm màu như răng thật nên giữ màu rất lâu. Bạn vẫn cần vệ sinh và cạo vôi định kỳ để bảo vệ răng thật phía dưới."),
      ])}</div>
    </section>
    {cta_band("Sẵn sàng thay đổi nụ cười của bạn?")}
  </main>"""

# ---------- THƯ VIỆN NỤ CƯỜI ----------
tiles = "\n          ".join([
    pair_tile("pair-1.jpg", "Cặp trước/sau: nụ cười ố vàng và nụ cười trắng đều sau veneer", "Trước / Sau · Veneer"),
    pair_tile("pair-2.jpg", "Cặp chân dung trước/sau của khách hàng nữ", "Trước / Sau · Chân dung"),
    pair_tile("pair-3.jpg", "Cặp trước/sau: răng nhiễm màu có khe thưa và hàm răng thẳng trắng", "Trước / Sau · Nam"),
    pair_tile("pair-4.jpg", "Cặp trước/sau: phục hình cho khách hàng nữ trung niên", "Trước / Sau · Phục hình"),
    pair_tile("pair-5.jpg", "Cặp chân dung trước/sau của khách hàng nam trên nền đen", "Trước / Sau · Chân dung"),
    pair_tile("pair-6.jpg", "Cặp trước/sau: khe thưa răng cửa và nụ cười khép kín sau veneer", "Trước / Sau · Veneer"),
    pair_tile("pair-1.jpg", "Cặp trước/sau: nụ cười ố vàng và nụ cười trắng đều sau veneer", "Trước / Sau · Veneer"),
    pair_tile("pair-3.jpg", "Cặp trước/sau: răng nhiễm màu có khe thưa và hàm răng thẳng trắng", "Trước / Sau · Nam"),
    pair_tile("pair-6.jpg", "Cặp trước/sau: khe thưa răng cửa và nụ cười khép kín sau veneer", "Trước / Sau · Veneer"),
])
main_gallery = f"""<main id="main">
    <section class="p-head">
      <p class="c-eyebrow">Thư viện nụ cười</p>
      <h1>TRƯỚC &amp; SAU</h1>
      <p>Mỗi nụ cười dưới đây là một câu chuyện riêng. Ảnh trong thư viện là ảnh mẫu minh hoạ cho giao diện — khi tích hợp cho khách, thay bằng ảnh ca điều trị thật đã có sự đồng ý của khách hàng.</p>
    </section>
    <section class="c-section u-pt0">
      <div class="c-wide">
        <div class="p-gallery">
          {tiles}
        </div>
      </div>
    </section>
    {cta_band()}
  </main>"""

# ---------- CASE NỤ CƯỜI ----------
def carousel(cid, imgs):
    slides = "\n              ".join(
        f'<img src="assets/images/{src}" alt="{alt}" width="1000" height="666" loading="lazy" decoding="async">' for src, alt in imgs)
    return f"""<div class="c-carousel" data-carousel id="{cid}">
            <div class="c-carousel__track" data-track>
              {slides}
            </div>
            <button type="button" class="c-carousel__btn c-carousel__btn--prev" data-prev aria-label="Ảnh trước">‹</button>
            <button type="button" class="c-carousel__btn c-carousel__btn--next" data-next aria-label="Ảnh tiếp">›</button>
            <span class="c-carousel__count" data-count>1 / {len(imgs)}</span>
          </div>"""

main_case = f"""<main id="main">
    <section class="p-head">
      <p class="c-eyebrow p-case__label">Câu chuyện khách hàng</p>
      <h1>ĐIỀU TRỊ CƯỜI HỞ LỢI</h1>
    </section>
    <section class="c-section u-pt0">
      <div class="p-case__body">
        <p>Khách hàng nữ, 28 tuổi, đến AURA với mong muốn duy nhất: "Em muốn cười thoải mái trong ảnh cưới mà không phải lấy tay che miệng." Khám lâm sàng cho thấy đường viền nướu hai bên không đều và phần nướu lộ nhiều khi cười lớn, dù răng và khớp cắn hoàn toàn khoẻ mạnh.</p>
        <p>Điều chị quan tâm nhất không phải là "trắng hơn" hay "đều hơn" — mà là sự tự nhiên. Chị sợ kết quả trông giả, sợ người quen nhận ra mình vừa làm răng. Vì vậy kế hoạch được giữ ở mức can thiệp tối thiểu: cân chỉnh đường viền nướu bằng laser, kết hợp veneer mỏng cho bốn răng cửa để hài hoà tỉ lệ.</p>
        <p>Sau hai buổi hẹn, đường cười cân đối hơn rõ rệt nhưng vẫn là nụ cười của chính chị — chỉ tự tin hơn. Đó là kiểu kết quả mà AURA theo đuổi trong mọi ca điều trị.</p>
      </div>
      <div class="p-case__shots u-mt">
        <figure>
          <figcaption>Trước điều trị</figcaption>
          {carousel("before", [("case-before.jpg", "Cận cảnh nụ cười trước điều trị"), ("smile-3.jpg", "Chân dung trước điều trị")])}
        </figure>
        <figure>
          <figcaption>Sau điều trị</figcaption>
          {carousel("after", [("case-after.jpg", "Cận cảnh nụ cười sau điều trị veneer"), ("smile-1.jpg", "Chân dung sau điều trị")])}
        </figure>
      </div>
      <p class="p-note">Ảnh minh hoạ cho giao diện mẫu; ảnh ca thật sẽ được thay khi tích hợp và có sự đồng ý của khách hàng.</p>
    </section>
    <section class="c-section u-pt0">
      <div class="c-narrow"><h2>Thêm những nụ cười khác</h2></div>
      <div class="c-wide u-mt">
        <div class="p-gallery">
          {tile("smile-2.jpg", "Nụ cười sau điều trị — khách hàng nam", "Nam · Thiết kế nụ cười")}
          {tile("smile-3.jpg", "Nụ cười sau điều trị — khách hàng nữ trung niên", "Nữ · Phục hình")}
          {tile("smile-1.jpg", "Nụ cười sau điều trị — khách hàng nữ", "Nữ · Veneer")}
        </div>
        <p class="u-center u-mt"><a class="c-link" href="nu-cuoi.html">Xem tất cả nụ cười</a></p>
      </div>
    </section>
    {cta_band()}
  </main>"""

# ---------- VỀ CHÚNG TÔI ----------
main_about = f"""<main id="main">
    <section class="p-head">
      <p class="c-eyebrow">Về chúng tôi</p>
      <h1>TRẢI NGHIỆM AURA</h1>
      <p>AURA Aesthetic ra đời từ một niềm tin đơn giản: đi nha khoa có thể là một trải nghiệm đẹp — yên tĩnh, riêng tư và đầy cảm hứng như bước vào một phòng trưng bày nghệ thuật.</p>
    </section>
    <div class="p-fullimg"><img src="assets/images/lounge.jpg" alt="Không gian nội thất gỗ tối yên tĩnh của phòng khám AURA" width="1280" height="853" fetchpriority="high" decoding="async"></div>
    <section class="c-section">
      <div class="c-wide p-split">
        <div>
          <p class="c-eyebrow">Người sáng lập</p>
          <h2>Người đứng sau thương hiệu</h2>
          <p>“Không chỉ là sửa lại hàm răng — đó là thay đổi cách một người nhìn chính mình mỗi sáng.”</p>
          <p>Bác sĩ sáng lập của AURA (tên và lý lịch là nội dung mẫu — thay bằng thông tin thật khi tích hợp) đã dành hơn 15 năm cho nha khoa thẩm mỹ và phục hình, với triết lý nhất quán: bảo tồn tối đa răng thật, can thiệp tối thiểu, và không bao giờ đánh đổi sự tự nhiên lấy sự nổi bật.</p>
          <p>Mỗi kế hoạch điều trị tại AURA đều qua tay bác sĩ sáng lập duyệt lần cuối trước khi thực hiện.</p>
        </div>
        <img src="assets/images/founder.jpg" alt="Bác sĩ sáng lập AURA Aesthetic" width="900" height="1350" loading="lazy" decoding="async">
      </div>
    </section>
    <section class="c-section u-pt0">
      <div class="c-narrow"><h2>Đội ngũ của chúng tôi</h2></div>
      <div class="c-wide p-team u-mt">
        <article class="p-person">
          <img src="assets/images/founder.jpg" alt="Bác sĩ sáng lập" width="900" height="1350" loading="lazy" decoding="async">
          <h3>Bác sĩ Sáng lập</h3>
          <p>Giám đốc chuyên môn · Thẩm mỹ &amp; phục hình</p>
        </article>
        <article class="p-person">
          <img src="assets/images/doctor-2.jpg" alt="Bác sĩ thẩm mỹ tại AURA" width="900" height="1800" loading="lazy" decoding="async">
          <h3>Bác sĩ Thẩm mỹ</h3>
          <p>Veneer &amp; thiết kế nụ cười</p>
        </article>
        <article class="p-person">
          <img src="assets/images/ceramist.jpg" alt="Giám đốc lab chế tác" width="900" height="1350" loading="lazy" decoding="async">
          <h3>Giám đốc Lab</h3>
          <p>Nghệ nhân chế tác sứ thủ công</p>
        </article>
      </div>
    </section>
    {cta_band()}
  </main>"""

# ---------- ĐẶT LỊCH ----------
main_booking = f"""<main id="main">
    <section class="p-head p-head--dark">
      <p class="c-eyebrow">Đặt lịch tư vấn</p>
      <h1>CHỌN CƠ SỞ CỦA BẠN</h1>
      <p>Chọn cơ sở gần bạn nhất, để lại thông tin — điều phối viên của AURA sẽ gọi lại để xếp lịch vào thời gian phù hợp với bạn.</p>
      <div class="p-places u-mt">
        <article class="p-place">
          <img src="assets/images/city-hcm.jpg" alt="Đường chân trời TP. Hồ Chí Minh lúc hoàng hôn" width="1200" height="800" fetchpriority="high" decoding="async">
          <div class="p-place__body">
            <h3>TP. Hồ Chí Minh</h3>
            <p>123 Đường Mẫu, Phường Bến Nghé, Quận 1 · 0900 000 000</p>
            <a class="c-link" href="#form-dat-lich">Đặt lịch tại đây</a>
          </div>
        </article>
        <article class="p-place">
          <img src="assets/images/city-hn.jpg" alt="Hồ Hoàn Kiếm, Hà Nội lúc hoàng hôn" width="1200" height="800" loading="lazy" decoding="async">
          <div class="p-place__body">
            <h3>Hà Nội</h3>
            <p>45 Phố Mẫu, Quận Hoàn Kiếm · 0911 111 111</p>
            <a class="c-link" href="#form-dat-lich">Đặt lịch tại đây</a>
          </div>
        </article>
      </div>
    </section>
    <section class="c-section" id="form-dat-lich">
      <div class="c-narrow">
        <h2>Để lại thông tin</h2>
        <p>Thông tin của bạn được lưu trữ an toàn và chỉ dùng cho việc liên hệ xếp lịch.</p>
      </div>
      <div class="p-booking-form u-mt">
        <form class="c-form" action="#" method="get">
          <div class="c-form__row">
            <div><label for="bk-name">Họ và tên *</label><input id="bk-name" name="name" type="text" required autocomplete="name"></div>
            <div><label for="bk-phone">Số điện thoại *</label><input id="bk-phone" name="phone" type="tel" required autocomplete="tel"></div>
          </div>
          <div><label for="bk-email">Email *</label><input id="bk-email" name="email" type="email" required autocomplete="email"></div>
          <div class="c-form__row">
            <div>
              <label for="bk-place">Cơ sở *</label>
              <select id="bk-place" name="place" required>
                <option value="">— Chọn cơ sở —</option>
                <option>TP. Hồ Chí Minh</option>
                <option>Hà Nội</option>
              </select>
            </div>
            <div>
              <label for="bk-doctor">Bác sĩ mong muốn</label>
              <select id="bk-doctor" name="doctor">
                <option value="">— Không chỉ định —</option>
                <option>Bác sĩ Sáng lập</option>
                <option>Bác sĩ Thẩm mỹ</option>
              </select>
            </div>
          </div>
          <div><label for="bk-msg">Điều bạn quan tâm</label><textarea id="bk-msg" name="message" rows="4"></textarea></div>
          <p class="u-center"><button type="button" class="c-btn" data-dialog-open="booking-dialog">Gửi yêu cầu</button></p>
        </form>
        <p class="p-note">Đây là form mẫu trong giao diện. Khi tích hợp cho khách, yêu cầu sẽ được gửi về hệ thống quản lý lịch hẹn / email của phòng khám.</p>
      </div>
    </section>
    <dialog class="c-dialog" id="booking-dialog" aria-labelledby="booking-title">
      <div class="c-dialog__inner">
        <button type="button" class="c-dialog__close" data-dialog-close aria-label="Đóng">✕</button>
        <h2 id="booking-title">Cảm ơn bạn</h2>
        <p>Yêu cầu của bạn đã được ghi nhận (bản mẫu). Điều phối viên sẽ gọi lại trong giờ làm việc để xác nhận lịch tư vấn.</p>
      </div>
    </dialog>
  </main>"""

# ---------- HỖ TRỢ ----------
main_support = f"""<main id="main">
    <section class="p-head">
      <p class="c-eyebrow">Hỗ trợ</p>
      <h1>CÂU HỎI THƯỜNG GẶP</h1>
      <p>Chưa tìm thấy điều bạn cần? Gọi <a href="tel:+84900000000">0900 000 000</a> hoặc ghé trang <a href="dat-lich.html">Đặt lịch</a> để lại lời nhắn.</p>
    </section>
    <section class="c-section u-pt0">
      <div>{faq([
        ("Buổi tư vấn đầu tiên gồm những gì?", "Trò chuyện về mong muốn của bạn, khám và chụp ảnh nụ cười, quét 3D nếu cần, rồi bác sĩ trình bày hướng điều trị cùng báo giá trọn gói. Bạn không có nghĩa vụ phải điều trị sau buổi tư vấn."),
        ("AURA có bảo hành không?", "Có. Veneer và phục hình sứ được bảo hành theo chính sách bằng văn bản, kèm lịch kiểm tra định kỳ miễn phí trong thời gian bảo hành."),
        ("Tôi có thể trả góp không?", "Phòng khám hỗ trợ trả góp qua thẻ tín dụng và đối tác tài chính — chi tiết sẽ được tư vấn rõ ràng trong kế hoạch điều trị của bạn. (Chính sách mẫu, thay bằng chính sách thật khi tích hợp.)"),
        ("Làm sao chăm sóc veneer tại nhà?", "Đánh răng mềm hai lần mỗi ngày, dùng chỉ nha khoa, tránh cắn vật quá cứng bằng răng cửa và tái khám 6 tháng một lần."),
        ("Chính sách bảo mật thông tin thế nào?", "Thông tin và hình ảnh của bạn chỉ dùng cho điều trị; ảnh ca lâm sàng chỉ được công bố khi có văn bản đồng ý của bạn."),
        ("Giờ làm việc của phòng khám?", "Thứ 2 – Thứ 7: 8:30 – 19:30. Chủ nhật: nghỉ (nhận lịch hẹn trước qua điện thoại)."),
      ])}</div>
    </section>
    {cta_band()}
  </main>"""

pages = {
    "dich-vu.html": ("Dịch vụ nha khoa thẩm mỹ — AURA Aesthetic", "Dán sứ veneer, thiết kế nụ cười, implant, niềng trong suốt và các dịch vụ thẩm mỹ tại AURA Aesthetic.", main_services),
    "dich-vu-chi-tiet.html": ("Dán sứ Veneer — AURA Aesthetic", "Veneer sứ chế tác thủ công, thiết kế riêng cho từng gương mặt, bảo tồn tối đa răng thật.", main_detail),
    "nu-cuoi.html": ("Thư viện nụ cười trước & sau — AURA Aesthetic", "Những câu chuyện nụ cười tại AURA Aesthetic: tự nhiên, tinh tế, không sao chép.", main_gallery),
    "ca-nu-cuoi.html": ("Câu chuyện: Điều trị cười hở lợi — AURA Aesthetic", "Câu chuyện khách hàng điều trị cười hở lợi với can thiệp tối thiểu tại AURA Aesthetic.", main_case),
    "ve-chung-toi.html": ("Về chúng tôi — AURA Aesthetic", "Triết lý, người sáng lập và đội ngũ AURA Aesthetic — nha khoa như một nghệ thuật.", main_about),
    "dat-lich.html": ("Đặt lịch tư vấn — AURA Aesthetic", "Chọn cơ sở TP. Hồ Chí Minh hoặc Hà Nội và để lại thông tin để được gọi lại xếp lịch.", main_booking),
    "ho-tro.html": ("Câu hỏi thường gặp — AURA Aesthetic", "Tư vấn, bảo hành, trả góp, chăm sóc và bảo mật tại AURA Aesthetic.", main_support),
}
for fname, (title, desc, main) in pages.items():
    (SRC / fname).write_text(page(title, desc, main), encoding="utf-8")
    print("wrote", fname)
