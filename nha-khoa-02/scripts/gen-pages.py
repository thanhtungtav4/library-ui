# -*- coding: utf-8 -*-
"""Sinh 7 trang con cho nha-khoa-02 từ chrome của index.html."""
import pathlib, re

SRC = pathlib.Path(__file__).resolve().parent.parent / "src"
index = (SRC / "index.html").read_text(encoding="utf-8")

header = index[index.index("<header"):index.index("</dialog>") + len("</dialog>")]
footer = index[index.index("<footer"):]

def chrome(title, desc, current, main):
    h = header
    h = h.replace('<a href="index.html" aria-current="page">Trang chủ</a>', '<a href="index.html">Trang chủ</a>')
    if current:
        h = h.replace(f'<a href="{current}">', f'<a href="{current}" aria-current="page">', 1)
    head = f"""<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<!-- CSS:BEGIN -->
<!-- CSS:END -->
</head>
<body>
"""
    return head + h + "\n\n" + main + "\n\n" + footer

def pagehead(crumb, h1, sub=""):
    s = f'<p class="p-pagehead__sub">{sub}</p>' if sub else ""
    return f"""<div class="p-pagehead"><div class="p-pagehead__in">
<p class="p-crumb"><a href="index.html">Trang chủ</a> › {crumb}</p>
<h1>{h1}</h1>{s}
</div></div>"""

CALLBACK = """<section class="c-section c-section--white"><div class="c-wrap">
<div class="c-callback">
<h2>Để lại số điện thoại — nhận cuộc gọi tư vấn miễn phí</h2>
<p>Đội ngũ An Tâm gọi lại trong vòng 15 phút (8h30–22h). Thông tin của bạn được bảo mật.</p>
<form class="c-callback__form js-lead">
<input class="c-input" type="text" name="name" placeholder="Họ và tên*" required aria-label="Họ và tên">
<input class="c-input" type="tel" name="phone" placeholder="Số điện thoại*" required aria-label="Số điện thoại">
<button class="c-btn c-btn--cta" type="submit">Đặt lịch ngay</button>
</form>
</div></div></section>"""

def price_card(img, alt, badge, cat, title, old, new, w=1000, h=750):
    return f"""<article class="c-card">
<div class="c-card__media"><span class="c-badge-sale">{badge}</span><img src="assets/images/{img}" alt="{alt}" width="{w}" height="{h}" loading="lazy"></div>
<div class="c-card__body"><a class="c-card__cat" href="dich-vu.html">{cat}</a><h3 class="c-card__title"><a href="dich-vu.html">{title}</a></h3>
<div class="c-price-row"><span class="c-price-old">{old}</span><span class="c-price-new">{new}</span></div></div>
</article>"""

