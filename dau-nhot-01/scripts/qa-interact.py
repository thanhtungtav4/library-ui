#!/usr/bin/env python3
"""Interaction QA for dau-nhot-01: screenshots + behaviour checks against local dist server."""
import subprocess
import sys
import time
import urllib.request

from playwright.sync_api import sync_playwright

PORT = 8738
BASE = f"http://127.0.0.1:{PORT}"
ROOT = "dau-nhot-01"

server = subprocess.Popen(
    [sys.executable, "-m", "http.server", str(PORT), "--directory", f"{ROOT}/dist"],
    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
)
for _ in range(30):
    try:
        urllib.request.urlopen(BASE + "/index.html", timeout=1)
        break
    except Exception:
        time.sleep(0.3)

fails = []


def check(name, ok, extra=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {extra}" if extra else ""))
    if not ok:
        fails.append(name)


try:
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)

        page.goto(BASE + "/index.html", wait_until="networkidle")
        page.wait_for_timeout(400)
        page.screenshot(path=f"{ROOT}/preview-pc.png")
        t1 = page.evaluate("document.querySelector('.p-hero__track').style.transform")
        page.wait_for_timeout(7000)
        t2 = page.evaluate("document.querySelector('.p-hero__track').style.transform")
        check("hero slider auto-advances", t1 != t2, f"{t1} -> {t2}")

        page.hover(".l-nav > li:nth-child(2)")
        page.wait_for_timeout(400)
        mega = page.evaluate("getComputedStyle(document.querySelector('.l-mega')).visibility")
        check("mega menu opens on hover", mega == "visible", mega)

        page.click(".js-search-open")
        page.wait_for_timeout(300)
        check("search overlay opens", page.evaluate("document.querySelector('.js-searchover').classList.contains('is-open')"))
        page.click(".js-search-close")

        page.click(".js-car-next")
        page.wait_for_timeout(600)
        sx = page.evaluate("document.querySelector('.p-products .c-carousel__track').scrollLeft")
        check("product carousel scrolls", sx > 50, f"scrollLeft={sx}")

        page.set_viewport_size({"width": 375, "height": 812})
        page.wait_for_timeout(300)
        page.screenshot(path=f"{ROOT}/preview-sp.png")
        page.click(".js-mmenu-open")
        page.wait_for_timeout(400)
        check("mobile menu opens", page.evaluate("document.querySelector('.js-mmenu').open"))
        page.click(".js-mmenu-close")
        page.set_viewport_size({"width": 1440, "height": 900})

        page.goto(BASE + "/danh-muc.html", wait_until="networkidle")
        page.click("[data-tab-btn='series']")
        page.wait_for_timeout(200)
        vis = page.evaluate("!document.querySelector(\"[data-tab-panel='series']\").hidden")
        check("category tabs switch", vis)
        page.screenshot(path=f"{ROOT}/preview-categories.png")

        page.goto(BASE + "/san-pham.html", wait_until="networkidle")
        src1 = page.get_attribute(".js-detail-main", "src")
        page.click(".p-detail__thumbs button:nth-child(2)")
        page.wait_for_timeout(200)
        src2 = page.get_attribute(".js-detail-main", "src")
        check("product gallery thumb swaps", src1 != src2, f"{src1} -> {src2}")
        page.click(".js-pills button:first-child")
        price = page.text_content(".js-price")
        check("volume pill changes price", "490.000" in price, price)
        page.click("[data-tab-btn='specs']")
        page.wait_for_timeout(200)
        check("product specs tab opens", page.evaluate("!document.querySelector(\"[data-tab-panel='specs']\").hidden"))
        page.screenshot(path=f"{ROOT}/preview-product.png")

        page.goto(BASE + "/dai-ly.html", wait_until="networkidle")
        page.select_option("[name=province]", "hn")
        page.wait_for_timeout(300)
        count = page.text_content(".js-dealer-count")
        check("dealer filter HN leaves 2", count.strip() == "2", count)

        page.goto(BASE + "/lua-chon.html", wait_until="networkidle")
        page.fill(".js-finder-input", "Camry")
        page.wait_for_timeout(300)
        txt = page.text_content(".js-finder-results")
        check("vehicle finder suggests oil", "APEX Touring" in txt, txt[:60])

        page.goto(BASE + "/tin-tuc.html", wait_until="networkidle")
        page.screenshot(path=f"{ROOT}/preview-news.png")

        check("no JS errors", not errors, "; ".join(errors[:3]))
        browser.close()
finally:
    server.terminate()

print("\nRESULT:", "ALL PASS" if not fails else f"{len(fails)} FAIL: {fails}")
sys.exit(1 if fails else 0)
