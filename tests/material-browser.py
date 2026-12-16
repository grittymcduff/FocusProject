"""Check cached WebGL material and part visibility changes."""
import os
from io import BytesIO
from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(
        executable_path=os.getenv("CHROMIUM", "/usr/bin/chromium"),
        args=["--enable-unsafe-swiftshader"])
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.set_default_timeout(90000)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(os.getenv("EXPLORER_URL", "http://127.0.0.1:8123/"))
    assert "Ford manual confirms" in page.inner_text("#visualPanel")
    page.eval_on_selector('#visualPanel','el=>el.open=true')
    page.click("#visShow")

    def frame():
        page.evaluate("() => new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(()=>done(true))))")
        assert page.evaluate("!!gfxActive()")
        return Image.open(BytesIO(page.locator("#stage").screenshot())).convert("RGB")

    blue = frame()
    page.select_option("#visPaint", "#a83a37")
    red = frame()
    diff = ImageChops.difference(red, blue)
    pixels = diff.get_flattened_data() if hasattr(diff, "get_flattened_data") else diff.getdata()
    assert sum(1 for r,g,b in pixels if r>30 and b>30)>1000
    page.click("#visCabin")
    assert ImageChops.difference(red, frame()).getbbox()
    page.eval_on_selector('#visualPanel','el=>el.open=true')
    page.click("#visShow")
    restored = frame()
    assert ImageChops.difference(red, restored).getbbox() is None
    assert not errors, errors
    print("Paint change and showroom restoration passed")
    browser.close()
