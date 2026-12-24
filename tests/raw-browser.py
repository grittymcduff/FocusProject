"""Synthetic electric readings, chart gaps and provenance checks."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
    p=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce',service_workers='block')
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(os.getenv('EXPLORER_URL','http://127.0.0.1:8152/'))
    p.click('#garageLaunch')
    p.fill('#carQuery','2025 Tesla Model Y')
    p.click('#carCustom')
    assert not p.is_visible('#scanDemo')
    def upload(csv,expected):
        p.set_input_files('#rawCSV',dict(name='sample.csv',mimeType='text/csv',buffer=csv.encode()))
        p.wait_for_function("v=>document.getElementById('rawTrends').textContent.includes(v)",arg=expected)
    upload('Data source,Charge (%),Power (kW)\nDemo,62,0.0002\nDemo,61,\nDemo,60,-8','3 samples')
    assert 'Simulation · Excluded' in p.inner_text('#rawTrends')
    p.select_option('#trendChannel',label='Power (kW)')
    assert '0.0002' in p.inner_text('.trend')
    p.locator('.trend input').press('ArrowRight')
    assert 'Missing' in p.inner_text('.trend')
    p.locator('.trend input').press('End')
    p.get_by_text('Save selected reading to journal',exact=True).click()
    assert 'Power (kW) · -8' in p.text_content('#garageRecords')
    upload('Garage vehicle ID,Power\nother,10','another garage')
    assert not p.is_visible('.trend')
    upload('Data source,Power\nDemo,3\nReal,4','Separate different')
    upload('Source,Power\nsample,10','Simulation · Excluded')
    upload('Origin,Data source,Power\nDemo,PCM,10','Duplicate data source')
    upload('Speed,Speed\n1,2','unique')
    upload('Charge;Power\n10;1\n2','Uneven')
    upload('"Charge, estimate";Power\n10;1\n;\n12;2','3 samples')
    p.locator('.trend input').press('ArrowRight')
    assert 'Missing' in p.inner_text('.trend')
    p.locator('#garage').get_by_text('Clear recording',exact=True).click()
    assert not p.inner_text('#rawTrends') and not errors,errors
    b.close()
    print('EV CSV chart, missing data, journal, source checks and clear passed')
