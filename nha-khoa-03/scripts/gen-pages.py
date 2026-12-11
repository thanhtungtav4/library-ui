#!/usr/bin/env python3
"""Generate sub-pages reusing chrome (header/menu + footer/dialogs) from index.html.
Anchor menu links (#...) are rewritten to index.html#... on sub-pages."""
import pathlib

SRC = pathlib.Path(__file__).resolve().parent.parent / "src"
index = (SRC / "index.html").read_text(encoding="utf-8")

head_end = index.index("</head>") + len("</head>")
header_end = index.index("<main>") + len("<main>")
footer_start = index.index("<footer")
HEAD = index[:head_end]
HEADER = index[head_end:header_end].replace('href="#', 'href="index.html#')
FOOTER = index[footer_start:]

HOME_TITLE = "RÊU Dental Studio — Nha khoa thẩm mỹ khiến bạn mỉm cười"
HOME_DESC = "RÊU Dental Studio (thương hiệu mẫu) — studio nha khoa thẩm mỹ: veneer sứ, implant, niềng trong suốt, chẩn đoán toàn diện. Không gian xanh rêu tĩnh lặng, kết quả xem trước bằng mô phỏng số."


def chrome(title, desc, main):
    head = HEAD.replace(f"<title>{HOME_TITLE}</title>", f"<title>{title}</title>").replace(
        f'content="{HOME_DESC}"', f'content="{desc}"'
    )
    return head + HEADER + main + "\n</main>\n" + FOOTER


def page_hero(label, h1, sub, video_img=None, video_alt=""):
    video = ""
    if video_img:
        video = f"""
    <div class="p-page-hero__video">
      <img src="assets/images/{video_img}" alt="{video_alt}" width="800" height="1000">
      <button class="c-play js-demo-open" type="button" aria-label="Xem phim giới thiệu">
        <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l13-7.5z"/></svg>
      </button>
    </div>"""
    return f"""
  <section class="p-page-hero">
    <div class="p-page-hero__strip" aria-hidden="true">
      <img src="assets/images/mountain.jpg" alt="" width="680" height="1209">
    </div>{video}
    <div class="p-page-hero__in">
      <p class="c-label">{label}</p>
      <h1>{h1}</h1>
      <p class="p-page-hero__sub">{sub}</p>
      <a class="c-pill c-pill--mint" href="dat-lich.html">Đặt lịch thăm khám</a>
    </div>
  </section>
"""


