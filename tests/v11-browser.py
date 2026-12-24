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
        ('rogue-sl-awd','blinking engine light','rogueMIL','2015 Nissan Rogue'),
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
        p.locator('#modelPaths .placementReview summary').first.click()
        p.locator('#modelPaths .placementCard').first.wait_for()
        assert 'Verify location' in p.locator('#modelPaths .placementReview').first.inner_text()
        p.locator('#modelPaths button').first.click()
        assert p.evaluate('diagnosticParts.size>0 && diagnosticParts.has(selected)')
    p.set_viewport_size({'width':1350,'height':940})
    for vehicle in ['rogue-sl-fwd','rogue-sl-awd']:
        p.goto(url+'?vehicle='+vehicle+'&view=bay')
        p.click('#visualPanel > summary')
        assert p.locator('#rogueLocations option').count()==11
        for index in range(1,11):
            p.select_option('#rogueLocations',index=index)
            assert p.evaluate("presentation.mode==='bay' && selected===Number($('rogueLocations').value) && visible(parts[selected])")
        assert p.evaluate("parts.filter(x=>x.name.startsWith('QR25DE ')&&x.name.endsWith(' pulley')).length===5")
    assert not errors,errors
    print('RS and F-150 coverage, source links and focused component navigation passed')
    browser.close()
