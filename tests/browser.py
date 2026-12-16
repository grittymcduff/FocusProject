"""Run against a local static server. Screenshots go outside the checkout."""
import os
from io import BytesIO
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

url = os.getenv("EXPLORER_URL", "http://127.0.0.1:8123/")
out = Path(os.getenv("SCREEN_DIR", "/tmp/explorer-views"))
out.mkdir(exist_ok=True, parents=True)
with sync_playwright() as playwright:
    browser = playwright.chromium.launch(
        executable_path=os.getenv("CHROMIUM", "/usr/bin/chromium"),
        args=["--enable-unsafe-swiftshader"])
    page = browser.new_page(viewport={"width": 1280, "height": 850})
    page.set_default_timeout(90000)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(url)
    profiles = page.locator("#variant option").evaluate_all("opts=>opts.map(o=>o.value)")
    assert len(set(profiles)) == 17
    profiles.remove('ariya')  # Dedicated EV workshop exercised by ariya-browser.py
    for i, profile in enumerate(profiles):
        mobile = i % 2
        if mobile:
            page.set_viewport_size({"width": 390, "height": 844})
        else:
            page.set_viewport_size({"width": 1280, "height": 850})
        page.goto(url+"?vehicle="+profile)
        assert page.input_value("#variant") == profile
        if mobile:
            page.click('[data-mobile-tab="controls"]')
        if not page.eval_on_selector("#visualPanel","panel=>panel.open"):
            page.click("#visualPanel > summary")
        mode = ["Show", "Bay", "Cabin"][i % 3]
        page.click("#vis"+mode)
        if mobile:
            page.click('[data-mobile-tab="model"]')
        assert page.evaluate("!!gfxActive()")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        if mode == "Cabin":
            assert page.evaluate("scope === 'cabin' && Math.cos(yaw)>0 && pitch>.6")
        elif mode == "Bay":
            assert page.evaluate("presentation.mode === 'bay' && presentation.hood")
        else:
            assert page.evaluate("presentation.mode === 'showroom'")
        shot = page.locator("#stage").screenshot()
        im = Image.open(BytesIO(shot)).convert("RGB")
        w, h = im.size
        center = im.crop((w//4,h//4,3*w//4,3*h//4))
        assert max(b-a for a,b in center.getextrema()) > 50, profile
        im.save(out/f"{profile}-{mode}.png")
        assert not errors, errors
        print(profile, mode, im.size, flush=True)
    browser.close()
