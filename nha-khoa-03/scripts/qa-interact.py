#!/usr/bin/env python3
"""Kiểm tra tương tác nha-khoa-03 bằng Playwright (server local cổng 8746)."""
import subprocess, sys, time, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PORT = 8746

server = subprocess.Popen(
    [sys.executable, "-m", "http.server", str(PORT), "--directory", str(ROOT / "dist")],
    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
)
time.sleep(1.2)

from playwright.sync_api import sync_playwright

results = []
def check(name, ok, detail=""):
    results.append((name, ok, detail))
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))

try:
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)

        page.goto(f"http://localhost:{PORT}/index.html")
        page.wait_for_timeout(700)
        page.screenshot(path=str(ROOT / "preview-pc.png"))

        # Thanh tiến trình menu dài ra khi cuộn
        w0 = page.eval_on_selector(".js-nav-progress i", "el => el.getBoundingClientRect().width")
        page.evaluate("scrollTo(0, document.body.scrollHeight * 0.55)")
        page.wait_for_timeout(500)
        w1 = page.eval_on_selector(".js-nav-progress i", "el => el.getBoundingClientRect().width")
        check("Thanh tiến trình menu dài ra khi cuộn", w1 > w0 + 40, f"{w0:.0f}px → {w1:.0f}px")

        # Scrollspy: mục đang xem được tô sáng
        active = page.eval_on_selector_all(".l-nav a.is-active", "els => els.map(e => e.textContent.trim())")
        check("Scrollspy tô sáng mục đang xem", len(active) == 1, str(active))

        # Tuyên ngôn sáng từng từ
        page.evaluate("document.querySelector('#ve-studio').scrollIntoView()")
        page.wait_for_timeout(600)
        page.evaluate("scrollBy(0, 500)")
        page.wait_for_timeout(600)
        lit = page.eval_on_selector_all(".js-manifesto .w.is-lit", "els => els.length")
        check("Tuyên ngôn sáng dần từng từ", lit >= 8, f"{lit} từ đã sáng")

        # Carousel tự chạy + pause
        page.evaluate("document.querySelector('.js-carousel').scrollIntoView()")
        page.wait_for_timeout(400)
        t0 = page.eval_on_selector(".p-carousel__track", "el => el.style.transform")
        page.wait_for_timeout(5600)
        t1 = page.eval_on_selector(".p-carousel__track", "el => el.style.transform")
        check("Carousel tự chuyển slide", t0 != t1, f"{t0} → {t1}")
        page.click(".js-carousel-toggle")
        page.wait_for_timeout(300)
        t2 = page.eval_on_selector(".p-carousel__track", "el => el.style.transform")
        page.wait_for_timeout(5600)
        t3 = page.eval_on_selector(".p-carousel__track", "el => el.style.transform")
        check("Nút pause dừng carousel", t2 == t3)

        # Vòng cung 6 lý do
        page.evaluate("document.querySelector('.js-reasons').scrollIntoView()")
        page.wait_for_timeout(400)
        page.click(".p-arc__btn--4")
        page.wait_for_timeout(300)
        visible = page.eval_on_selector_all(".p-reason:not([hidden]) h3", "els => els.map(e => e.textContent.trim())")
        check("Bấm số trên vòng cung chuyển lý do", visible == ["Trải nghiệm điện ảnh trên ghế nha"], str(visible))

        # Portfolio xem thêm
        page.evaluate("document.querySelector('#portfolio').scrollIntoView()")
        page.wait_for_timeout(400)
        page.click(".js-portfolio-more")
        page.wait_for_timeout(300)
        extra = page.eval_on_selector(".js-portfolio-grid", "el => el.classList.contains('is-open')")
        check("Portfolio Xem thêm hiện ca bổ sung", extra)

        # Tab bảng giá
        page.evaluate("document.querySelector('#bang-gia').scrollIntoView()")
        page.wait_for_timeout(400)
        page.click("[data-tab-btn='tham-my']")
        page.wait_for_timeout(300)
        price_visible = page.eval_on_selector("[data-tab-panel='tham-my']", "el => !el.hidden")
        check("Tab bảng giá chuyển nhóm", price_visible)

        # FAQ accordion
        page.evaluate("document.querySelector('#hoi-dap').scrollIntoView()")
        page.wait_for_timeout(400)
        page.click(".c-faq__group:nth-child(2) summary")
        page.wait_for_timeout(300)
        faq_open = page.eval_on_selector(".c-faq__group:nth-child(2) details", "el => el.open")
        check("FAQ accordion mở câu trả lời", faq_open)

        # Overlay hồ sơ bác sĩ
        page.evaluate("document.querySelector('#doi-ngu').scrollIntoView()")
        page.wait_for_timeout(500)
        page.click(".js-member-open")
        page.wait_for_timeout(400)
        prof_open = page.eval_on_selector(".js-profile", "el => el.open")
        prof_name = page.eval_on_selector(".js-profile-name", "el => el.textContent.trim()")
        check("Overlay hồ sơ mở đúng người", prof_open and "Thanh Hà" in prof_name, prof_name)
        page.click(".js-profile-close")
        page.wait_for_timeout(300)
        check("Overlay hồ sơ đóng", not page.eval_on_selector(".js-profile", "el => el.open"))

        # Tab đội ngũ hành chính
        page.click("[data-tab-btn='admin']")
        page.wait_for_timeout(300)
        admin_visible = page.eval_on_selector("[data-tab-panel='admin']", "el => !el.hidden")
        check("Tab đội ngũ hành chính", admin_visible)

        # Dialog demo video
        page.evaluate("scrollTo(0, 0)")
        page.wait_for_timeout(400)
        page.click(".p-hero .js-demo-open")
        page.wait_for_timeout(300)
        check("Dialog demo video mở", page.eval_on_selector(".js-demo", "el => el.open"))
        page.click(".js-demo .js-demo-close")
        page.wait_for_timeout(300)

        # Trang đặt lịch: chọn thẻ + gửi form
        page.goto(f"http://localhost:{PORT}/dat-lich.html")
        page.wait_for_timeout(600)
        page.click(".p-choice:nth-of-type(2)")
        page.wait_for_timeout(200)
        checked = page.eval_on_selector("input[name='service']:checked", "el => el.value")
        check("Chọn thẻ dịch vụ đặt lịch", "Vệ sinh" in checked, checked)
        page.fill("#bk-name", "Nguyễn Văn A")
        page.fill("#bk-phone", "0901234567")
        page.fill("#bk-date", "2026-12-20")
        page.click(".p-booking__submit button")
        page.wait_for_timeout(400)
        thanks_open = page.eval_on_selector(".js-thanks", "el => el.open")
        thanks_service = page.eval_on_selector(".js-thanks-service", "el => el.textContent.trim()")
        check("Form đặt lịch mở dialog cảm ơn đúng dịch vụ", thanks_open and "Vệ sinh" in thanks_service, thanks_service)

        # Trang chi tiết: thanh tiến trình dọc
        page.goto(f"http://localhost:{PORT}/dich-vu-chi-tiet.html")
        page.wait_for_timeout(600)
        page.evaluate("scrollTo(0, document.body.scrollHeight * 0.4)")
        page.wait_for_timeout(500)
        vh = page.eval_on_selector(".js-vprogress i", "el => el.getBoundingClientRect().height")
        check("Thanh tiến trình dọc trang chi tiết chạy", vh > 10, f"{vh:.0f}px")

        # Mobile: menu mở + screenshot
        mob = browser.new_page(viewport={"width": 375, "height": 812})
        mob.on("pageerror", lambda e: errors.append("mobile: " + str(e)))
        mob.goto(f"http://localhost:{PORT}/index.html")
        mob.wait_for_timeout(700)
        mob.screenshot(path=str(ROOT / "preview-sp.png"))
        mob.click(".js-mmenu-open")
        mob.wait_for_timeout(400)
        check("Menu mobile mở", mob.eval_on_selector(".js-mmenu", "el => el.open"))
        overflow = mob.evaluate("document.documentElement.scrollWidth - innerWidth")
        check("Không tràn ngang mobile", overflow <= 0, f"overflow {overflow}px")

        check("0 lỗi JS", not errors, "; ".join(errors[:3]))
        browser.close()
finally:
    server.terminate()

failed = [r for r in results if not r[1]]
print(f"\n{len(results) - len(failed)}/{len(results)} PASS")
sys.exit(1 if failed else 0)
