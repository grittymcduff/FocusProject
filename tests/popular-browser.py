"""Quick onboarding in an empty local phone browser."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
    p=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce',service_workers='block')
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(os.getenv('EXPLORER_URL','http://127.0.0.1:8152/'))
    p.click('#garageLaunch')
    assert p.locator('#popularModel option').count()==56
    p.select_option('#popularModel','Toyota Camry')
    p.get_by_role('button',name='2024 Toyota Camry').click()
    assert p.input_value('#carQuery')=='2024 Toyota Camry'
    p.click('#carCustom')
    assert 'Manufacturer data pending' in p.text_content('#garageAudit')
    assert '2024 Toyota Camry' in p.inner_text('#garageName')
    assert p.is_visible('#scanCodes') and not p.is_visible('#garageActions button')
    p.click('#garageBack')
    p.fill('#carQuery','2025 Tesla Model Y')
    p.click('#carCustom')
    assert not p.is_visible('#scanCodes') and p.is_visible('#garageNote')
    p.click('#garageClose')
    p.click('#globalFind')
    p.fill('#findText','2022 f150')
    p.get_by_text('Quick add · Ford F-150',exact=True).click()
    assert p.input_value('#carQuery')=='2022 Ford F-150'
    assert p.locator('#savedCars .garageRow').count()==2
    assert p.evaluate("$('garage').scrollWidth<=$('garage').clientWidth")
    assert not errors,errors
    print('Phone quick add, search, journal, coverage and EV checks passed')
    b.close()
