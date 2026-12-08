#!/usr/bin/env python3
"""Test gallery, cart, and demo forms in a local, isolated Chromium session."""
import os
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from urllib.parse import parse_qs, urlsplit

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parent.parent


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass


def test(base, browser):
    page = browser.new_page(viewport={"width": 390, "height": 844})
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.goto(base + "/")
    gallery = page.locator("[data-card-grid]")
    for slug in ("thoi-trang-01", "nha-khoa-01"):
        page.goto(base + "/")
        card = gallery.locator(".c-card").filter(has=page.locator(f'[data-detail="{slug}"]'))
        card.scroll_into_view_if_needed()
        expect(card.locator("img")).to_have_js_property("complete", True)
        assert card.locator("img").evaluate("(img) => img.naturalWidth > 0 && img.currentSrc.endsWith('.webp')")
        mailto = urlsplit(card.get_by_role("link", name="Chọn mẫu này").get_attribute("href"))
        assert mailto.scheme == "mailto" and slug in parse_qs(mailto.query)["subject"][0]
        card.get_by_role("link", name="Xem preview", exact=True).click()
        expect(page).to_have_url(base + f"/{slug}/dist/index.html")
        expect(page.get_by_role("heading", level=1)).to_be_visible()

    fashion = base + "/thoi-trang-01/dist/"
    page.goto(fashion + "shop.html")
    page.locator(".c-product").filter(has_text="Váy midi đen").locator("[data-add-bag]").click()
    page.goto(fashion + "san-pham.html")
    page.get_by_role("button", name="Màu xanh cobalt").click()
    page.get_by_role("button", name="L", exact=True).click()
    page.locator("[data-qty-plus]").click()
    page.locator("[data-buy-now]").click()
    expect(page).to_have_url(fashion + "gio-hang.html")
    expect(page.locator("[data-cart-item]")).to_have_count(2)
    coat = page.locator("[data-cart-item]").filter(has_text="Áo len cổ tròn đỏ")
    expect(coat.locator("[data-cart-meta]")).to_contain_text("Màu xanh cobalt · Size: L")
    expect(coat.locator("[data-cart-qty]")).to_have_text("2")
    expect(page.locator("[data-grand-total]")).to_contain_text("4.470.000")
    page.reload()
    expect(coat.locator("[data-cart-qty]")).to_have_text("2")
    coat.locator("[data-cart-minus]").click()
    expect(coat.locator("[data-cart-qty]")).to_have_text("1")
    coat.locator("[data-cart-remove]").click()
    expect(page.locator("[data-grand-total]")).to_contain_text("1.920.000")
    page.locator("[data-cart-remove]").click()
    expect(page.locator("[data-cart-empty]")).to_be_visible()
    expect(page.locator("[data-cart-wrap]")).to_be_hidden()

    for url in (fashion + "lien-he.html", base + "/nha-khoa-01/dist/dat-lich.html"):
        page.goto(url)
        form = page.locator("[data-demo-form]")
        button = form.get_by_role("button", name="Thử gửi (demo)")
        dialog = page.locator("#" + form.get_attribute("data-demo-form"))
        button.click()
        expect(dialog).to_be_hidden()
        for control in form.locator("input[required], textarea[required]").all():
            typ = control.get_attribute("type")
            control.fill({"email": "demo@example.test", "tel": "0000000000"}.get(typ, "Dữ liệu thử"))
        for select in form.locator("select[required]").all():
            select.select_option(index=1)
        requests = []
        def on_request(request):
            requests.append(request)
        page.on("request", on_request)
        button.click()
        expect(dialog).to_contain_text("Không có thông tin nào được gửi hoặc lưu.")
        expect(dialog).to_be_visible()
        expect(page).to_have_url(url)
        page.remove_listener("request", on_request)
        assert not requests
        expect(form.locator("input").first).to_have_value("")
        dialog.get_by_role("button", name="Đóng").click()
        expect(dialog).to_be_hidden()

    assert not errors, errors


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=ROOT)) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH") or None)
            test(f"http://127.0.0.1:{server.server_port}", browser)
        server.shutdown()
    print("Gallery, cart, and demo form smoke tests passed.")