# ---------------------------------------------------------------- dich-vu-chi-tiet
detail = page_hero(
    "Dịch vụ · Veneer sứ",
    "Veneer sứ — <em>mỏng như cánh hoa</em>",
    "Mặt dán sứ chế tác thủ công tại lab trong studio, thiết kế theo khuôn mặt và thử mẫu trực tiếp trước khi gắn cố định.",
    "smile-a.jpg", "Nụ cười veneer sứ tự nhiên (ảnh mẫu)",
) + """
  <section class="c-section c-section--mint">
    <div class="c-frame">
      <div class="p-sticky-cols js-vprogress-wrap">
        <div class="p-sticky-cols__side">
          <div class="p-vprogress js-vprogress" aria-hidden="true"><i></i></div>
          <div>
            <p class="c-label">Về veneer</p>
            <h2 class="c-h2">Một lớp sứ mỏng, <em>một nụ cười mới</em></h2>
          </div>
        </div>
        <div class="p-sticky-cols__body">
          <div>
            <h3>Thiết kế trước, mài răng sau</h3>
            <p>Mọi ca veneer tại RÊU bắt đầu bằng mô phỏng số và mẫu thử mock-up trên miệng. Bạn nhìn thấy, cảm nhận và chỉnh sửa nụ cười mới cùng bác sĩ — chỉ khi thật sự hài lòng, điều trị mới bắt đầu.</p>
          </div>
          <div>
            <h3>Bảo tồn tối đa mô răng thật</h3>
            <p>Mặt dán sứ siêu mỏng cho phép mài rất ít, nhiều trường hợp gần như không mài. Men răng thật được giữ lại tối đa — nền tảng cho nụ cười bền vững lâu dài.</p>
          </div>
          <div>
            <h3>Chế tác thủ công tại lab studio</h3>
            <p>Nghệ nhân sứ làm việc ngay trong studio, đối chiếu màu và độ trong mờ dưới ánh sáng tự nhiên cùng bác sĩ điều trị. Mỗi mặt dán là một tác phẩm riêng, không sản xuất hàng loạt.</p>
          </div>
          <div>
            <h3>Tự nhiên đến mức không ai nhận ra</h3>
            <p>Chúng tôi theo đuổi vẻ đẹp lặng: răng đều hơn, sáng hơn nhưng vẫn là bạn. Mục tiêu là lời khen "trông bạn tươi tắn quá", không phải "bạn làm răng ở đâu vậy".</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="c-section c-section--mint">
    <div class="c-frame">
      <h2 class="c-h2">Khi nào veneer <em>là lựa chọn đúng?</em></h2>
      <ol class="p-numlist">
        <li><span class="p-numlist__num">01</span><div><h3>Răng xỉn màu không đáp ứng tẩy trắng</h3><p>Nhiễm màu sâu do thuốc, fluor hoặc tuổi tác — veneer che phủ và cho màu sáng ổn định lâu dài.</p></div></li>
        <li><span class="p-numlist__num">02</span><div><h3>Răng thưa, mẻ hoặc không đều nhẹ</h3><p>Đóng khe thưa, sửa cạnh mẻ và cân chỉnh hình thể răng trong vài buổi hẹn, không cần niềng.</p></div></li>
        <li><span class="p-numlist__num">03</span><div><h3>Răng mòn, ngắn do nghiến</h3><p>Khôi phục chiều dài và đường cười, kết hợp máng chống nghiến bảo vệ kết quả.</p></div></li>
        <li><span class="p-numlist__num">04</span><div><h3>Muốn thay đổi nụ cười toàn diện</h3><p>Thiết kế lại hình thể, màu sắc và tỷ lệ cả hàm răng hài hoà với khuôn mặt.</p></div></li>
      </ol>
      <div class="p-offer u-mt">
        <div>
          <p class="c-label">Ưu đãi chẩn đoán</p>
          <h2>Chẩn đoán toàn diện + thiết kế nụ cười</h2>
        </div>
        <div class="p-offer__prices">
          <p class="p-offer__old">4.300.000đ</p>
          <p class="p-offer__new">2.800.000đ</p>
          <a class="c-pill c-pill--mint" href="dat-lich.html">Đặt lịch chẩn đoán</a>
        </div>
      </div>
    </div>
  </section>

  <section class="c-section c-section--mint">
    <div class="c-frame">
      <h2 class="c-h2">Quy trình <em>bốn bước</em> thong thả</h2>
      <div class="p-steps">
        <article class="p-step"><p class="p-step__num">1</p><h3>Chẩn đoán &amp; thiết kế</h3><p>Khám, chụp phim, quét 3D và mô phỏng nụ cười số theo khuôn mặt của bạn.</p></article>
        <article class="p-step"><p class="p-step__num">2</p><h3>Thử mẫu mock-up</h3><p>Bạn đeo thử nụ cười mới trong sinh hoạt thật vài ngày và góp ý chỉnh sửa.</p></article>
        <article class="p-step"><p class="p-step__num">3</p><h3>Chế tác tại lab</h3><p>Nghệ nhân sứ chế tác từng mặt dán thủ công; răng tạm bảo vệ trong lúc chờ.</p></article>
        <article class="p-step"><p class="p-step__num">4</p><h3>Gắn cố định &amp; chăm sóc</h3><p>Thử, tinh chỉnh khớp cắn và gắn cố định. Tái khám kiểm tra sau một tuần.</p></article>
      </div>

      <div class="p-story">
        <div class="p-story__media">
          <img src="assets/images/smile-c.jpg" alt="Khách hàng sau điều trị veneer (ảnh mẫu)" width="800" height="1000" loading="lazy">
          <button class="c-play js-demo-open" type="button" aria-label="Xem câu chuyện của khách hàng">
            <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l13-7.5z"/></svg>
          </button>
        </div>
        <dl>
          <div><dt>Mục tiêu</dt><dd>Chị Lan (52 tuổi, nhân vật mẫu) muốn nụ cười tươi trẻ hơn cho lễ cưới của con gái, nhưng sợ răng sứ trông giả và sợ mài răng nhiều.</dd></div>
          <div><dt>Chúng tôi đã làm</dt><dd>Thiết kế số và mock-up thử hai tuần; 8 mặt dán sứ siêu mỏng hàm trên, mài tối thiểu, màu sáng tự nhiên theo tông da.</dd></div>
          <div><dt>Kết quả</dt><dd>Ba buổi hẹn trong ba tuần. Chị cười thoải mái trong mọi bức ảnh cưới — và không ai nhận ra chị đã làm răng.</dd></div>
        </dl>
      </div>

      <div class="p-cases">
        <article class="p-case">
          <img src="assets/images/pair-1.jpg" alt="Cặp ảnh trước và sau veneer (ảnh mẫu)" width="800" height="800" loading="lazy">
          <h3>Ca 01 — Đóng khe thưa</h3>
          <p>6 mặt dán sứ, không mài răng. Hoàn thành trong 2 buổi hẹn.</p>
        </article>
        <article class="p-case">
          <img src="assets/images/pair-3.jpg" alt="Cặp ảnh trước và sau phục hình (ảnh mẫu)" width="800" height="800" loading="lazy">
          <h3>Ca 02 — Răng nhiễm màu</h3>
          <p>8 mặt dán che phủ màu nhiễm sâu, giữ nguyên hình thể tự nhiên.</p>
        </article>
        <article class="p-case">
          <img src="assets/images/pair-6.jpg" alt="Cặp ảnh trước và sau thiết kế nụ cười (ảnh mẫu)" width="800" height="800" loading="lazy">
          <h3>Ca 03 — Thiết kế nụ cười</h3>
          <p>10 mặt dán kết hợp chỉnh đường viền nướu bằng laser nhẹ nhàng.</p>
        </article>
      </div>
      <p class="u-note u-mt">Ảnh ca điều trị là ảnh mẫu minh họa bố cục — khi tích hợp, thay bằng ảnh ca thật kèm văn bản đồng ý của khách hàng.</p>
    </div>
  </section>

  <section class="c-section c-section--mint">
    <div class="c-frame">
      <h2 class="c-h2">Khách hàng <em>nói gì</em></h2>
      <div class="p-reviews">
        <figure class="p-review">
          <p class="p-review__stars" aria-label="5 trên 5 sao">★★★★★</p>
          <blockquote>"Tôi được đeo thử nụ cười mới hai tuần trước khi quyết định. Cảm giác kiểm soát được mọi thứ khiến nỗi sợ biến mất."</blockquote>
          <figcaption>Chị Lan — Veneer sứ (mẫu)</figcaption>
        </figure>
        <figure class="p-review">
          <p class="p-review__stars" aria-label="5 trên 5 sao">★★★★★</p>
          <blockquote>"Không ai ở công ty nhận ra tôi làm răng, chỉ khen trông tươi hơn. Đúng điều tôi muốn."</blockquote>
          <figcaption>Anh Tuấn — Veneer sứ (mẫu)</figcaption>
        </figure>
        <figure class="p-review">
          <p class="p-review__stars" aria-label="5 trên 5 sao">★★★★★</p>
          <blockquote>"Phòng riêng, nhạc nhẹ, bác sĩ giải thích từng bước. Buổi gắn răng xong tôi còn ngạc nhiên vì nhanh thế."</blockquote>
          <figcaption>Chị Mai — Veneer sứ (mẫu)</figcaption>
        </figure>
      </div>
      <div class="c-faq u-mt">
        <div class="c-faq__group">
          <h3>Hỏi đáp về veneer</h3>
          <details open>
            <summary>Veneer có bền không, dùng được bao lâu?</summary>
            <p>Với chăm sóc đúng và tái khám định kỳ, mặt dán sứ chất lượng cao thường bền 10–15 năm trở lên. Studio bảo hành mặt dán theo chính sách ghi rõ trong kế hoạch điều trị. (Thông tin mẫu)</p>
          </details>
          <details>
            <summary>Làm veneer có phải mài nhiều răng không?</summary>
            <p>Phần lớn ca chỉ mài rất ít hoặc không mài nhờ sứ siêu mỏng. Mức độ mài được quyết định sau mô phỏng và luôn được trao đổi trước với bạn.</p>
          </details>
          <details>
            <summary>Sau khi làm veneer ăn uống thế nào?</summary>
            <p>Bạn ăn uống bình thường sau vài ngày thích nghi. Chỉ cần tránh cắn vật quá cứng bằng răng cửa và đeo máng chống nghiến nếu có thói quen nghiến răng.</p>
          </details>
        </div>
      </div>
    </div>
  </section>
"""
(SRC / "dich-vu-chi-tiet.html").write_text(
    chrome("Veneer sứ — RÊU Dental Studio",
           "Veneer sứ tại RÊU Dental Studio (mẫu): thiết kế nụ cười số, thử mock-up, chế tác thủ công tại lab studio, giá từ 6.500.000đ/răng.",
           detail),
    encoding="utf-8",
)
print("dich-vu-chi-tiet done")


