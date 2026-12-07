from playwright.sync_api import sync_playwright
import os

out = r"D:\Downloads\missmrHr\shots"
os.makedirs(out, exist_ok=True)
url = "http://127.0.0.1:8123/"
sizes = [(1440, 1000), (1280, 800), (1366, 768), (1024, 768), (390, 844), (360, 780), (320, 780)]

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True, args=["--hide-scrollbars"])
    pg = b.new_page(viewport={"width": 1440, "height": 1000})
    for w, h in sizes:
        pg.set_viewport_size({"width": w, "height": h})
        pg.goto(url, wait_until="networkidle")
        pg.wait_for_timeout(700)
        pg.screenshot(path=os.path.join(out, f"hero-{w}x{h}.png"))
        info = pg.evaluate("""() => {
          const q = s => { const el=document.querySelector(s); if(!el) return null; const r=el.getBoundingClientRect(); return [Math.round(r.top),Math.round(r.bottom),Math.round(r.width)]; };
          return {hero:q('.hero'), plaque:q('.hero-plaque'), l1:q('.hero-plaque__line1'), l2:q('.hero-plaque__line2'), cd:q('.countdown')};
        }""")
        print(w, h, info)
    b.close()
