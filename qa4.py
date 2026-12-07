from playwright.sync_api import sync_playwright
import os

out = r"D:\Downloads\missmrHr\shots"
url = "http://127.0.0.1:8123/"
widths = [320, 360, 414, 768, 1024, 1440]

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True, args=["--hide-scrollbars"])
    page = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=1)
    page.goto(url, wait_until="networkidle")
    for w in widths:
        page.set_viewport_size({"width": w, "height": 900})
        page.wait_for_timeout(250)
        sw = page.evaluate("document.documentElement.scrollWidth")
        cw = page.evaluate("document.documentElement.clientWidth")
        note = page.locator(".topbar__note").bounding_box()
        hero_btn = page.locator(".hero__actions .btn").first.bounding_box()
        print(w, "scroll", sw, "client", cw, "topbarH", round(note["height"],1), "btnH", round(hero_btn["height"],1))

    page.set_viewport_size({"width": 320, "height": 780})
    page.add_style_tag(content=".reveal{opacity:1!important;transform:none!important;transition:none!important}")
    page.screenshot(path=os.path.join(out, "m320-hero.png"))
    page.screenshot(path=os.path.join(out, "m320-full.png"), full_page=True)
    browser.close()