# ---------- uu-dai.html ----------
cards = "\n".join([
    price_card("implant.jpg", "Gói Implant Hàn Quốc", "Giảm 30%", "Trồng răng Implant", "Gói Implant Hàn Quốc trọn gói", "16.900.000đ", "11.900.000đ"),
    price_card("implant.jpg", "Implant Thuỵ Sĩ", "Giảm 30%", "Trồng răng Implant", "Implant Thuỵ Sĩ cao cấp", "32.000.000đ", "22.400.000đ"),
    price_card("aligner.jpg", "Niềng trong suốt Comprehensive", "Giảm 30%", "Niềng răng", "Niềng trong suốt Comprehensive 3 năm", "118.000.000đ", "82.600.000đ"),
    price_card("aligner.jpg", "Niềng trong suốt Lite", "Giảm 25%", "Niềng răng", "Niềng trong suốt Lite (ca nhẹ)", "52.000.000đ", "39.000.000đ"),
    price_card("smile-3.jpg", "Niềng mắc cài kim loại", "Giảm 20%", "Niềng răng", "Niềng răng mắc cài kim loại", "36.000.000đ", "28.800.000đ", 800, 1000),
    price_card("veneer.jpg", "Răng sứ Zirconia", "Giảm 25%", "Nha khoa thẩm mỹ", "Răng sứ Zirconia (đơn vị: răng)", "6.500.000đ", "4.900.000đ", 1000, 667),
    price_card("kids.jpg", "Gói nha khoa trẻ em", "Giảm 15%", "Nha khoa trẻ em", "Gói khám & chăm sóc răng cho bé", "1.200.000đ", "1.020.000đ"),
    price_card("smile-2.jpg", "Tẩy trắng răng", "Giảm 40%", "Nha khoa thẩm mỹ", "Tẩy trắng răng công nghệ đèn lạnh", "2.500.000đ", "1.500.000đ", 800, 1000),
])
main_uudai = f"""<main>
{pagehead("Ưu đãi", "Ưu đãi", "Ưu đãi tốt nhất cho bạn — cập nhật các chương trình mới & hot nhất tại Nha Khoa An Tâm. Giá dưới đây là giá mẫu minh hoạ cho giao diện.")}
<section class="c-section"><div class="c-wrap">
<div class="p-promos">
{cards}
</div>
</div></section>
{CALLBACK}
</main>"""
(SRC / "uu-dai.html").write_text(chrome("Ưu đãi — Nha Khoa An Tâm", "Các chương trình ưu đãi nha khoa mẫu: Implant, niềng răng, răng sứ giảm đến 40%.", "uu-dai.html", main_uudai), encoding="utf-8")

# ---------- bang-gia.html ----------
def prow(name, price, unit="Lần", off="", old=""):
    off_html = f'<span class="c-off">{off}</span>' if off else ""
    if old:
        price_html = f'<span class="c-price-old">{old}</span> <span class="c-price-new">{price}</span>'
    else:
        price_html = price
    return f'<tr><td>{name}{off_html}</td><td>{price_html}</td><td>{unit}</td><td><a href="dich-vu.html">Chi tiết</a></td></tr>'

def ptable(cat, key, rows, cta):
    body = "\n".join(rows)
    return f"""<div class="c-ptable js-ptable" data-cat="{key}"><table>
<caption>{cat}</caption>
{body}
</table></div>
<p class="p-price-cta"><a class="c-btn c-btn--navy" href="dat-lich.html">{cta}</a></p>"""

