from playwright.sync_api import sync_playwright
import json, os
from PIL import Image

out = r"D:\Downloads\missmrHr\shots"
os.makedirs(out, exist_ok=True)
url = "http://127.0.0.1:8123/"

def run(page, name, width, height):
    page.set_viewport_size({"width": width, "height": height})
    page.goto(url, wait_until="networkidle")
    page.wait_for_timeout(1200)
    page.add_style_tag(content=".reveal{opacity:1!important;transform:none!important;transition:none!important}")
    page.wait_for_timeout(300)
    page.screenshot(path=os.path.join(out, f"{name}-hero.png"))
    page.screenshot(path=os.path.join(out, f"{name}-full.png"), full_page=True)
    dims = page.evaluate("() => ({sw:document.documentElement.scrollWidth, cw:document.documentElement.clientWidth, sh:document.documentElement.scrollHeight, hero:document.querySelector('.hero').getBoundingClientRect().height})")
    print(name, dims)
    return dims

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True, args=["--hide-scrollbars"])
    errors = []
    page = browser.new_page(viewport={"width":1440,"height":1000}, device_scale_factor=1)
    page.on("console", lambda m: errors.append(("console:"+m.type, m.text)) if m.type in ("error","warning") else None)
    page.on("pageerror", lambda e: errors.append(("pageerror", str(e))))

    run(page, "d1440", 1440, 1000)
    run(page, "d1280", 1280, 800)
    run(page, "m390", 390, 844)

    print("ERRORS:", errors)
    browser.close()

# crop desktop full page into 1500px slices at full width
im = Image.open(os.path.join(out, "d1440-full.png"))
print("full", im.size)
h = 1500
for i in range(0, im.height, h):
    im.crop((0, i, im.width, min(i+h, im.height))).save(os.path.join(out, f"slice{i//h+1}.png"))
print("slices", (im.height + h - 1)//h)

# mobile slices
im = Image.open(os.path.join(out, "m390-full.png"))
print("mobile full", im.size)
h = 1400
for i in range(0, im.height, h):
    im.crop((0, i, im.width, min(i+h, im.height))).save(os.path.join(out, f"mslice{i//h+1}.png"))
print("mobile slices", (im.height + h - 1)//h)
