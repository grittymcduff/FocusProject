"""Exercise custom vehicle diagnostic gates with synthetic observations."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
    p=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce',service_workers='block')
    p.set_default_timeout(45000)
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(os.getenv('EXPLORER_URL','http://127.0.0.1:8152/'))
    p.click('#garageLaunch')
    p.fill('#carQuery','2016 Ford Focus')
    p.click('#carCustom')
    assert p.input_value('#ownerPower')=='unknown' and not p.is_visible('#scanDemo')
    p.fill('#scanCodes','p0171')
    p.click('#scanExplain')
    assert 'lean' in p.inner_text('#scanResult') and 'intake sealing' not in p.inner_text('#scanResult')
    p.get_by_text('Save reference to journal',exact=True).click()
    p.fill('#garageNote','Keep draft')
    p.once('dialog',lambda d:d.dismiss())
    p.select_option('#ownerPower','diesel')
    assert p.input_value('#ownerPower')=='unknown'
    p.once('dialog',lambda d:d.accept())
    p.select_option('#ownerPower','diesel')
    for choice in ['hybrid','other','electric']:
        p.select_option('#ownerPower',choice)
        assert not p.is_visible('#scanFile') and not p.is_visible('#garageActions summary')
        assert p.input_value('#garageNote')=='Keep draft'
    assert not p.is_visible('#scanCodes')
    p.select_option('#ownerPower','gas')
    assert p.is_visible('#scanDemo') and p.is_visible('#garageActions summary')
    p.click('#garageSave')
    p.reload()
    p.click('#garageLaunch')
    p.locator('#savedCars button').first.click()
    assert p.input_value('#ownerPower')=='gas'
    assert 'Keep draft' in p.text_content('#garageRecords') and 'P0171' in p.text_content('#garageRecords')
    assert p.evaluate("garagePackage(JSON.parse(exportGarage()).entries).length===3")
    assert not errors, errors
    print('Powertrain gates, draft, confirmation, journal, reload and backup passed')
    b.close()