tables = "\n".join([
    ptable("Niềng răng", "nieng", [
        prow("Niềng răng mắc cài kim loại", "28.800.000đ", "Ca", "−20%", "36.000.000đ"),
        prow("Niềng răng mắc cài tự buộc", "38.000.000đ", "Ca"),
        prow("Niềng trong suốt Lite", "39.000.000đ", "Ca", "−25%", "52.000.000đ"),
        prow("Niềng trong suốt Comprehensive 3 năm", "82.600.000đ", "Ca", "−30%", "118.000.000đ"),
        prow("Hàm duy trì sau niềng", "4.500.000đ", "Hàm"),
    ], "Đăng ký quét 3D xem trước kết quả — miễn phí"),
    ptable("Trồng răng Implant", "implant", [
        prow("Implant Hàn Quốc trọn gói", "11.900.000đ", "Trụ", "−30%", "16.900.000đ"),
        prow("Implant Thuỵ Sĩ cao cấp", "22.400.000đ", "Trụ", "−30%", "32.000.000đ"),
        prow("Ghép xương (khi cần)", "5.000.000đ", "Vùng"),
        prow("Nâng xoang kín", "8.000.000đ", "Bên"),
    ], "Đăng ký tư vấn Implant 1:1 miễn phí"),
    ptable("Nha khoa tổng quát", "tong-quat", [
        prow("Lấy cao răng & đánh bóng", "400.000đ"),
        prow("Trám răng thẩm mỹ", "500.000đ", "Răng"),
        prow("Nhổ răng khôn", "1.500.000–4.500.000đ", "Răng"),
        prow("Điều trị tuỷ", "1.200.000đ", "Răng"),
    ], "Đặt lịch điều trị ngay"),
    ptable("Nha khoa thẩm mỹ", "tham-my", [
        prow("Răng sứ Zirconia", "4.900.000đ", "Răng", "−25%", "6.500.000đ"),
        prow("Mặt dán sứ veneer", "8.500.000đ", "Răng"),
        prow("Tẩy trắng răng đèn lạnh", "1.500.000đ", "Liệu trình", "−40%", "2.500.000đ"),
    ], "Đăng ký tư vấn thẩm mỹ miễn phí"),
    ptable("Nha khoa trẻ em", "tre-em", [
        prow("Khám & tư vấn cho bé", "Miễn phí"),
        prow("Bôi fluor ngừa sâu răng", "300.000đ", "Lần"),
        prow("Trám răng sữa", "350.000đ", "Răng"),
        prow("Nhổ răng sữa", "200.000đ", "Răng"),
    ], "Đặt lịch cho bé ngay"),
])
main_banggia = f"""<main>
{pagehead("Bảng giá", "Bảng giá dịch vụ mới nhất", "Bảng giá mẫu minh hoạ cho giao diện. Chi phí thực tế được xác định sau khi bác sĩ thăm khám và chỉ định.")}
<section class="c-section"><div class="c-wrap">
<div class="p-price-layout">
<div>
<div class="p-filterbar">
<label for="price-filter">Chọn dịch vụ</label>
<select class="js-price-filter" id="price-filter">
<option value="">Tất cả dịch vụ</option>
<option value="nieng">Niềng răng</option>
<option value="implant">Trồng răng Implant</option>
<option value="tong-quat">Nha khoa tổng quát</option>
<option value="tham-my">Nha khoa thẩm mỹ</option>
<option value="tre-em">Nha khoa trẻ em</option>
</select>
</div>
{tables}
<p class="p-price-note">* Bảng giá mang tính tham khảo, chưa gồm các chương trình trả góp. Dịch vụ y tế không chịu thuế GTGT theo quy định hiện hành.</p>
</div>
<aside class="p-price-side">
<img src="assets/images/lounge.jpg" alt="Không gian phòng khám An Tâm" width="1280" height="853" loading="lazy">
<div><h3>Nha Khoa An Tâm</h3><p>12 chi nhánh toàn quốc — hồ sơ bệnh án dùng chung, đặt lịch chi nhánh nào cũng được chăm sóc như nhau.</p></div>
</aside>
</div>
</div></section>
{CALLBACK}
</main>"""
(SRC / "bang-gia.html").write_text(chrome("Bảng giá dịch vụ — Nha Khoa An Tâm", "Bảng giá nha khoa mẫu: niềng răng, Implant, tổng quát, thẩm mỹ, trẻ em — giá trọn gói minh bạch.", "bang-gia.html", main_banggia), encoding="utf-8")
print("part 1 done")

