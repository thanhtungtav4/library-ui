#!/usr/bin/env python3
"""Interaction QA for thuc-pham-01: screenshots + behaviour checks against local dist server."""
import subprocess
import sys
import time
import urllib.request

from playwright.sync_api import sync_playwright

PORT = 8743
BASE = f"http://127.0.0.1:{PORT}"
ROOT = "thuc-pham-01"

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
        page.wait_for_timeout(600)
        page.screenshot(path=f"{ROOT}/preview-pc.png")

        # Header alignment: burger and pair vertically centered in header band
        cy = page.evaluate("""() => {
          const c = (s) => { const b = document.querySelector(s).getBoundingClientRect(); return Math.round(b.top + b.height/2); };
          return { burger: c('.l-burger'), pair: c('.l-header__pair') };
        }""")
        check("header items vertically aligned", abs(cy["burger"] - cy["pair"]) <= 2, str(cy))

        # Left drawer
        page.click(".l-burger")
        page.wait_for_timeout(300)
        check("left drawer opens", page.evaluate("document.querySelector('.js-drawer-left').open"))
        page.click(".js-drawer-left .js-drawer-close")
        page.wait_for_timeout(200)

        # Right drawer + booking dialog from inside it
        page.click(".l-pair-book")
        page.wait_for_timeout(300)
        check("right drawer opens", page.evaluate("document.querySelector('.js-drawer-right').open"))
        page.click(".js-drawer-right .js-open-book")
        page.wait_for_timeout(300)
        check("booking dialog opens from drawer", page.evaluate("document.querySelector('.js-book-dialog').open"))
        page.fill("#bk-date", "2026-12-20")
        page.select_option("#bk-time", index=1)
        page.select_option("#bk-guests", index=2)
        page.fill("#bk-name", "Khách Mẫu")
        page.fill("#bk-phone", "0900000000")
        page.click(".js-book-dialog button[type=submit]")
        page.wait_for_timeout(300)
        check("thanks dialog after submit", page.evaluate("document.querySelector('.js-thanks').open"))
        page.click(".js-thanks .c-btn")
        page.wait_for_timeout(200)
        if page.evaluate("document.querySelector('.js-drawer-right').open"):
            page.click(".js-drawer-right .js-drawer-close")
            page.wait_for_timeout(200)

        # Sticky stage crossfade on scroll
        page.evaluate("document.querySelector('#thuc-don').scrollIntoView()")
        page.wait_for_timeout(1200)
        active = page.evaluate("document.querySelector('.js-stage img.is-active')?.dataset.img")
        check("stage crossfades to menu image", active == "noi-that-sang", str(active))
        page.screenshot(path=f"{ROOT}/preview-menu.png")
        page.evaluate("document.querySelector('#gio-mo-cua').scrollIntoView()")
        page.wait_for_timeout(1200)
        active2 = page.evaluate("document.querySelector('.js-stage img.is-active')?.dataset.img")
        check("stage crossfades to chair image", active2 == "ghe", str(active2))

        # Mobile
        page.goto(BASE + "/index.html", wait_until="networkidle")
        page.set_viewport_size({"width": 375, "height": 812})
        page.wait_for_timeout(500)
        page.screenshot(path=f"{ROOT}/preview-sp.png")
        page.click(".l-burger")
        page.wait_for_timeout(300)
        check("mobile drawer opens", page.evaluate("document.querySelector('.js-drawer-left').open"))
        page.click(".js-drawer-left .js-drawer-close")

        # Subpage booking form
        page.set_viewport_size({"width": 1440, "height": 900})
        page.goto(BASE + "/dat-ban.html", wait_until="networkidle")
        page.fill("#db-date", "2026-12-21")
        page.select_option("#db-time", index=4)
        page.select_option("#db-guests", index=2)
        page.fill("#db-name", "Khách Mẫu")
        page.fill("#db-phone", "0900000000")
        page.click("form.js-book button[type=submit]")
        page.wait_for_timeout(300)
        check("dat-ban form opens thanks", page.evaluate("document.querySelector('.js-thanks').open"))

        check("no JS errors", not errors, "; ".join(errors[:3]))
        browser.close()
finally:
    server.terminate()

print("\nRESULT:", "ALL PASS" if not fails else f"{len(fails)} FAIL: {fails}")
sys.exit(1 if fails else 0)
