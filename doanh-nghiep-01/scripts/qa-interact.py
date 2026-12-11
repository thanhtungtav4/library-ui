#!/usr/bin/env python3
"""Interaction QA for doanh-nghiep-01: screenshots + behaviour checks against local dist server."""
import subprocess
import sys
import time
import urllib.request

from playwright.sync_api import sync_playwright

PORT = 8745
BASE = f"http://127.0.0.1:{PORT}"
ROOT = "doanh-nghiep-01"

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


def visible_cards(page):
    return page.evaluate(
        "[...document.querySelectorAll('.js-feed .c-project')].filter(c => !c.hidden).length"
    )


try:
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)

        page.goto(BASE + "/index.html", wait_until="networkidle")
        splash_gone = page.evaluate("!!document.querySelector('.l-splash')")
        page.wait_for_timeout(2200)
        splash_after = page.evaluate("!!document.querySelector('.l-splash')")
        check("splash shows then fades/removes", splash_gone and not splash_after)
        page.screenshot(path=f"{ROOT}/preview-pc.png")

        # Menu push
        page.click(".js-menu-open")
        page.wait_for_timeout(600)
        transform = page.evaluate("getComputedStyle(document.querySelector('.l-page')).transform")
        overflow = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
        check("menu pushes page right", "matrix" in transform and "300" in transform, transform)
        check("no horizontal overflow with menu open", overflow <= 0, f"overflow={overflow}")
        page.screenshot(path=f"{ROOT}/preview-menu.png")
        page.click(".js-menu-close")
        page.wait_for_timeout(600)

        # Filter panel + filtering
        page.click(".js-filter-open")
        page.wait_for_timeout(600)
        check("filter panel pushes page left",
              page.evaluate("document.body.classList.contains('is-filter-open')"))
        page.click("[data-sector='noi-that']")
        page.wait_for_timeout(250)
        check("filter sector noi-that leaves 1", visible_cards(page) == 1, str(visible_cards(page)))
        page.click("[data-sector='kien-truc']")
        page.wait_for_timeout(250)
        subs_visible = page.evaluate("!document.querySelector('.l-filter__subs').hidden")
        check("kien-truc expands subcategories", subs_visible)
        check("filter sector kien-truc leaves 7", visible_cards(page) == 7, str(visible_cards(page)))
        page.click("[data-type='van-hoa']")
        page.wait_for_timeout(250)
        check("filter type van-hoa leaves 2", visible_cards(page) == 2, str(visible_cards(page)))
        page.click("[data-sector='tat-ca']")
        page.fill(".js-filter-search", "da lat")
        page.wait_for_timeout(300)
        check("search 'da lat' leaves 1", visible_cards(page) == 1, str(visible_cards(page)))
        page.fill(".js-filter-search", "khong-co-dau-nay")
        page.wait_for_timeout(300)
        empty_shown = page.evaluate("!document.querySelector('.js-feed-empty').hidden")
        check("empty state shows for no match", empty_shown and visible_cards(page) == 0)
        page.fill(".js-filter-search", "")
        page.click(".js-filter-close")
        page.wait_for_timeout(600)
        check("filter reset leaves 12", visible_cards(page) == 12, str(visible_cards(page)))

        # Sticky header still sticks despite transform wrapper
        page.evaluate("window.scrollTo(0, 900)")
        page.wait_for_timeout(300)
        header_top = page.evaluate("document.querySelector('.l-header').getBoundingClientRect().top")
        check("header sticks on scroll", abs(header_top) < 2, f"top={header_top}")

        # Mobile
        page.set_viewport_size({"width": 375, "height": 812})
        page.goto(BASE + "/index.html", wait_until="networkidle")
        page.wait_for_timeout(2200)
        page.screenshot(path=f"{ROOT}/preview-sp.png")
        page.click(".js-menu-open")
        page.wait_for_timeout(600)
        overflow_m = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
        check("mobile menu push no overflow", overflow_m <= 0, f"overflow={overflow_m}")
        page.keyboard.press("Escape")
        page.set_viewport_size({"width": 1440, "height": 900})

        # Detail: diagram stepper + readmore
        page.goto(BASE + "/du-an-chi-tiet.html", wait_until="networkidle")
        c1 = page.text_content(".js-diagram-count")
        page.click(".js-diagram-next")
        page.wait_for_timeout(200)
        c2 = page.text_content(".js-diagram-count")
        check("diagram counter advances", c1.strip() == "01 / 06" and c2.strip() == "02 / 06", f"{c1} -> {c2}")
        page.click(".js-readmore")
        page.wait_for_timeout(200)
        check("readmore expands", page.evaluate("!document.getElementById('detail-more').hidden"))
        page.screenshot(path=f"{ROOT}/preview-detail.png")

        # Team accordion
        page.goto(BASE + "/doi-ngu.html", wait_until="networkidle")
        page.click(".p-partner > button")
        page.wait_for_timeout(250)
        check("partner accordion opens",
              page.evaluate("!document.querySelector('.p-partner__panel').hidden"))

        # Footer accordion + contact form dialog
        page.goto(BASE + "/lien-he.html", wait_until="networkidle")
        page.click(".l-footer__acc > button")
        page.wait_for_timeout(250)
        check("footer accordion opens",
              page.evaluate("!document.querySelector('.l-footer__panel').hidden"))
        page.fill("[name=name]", "Khách Mẫu")
        page.fill("[name=email]", "khach@example.com")
        page.fill("[name=message]", "Tôi có khu đất ven sông muốn tư vấn.")
        page.click(".p-form button[type=submit]")
        page.wait_for_timeout(300)
        check("contact form opens thanks dialog",
              page.evaluate("document.querySelector('.js-thanks').open"))

        check("no JS errors", not errors, "; ".join(errors[:3]))
        browser.close()
finally:
    server.terminate()

print("\nRESULT:", "ALL PASS" if not fails else f"{len(fails)} FAIL: {fails}")
sys.exit(1 if fails else 0)
