"""Verify source labels, contextual prompts and safe print document generation."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as runtime:
    browser=runtime.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
    p=browser.new_page(viewport={'width':390,'height':844},reduced_motion='reduce',service_workers='block')
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.set_default_timeout(16000)
    url=os.getenv('EXPLORER_URL','http://127.0.0.1:8152/')
    p.goto(url+'?vehicle=rs')
    p.click('#diagnoseNav')
    p.click('#scanLaunch')
    p.select_option('#scanSymptom','misfire')
    assert 'under load' in p.inner_text('#storyFollow')
    p.fill('#storyAnswer','Cold idle')
    p.fill('#scanCodes','P0171 P0174 P0301')
    p.click('#scanExplain')
    assert 'kinds of evidence' in p.inner_text('#scanResult')
    p.get_by_text('Technician report',exact=True).click()
    assert 'Cold idle' in p.inner_text('#workshopPrint')
    assert 'No recording' in p.inner_text('#workshopPrint')
    p.fill('#workshopPrint textarea','<strong>Example note</strong>')
    p.evaluate("""()=>{const box=$('workshopPrint'),append=box.append.bind(box);
    box.append=f=>{append(f);f.contentWindow.print=()=>window.printed=f.contentDocument.body.innerText}}""")
    p.get_by_text('Print / save PDF',exact=True).click()
    assert '<strong>Example note</strong>' in p.evaluate('window.printed')
    p.get_by_text('Close preview',exact=True).click()
    p.click('#scanClear')
    assert not p.is_visible('#storyFollow')
    p.goto(url+'?vehicle=ariya')
    p.fill('#evNote','Station message')
    p.get_by_text('Technician report',exact=True).click()
    assert 'Station message' in p.inner_text('#workshopPrint')
    assert not errors,errors
    print('Adaptive questions, owner and EV handoffs and isolated print document passed')
    browser.close()