# ---------- dich-vu.html (chi tiết Implant) ----------
main_dichvu = f"""<main>
<div class="p-pagehead"><div class="p-pagehead__in">
<p class="p-crumb"><a href="index.html">Trang chủ</a> › Dịch vụ › Trồng răng Implant</p>
<h1>Trồng răng Implant — phục hồi răng mất chắc khoẻ, bền lâu</h1>
</div></div>
<section class="c-section"><div class="c-wrap">
<div class="p-svc">
<div class="p-svc__main">
<img class="js-svc-main" src="assets/images/implant.jpg" alt="Trụ Implant và mão sứ" width="1000" height="750">
<div class="p-svc__thumbs">
<button type="button" aria-current="true" data-src="assets/images/implant.jpg"><img src="assets/images/implant.jpg" alt="Ảnh Implant 1" width="1000" height="750" loading="lazy"></button>
<button type="button" aria-current="false" data-src="assets/images/hero.jpg"><img src="assets/images/hero.jpg" alt="Ảnh labo chế tác" width="1600" height="1066" loading="lazy"></button>
<button type="button" aria-current="false" data-src="assets/images/hero-clinic.jpg"><img src="assets/images/hero-clinic.jpg" alt="Ảnh phòng khám" width="1280" height="960" loading="lazy"></button>
<button type="button" aria-current="false" data-src="assets/images/ceramist.jpg"><img src="assets/images/ceramist.jpg" alt="Ảnh kỹ thuật viên kiểm tra mẫu hàm" width="1000" height="667" loading="lazy"></button>
</div>
</div>
<aside class="p-svc__price">
<h2>Giá dịch vụ trọn gói</h2>
<p><span class="c-price-old">16.900.000đ</span><br><span class="c-price-new">11.900.000đ</span> <span class="c-off">−30%</span></p>
<dl>
<div><dt>Đơn vị:</dt> <dd>Trụ (gồm trụ + abutment + mão sứ)</dd></div>
<div><dt>Bảo hành:</dt> <dd>Đến 20 năm tuỳ dòng trụ</dd></div>
<div><dt>Lưu ý:</dt> <dd>Giá xác định sau thăm khám &amp; chụp phim 3D</dd></div>
</dl>
<a class="c-btn c-btn--navy" href="tel:19006789">Gọi ngay — tư vấn miễn phí</a>
<a class="c-btn c-btn--hotline" href="dat-lich.html">Đặt lịch ngay</a>
</aside>
</div>
<div class="p-svc-body">
<p>Trồng răng Implant là phương pháp phục hồi răng mất bằng trụ titanium cấy vào xương hàm, thay thế chân răng thật. Đây là giải pháp duy nhất hiện nay giúp ngăn tiêu xương hàm và khôi phục khả năng ăn nhai gần như răng thật.</p>
<h2>Trường hợp nên trồng Implant</h2>
<ul><li>Mất một răng, nhiều răng hoặc mất răng toàn hàm</li><li>Răng thật kế cận còn khoẻ, không muốn mài làm cầu răng</li><li>Hàm giả tháo lắp lỏng lẻo, ăn nhai kém</li><li>Muốn phục hồi lâu dài, hạn chế tiêu xương</li></ul>
<h2>Ưu điểm tại An Tâm</h2>
<ul><li>Chụp phim 3D và lập kế hoạch cấy ghép số hoá trước phẫu thuật</li><li>Trụ chính hãng, có thẻ bảo hành và mã kiểm chứng</li><li>Một bác sĩ theo sát từ tư vấn đến tái khám</li><li>Giá trọn gói công khai, cam kết không phát sinh</li></ul>
<h2>Quy trình điều trị</h2>
<ol><li>Thăm khám, chụp phim 3D, hội chẩn chuyên môn</li><li>Lập kế hoạch và báo giá trọn gói</li><li>Cấy trụ Implant (gây tê tại chỗ)</li><li>Tái khám, cắt chỉ sau 7–10 ngày</li><li>Chờ tích hợp xương 2–4 tháng</li><li>Lấy dấu, chế tác mão sứ tại labo</li><li>Gắn mão sứ, kiểm tra khớp cắn</li><li>Hướng dẫn chăm sóc tại nhà</li><li>Tái khám định kỳ 6 tháng/lần</li></ol>
<h2>Vì sao nên chọn An Tâm?</h2>
<ul><li>Miễn phí khám, tư vấn và chụp phim lần đầu</li><li>Hệ thống 12 chi nhánh — hồ sơ dùng chung toàn hệ thống</li><li>Trả góp 0% đến 24 tháng</li><li>Cam kết hiệu quả bằng văn bản</li></ul>
</div>
<h2 class="u-mt-lg">Dịch vụ khác dành cho bạn</h2>
<div class="p-promos u-mt u-grid-3">
{price_card("aligner.jpg", "Niềng trong suốt", "Giảm 30%", "Niềng răng", "Niềng trong suốt Comprehensive 3 năm", "118.000.000đ", "82.600.000đ")}
{price_card("veneer.jpg", "Răng sứ Zirconia", "Giảm 25%", "Nha khoa thẩm mỹ", "Răng sứ Zirconia (đơn vị: răng)", "6.500.000đ", "4.900.000đ", 1000, 667)}
{price_card("kids.jpg", "Gói trẻ em", "Giảm 15%", "Nha khoa trẻ em", "Gói khám & chăm sóc răng cho bé", "1.200.000đ", "1.020.000đ")}
</div>
</div></section>
{CALLBACK}
</main>"""
(SRC / "dich-vu.html").write_text(chrome("Trồng răng Implant — Nha Khoa An Tâm", "Chi tiết dịch vụ trồng răng Implant mẫu: giá trọn gói, quy trình 9 bước, bảo hành đến 20 năm.", "", main_dichvu), encoding="utf-8")