# ---------------------------------------------------------------- bang-gia
def price(name, amount, items, small="từ"):
    lis = "".join(f"<li>{i}</li>" for i in items)
    amt = f"<small>{small}</small>{amount}" if small else amount
    return f"""
          <article class="c-price">
            <div class="c-price__head">
              <h3 class="c-price__name">{name}</h3>
              <p class="c-price__amount">{amt}</p>
            </div>
            <ul>{lis}</ul>
          </article>"""


bang_gia = page_hero(
    "Bảng giá",
    "Bảng giá — <em>đầu tư</em> cho nụ cười",
    "Giá mẫu tham khảo cho mọi nhóm dịch vụ. Chi phí chính xác của bạn được chốt trong kế hoạch điều trị sau buổi chẩn đoán toàn diện — minh bạch, không phát sinh.",
) + """
  <section class="c-section c-section--mint">
    <div class="c-frame">
      <h2 class="c-h2">Chẩn đoán <em>toàn diện</em></h2>
""" + price("Chẩn đoán toàn diện", "2.800.000đ", [
    "Khám và tư vấn cùng bác sĩ chuyên khoa (60 phút)",
    "Chụp phim toàn cảnh và CT 3D khi cần thiết",
    "Quét dấu răng số và phân tích nụ cười",
    "Kế hoạch điều trị chi tiết kèm chi phí minh bạch",
], small="") + price("Tư vấn thiết kế nụ cười", "1.500.000đ", [
    "Mô phỏng nụ cười số theo khuôn mặt",
    "Thử mẫu mock-up trực tiếp trên miệng",
]) + """
      <h2 class="c-h2 u-mt">Vệ sinh &amp; <em>chăm sóc</em></h2>
""" + price("Vệ sinh chuyên sâu", "1.100.000đ", [
    "Lấy cao răng bằng sóng siêu âm nhẹ nhàng",
    "Đánh bóng và thổi cát làm sạch mảng bám",
    "Hướng dẫn chăm sóc tại nhà cá nhân hoá",
]) + price("Tẩy trắng tại studio", "4.900.000đ", [
    "Một buổi 90 phút, kiểm soát ê buốt",
    "Kèm máng duy trì và gel tại nhà",
]) + price("Điều trị viêm nướu", "2.200.000đ", [
    "Làm sạch sâu dưới nướu theo vùng",
    "Theo dõi và tái khám kiểm tra túi nướu",
]) + """
      <h2 class="c-h2 u-mt">Phục hồi &amp; <em>điều trị</em></h2>
""" + price("Implant trọn gói", "18.900.000đ", [
    "Trụ implant chính hãng, bảo hành dài hạn",
    "Mão sứ trên implant chế tác tại lab studio",
    "Tái khám và chăm sóc sau phẫu thuật",
]) + price("All-on-X toàn hàm", "149.000.000đ/hàm", [
    "Phục hình cố định trên 4–6 trụ implant",
    "Răng tạm cố định ngay sau phẫu thuật khi đủ điều kiện",
    "Kế hoạch số và hướng dẫn phẫu thuật 3D",
]) + price("Điều trị tuỷ dưới kính hiển vi", "3.500.000đ", [
    "Đê cao su cách ly tuyệt đối",
    "Trám phục hồi thẩm mỹ sau điều trị",
]) + price("Nhổ răng khôn phẫu thuật", "2.500.000đ", [
    "Chụp CT đánh giá dây thần kinh trước nhổ",
    "Thuốc và tái khám cắt chỉ included".replace(" included", " kèm theo"),
]) + """
      <h2 class="c-h2 u-mt">Thẩm mỹ &amp; <em>chỉnh nha</em></h2>
""" + price("Veneer sứ", "6.500.000đ/răng", [
    "Sứ nguyên khối chế tác thủ công tại lab studio",
    "Thử mẫu và chỉnh sửa trước khi gắn cố định",
    "Bảo hành mặt dán theo chính sách studio",
]) + price("Niềng trong suốt", "45.000.000đ", [
    "Kế hoạch số xem trước toàn bộ hành trình",
    "Theo dõi từ xa, ít buổi hẹn trực tiếp",
    "Hàm duy trì sau điều trị",
]) + price("Mão sứ thẩm mỹ", "5.500.000đ/răng", [
    "Sứ nguyên khối hoặc sứ đắp lớp theo vị trí răng",
    "Chỉnh màu dưới ánh sáng tự nhiên tại lab studio",
]) + """
      <p class="u-note u-mt">Giá mẫu tham khảo, chưa gồm các thủ thuật phát sinh theo chỉ định riêng. Kế hoạch dài hạn có thể chia theo giai đoạn điều trị. Đặt lịch chẩn đoán để nhận kế hoạch và chi phí chính xác của bạn.</p>
      <p class="u-center u-mt"><a class="c-pill c-pill--deep" href="dat-lich.html">Đặt lịch chẩn đoán toàn diện</a></p>
    </div>
  </section>
"""
(SRC / "bang-gia.html").write_text(
    chrome("Bảng giá — RÊU Dental Studio",
           "Bảng giá mẫu RÊU Dental Studio: chẩn đoán toàn diện 2.800.000đ, vệ sinh từ 1.100.000đ, veneer từ 6.500.000đ/răng, implant từ 18.900.000đ.",
           bang_gia),
    encoding="utf-8",
)
print("bang-gia done")

