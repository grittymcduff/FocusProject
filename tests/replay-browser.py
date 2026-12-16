"""End-to-end reports using only synthetic readings and a simulated adapter."""
import os
from playwright.sync_api import sync_playwright
url=os.getenv('EXPLORER_URL','http://127.0.0.1:8123/')
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    page.set_default_timeout(45000)
    errors=[]
    page.on('pageerror',lambda e: (errors.append(str(e)),print(e,flush=True)))
    page.goto(url+'?vehicle=trax-lt-awd')
    import json
    page.click('#liveLaunch')
    def upload(n):
        data=dict(schema=1,source='demo',profileId='trax-lt-awd',sampleCount=n,samples=[dict(time=0,rpm=0),dict(time=3)])
        page.set_input_files('#liveReplayFile',dict(name='test.json',mimeType='application/json',buffer=json.dumps(data).encode()))
    upload(3)
    page.wait_for_function("document.querySelector('#liveReplayStatus').textContent.includes('mismatch')")
    upload(2)
    page.wait_for_selector('#liveReplayControls')
    assert '3.00 s' in page.text_content('#liveAudit')
    assert 'rpm · 1 / 2' in page.text_content('#liveSignals')
    assert page.is_disabled('#liveDemo')
    page.click('#liveReplayClose')
    assert page.is_enabled('#liveDemo') and not errors,errors
    print('Replay manifest, interval, missing signals and device isolation passed')
    browser.close()