# ---------- bac-si.html ----------
def doctor_card(img, alt, name, role, region, lines):
    lis = "".join(f"<li>{x}</li>" for x in lines)
    return f"""<article class="p-doctor js-doc-card" data-region="{region}" data-name="{name}">
<img src="assets/images/{img}" alt="Bác sĩ {name}" width="800" height="1000" loading="lazy">
<div class="p-doctor__body"><p class="p-doctor__role">{role}</p><h3>{name}</h3><ul>{lis}</ul><a class="c-more" href="dat-lich.html">Đặt lịch với bác sĩ →</a></div>
</article>"""
doctors = "\n".join([
    doctor_card("founder.jpg", "", "Trần Quốc Bảo", "Bác sĩ — Giám đốc chuyên môn · TP.HCM", "hcm", ["Thạc sĩ Răng Hàm Mặt, ĐH Y Dược TP.HCM", "15 năm kinh nghiệm Implant", "Hơn 3.000 ca Implant thành công"]),
    doctor_card("doctor-2.jpg", "", "Phạm Thu Hằng", "Bác sĩ — Chỉnh nha · TP.HCM", "hcm", ["Chuyên khoa I, ĐH Y Hà Nội", "Chứng chỉ chỉnh nha trong suốt quốc tế", "Hơn 1.200 ca niềng hoàn thành"]),
    doctor_card("ceramist.jpg", "", "Lê Hoàng Nam", "Bác sĩ — Phục hình · Hà Nội", "hn", ["Bác sĩ Răng Hàm Mặt, ĐH Y Hà Nội", "Chuyên sâu phục hình & labo số hoá", "10 năm kinh nghiệm răng sứ, veneer"]),
    doctor_card("hero-clinic.jpg", "", "Vũ Thanh Tùng", "Bác sĩ — Tổng quát · Hà Nội", "hn", ["Bác sĩ Răng Hàm Mặt, ĐH Y Dược TP.HCM", "Chuyên sâu điều trị tuỷ & nhổ răng khôn", "Hơn 8 năm kinh nghiệm lâm sàng"]),
])
main_bacsi = f"""<main>
{pagehead("Bác sĩ", "Đội ngũ bác sĩ răng hàm mặt giàu kinh nghiệm", "Đội ngũ bác sĩ tâm đức, đề cao hội chẩn chuyên môn và lắng nghe khách hàng trước mọi chỉ định.")}
<section class="c-section"><div class="c-wrap">
<form class="p-doc-filter js-doc-filter">
<div class="c-field"><label for="doc-region">Khu vực</label>
<select class="c-input" id="doc-region" name="region"><option value="">Tất cả khu vực</option><option value="hcm">TP. Hồ Chí Minh</option><option value="hn">Hà Nội</option></select></div>
<div class="c-field"><label for="doc-name">Tên bác sĩ</label>
<input class="c-input" id="doc-name" name="name" type="text" placeholder="Nhập tên bác sĩ"></div>
<button class="c-btn c-btn--navy" type="submit">Tìm bác sĩ</button>
</form>
<div class="p-doc-grid">
{doctors}
</div>
<p class="p-doc-empty js-doc-empty" hidden>Không tìm thấy bác sĩ phù hợp — thử bỏ bớt điều kiện lọc.</p>
</div></section>
{CALLBACK}
</main>"""
(SRC / "bac-si.html").write_text(chrome("Đội ngũ bác sĩ — Nha Khoa An Tâm", "Danh sách bác sĩ mẫu của hệ thống An Tâm, lọc theo khu vực và tên.", "bac-si.html", main_bacsi), encoding="utf-8")

