"""Synthetic observations in an isolated garage."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
    p=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce',service_workers='block')
    p.set_default_timeout(60000)
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(os.getenv('EXPLORER_URL','http://127.0.0.1:8152/')+'?vehicle=rogue-sl-awd')
    p.click('#garageLaunch')
    p.locator('#carMatches button').first.click()
    assert 'health is unknown' in p.inner_text('#ownerSummary')
    p.fill('#story','My car shakes at idle P0301')
    assert p.input_value('#scanSymptom')==''
    p.get_by_text('Use Shaking or uneven firing',exact=True).click()
    p.get_by_text('Add P0301',exact=True).click()
    p.fill('#storyAnswer','Only at idle')
    p.click('#scanExplain')
    assert 'Only at idle' in p.inner_text('#scanResult')
    p.get_by_text('Save report to journal',exact=True).click()
    p.click('#garageBack')
    p.locator('#savedCars button').first.click()
    assert '1 journal' in p.inner_text('#ownerSummary')
    p.click('#garageClose')
    p.click('#diagnoseNav')
    p.click('#scanLaunch')
    p.fill('#scanCodes','P0335 P0116')
    p.click('#scanExplain')
    p.get_by_text('Highlight related parts in 3D',exact=True).click()
    assert p.evaluate('diagnosticParts.size>=2 && diagnosticParts.has(selected)')
    assert not errors,errors
    print('Confirmed symptom, owner notes, garage dashboard and direct 3D passed')
    b.close()
