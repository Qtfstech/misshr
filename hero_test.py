from playwright.sync_api import sync_playwright

url = "http://127.0.0.1:8123/"
sizes = [(1440, 1000), (1280, 800), (1366, 768), (1024, 768), (390, 844), (360, 780), (320, 780)]

css = """
@media (min-width:761px){
  .hero{padding-top:clamp(100px,13vh,140px);padding-bottom:clamp(64px,9vh,120px)}
  .hero__title{font-size:clamp(1.95rem,min(4.45vw,7vh),3.85rem)}
  .hero-plaque{width:min(590px,86%,56vh);margin-top:clamp(4px,1.2vh,12px)}
  .hero__tagline{margin-top:clamp(8px,1.5vh,16px)}
  .hero__actions{margin-top:clamp(12px,2vh,22px)}
  .countdown{margin-top:clamp(10px,1.8vh,20px)}
}
"""

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width": 1440, "height": 1000})
    pg.goto(url, wait_until="networkidle")
    pg.add_style_tag(content=css)
    for w, h in sizes:
        pg.set_viewport_size({"width": w, "height": h})
        pg.wait_for_timeout(200)
        data = pg.evaluate("""() => {
          const q = s => { const el=document.querySelector(s); if(!el) return null; const r=el.getBoundingClientRect(); return {top:Math.round(r.top), bottom:Math.round(r.bottom), h:Math.round(r.height), w:Math.round(r.width)}; };
          return {vh: innerHeight, hero:q('.hero'), title:q('.hero__title'), plaque:q('.hero-plaque'), tagline:q('.hero__tagline'), actions:q('.hero__actions'), countdown:q('.countdown'), scroll:q('.hero__scroll')};
        }""")
        print(w, h, data)
    b.close()
