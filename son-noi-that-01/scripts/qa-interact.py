#!/usr/bin/env python3
"""Interaction QA for son-noi-that-01: screenshots + behaviour checks against local dist server."""
import subprocess
import sys
import time
import urllib.request

from playwright.sync_api import sync_playwright

PORT = 8744
BASE = f"http://127.0.0.1:{PORT}"
ROOT = "son-noi-that-01"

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
        try:
            browser = pw.chromium.launch()
        except Exception:
            browser = pw.chromium.launch(executable_path="/tmp/pw-shell/chrome-headless-shell-linux64/chrome-headless-shell")
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)

        page.goto(BASE + "/index.html", wait_until="networkidle")
        page.wait_for_timeout(400)
        page.screenshot(path=f"{ROOT}/preview-pc.png")

        # Header alignment: logo / nav / search share vertical centre
        cys = page.evaluate("""() => {
          const cy = (s) => { const b = document.querySelector(s).getBoundingClientRect(); return Math.round(b.top + b.height/2); };
          return { logo: cy('.l-logo'), nav: cy('.l-nav > li > a'), search: cy('.l-search') };
        }""")
        check("header vertically centred", len(set(cys.values())) == 1, str(cys))

        page.click(".js-mega-btn[data-mega='mega-son']")
        page.wait_for_timeout(300)
        check("mega menu opens", page.evaluate("document.getElementById('mega-son').classList.contains('is-open')"))
        page.screenshot(path=f"{ROOT}/preview-mega.png")
        page.keyboard.press("Escape")
        page.wait_for_timeout(200)
        check("mega menu closes on Escape", page.evaluate("!document.getElementById('mega-son').classList.contains('is-open')"))

        page.click(".js-search-open")
        page.wait_for_timeout(200)
        check("search overlay opens", page.evaluate("document.querySelector('.js-searchover').classList.contains('is-open')"))
        page.click(".js-search-close")

        page.set_viewport_size({"width": 375, "height": 812})
        page.wait_for_timeout(300)
        page.evaluate("window.scrollTo(0, 0)")
        page.screenshot(path=f"{ROOT}/preview-sp.png")
        page.click(".js-mmenu-open")
        page.wait_for_timeout(300)
        check("mobile menu opens", page.evaluate("document.querySelector('.js-mmenu').open"))
        page.click(".js-mmenu-close")
        page.set_viewport_size({"width": 1440, "height": 900})

        # Colour list + filter drawer
        page.goto(BASE + "/mau-son.html", wait_until="networkidle")
        total = page.evaluate("document.querySelectorAll('.js-swatch-grid .c-swatch:not([hidden])').length")
        check("swatch grid shows 24", total == 24, str(total))
        page.click(".js-filter-open")
        page.wait_for_timeout(400)
        check("filter drawer opens", page.evaluate("document.querySelector('.js-drawer').classList.contains('is-open')"))
        page.click(".c-chip[data-group='do']")
        page.wait_for_timeout(300)
        vis = page.evaluate("document.querySelectorAll('.js-swatch-grid .c-swatch:not([hidden])').length")
        count_txt = page.text_content(".js-count")
        check("filter group do leaves 4", vis == 4 and "4/96" in count_txt, f"{vis} / {count_txt}")
        page.screenshot(path=f"{ROOT}/preview-filter.png")
        page.click(".js-filter-clear")
        page.wait_for_timeout(200)
        vis2 = page.evaluate("document.querySelectorAll('.js-swatch-grid .c-swatch:not([hidden])').length")
        check("clear filter restores 24", vis2 == 24, str(vis2))
        page.click(".js-filter-apply")
        page.wait_for_timeout(300)
        check("drawer closes on apply", page.evaluate("!document.querySelector('.js-drawer').classList.contains('is-open')"))

        # Colour detail
        page.goto(BASE + "/chi-tiet-mau.html", wait_until="networkidle")
        page.wait_for_timeout(300)
        page.screenshot(path=f"{ROOT}/preview-detail.png")
        page.click(".js-sizes button[data-price='999000']")
        price = page.text_content(".js-price")
        check("size 2.5L price updates", "999.000" in price, price)
        src1 = page.get_attribute(".js-gallery-main", "src")
        page.click(".p-gallery__thumbs button:nth-child(2)")
        page.wait_for_timeout(200)
        src2 = page.get_attribute(".js-gallery-main", "src")
        check("gallery thumb swaps", src1 != src2, f"{src1} -> {src2}")
        page.click(".p-order .js-dialog-open")
        page.wait_for_timeout(300)
        check("add-to-cart dialog opens", page.evaluate("document.querySelector('.js-dialog').open"))
        page.click(".js-dialog-close")

        # Rooms carousel
        page.goto(BASE + "/cam-hung.html", wait_until="networkidle")
        page.click(".js-rooms-next")
        page.wait_for_timeout(700)
        dot = page.evaluate("document.querySelectorAll('.js-rooms-dots button')[1].getAttribute('aria-current')")
        check("rooms carousel advances dot", dot == "true", dot)

        # Cart math
        page.goto(BASE + "/gio-hang.html", wait_until="networkidle")
        total0 = page.text_content(".js-total")
        check("cart initial total 1.197.000", "1.197.000" in total0, total0)
        page.click(".p-cart__item:first-child .js-qty-plus")
        page.wait_for_timeout(200)
        total1 = page.text_content(".js-total")
        check("cart +1 sample pot = 1.296.000", "1.296.000" in total1, total1)
        page.click(".p-cart__item:nth-child(2) .js-remove")
        page.wait_for_timeout(200)
        total2 = page.text_content(".js-total")
        ship = page.text_content(".js-shipping")
        check("cart after remove = 297.000 + ship 40.000 = 337.000", "337.000" in total2 and "40.000" in ship, f"{total2} / {ship}")

        check("no JS errors", not errors, "; ".join(errors[:3]))
        browser.close()
finally:
    server.terminate()

print("\nRESULT:", "ALL PASS" if not fails else f"{len(fails)} FAIL: {fails}")
sys.exit(1 if fails else 0)
