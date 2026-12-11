#!/usr/bin/env python3
"""QA tương tác dich-vu-01 bằng Playwright: lọc, 3 chế độ xem, hover, form, menu mobile.
Chạy: python3 scripts/qa-interact.py  (tự dựng server local cổng 8747 trên dist/)"""
import pathlib
import subprocess
import sys
import time

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
PORT = 8747
BASE = f"http://127.0.0.1:{PORT}"

server = subprocess.Popen(
    [sys.executable, "-m", "http.server", str(PORT), "--directory", str(ROOT / "dist")],
    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.2)

results = []


def check(name, ok, detail=""):
    results.append((name, ok, detail))
    print(("PASS" if ok else "FAIL"), name, detail)


try:
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)

        page.goto(f"{BASE}/index.html")
        page.wait_for_timeout(2300)  # loader: 1,15s chờ + 0,6s fade
        check("loader ẩn sau ~1s",
              page.eval_on_selector(".js-loader", "el => getComputedStyle(el).visibility") == "hidden")

        # Lọc hạng mục
        page.click('.p-filter button[data-filter="web"]')
        visible = page.eval_on_selector_all(
            ".p-tile", "els => els.filter(e => !e.classList.contains('u-hide')).length")
        check("lọc Web còn 3 ô", visible == 3, f"visible={visible}")
        page.click('.p-filter button[data-filter="all"]')
        visible = page.eval_on_selector_all(
            ".p-tile", "els => els.filter(e => !e.classList.contains('u-hide')).length")
        check("lọc Tất cả đủ 12 ô", visible == 12, f"visible={visible}")

        # Hover caption
        page.hover(".p-tile >> nth=0")
        page.wait_for_timeout(600)
        op = page.eval_on_selector(".p-tile__cap", "el => getComputedStyle(el).opacity")
        check("hover hiện caption", op == "1", f"opacity={op}")

        # Chế độ Chữ: nền đảo đen + bảng hiện
        page.click('.c-modepill button[data-mode="text"]')
        page.wait_for_timeout(800)
        bg = page.evaluate("getComputedStyle(document.body).backgroundColor")
        table_visible = page.eval_on_selector(
            ".p-textlist", "el => getComputedStyle(el).display") == "block"
        rows = page.eval_on_selector_all(".p-textlist tbody tr", "els => els.length")
        check("chế độ Chữ đảo nền đen", bg == "rgb(10, 10, 10)", bg)
        check("bảng chữ hiện đủ 12 dòng", table_visible and rows == 12, f"rows={rows}")
        page.click('.p-filter button[data-filter="phim"]')
        vis_rows = page.eval_on_selector_all(
            ".p-textlist tbody tr", "els => els.filter(e => !e.classList.contains('u-hide')).length")
        check("lọc Phim trong bảng chữ còn 2 dòng", vis_rows == 2, f"rows={vis_rows}")
        page.click('.p-filter button[data-filter="all"]')

        # Chế độ Người: sân khấu + modal + đếm
        page.click('.c-modepill button[data-mode="human"]')
        page.wait_for_timeout(700)
        dialog_open = page.evaluate("document.querySelector('.js-human-dialog').open")
        check("modal giới thiệu chế độ Người mở", dialog_open is True)
        page.click(".js-human-dialog .js-dialog-close")
        stage_visible = page.eval_on_selector(
            ".p-human", "el => getComputedStyle(el).display") == "block"
        count1 = page.inner_text(".js-stage-count")
        page.click(".js-stage-next")
        page.wait_for_timeout(300)
        count2 = page.inner_text(".js-stage-count")
        stage_bg = page.evaluate("document.querySelector('.js-stage').dataset.stage")
        check("sân khấu Người hiện, đếm 1/5 → 2/5",
              stage_visible and count1 == "(1/5)" and count2 == "(2/5)" and stage_bg == "1",
              f"{count1} {count2} stage={stage_bg}")

        # Về Hình
        page.click('.c-modepill button[data-mode="visual"]')
        page.wait_for_timeout(700)
        bg = page.evaluate("getComputedStyle(document.body).backgroundColor")
        check("chế độ Hình nền trắng lại", bg == "rgb(255, 255, 255)", bg)

        page.screenshot(path=str(ROOT / "preview-pc.png"))

        # Trang con: case, studio (lọc đội ngũ), quy trình, liên hệ (validate + dialog)
        page.goto(f"{BASE}/du-an-chi-tiet.html")
        check("case hero xanh + h1",
              page.inner_text("h1").strip() == "Website Khách sạn Sông Trăng")

        page.goto(f"{BASE}/ve-studio.html")
        page.click('.js-rail button[data-group="sang-tao"]')
        vis_people = page.eval_on_selector_all(
            ".p-person", "els => els.filter(e => !e.classList.contains('u-hide')).length")
        check("lọc đội ngũ Sáng tạo còn 2 người", vis_people == 2, f"people={vis_people}")

        page.goto(f"{BASE}/lien-he.html")
        check("nút Gửi disabled khi form trống",
              page.eval_on_selector(".js-send", "el => el.disabled") is True)
        page.select_option("#f-topic", index=1)
        page.fill("#f-name", "Nguyễn Văn A")
        page.fill("#f-email", "a@congty.vn")
        page.fill("#f-detail", "Chúng tôi muốn làm lại nhận diện.")
        page.check('input[name="agree"]')
        page.wait_for_timeout(200)
        check("nút Gửi bật khi form hợp lệ",
              page.eval_on_selector(".js-send", "el => el.disabled") is False)
        page.click(".js-send")
        page.wait_for_timeout(400)
        check("dialog cảm ơn mở sau khi gửi",
              page.evaluate("document.querySelector('.js-thanks').open") is True)
        page.click(".js-thanks-close")

        # Mobile: menu + screenshot
        mob = browser.new_page(viewport={"width": 375, "height": 812})
        mob.on("pageerror", lambda e: errors.append(str(e)))
        mob.goto(f"{BASE}/index.html")
        mob.wait_for_timeout(1600)
        mob.click(".js-mmenu-open")
        mob.wait_for_timeout(600)
        check("menu mobile mở",
              mob.eval_on_selector(".js-mmenu", "el => el.classList.contains('is-open')") is True)
        mob.click(".js-mmenu-close")
        mob.wait_for_timeout(600)
        mob.screenshot(path=str(ROOT / "preview-sp.png"))

        check("0 lỗi JS", len(errors) == 0, "; ".join(errors[:3]))
        browser.close()
finally:
    server.terminate()

failed = [r for r in results if not r[1]]
print(f"\n{len(results) - len(failed)}/{len(results)} PASS" + (" — ALL PASS" if not failed else " — CÓ FAIL"))
sys.exit(1 if failed else 0)