# ---------- dat-lich.html ----------
branches_hcm = "".join(f"<li><b>{n}</b> — {a}</li>" for n, a in [
    ("Quận 7", "123 Nguyễn Văn Linh, P. Tân Phong (địa chỉ mẫu)"),
    ("Quận 3", "215 Nam Kỳ Khởi Nghĩa, P. Võ Thị Sáu (địa chỉ mẫu)"),
    ("Quận 1", "88 Trần Hưng Đạo, P. Phạm Ngũ Lão (địa chỉ mẫu)"),
    ("Thủ Đức", "45 Võ Văn Ngân, P. Linh Chiểu (địa chỉ mẫu)"),
    ("Gò Vấp", "312 Quang Trung, P. 10 (địa chỉ mẫu)"),
    ("Tân Bình", "156 Cộng Hoà, P. 12 (địa chỉ mẫu)"),
    ("Bình Thạnh", "201 Điện Biên Phủ, P. 15 (địa chỉ mẫu)"),
])
branches_hn = "".join(f"<li><b>{n}</b> — {a}</li>" for n, a in [
    ("Đống Đa", "102 Thái Hà, P. Trung Liệt (địa chỉ mẫu)"),
    ("Cầu Giấy", "77 Trung Hoà, P. Trung Hoà (địa chỉ mẫu)"),
    ("Hai Bà Trưng", "54 Đại Cồ Việt, P. Lê Đại Hành (địa chỉ mẫu)"),
    ("Thanh Xuân", "230 Nguyễn Trãi, P. Thượng Đình (địa chỉ mẫu)"),
])
main_datlich = f"""<main>
{pagehead("Đặt lịch hẹn", "Đặt lịch hẹn — khám tư vấn miễn phí", "Điền thông tin, đội ngũ An Tâm gọi lại trong vòng 15 phút (8h30–22h) để xác nhận lịch hẹn.")}
<section class="c-section"><div class="c-wrap">
<div class="p-trust u-transparent">
<div class="p-stats">
<div><b>12+</b><span>Năm kinh nghiệm</span></div>
<div><b>120.000+</b><span>Khách hàng</span></div>
<div><b>12</b><span>Chi nhánh toàn quốc</span></div>
</div>
<p class="u-mt">Triết lý điều trị: chăm sóc nụ cười khoẻ đẹp từ gốc, bảo tồn răng thật tối đa.</p>
</div>
<div class="p-book-layout u-mt">
<div class="p-book-card">
<div class="p-offer"><strong>Ưu đãi tháng này:</strong> miễn phí khám, chụp phim &amp; quét 3D (trị giá 2.000.000đ) cho khách đặt lịch online.</div>
<form class="c-form js-lead">
<div class="c-field"><label for="bk-name">Họ và tên*</label><input class="c-input" id="bk-name" name="name" type="text" placeholder="Nhập họ và tên" required></div>
<div class="c-field"><label for="bk-phone">Số điện thoại*</label><input class="c-input" id="bk-phone" name="phone" type="tel" placeholder="Nhập số điện thoại" required></div>
<div class="c-field"><label for="bk-branch">Phòng khám*</label>
<select class="c-input" id="bk-branch" name="branch" required>
<option value="">Chọn phòng khám</option>
<optgroup label="TP. Hồ Chí Minh"><option>Quận 7</option><option>Quận 3</option><option>Quận 1</option><option>Thủ Đức</option><option>Gò Vấp</option><option>Tân Bình</option><option>Bình Thạnh</option></optgroup>
<optgroup label="Hà Nội"><option>Đống Đa</option><option>Cầu Giấy</option><option>Hai Bà Trưng</option><option>Thanh Xuân</option></optgroup>
<optgroup label="Các tỉnh"><option>Bình Dương</option></optgroup>
</select></div>
<div class="c-field"><label for="bk-service">Dịch vụ*</label>
<select class="c-input" id="bk-service" name="service" required>
<option value="">Chọn dịch vụ</option>
<optgroup label="Niềng răng"><option>Niềng trong suốt</option><option>Niềng mắc cài</option></optgroup>
<option>Trồng răng Implant</option><option>Nha khoa tổng quát</option><option>Nha khoa thẩm mỹ</option>
<optgroup label="Nha khoa trẻ em"><option>Gói gia đình</option><option>Niềng răng trẻ em</option></optgroup>
<option>Chưa rõ — cần bác sĩ tư vấn</option>
</select></div>
<div class="c-field"><label for="bk-note">Ghi chú</label><textarea class="c-input" id="bk-note" name="note" rows="3" placeholder="Mô tả ngắn tình trạng của bạn (không bắt buộc)"></textarea></div>
<button class="c-btn c-btn--cta" type="submit">Đặt lịch ngay</button>
<p class="c-form__note">Đội ngũ An Tâm sẽ gọi lại trong vòng 15 phút (8h30–22h). Thông tin của bạn được bảo mật.</p>
</form>
</div>
<div class="p-branch-list" id="chi-nhanh">
<div><h3>TP. Hồ Chí Minh — 7 phòng khám</h3><ul>{branches_hcm}</ul></div>
<div><h3>Hà Nội — 4 phòng khám</h3><ul>{branches_hn}</ul></div>
<div><h3>Các tỉnh — 1 phòng khám</h3><ul><li><b>Bình Dương</b> — 18 Đại lộ Bình Dương, TP. Thủ Dầu Một (địa chỉ mẫu)</li></ul></div>
<p class="p-price-note">Hồ sơ bệnh án được dùng chung toàn hệ thống — bạn có thể khám và tái khám ở bất kỳ chi nhánh nào.</p>
</div>
</div>
</div></section>
</main>"""
(SRC / "dat-lich.html").write_text(chrome("Đặt lịch hẹn — Nha Khoa An Tâm", "Đặt lịch khám tư vấn miễn phí tại hệ thống Nha Khoa An Tâm — gọi lại trong 15 phút.", "dat-lich.html", main_datlich), encoding="utf-8")

