"""Verify the app shell and a saved case key survive an offline reload."""
import os
from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(
        executable_path=os.getenv("CHROMIUM", "/usr/bin/chromium"),
        args=["--disable-webgl"])
    context = browser.new_context()
    page = context.new_page()
    page.set_default_timeout(90000)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    url = os.getenv("EXPLORER_URL", "http://127.0.0.1:8123/")
    # Avoid the expensive full-scene software draw while the cache installs.
    page.goto(url+"?vehicle=rogue-sl-fwd", wait_until="domcontentloaded")
    page.evaluate("navigator.serviceWorker.ready.then(()=>true)")
    page.wait_for_function("!!navigator.serviceWorker.controller")
    page.evaluate("localStorage.setItem(caseStorageKey('rs'), '[]')")
    context.set_offline(True)
    response = page.reload(wait_until="domcontentloaded")
    assert response.from_service_worker
    assert page.input_value("#variant") == "rogue-sl-fwd"
    assert page.evaluate("localStorage.getItem(caseStorageKey('rs')) === '[]'")
    assert page.evaluate("!gfxActive()")
    assert page.is_disabled("#quickMotion")
    page.click("#whatsNew")
    page.click("#releaseIndex")
    assert page.is_visible("#releaseList")
    page.keyboard.press("Escape")
    page.eval_on_selector('#visualPanel','el=>el.open=true')
    page.click("#visShow")
    page.wait_for_function("document.getElementById('c').width > 0 && !raf")
    assert page.evaluate("presentation.mode === 'showroom'")
    assert not errors, errors
    print("Offline profile reload, storage sentinel and Canvas fallback passed")
    browser.close()