# ---------------------------------------------------------------- doi-ngu
def member(img, w, h, name, role, bio):
    return f"""
            <article class="p-member">
              <button class="p-member__media js-member-open" type="button" aria-label="Xem tiểu sử {name}"
                data-name="{name}" data-role="{role}"
                data-img="assets/images/{img}"
                data-bio="{bio}">
                <img src="assets/images/{img}" alt="Chân dung {name}" width="{w}" height="{h}" loading="lazy">
                <span class="c-arrow"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 18 18 6M9 6h9v9"/></svg></span>
              </button>
              <h3 class="p-member__name">{name}</h3>
              <p class="p-member__role">{role}</p>
            </article>"""


dental = "".join([
    member("portrait-1.jpg", 800, 1000, "BS. Nguyễn Thanh Hà", "Giám đốc chuyên môn",
           "Hơn 15 năm gắn bó với phục hình thẩm mỹ, bác sĩ Hà tin rằng một nụ cười đẹp là nụ cười không ai nhận ra đã can thiệp.|Chị trực tiếp thiết kế nụ cười cho mọi ca veneer tại RÊU và đào tạo đội ngũ nghệ nhân sứ trong studio. (Tiểu sử mẫu)"),
    member("portrait-2.jpg", 800, 1000, "BS. Trần Minh Quân", "Implant &amp; phẫu thuật",
           "Bác sĩ Quân phụ trách implant và phẫu thuật, nổi tiếng với những ca ghép xương phức tạp được thực hiện nhẹ nhàng đến bất ngờ.|Anh theo dõi sát từng ca trong suốt quá trình tích hợp xương và luôn là người gọi điện hỏi thăm sau phẫu thuật. (Tiểu sử mẫu)"),
    member("portrait-3.jpg", 800, 1000, "BS. Lê Phương Linh", "Chỉnh nha trong suốt",
           "Bác sĩ Linh thiết kế hành trình niềng trong suốt cho người bận rộn — ít buổi hẹn, kết quả dự đoán được theo từng tuần.|Chị đồng hành cùng khách qua ứng dụng theo dõi, nhắc khay và điều chỉnh kế hoạch khi cuộc sống thay đổi. (Tiểu sử mẫu)"),
    member("portrait-4.jpg", 800, 1000, "BS. Phạm Đức Anh", "Điều trị tuỷ &amp; tổng quát",
           "Với kính hiển vi và sự kiên nhẫn hiếm có, bác sĩ Đức Anh cứu những chiếc răng tưởng như phải nhổ bỏ.|Anh phụ trách điều trị tuỷ, trám thẩm mỹ và chương trình chăm sóc phòng ngừa cho cả gia đình. (Tiểu sử mẫu)"),
])
admin = "".join([
    member("founder.jpg", 900, 1350, "Vũ Ngọc Mai", "Điều phối viên điều trị",
           "Chị Mai là người đầu tiên bạn gặp và là người đồng hành xuyên suốt: lịch hẹn, chi phí, bảo hành — mọi thứ rõ ràng trong một đầu mối duy nhất.|(Tiểu sử mẫu)"),
    member("doctor-2.jpg", 900, 1800, "Hoàng Văn Nam", "Chăm sóc khách hàng",
           "Anh Nam phụ trách nhắc lịch, hỗ trợ sau điều trị và những chi tiết nhỏ khiến buổi hẹn trở nên dễ chịu — từ trà ấm đến chỗ đậu xe.|(Tiểu sử mẫu)"),
])

