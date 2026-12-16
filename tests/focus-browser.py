"""Render the road RS, exercise movable panels and follow the battery guide."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

out = Path(os.getenv("SCREEN_DIR", "/tmp/focus-views"))
out.mkdir(parents=True, exist_ok=True)
with sync_playwright() as runtime:
    browser = runtime.chromium.launch(executable_path=os.getenv("CHROMIUM","/usr/bin/chromium"),
                                      args=["--enable-unsafe-swiftshader"])
    page = browser.new_page(viewport={"width":1360,"height":970})
    page.set_default_timeout(90000)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(os.getenv("EXPLORER_URL","http://127.0.0.1:8123/")+"?vehicle=rs&view=showroom")
    assert page.evaluate("presentation.mode === 'showroom'")
    stage = page.locator("#stage")
    frames = set()

    def capture(name):
        page.wait_for_function("!raf && !!gfxActive()")
        image = stage.screenshot(path=out/(name+".png"))
        assert image not in frames, name
        frames.add(image)
        assert not errors, errors

    page.click("#visualPanel > summary")
    for mode in ["Show","Bay","Cabin","Under","Tech","Xray"]:
        page.click("#vis"+mode)
        capture(mode)
    page.eval_on_selector('#visualPanel','el=>el.open=true')
    page.click("#visShow")
    page.evaluate("yaw=.67;pitch=.18;render()")
    capture("Rear")
    page.click("#visHatch")
    page.click("#visRight")
    assert page.evaluate("presentation.hatch && presentation.right")
    capture("Open")
    page.set_viewport_size({"width":390,"height":844})
    page.click('[data-mobile-tab="controls"]')
    page.click("#visBay")
    page.click('[data-mobile-tab="model"]')
    capture("BayMobile")
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    page.click('#diagnoseNav')
    page.click("#issueLaunch")
    page.fill("#issueSearch","12-V battery")
    page.locator("#issueRows summary").first.click()
    page.get_by_role("button",name="View Representative battery enclosure").click()
    assert page.evaluate("scope==='bay' && visible(parts[selected]) && parts[selected].name==='Representative battery enclosure'")
    assert not errors, errors
    print(len(frames),"distinct views, hatch, door, mobile framing and battery link passed")
    browser.close()
