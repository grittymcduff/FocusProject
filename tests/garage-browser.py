"""Garage isolation and mocked VIN response. Never transmit a real VIN in tests."""
import os
from playwright.sync_api import sync_playwright
url = os.getenv('EXPLORER_URL','http://127.0.0.1:8123/')
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
    page = browser.new_page(viewport={'width':390,'height':844},service_workers='block')
    page.set_default_timeout(35000)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(url+'?vehicle=trax-lt-awd')
    page.click('#garageLaunch')
    page.fill('#carQuery','2018 Honda Civic EX')
    page.click('#carCustom')
    assert 'Manufacturer data pending' in page.text_content('#garageAudit')
    page.fill('#garageNote','Cold start check')
    page.click('#garageSave')
    page.reload()
    page.click('#garageLaunch')
    page.locator('#savedCars button').first.click()
    assert 'Cold start check' in page.inner_text('#garageRecords')
    page.click('#garageBack')
    page.route('https://vpic.nhtsa.dot.gov/**',lambda route:route.fulfill(json={'Results':[{'ErrorCode':'0','ModelYear':'2017','Make':'CHEVROLET','Model':'Trax','DriveType':'AWD'}]}))
    page.click('#garageList details:has(#carVIN) summary')
    page.fill('#carVIN','1'*17)
    page.click('#carDecode')
    page.wait_for_function("document.getElementById('carQuery').value==='2017 CHEVROLET Trax'")
    assert '11111111111111111' not in page.evaluate("JSON.stringify(localStorage)")
    for alias in ['First','Second']:
        page.fill('#carQuery','2017 Chevy Trax')
        page.fill('#carAlias',alias)
        page.locator('#carMatches button').click()
        assert 'Partial coverage' in page.text_content('#garageAudit')
        assert page.locator('#garageAudit a').count()>0
        assert 'Cold start check' not in page.inner_text('#garageRecords')
        if alias=='First':
            page.click('#garageBack')
    page.locator('#garageActions button').click()
    page.wait_for_url('**/*garage=*')
    assert 'Second' in page.inner_text('#activeVehicle')
    assert page.evaluate("recordSuffix.endsWith(activeCar.id)")
    page.click('#garageLaunch')
    first = page.locator('#savedCars .garageRow').filter(has_text='First')
    page.once('dialog',lambda d:d.dismiss())
    first.get_by_text('Remove',exact=True).click()
    assert first.count()==1
    page.once('dialog',lambda d:d.accept())
    first.get_by_text('Remove',exact=True).click()
    assert first.count()==0
    page.get_by_text('Current vehicle journal',exact=True).click()
    page.once('dialog',lambda d:d.accept())
    page.click('#garageRemove')
    page.wait_for_url(lambda u:'garage=' not in u)
    page.click('#garageLaunch')
    assert page.locator('#savedCars .garageRow').count()==1
    page.click('#removedGroup summary')
    assert page.locator('#removedCars .garageRow').count()==2
    page.locator('#removedCars .garageRow').filter(has_text='First').get_by_text('Restore').click()
    assert first.count()==1
    page.locator('#savedCars button').filter(has_text='Honda').click()
    assert 'Cold start check' in page.inner_text('#garageRecords')
    page.once('dialog',lambda d:d.accept())
    page.click('#garageRemove')
    page.locator('#removedCars .garageRow').filter(has_text='Honda').get_by_text('Restore').click()
    page.locator('#savedCars button').filter(has_text='Honda').click()
    assert 'Cold start check' in page.inner_text('#garageRecords')
    assert not errors,errors
    print('Custom record, reload, VIN fixture separate catalog entries, removal and restore passed',flush=True)
    browser.close()
