# QA thủ công tự động hoá: chụp preview + bấm thử tương tác chính trên server local.
import pathlib
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8735"
OUT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["index", "dich-vu", "dich-vu-chi-tiet", "nu-cuoi", "ca-nu-cuoi", "ve-chung-toi", "dat-lich", "ho-tro"]

with sync_playwright() as pw:
    b = pw.chromium.launch()
    # Kiểm lỗi JS trên mọi trang
    for name in PAGES:
        pg = b.new_page(viewport={"width": 1440, "height": 900})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.goto(f"{BASE}/{name}.html")
        pg.wait_for_timeout(700)
        print(name, "console errors:", errs or "none")
        pg.close()

    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(f"{BASE}/index.html")
    pg.wait_for_timeout(900)
    pg.screenshot(path=str(OUT / "preview-pc.png"))

    # Dropdown Dịch vụ
    pg.hover(".l-nav > li:first-child .l-nav__label")
    pg.wait_for_timeout(450)
    vis = pg.eval_on_selector(".l-drop", "el => getComputedStyle(el).visibility")
    print("dropdown visibility on hover:", vis)

    # Menu phủ toàn màn hình
    pg.click("[data-menu-open]")
    pg.wait_for_timeout(400)
    print("overlay menu open:", pg.eval_on_selector("[data-menu]", "el => el.open"))
    pg.click("[data-menu-close]")
    pg.wait_for_timeout(300)
    print("overlay menu closed:", pg.eval_on_selector("[data-menu]", "el => !el.open"))
    pg.close()

    # Carousel ở trang case
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(f"{BASE}/ca-nu-cuoi.html")
    pg.wait_for_timeout(800)
    before = pg.text_content("#before [data-count]")
    pg.click("#before [data-next]")
    pg.wait_for_timeout(550)
    after = pg.text_content("#before [data-count]")
    print("carousel counter:", before.strip(), "->", after.strip())
    pg.close()

    # Dialog đặt lịch
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(f"{BASE}/dat-lich.html")
    pg.wait_for_timeout(800)
    pg.click("[data-dialog-open]")
    pg.wait_for_timeout(400)
    print("booking dialog open:", pg.eval_on_selector("#booking-dialog", "el => el.open"))
    pg.close()

    # Preview mobile + các trang con chính
    pg = b.new_page(viewport={"width": 375, "height": 812})
    pg.goto(f"{BASE}/index.html")
    pg.wait_for_timeout(900)
    pg.screenshot(path=str(OUT / "preview-sp.png"))
    pg.close()
    for name, shot in [("dich-vu-chi-tiet", "preview-service.png"), ("nu-cuoi", "preview-gallery.png"), ("dat-lich", "preview-booking.png")]:
        pg = b.new_page(viewport={"width": 1440, "height": 900})
        pg.goto(f"{BASE}/{name}.html")
        pg.wait_for_timeout(800)
        pg.screenshot(path=str(OUT / shot))
        pg.close()
    b.close()
print("QA interact done")
