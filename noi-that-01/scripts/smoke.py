#!/usr/bin/env python3
"""Browser smoke test against a locally served GitHub Pages-style prefix."""
import argparse
import os
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

parser = argparse.ArgumentParser()
parser.add_argument("--base", default="http://127.0.0.1:8000/library-ui/")
parser.add_argument("--screenshots", type=Path)
args = parser.parse_args()
base = args.base.rstrip("/") + "/"
demo = base + "noi-that-01/dist/"

with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH") or None)
    for width, height in ((375, 812), (1440, 900)):
        page = browser.new_page(viewport={"width": width, "height": height})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("response", lambda r: errors.append(f"{r.status} {r.url}") if r.status >= 400 else None)
        page.on("requestfailed", lambda r: errors.append(f"request failed {r.url}") if r.failure != "net::ERR_ABORTED" else None)
        page.goto(base)
        card = page.locator(".c-card", has_text="Nếp Mộc")
        expect(card).to_be_visible()
        card.get_by_role("link", name="Xem preview", exact=True).click()
        expect(page).to_have_url(demo + "index.html")
        page.locator("main img").first.evaluate("(img) => img.decode()")
        expect(page.get_by_role("heading", level=1)).to_contain_text("Một căn nhà.")
        page.keyboard.press("Tab")
        expect(page.get_by_role("link", name="Đến nội dung chính")).to_be_focused()
        page.keyboard.press("Tab")
        page.locator("main").click(position={"x": 0, "y": 0})
        if args.screenshots:
            args.screenshots.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=str(args.screenshots / f"nep-moc-{width}.png"), animations="disabled")
        page.get_by_role("link", name="Xem các công trình").click()
        expect(page.locator("[data-project]:visible")).to_have_count(3)
        selected = page.get_by_role("button", name="Tủ đóng riêng")
        selected.focus()
        page.keyboard.press("Enter")
        expect(selected).to_have_attribute("aria-pressed", "true")
        expect(page.locator("[data-project]:visible")).to_have_count(2)
        page.get_by_role("button", name="Tất cả").click()
        page.locator("h3").get_by_role("link", name="Nhà Có Nắng").click()
        expect(page.get_by_role("heading", level=1)).to_contain_text("Nhà Có Nắng")
        page.get_by_role("link", name="Trao đổi về bếp của bạn").click()
        form = page.locator("[data-demo-form]")
        submit = form.get_by_role("button", name="Thử gửi yêu cầu")
        submit.click()
        expect(page.locator("[data-demo-result]")).to_be_hidden()
        form.get_by_label("Loại công trình").select_option("bep")
        form.get_by_label("Nhu cầu giả lập").fill("Mẫu bếp 3 mét có đảo nhỏ.")
        requests = []
        page.on("request", lambda request: requests.append(request.url))
        submit.click()
        expect(page.get_by_role("status")).to_contain_text("Không có dữ liệu nào được gửi hoặc lưu.")
        expect(form.get_by_label("Nhu cầu giả lập")).to_have_value("")
        assert not requests, requests
        for name in ("index", "du-an", "nha-co-nang", "tu-van"):
            page.goto(demo + name + ".html", wait_until="networkidle")
            expect(page.get_by_role("heading", level=1)).to_have_count(1)
            expect(page.locator('meta[name="robots"]')).to_have_attribute("content", "noindex, follow")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (width, name)
        assert not errors, (width, errors)
        print(f"PASS {width} px: gallery, ảnh, lọc, chi tiết, form, bàn phím, noindex, không tràn ngang")
        page.close()
    context = browser.new_context(java_script_enabled=False)
    page = context.new_page()
    page.goto(demo + "du-an.html")
    expect(page.locator("[data-project]:visible")).to_have_count(3)
    expect(page.locator("[data-filters]")).to_be_hidden()
    page.goto(demo + "tu-van.html")
    expect(page.locator("[data-demo-form]")).to_be_hidden()
    print("PASS: nội dung và điều hướng còn dùng được khi tắt JS")
