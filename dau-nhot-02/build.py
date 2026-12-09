from pathlib import Path
import json, shutil
from html import escape
R=Path(__file__).resolve().parent
D=R/'dist'
if D.exists():
    shutil.rmtree(D)
shutil.copytree(R/'src',D,dirs_exist_ok=True)
A=D/'assets/images'
A.mkdir(exist_ok=True)
P=json.loads((R/'src/assets/products.json').read_text())
def img(src,alt,w=420,h=360,lazy=True):
    return f'<img src="assets/images/{src}.svg" alt="{escape(alt)}" width="{w}" height="{h}" '+('loading="lazy"' if lazy else 'fetchpriority="high"')+'>'
def money(n):
    return f'{n:,}'.replace(',','.')+' ₫'
def bottle(p):
    c=p['color']
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 360">
<defs><linearGradient id="shell"><stop stop-color="#191c18"/><stop offset=".48" stop-color="#52564b"/><stop offset=".68" stop-color="#36392e"/><stop offset="1" stop-color="#161915"/></linearGradient><linearGradient id="face" x2=".9" y2="1"><stop stop-color="#fff4da"/><stop offset="1" stop-color="#b9aa8c"/></linearGradient><radialGradient id="shadow"><stop stop-color="#141811" stop-opacity=".48"/><stop offset="1" stop-color="#141811" stop-opacity="0"/></radialGradient></defs>
<ellipse cx="211" cy="318" rx="140" ry="22" fill="url(#shadow)"/>
<path d="M153 64h86l31 39 27 16q16 10 16 33v143q0 19-19 19H126q-19 0-19-19V153q0-25 17-39l29-29Z" fill="url(#shell)" stroke="#626657" stroke-width="2"/>
<rect x="148" y="49" width="96" height="35" rx="7" fill="#232620"/>
<path d="M157 55v22m9-22v22m9-22v22m9-22v22m9-22v22m9-22v22m9-22v22m9-22v22m9-22v22" stroke="#6a6d61" opacity=".62"/>
<path d="M141 139h136v148H141z" fill="url(#face)"/><path d="M141 228 277 207v80H141Z" fill="{c}"/>
<path d="m150 152 13 0 -8 16 h-12z" fill="{c}"/><text x="171" y="166" font-family="sans-serif" font-size="16" font-weight="900" fill="#1d211b">GARAGE 26</text>
<text x="152" y="202" font-family="sans-serif" font-size="17" font-weight="750" fill="#1d211b">{p['label']}</text>
<text x="152" y="258" font-family="sans-serif" font-size="29" font-weight="900" fill="#fff7e8">{p['grade']}</text>
<text x="152" y="276" font-family="monospace" font-size="9" fill="#fff7e8">DEMO SERIES / {p['id'][-2:].upper()}</text>
<path d="m123 147 0 146m168-146v146" stroke="#b7bba8" opacity=".3" stroke-width="2"/></svg>'''
for p in P:
    (A/(p['id']+'.svg')).write_text(bottle(p))
hero='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 510"><defs><pattern id="grid" width="31" height="31" patternUnits="userSpaceOnUse"><path d="M31 0H0v31" fill="none" stroke="#a79c7a" opacity=".19"/></pattern><radialGradient id="g"><stop stop-color="#af763b" stop-opacity=".55"/><stop offset="1" stop-color="#b18749" stop-opacity="0"/></radialGradient></defs><ellipse cx="330" cy="274" rx="309" ry="233" fill="url(#g)"/><path d="M32 26h577v432H32z" fill="url(#grid)"/><circle cx="340" cy="252" r="195" fill="none" stroke="#bd9667" opacity=".55"/><circle cx="340" cy="252" r="175" fill="none" stroke="#bd9667" opacity=".38" stroke-dasharray="2 8"/><path d="M55 414h545M92 442h470M330 26v430" stroke="#b68c5d" opacity=".4"/><text x="488" y="71" fill="#e6bd83" font-family="monospace" font-size="14">FIG. 01</text>'''
for p,x,y,s,rot in [(P[1],260,60,.83,13),(P[0],57,66,1.07,-9)]:
    inner=bottle(p).split('viewBox="0 0 420 360">',1)[1][:-6]
    import re
    inner=re.sub(r'(id="|url\(#)(shell|face|shadow)',lambda m:m[1]+p['id']+m[2],inner)
    hero+=f'<g transform="translate({x} {y}) scale({s}) rotate({rot} 210 190)">{inner}</g>'
(A/'hero.svg').write_text(hero+'</svg>')
nav='<nav class="nav" aria-label="Menu chính"><a href="index.html">Trang chủ</a><a href="san-pham.html">Sản phẩm</a><a href="index.html#chon-nhot">Chọn theo xe</a></nav>'
def page(file,title,desc,body):
    (D/file).write_text(f'''<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{escape(desc)}"><meta name="robots" content="noindex, follow"><title>{title} | Garage 26</title><link rel="stylesheet" href="assets/style.css"><script src="assets/shop.js" defer></script></head>
<body><a class="skip" href="#main">Đến nội dung</a><div class="notice">GARAGE 26 • Mẫu giao diện bán lẻ, không nhận đơn thật</div>
<header class="top"><div class="wrap bar"><a href="index.html" class="brand"><i aria-hidden="true">◩</i> GARAGE 26</a>{nav}<a class="cart-link" href="gio-hang.html">Giỏ hàng <span data-count>0</span></a></div></header>
<main id="main">{body}</main><footer class="foot"><div class="wrap"><strong>◩ GARAGE 26</strong><span>Thương hiệu, hình ảnh và thông số minh họa.</span><a href="san-pham.html">Xem sản phẩm</a></div></footer><div class="flash" role="status"></div></body></html>''')
def card(p):
    f=f"sp-{p['id']}.html"
    return f'''<article class="card" data-kind="{p['kind']}" data-grade="{p['grade']}"><a href="{f}" tabindex="-1" aria-hidden="true">{img(p['id'], '')}</a><div class="card-in"><p class="kicker">{p['group']} / {p['grade']}</p><h3><a href="{f}">{p['name']}</a></h3><p class="muted">Từ <strong class="price">{money(p['variants'][0]['price'])}</strong></p><a class="btn light" href="{f}">Chọn dung tích</a></div></article>'''
