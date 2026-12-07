from playwright.sync_api import sync_playwright
import json, os

out = r"D:\Downloads\missmrHr\shots"
os.makedirs(out, exist_ok=True)
url = "http://127.0.0.1:8123/"

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True, args=["--hide-scrollbars"])
    page = browser.new_page(viewport={"width":1440,"height":1000}, device_scale_factor=1)
    errors = []
    page.on("console", lambda m: errors.append(("console:"+m.type, m.text)) if m.type in ("error","warning") else None)
    page.on("pageerror", lambda e: errors.append(("pageerror", str(e))))
    page.goto(url, wait_until="networkidle")
    page.wait_for_timeout(1500)
    page.screenshot(path=os.path.join(out,"qa-hero.png"))
    info = page.evaluate("""() => {
      const t = document.querySelector('.hero__title');
      const cs = getComputedStyle(t);
      const r = t.getBoundingClientRect();
      const hero = document.querySelector('.hero').getBoundingClientRect();
      const count = document.querySelectorAll('.reveal.is-in').length;
      const total = document.querySelectorAll('.reveal').length;
      return {titleFont:cs.fontSize, titleWidth:r.width, titleHeight:r.height, titleText:t.textContent.trim(),
              heroHeight:hero.height, revealed:count, revealTotal:total,
              fonts:[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family+':'+f.weight+':'+f.style)};
    }""")
    print(json.dumps(info, indent=2))
    print("ERRORS:", errors)
    page.screenshot(path=os.path.join(out,"qa-full.png"), full_page=True)
    print("full page size:", page.evaluate("[document.documentElement.scrollWidth, document.documentElement.scrollHeight]"))
    browser.close()
