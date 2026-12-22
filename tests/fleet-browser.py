import os
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
    p=b.new_page(viewport={'width':390,'height':844},service_workers='block',reduced_motion='reduce')
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.goto(os.getenv('EXPLORER_URL','http://127.0.0.1:8457/'))
    p.click('#garageLaunch')
    for name in ['2022 Nissan Rogue','2025 Tesla Model Y','2024 Mazda CX-5','2024 Toyota Camry']:
        p.fill('#carQuery',name)
        p.click('#carCustom')
        if 'Camry' in name:
            assert not p.locator('#fleetModel').count()
            break
        p.click('#fleetModel summary')
        panel=p.locator('#fleetModel')
        img=lambda:panel.locator('canvas:not(.refImage)').evaluate('c=>c.toDataURL()')
        before=img()
        panel.locator('select').select_option(index=1)
        assert before!=img()
        assert p.evaluate("$('garage').scrollWidth<=$('garage').clientWidth")
        if 'Rogue' in name:
            assert 'WAA0301X' in panel.inner_text()
            assert '#page=19' in panel.locator('a').get_attribute('href')
        elif 'Mazda' in name:
            assert 'SKYACTIV-G 2.5T' in panel.inner_text()
            assert '2024/cx-5' in panel.locator('a').get_attribute('href')
        else:
            before=img()
            panel.locator('input[type=checkbox]').uncheck()
            assert before!=img()
        before=img()
        panel.locator(':scope > input[type=range]').press('End')
        assert before!=img()
        p.click('#garageBack')
    assert not errors,errors
    print('Phone layout, engine selection, drive comparison, HV toggle, tilt and pending fallback passed')
    b.close()