# ---------- ve-chung-toi.html ----------
main_about = f"""<main>
{pagehead("Giới thiệu", "Về Nha Khoa An Tâm", "")}
<section class="c-section"><div class="c-wrap">
<div class="p-about-hero">
<div>
<h2>Hệ thống nha khoa lấy khách hàng làm trung tâm</h2>
<p>An Tâm là thương hiệu mẫu được dựng cho kho giao diện, mô phỏng một chuỗi nha khoa hiện đại tại Việt Nam: minh bạch về giá, hội chẩn chuyên môn trước mọi ca điều trị và một bác sĩ theo sát khách hàng từ đầu đến cuối.</p>
<p>Mọi phòng khám trong hệ thống dùng chung hồ sơ bệnh án điện tử, quy trình vô trùng chuẩn và vật liệu chính hãng có thẻ bảo hành — để khách hàng ở chi nhánh nào cũng nhận được chất lượng như nhau.</p>
<div class="p-stats u-start">
<div><b>12+</b><span>Năm kinh nghiệm</span></div>
<div><b>120.000+</b><span>Khách hàng</span></div>
<div><b>12</b><span>Chi nhánh</span></div>
</div>
</div>
<img src="assets/images/hero-clinic.jpg" alt="Bác sĩ An Tâm tư vấn cho khách hàng" width="1280" height="960">
</div>
</div></section>
<section class="c-section c-section--white"><div class="c-wrap">
<div class="c-section__head"><div><h2>Giá trị cốt lõi</h2></div></div>
<div class="p-values">
<div class="p-value"><h3>Bảo tồn răng thật tối đa</h3><p>Chỉ định điều trị bắt đầu từ phương án giữ răng thật; can thiệp xâm lấn chỉ khi thật sự cần thiết.</p></div>
<div class="p-value"><h3>Minh bạch trọn gói</h3><p>Báo giá trọn gói trước điều trị, cam kết không phát sinh; mọi vật liệu đều có thẻ bảo hành chính hãng.</p></div>
<div class="p-value"><h3>Hội chẩn chuyên môn</h3><p>Các ca phức tạp được hội chẩn liên chuyên khoa trước khi lên kế hoạch, giảm rủi ro và rút ngắn thời gian điều trị.</p></div>
</div>
<p class="u-center u-mt"><a class="c-btn c-btn--navy" href="bac-si.html">Gặp đội ngũ bác sĩ</a></p>
</div></section>
{CALLBACK}
</main>"""
(SRC / "ve-chung-toi.html").write_text(chrome("Về chúng tôi — Nha Khoa An Tâm", "Giới thiệu hệ thống Nha Khoa An Tâm (thương hiệu mẫu): triết lý điều trị, giá trị cốt lõi, quy mô chi nhánh.", "ve-chung-toi.html", main_about), encoding="utf-8")

