from playwright.sync_api import sync_playwright
import re

url = "http://127.0.0.1:8123/"
results = []

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    page = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=1)
    errors = []
    page.on("console", lambda m: errors.append((m.type, m.text)) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(("pageerror", str(e))))
    page.goto(url, wait_until="networkidle")

    # topbar single line
    note = page.locator(".topbar__note")
    box = note.bounding_box()
    results.append(("topbar height", round(box["height"], 1)))

    # mobile nav
    page.click("#navToggle")
    page.wait_for_timeout(600)
    expanded = page.get_attribute("#navToggle", "aria-expanded")
    menu_visible = page.locator("#mobileMenu").is_visible()
    results.append(("menu open", expanded, menu_visible))
    page.click("#mobileMenu a[href='#levels']")
    page.wait_for_timeout(800)
    results.append(("menu closed", page.get_attribute("#navToggle", "aria-expanded")))

    # reveal sections
    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    page.wait_for_timeout(1500)
    total = page.locator(".reveal").count()
    shown = page.locator(".reveal.is-in").count()
    results.append(("reveal", shown, "/", total))

    # form: submit empty
    page.locator("#register").scroll_into_view_if_needed()
    page.wait_for_timeout(400)
    page.click("#regForm button[type='submit']")
    page.wait_for_timeout(500)
    errs = page.locator(".field.has-error, .field__error.is-shown").count()
    results.append(("empty submit errors", errs))

    # fill
    page.fill("#fullName", "Ananya Rao")
    page.fill("#email", "ananya@example.com")
    page.fill("#phone", "9876543210")
    page.fill("#city", "Hyderabad")
    page.select_option("#category", "under-30")
    page.fill("#organisation", "Acme People Co")
    page.fill("#designation", "HR Business Partner")
    page.check("#consent")
    page.click("#regForm button[type='submit']")
    page.wait_for_timeout(700)
    success_visible = page.locator("#formSuccess").is_visible()
    ref = page.locator("#successRef").inner_text()
    success_name = page.locator("#successName").inner_text()
    results.append(("success", success_visible, ref, success_name, bool(re.match(r"ILH-2027-\d{4}$", ref))))

    # reset
    page.click("#resetForm")
    page.wait_for_timeout(300)
    results.append(("reset", page.locator("#regForm").is_visible(), page.input_value("#fullName")))

    # desktop topbar / nav check
    page.set_viewport_size({"width": 1280, "height": 800})
    page.goto(url, wait_until="networkidle")
    results.append(("desktop nav visible", page.locator(".nav").is_visible()))
    results.append(("scrollwidth", page.evaluate("document.documentElement.scrollWidth"), page.evaluate("document.documentElement.clientWidth")))

    results.append(("console errors", errors))
    browser.close()

for r in results:
    print(r)