doi_ngu = page_hero(
    "Đội ngũ",
    "Sau mỗi nụ cười là <em>một đội ngũ</em>",
    "Bác sĩ, nghệ nhân sứ và những người chăm sóc — cùng hội chẩn cho từng ca điều trị trước khi bắt đầu.",
) + f"""
  <section class="c-section c-section--mint">
    <div class="c-frame">
      <div class="p-team__intro">
        <img src="assets/images/team-group.jpg" alt="Đội ngũ RÊU Dental Studio" width="900" height="1600" loading="lazy">
        <div class="p-team__intro-text">
          <p class="lead">Chúng tôi chọn làm ít ca hơn để làm kỹ hơn. Mỗi khách hàng có một bác sĩ chính và một điều phối viên đồng hành từ đầu đến cuối.</p>
          <p>Hồ sơ của bạn được hội chẩn liên chuyên khoa: phục hình, phẫu thuật, chỉnh nha và lab sứ cùng ngồi lại trước khi kế hoạch được trình bày với bạn.</p>
        </div>
      </div>
      <div data-tabs>
        <div class="p-team__tabs" role="tablist" aria-label="Nhóm đội ngũ">
          <button class="c-pill c-pill--outline" type="button" role="tab" data-tab-btn="dental" aria-selected="true">Đội ngũ nha khoa</button>
          <button class="c-pill c-pill--outline" type="button" role="tab" data-tab-btn="admin" aria-selected="false">Đội ngũ hành chính</button>
        </div>
        <div class="p-team__panel" data-tab-panel="dental">
          <div class="p-team__grid">{dental}
          </div>
        </div>
        <div class="p-team__panel" data-tab-panel="admin" hidden>
          <div class="p-team__grid">{admin}
          </div>
        </div>
      </div>
      <p class="u-center u-mt"><a class="c-pill c-pill--deep" href="dat-lich.html">Đặt lịch gặp bác sĩ</a></p>
    </div>
  </section>
"""
(SRC / "doi-ngu.html").write_text(
    chrome("Đội ngũ — RÊU Dental Studio",
           "Đội ngũ RÊU Dental Studio (mẫu): bác sĩ phục hình, implant, chỉnh nha và điều phối viên đồng hành xuyên suốt quá trình điều trị.",
           doi_ngu),
    encoding="utf-8",
)
print("doi-ngu done")

