"""Run against repository root via HTTP: python docs/smoke.py http://localhost:8312."""
from io import BytesIO
from pathlib import Path
import os
import sys
from PIL import Image
from playwright.sync_api import sync_playwright, expect

root = sys.argv[1].rstrip('/')
dest = Path(__file__).resolve().parents[1]
base = root + '/dau-nhot-02/dist/'
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_BIN'), args=['--no-sandbox'])
    for width, height, suffix in [(1440,900,'pc'),(375,812,'sp')]:
        context = browser.new_context(viewport={'width':width,'height':height})
        page = context.new_page()
        errors, failed = [], []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.on('response', lambda r: failed.append(r.url) if r.status >= 400 else None)
        page.goto(root + '/index.html')
        card = page.locator('.c-card').filter(has_text='Garage 26')
        expect(card).to_have_count(1)
        card.get_by_role('link',name='Xem preview',exact=True).click()
        expect(page.get_by_role('heading',level=1)).to_have_text('Đúng nhớt.Đúng xe.')
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        pic = Image.open(BytesIO(page.screenshot(animations='disabled'))).convert('RGB')
        pic.save(dest / f'preview-{suffix}.webp', quality=82)
        if suffix == 'pc':
            for w in (384,768):
                pic.resize((w,w*5//8), Image.Resampling.LANCZOS).save(dest / f'card-{w}.webp',quality=81)
        page.get_by_role('link',name='Xe tay ga').click()
        expect(page.locator('#results')).to_have_text('1 sản phẩm')
        page.locator('#grade').select_option('10W-40')
        expect(page.locator('#empty')).to_be_visible()
        page.locator('#reset').click()
        page.locator('#query').fill('touring')
        expect(page.locator('#results')).to_have_text('1 sản phẩm')
        page.get_by_role('link',name='Touring 5W').click()
        page.locator('#size').select_option('40')
        expect(page.locator('#variant-price')).to_have_text('850.000 ₫')
        page.locator('#add').click()
        expect(page.locator('[data-count]')).to_have_text('1')
        page.locator('#size').select_option('10')
        page.locator('#add').click()
        page.get_by_role('link',name='Giỏ hàng').click()
        expect(page.locator('#lines .line')).to_have_count(2)
        expect(page.locator('#total')).to_have_text('1.085.000 ₫')
        page.get_by_role('spinbutton',name='Số lượng Touring 5W 4 lít').fill('2')
        page.get_by_role('spinbutton',name='Số lượng Touring 5W 4 lít').press('Tab')
        expect(page.locator('#total')).to_have_text('1.935.000 ₫')
        page.reload()
        expect(page.locator('#total')).to_have_text('1.935.000 ₫')
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        sent = []
        page.on('request', lambda request: sent.append(request.url))
        page.locator('#demo-checkout').click()
        expect(page.locator('#confirmation')).to_contain_text('không có đơn nào được gửi')
        assert not sent, sent
        page.get_by_role('button',name='Xóa Touring 5W 1 lít').click()
        expect(page.locator('#total')).to_have_text('1.700.000 ₫')
        page.get_by_role('button',name='Xóa Touring 5W 4 lít').click()
        expect(page.locator('#cart-empty')).to_be_visible()
        expect(page.locator('[data-count]')).to_have_text('0')
        assert not errors and not failed, (errors, failed)
        print(f'{width}px: gallery, filtering, variants, cart, persistence, no-network checkout passed')
        context.close()
    context = browser.new_context(java_script_enabled=False)
    page = context.new_page()
    page.goto(base + 'san-pham.html')
    expect(page.locator('article.card')).to_have_count(4)