# ---------- ho-tro.html ----------
faqs = "\n".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in [
    ("Đặt lịch online rồi có cần gọi lại xác nhận không?", "Không cần. Sau khi gửi form, đội ngũ An Tâm sẽ gọi lại trong 15 phút (8h30–22h) để xác nhận lịch hẹn và chi nhánh bạn chọn."),
    ("Khám và tư vấn lần đầu có mất phí không?", "Khám, tư vấn và chụp phim lần đầu được miễn phí trong chương trình ưu đãi hiện tại. Bác sĩ sẽ báo giá trọn gói trước khi bạn quyết định điều trị."),
    ("Niềng răng có trả góp được không?", "Có. An Tâm hỗ trợ trả góp 0% đến 24 tháng cho niềng răng và Implant, thủ tục đơn giản với CCCD."),
    ("Giá trên website đã là giá cuối cùng chưa?", "Bảng giá là giá trọn gói tham khảo. Chi phí chính xác được xác định sau thăm khám vì phụ thuộc tình trạng răng và chỉ định của bác sĩ — luôn được báo trước, không phát sinh bất ngờ."),
    ("Tôi ở tỉnh xa, tái khám ở chi nhánh khác được không?", "Được. Hồ sơ bệnh án điện tử dùng chung toàn hệ thống, bạn có thể khám và tái khám ở bất kỳ chi nhánh nào trong 12 phòng khám."),
    ("Phòng khám làm việc những ngày nào?", "Tất cả các ngày trong tuần, 8h30–18h30, kể cả ngày lễ (trừ Tết Nguyên đán theo thông báo riêng)."),
])
main_hotro = f"""<main>
{pagehead("Hỗ trợ", "Hỗ trợ &amp; câu hỏi thường gặp", "Không tìm thấy câu trả lời? Gọi hotline 1900 6789 hoặc để lại số điện thoại bên dưới.")}
<section class="c-section"><div class="c-wrap">
<div class="c-faq">
{faqs}
</div>
</div></section>
{CALLBACK}
</main>"""
(SRC / "ho-tro.html").write_text(chrome("Hỗ trợ & hỏi đáp — Nha Khoa An Tâm", "Câu hỏi thường gặp về đặt lịch, bảng giá, trả góp và tái khám tại Nha Khoa An Tâm.", "ho-tro.html", main_hotro), encoding="utf-8")
print("part 2 done")