# ---------------------------------------------------------------- dat-lich
dat_lich = """
  <section class="p-booking">
    <div class="p-booking__in">
      <h1>Đặt lịch thăm khám</h1>
      <p class="p-booking__sub">Chọn buổi hẹn đầu tiên của bạn. Đội ngũ điều phối sẽ gọi xác nhận trong giờ làm việc và chuẩn bị phòng riêng cho bạn.</p>
      <form class="p-booking__form js-booking-form">
        <fieldset>
          <legend class="p-booking__legend">1 · Chọn dịch vụ buổi đầu</legend>
          <label class="p-choice">
            <span class="p-choice__text">
              <span class="p-choice__name">Chẩn đoán toàn diện</span>
              <span class="p-choice__meta">2.800.000đ · 60 phút · khám, chụp phim, quét 3D, kế hoạch điều trị</span>
            </span>
            <input type="radio" name="service" value="Chẩn đoán toàn diện" checked>
          </label>
          <label class="p-choice">
            <span class="p-choice__text">
              <span class="p-choice__name">Vệ sinh &amp; chăm sóc răng</span>
              <span class="p-choice__meta">từ 1.100.000đ · 60 phút · lấy cao răng, đánh bóng, tư vấn chăm sóc</span>
            </span>
            <input type="radio" name="service" value="Vệ sinh &amp; chăm sóc răng">
          </label>
        </fieldset>
        <div class="p-booking__fields">
          <div>
            <label for="bk-name">Họ và tên</label>
            <input id="bk-name" name="name" type="text" autocomplete="name" required placeholder="Nguyễn Văn A">
          </div>
          <div>
            <label for="bk-phone">Số điện thoại</label>
            <input id="bk-phone" name="phone" type="tel" autocomplete="tel" required placeholder="09xx xxx xxx">
          </div>
          <div>
            <label for="bk-date">Ngày mong muốn</label>
            <input id="bk-date" name="date" type="date" required>
          </div>
          <div>
            <label for="bk-time">Khung giờ</label>
            <select id="bk-time" name="time">
              <option>Buổi sáng (8:30 – 11:30)</option>
              <option>Buổi chiều (13:30 – 17:00)</option>
              <option>Buổi tối (17:00 – 19:30)</option>
            </select>
          </div>
          <div class="p-booking__wide">
            <label for="bk-note">Điều bạn đang quan tâm (không bắt buộc)</label>
            <textarea id="bk-note" name="note" rows="3" placeholder="Ví dụ: răng thưa, muốn tìm hiểu veneer…"></textarea>
          </div>
        </div>
        <p class="p-booking__submit">
          <button class="c-pill c-pill--deep" type="submit">Tiếp tục đặt lịch</button>
        </p>
        <p class="p-booking__note">Đây là biểu mẫu mẫu — khi tích hợp, lịch hẹn sẽ đồng bộ với hệ thống quản lý phòng khám và gửi xác nhận tự động.</p>
      </form>
    </div>
  </section>

  <dialog class="c-dialog js-thanks" aria-label="Đặt lịch thành công (bản demo)">
    <div class="c-dialog__in">
      <button class="c-dialog__close js-thanks-close" type="button" aria-label="Đóng">✕</button>
      <h2>Hẹn gặp bạn tại RÊU</h2>
      <p>Yêu cầu đặt lịch <strong class="js-thanks-service">Chẩn đoán toàn diện</strong> đã được ghi nhận (bản demo). Đội ngũ điều phối sẽ gọi xác nhận trong giờ làm việc. Cảm ơn bạn đã tin tưởng.</p>
      <button class="c-pill c-pill--deep js-thanks-close" type="button">Đã hiểu</button>
    </div>
  </dialog>
"""
(SRC / "dat-lich.html").write_text(
    chrome("Đặt lịch thăm khám — RÊU Dental Studio",
           "Đặt lịch tại RÊU Dental Studio (mẫu): chẩn đoán toàn diện 2.800.000đ/60 phút hoặc vệ sinh chuyên sâu từ 1.100.000đ.",
           dat_lich),
    encoding="utf-8",
)
print("dat-lich done")
