import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv("CHROMIUM","/usr/bin/chromium"),args=['--enable-unsafe-swiftshader'])
    p=browser.new_page(service_workers='block')
    p.set_default_timeout(12000)
    errors=[]
    p.on('pageerror',lambda error:errors.append(str(error)))
    p.goto(os.getenv('EXPLORER_URL','http://localhost:8177/'))
    p.click('#liveLaunch')
    p.click('#openMonitor')
    assert p.inner_text('#monitorSource')=='DISCONNECTED'
    assert p.locator('#monitorGrid b').all_text_contents()==['—']*6
    p.click('#monitorBack')
    p.click('#liveDemo')
    p.click('#openMonitor')
    p.wait_for_function("document.querySelector('#monitorGrid b').textContent==='800'")
    assert p.inner_text('#monitorSource')=='SIMULATION'
    p.click('#monitorUnits')
    assert '196' in p.inner_text('#monitorGrid')
    for width,height in [(390,844),(844,390),(1280,720)]:
        p.set_viewport_size(dict(width=width,height=height))
        assert p.locator('#monitor').evaluate('e=>e.scrollWidth<=e.clientWidth && e.scrollHeight<=e.clientHeight')
    p.keyboard.press('Escape')
    p.click('#liveDemo')
    p.click('#openMonitor')
    assert p.locator('#monitorGrid b').all_text_contents()==['—']*6
    assert not errors,errors
    print('Gauges passed')
    browser.close()