cards=''.join(map(card,P))
cats=[('ga','Xe tay ga'),('so','Xe số / côn tay'),('oto','Ô tô')]
chips='<ul class="chips" id="chon-nhot">'+''.join(f'<li><a href="san-pham.html#xe={k}">{n} →</a></li>' for k,n in cats)+'</ul>'
page('index.html','Nhớt cho từng loại xe','Mẫu shop dầu nhớt bán lẻ: chọn theo loại xe, dung tích và thử giỏ hàng.',f'''<section class="hero"><div class="wrap hero-in"><div class="hero-copy"><p class="kicker">Bảo dưỡng định kỳ / 01</p><h1>Đúng nhớt.<br><em>Đúng xe.</em></h1><p>Từ xe tay ga đi làm mỗi ngày đến ô tô đi đường dài. Tìm theo loại xe, xem độ nhớt và chọn đúng dung tích.</p><a class="btn" href="san-pham.html">Xem cửa hàng →</a></div>{img('hero','Hai chai dầu nhớt Garage 26 minh họa',640,510,False)}</div></section><div class="strip"><div class="wrap"><span>01 / THEO LOẠI XE</span><span>02 / LỌC ĐỘ NHỚT</span><span>03 / CHỌN DUNG TÍCH</span></div></div><section class="wrap section"><p class="kicker">Vào đúng kệ</p><h2>Tìm nhớt theo xe</h2>{chips}<div class="grid">{cards}</div></section>''')
options=''.join(f'<option value="{k}">{n}</option>' for k,n in cats)
grades=''.join(f'<option>{g}</option>' for g in sorted({p['grade'] for p in P}))
page('san-pham.html','Cửa hàng','Lọc các sản phẩm dầu nhớt minh họa theo loại xe và độ nhớt.',f'''<section class="wrap section"><p class="kicker">Garage 26 / Cửa hàng</p><h1>Kệ dầu nhớt</h1><div class="filters"><label>Tìm sản phẩm <input type="search" id="query" placeholder="VD: Scooter"></label><label>Loại xe <select id="kind"><option value="">Tất cả</option>{options}</select></label><label>Độ nhớt <select id="grade"><option value="">Tất cả</option>{grades}</select></label><button class="btn light" id="reset" type="button">Bỏ lọc</button></div><p id="results" role="status"></p><p id="empty" hidden>Không có sản phẩm phù hợp. Thử bỏ bớt bộ lọc.</p><div class="grid">{cards}</div></section>''')
for p in P:
    options=''.join(f'<option value="{v["id"]}">{v["size"]}</option>' for v in p['variants'])
    page(f"sp-{p['id']}.html",p['name'],f'Dung tích, giá và độ nhớt minh họa của {p["name"]}.',f'''<section class="wrap section"><p><a href="san-pham.html">← Tất cả sản phẩm</a></p><div class="detail">{img(p['id'],p['name'],lazy=False)}<div data-product="{p['id']}"><p class="kicker">{p['group']} / {p['grade']}</p><h1>{p['name']}</h1><p class="price total" id="variant-price">{money(p['variants'][0]['price'])}</p><label class="field">Dung tích <select id="size">{options}</select></label><button type="button" class="btn" id="add" disabled>Thêm vào giỏ demo</button> <a href="gio-hang.html">Xem giỏ</a><p class="spec"><strong>Độ nhớt minh họa:</strong> {p['grade']}<br><strong>Nhóm xe:</strong> {p['group']}<br>Thông số chỉ để xem bố cục. Khi mua thật, kiểm tra sổ tay xe.</p><noscript><p>Bật JavaScript để thử giỏ hàng.</p></noscript></div></div></section>''')
page('gio-hang.html','Giỏ hàng demo','Giỏ mẫu Garage 26: đổi số lượng và thử tính tổng, không gửi đơn.', '''<section class="wrap section"><p class="kicker">Garage 26 / Bán lẻ</p><h1>Giỏ hàng demo</h1><p><a href="san-pham.html">← Mua tiếp</a></p><p id="cart-empty">Giỏ đang trống.</p><div class="cart-grid" id="cart-grid" hidden><div id="lines"></div><aside class="summary"><h2>Tạm tính</h2><p class="total" id="total" aria-live="polite"></p><p class="muted">Không thu tiền, không gửi đơn, chưa gồm phí vận chuyển.</p><button type="button" class="btn" id="demo-checkout">Thử xác nhận đơn</button><p id="confirmation" role="status"></p></aside></div><noscript><p>Bật JavaScript để thử giỏ hàng.</p></noscript></section>''')
