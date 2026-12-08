# -*- coding: utf-8 -*-
"""QA tuong tac nha-khoa-02: screenshot PC/SP + kiem tra slider, carousel, loc bac si, loc bang gia, gallery, form."""
import subprocess, sys, time, socket

PORT = 8736
srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--directory", "dist"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
for _ in range(50):
    try:
        socket.create_connection(("127.0.0.1", PORT), 0.2).close(); break
    except OSError:
        time.sleep(0.2)

from playwright.sync_api import sync_playwright

BASE = f"http://127.0.0.1:{PORT}"
errors = []
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(BASE + "/index.html")
    pg.wait_for_timeout(800)
    # Promo modal appears after 5s; close it if present
    pg.wait_for_timeout(4600)
    if pg.evaluate("document.querySelector('.js-promo')?.open"):
        pg.click(".js-promo-close")
        pg.wait_for_timeout(300)
        print("promo modal: opened and closed OK")
    else:
        print("WARN: promo modal did not open")
    pg.screenshot(path="preview-pc.png")
    # Hero slider next
    t0 = pg.evaluate("document.querySelector('.p-hero__track').style.transform")
    pg.click(".js-hero-next"); pg.wait_for_timeout(800)
    t1 = pg.evaluate("document.querySelector('.p-hero__track').style.transform")
    print("hero slider:", t0, "->", t1, "OK" if t1 != t0 else "FAIL")
    # Price carousel scroll
    pg.evaluate("document.querySelector('.p-prices').scrollIntoView()")
    pg.wait_for_timeout(300)
    track = pg.locator(".p-prices .c-carousel__track")
    x0 = track.evaluate("e => e.scrollLeft")
    pg.locator(".p-prices .js-car-next").click(); pg.wait_for_timeout(700)
    x1 = track.evaluate("e => e.scrollLeft")
    print("price carousel scroll:", x0, "->", x1, "OK" if x1 > x0 else "FAIL")
    # Callback form -> thanks dialog
    pg.evaluate("document.querySelector('.c-callback').scrollIntoView()")
    pg.fill(".c-callback input[name=name]", "Nguyen Van A")
    pg.fill(".c-callback input[name=phone]", "0901234567")
    pg.click(".c-callback button[type=submit]"); pg.wait_for_timeout(400)
    print("callback dialog open:", pg.evaluate("document.querySelector('.js-thanks').open"))
    pg.click(".js-thanks .js-thanks-close"); pg.wait_for_timeout(200)
    # Bang gia filter
    pg.goto(BASE + "/bang-gia.html"); pg.wait_for_timeout(400)
    pg.screenshot(path="preview-banggia.png")
    pg.select_option(".js-price-filter", "implant"); pg.wait_for_timeout(200)
    vis = pg.evaluate("[...document.querySelectorAll('.js-ptable')].filter(t => !t.hidden).length")
    print("price filter implant -> visible tables:", vis)
    # Dich vu gallery
    pg.goto(BASE + "/dich-vu.html"); pg.wait_for_timeout(400)
    pg.locator(".p-svc__thumbs button").nth(1).click(); pg.wait_for_timeout(200)
    src = pg.evaluate("document.querySelector('.js-svc-main').getAttribute('src')")
    print("gallery swap:", src)
    # Bac si filter
    pg.goto(BASE + "/bac-si.html"); pg.wait_for_timeout(400)
    pg.select_option("[name=region]", "hn"); pg.wait_for_timeout(200)
    vis = pg.evaluate("[...document.querySelectorAll('.js-doc-card')].filter(c => !c.hidden).length")
    print("doctor filter HN -> visible:", vis)
    # Dat lich form
    pg.goto(BASE + "/dat-lich.html"); pg.wait_for_timeout(400)
    pg.fill("#bk-name", "Tran Thi B"); pg.fill("#bk-phone", "0912345678")
    pg.select_option("#bk-branch", index=1); pg.select_option("#bk-service", index=3)
    pg.click(".p-book-card button[type=submit]"); pg.wait_for_timeout(400)
    print("booking dialog open:", pg.evaluate("document.querySelector('.js-thanks').open"))
    # Mobile
    pg2 = b.new_page(viewport={"width": 375, "height": 812})
    pg2.on("pageerror", lambda e: errors.append("SP: " + str(e)))
    pg2.goto(BASE + "/index.html"); pg2.wait_for_timeout(600)
    pg2.evaluate("sessionStorage.setItem('antam-promo','1')")
    pg2.screenshot(path="preview-sp.png")
    pg2.click(".js-mmenu-open"); pg2.wait_for_timeout(400)
    print("mobile menu open:", pg2.evaluate("document.querySelector('.js-mmenu').open"))
    b.close()
print("JS errors:", errors if errors else "none")
srv.terminate()
