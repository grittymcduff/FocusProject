import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--enable-unsafe-swiftshader'])
    p=b.new_page(viewport={'width':390,'height':844},service_workers='block')
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.set_default_timeout(15000)
    p.goto(os.getenv('EXPLORER_URL','http://127.0.0.1:8497/')+'?vehicle=escape20-awd')
    p.click('#garageLaunch')
    p.click('#carMatches button')
    panel=p.locator('#serviceRecords')
    panel.locator('summary').first.click()
    search=panel.locator('input[type=search]')
    search.fill('SSM 49571')
    assert 'SSM 49571' in panel.inner_text()
    search.fill('customer satisfaction')
    panel.locator('select').last.select_option('Programs & warranty')
    assert panel.locator('details').count()>1
    search.fill('')
    panel.locator('select').last.select_option('Recalls')
    assert panel.locator('details').count()>1
    panel.get_by_text('Estimate labor · USD').click()
    panel.get_by_label('Labor hours').fill('1.5')
    panel.get_by_label('Shop rate ($/hour)').fill('120')
    assert '$180.00' in panel.inner_text()
    p.click('#garageClose')
    p.click('#allVehicles')
    p.fill('#libQuery','2024 Chevrolet Silverado')
    p.click('#libRows button')
    panel.locator('summary').first.click()
    listing=panel.get_by_label('NHTSA model family')
    listing.select_option('2024CHEVROLETSILVERADO1500')
    search.wait_for()
    assert 'SSM 49571' not in panel.inner_text()
    assert p.evaluate("$('garage').scrollWidth<=$('garage').clientWidth")
    assert not errors,errors
    print('SSM, program search, recalls, labor and Silverado listing passed')
    b.close()
