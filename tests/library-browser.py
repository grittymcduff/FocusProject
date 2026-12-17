import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--enable-unsafe-swiftshader'])
    p=b.new_page(viewport={'width':390,'height':844},service_workers='block')
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.set_default_timeout(10000)
    p.goto(os.getenv('EXPLORER_URL','http://127.0.0.1:8461/'))
    def search(q):
        p.click('#allVehicles')
        p.fill('#libQuery',q)
    search('2022 Nissan Rogue')
    assert p.locator('#libRows section').count()==1
    p.click('#libRows button')
    p.wait_for_selector('#fleetModel canvas')
    assert p.locator('#garageJournal').is_hidden()
    p.click('#garageActions button')
    p.wait_for_selector('#garageNote')
    p.click('#garageClose')
    p.reload()
    search('2022 rogue')
    assert p.locator('#libRows section').count()==1 and 'My garage' in p.inner_text('#libRows')
    p.click('#libRows button')
    assert p.locator('#garageJournal').is_visible()
    p.click('#garageClose')
    seen=[]
    def decode(route):
        seen.append(True)
        route.fulfill(json={'Results':[{'ErrorCode':'0','ModelYear':'2022','Make':'NISSAN','Model':'Rogue'}]})
    p.route('https://vpic.nhtsa.dot.gov/**',decode)
    search('1'*17)
    p.click('#libAdd')
    assert not seen and p.input_value('#carVIN')=='1'*17
    p.click('#carDecode')
    p.click('#existingCars button')
    assert seen and p.locator('#garageJournal').is_visible()
    assert '1'*17 not in p.evaluate('JSON.stringify(localStorage)')
    p.click('#garageClose')
    search('2018 Honda Civic EX')
    p.click('#libAdd')
    assert p.input_value('#carQuery')=='2018 Honda Civic EX'
    p.click('#carCustom')
    p.click('#garageClose')
    search('2018 civic')
    assert 'This browser only' in p.inner_text('#libRows')
    p.fill('#libQuery','')
    assert p.locator('#libRows section').count()>=364
    assert p.evaluate("document.querySelector('#vehicleLibrary').scrollWidth<=document.querySelector('#vehicleLibrary').clientWidth")
    p.click('#libClose')
    for width in [390,768,1024,1440]:
        p.set_viewport_size({'width':width,'height':844})
        assert p.evaluate("document.querySelector('#allVehicles').getBoundingClientRect().right<=innerWidth")
    assert not errors,errors
    print('Library search, preview, save, reload, reuse, custom entry and responsive selector passed')
    b.close()
