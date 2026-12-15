"""Check demo-to-model navigation without an adapter or real user data."""
import os
from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(
        executable_path=os.getenv("CHROMIUM", "/usr/bin/chromium"),
        args=["--enable-unsafe-swiftshader"])
    page = browser.new_page(viewport={"width": 390, "height": 844})
    page.set_default_timeout(90000)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(os.getenv("EXPLORER_URL", "http://127.0.0.1:8123/"))
    page.click("#liveLaunch")
    page.click("#liveDemo")
    page.click("#liveModelSample")
    page.select_option("#sensorLocate", "rpm")
    assert page.evaluate("parts[selected].name.includes('Crankshaft') && visible(parts[selected])")
    assert "SYNTHETIC" in page.inner_text("#sensorOverlayStatus")
    page.click("#liveLaunch")
    page.click("#liveDemo")
    page.click("#liveBack")
    page.evaluate("setModelTelemetry('test', {rpm:800}, true); modelTelemetry.at-=13000")
    page.wait_for_selector("#sensorLocate", state="hidden")
    assert "stale" in page.inner_text("#sensorOverlayStatus")
    assert not errors, errors
    print("Mobile synthetic demo, component selection and staleness passed")
    browser.close()
