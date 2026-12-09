# Đóng gói bản xem nhanh 1 file cho mọi trang: nhúng CSS (kèm font data-URI), ảnh (data-URI)
# và JS (gộp module) vào từng HTML; link giữa các trang trỏ sang tên file xem nhanh tương ứng.
import base64, re, os, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
OUT = ROOT / "preview-standalone"
PAGES = {
    "index.html": "xem-trang-chu.html",
    "danh-muc.html": "xem-danh-muc.html",
    "danh-sach.html": "xem-danh-sach.html",
    "san-pham.html": "xem-san-pham.html",
    "dai-ly.html": "xem-dai-ly.html",
    "tin-tuc.html": "xem-tin-tuc.html",
    "gioi-thieu.html": "xem-gioi-thieu.html",
    "lien-he.html": "xem-lien-he.html",
    "lua-chon.html": "xem-lua-chon.html",
}

def b64_file(path, mime):
    return f"data:{mime};base64," + base64.b64encode(pathlib.Path(path).read_bytes()).decode()

css = (DIST / "assets/style.css").read_text(encoding="utf-8")
for fn in os.listdir(DIST / "assets/fonts"):
    css = css.replace(f"../assets/fonts/{fn}", b64_file(DIST / "assets/fonts" / fn, "font/woff2"))

js_parts = []
for f in ["modules/header.js", "modules/slider.js", "modules/carousel.js", "modules/tabs.js", "modules/product.js", "modules/dealers.js", "modules/finder.js"]:
    js_parts.append((DIST / "assets" / "js" / f).read_text(encoding="utf-8").replace("export function", "function"))
main_js = (DIST / "assets" / "js/main.js").read_text(encoding="utf-8")
main_js = re.sub(r"import .*?\n", "", main_js)
js = "\n".join(js_parts) + "\n" + main_js

img_cache = {}
def img_uri(name):
    if name not in img_cache:
        img_cache[name] = b64_file(DIST / "assets/images" / name, "image/jpeg")
    return img_cache[name]

OUT.mkdir(exist_ok=True)
for src_name, out_name in PAGES.items():
    h = (DIST / src_name).read_text(encoding="utf-8")
    h = h.replace('<link rel="stylesheet" href="assets/style.css">', "<style>\n" + css + "\n</style>")
    for img in os.listdir(DIST / "assets/images"):
        h = h.replace(f"assets/images/{img}", img_uri(img))
    h = h.replace('<script type="module" src="assets/js/main.js"></script>', '<script type="module">\n' + js + "\n</script>")
    for a, b in PAGES.items():
        h = h.replace(f'href="{a}"', f'href="{b}"')
        h = h.replace(f'data-gallery-thumb="{b}"', 'data-gallery-thumb-SKIP')  # an toàn: không đổi data attr
    # khôi phục data-gallery-thumb gốc (giữ đường dẫn ảnh đã được thay bằng data URI ở bước ảnh)
    h = h.replace('data-gallery-thumb-SKIP', 'data-gallery-thumb')
    (OUT / out_name).write_text(h, encoding="utf-8")
    print(out_name, round(os.path.getsize(OUT / out_name) / 1024), "KB")
