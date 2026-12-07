from playwright.sync_api import sync_playwright

url = "http://127.0.0.1:8123/"
sizes = [(1440, 1000), (1280, 800), (1366, 768), (1024, 768), (390, 844), (360, 780), (320, 780)]

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width": 1440, "height": 1000})
    pg.goto(url, wait_until="networkidle")
    for w, h in sizes:
        pg.set_viewport_size({"width": w, "height": h})
        pg.wait_for_timeout(300)
        data = pg.evaluate("""() => {
          const q = s => { const el=document.querySelector(s); if(!el) return null; const r=el.getBoundingClientRect(); return {top:Math.round(r.top), bottom:Math.round(r.bottom), h:Math.round(r.height), w:Math.round(r.width)}; };
          return {
            vh: window.innerHeight,
            hero: q('.hero'),
            inner: q('.hero__inner'),
            title: q('.hero__title'),
            plaque: q('.hero-plaque'),
            tagline: q('.hero__tagline'),
            actions: q('.hero__actions'),
            countdown: q('.countdown'),
            scroll: q('.hero__scroll'),
            facts: q('.facts')
          };
        }""")
        print(w, h, data)
    b.close()
