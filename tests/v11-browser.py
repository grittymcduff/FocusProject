"""Check coverage, OEM guidance and per-finding model focus without hardware."""
import os
from playwright.sync_api import sync_playwright
url=os.getenv('EXPLORER_URL','http://127.0.0.1:8152/')
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
    p=browser.new_page(viewport={'width':390,'height':844},reduced_motion='reduce',service_workers='block')
    p.set_default_timeout(16000)
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    for vehicle,observation,choice,phrase in [
        ('rs','white smoke','head','17B32'),
        ('f150','flashing check engine light','flashing','one-second intervals')]:
        p.goto(url+'?vehicle='+vehicle)
        p.click('#diagnoseNav')
        p.click('#scanLaunch')
        p.click('#vehicleCoverage summary')
        assert 'Manufacturer information' in p.inner_text('#vehicleCoverage')
        p.fill('#story',observation)
        p.click('#storyHints button')
        assert p.input_value('#scanSymptom')==choice
        p.click('#scanExplain')
        assert phrase in p.inner_text('#scanResult')
        assert p.locator('#scanResult a').first.get_attribute('href').startswith('https://')
        p.click('#modelPaths summary')
        p.locator('#modelPaths button').first.click()
        assert p.evaluate('diagnosticParts.size>0 && diagnosticParts.has(selected)')
    assert not errors,errors
    print('RS and F-150 coverage, source links and focused component navigation passed')
    browser.close()
