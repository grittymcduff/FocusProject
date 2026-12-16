"""Use a synthetic log to exercise the entire report-to-record path."""
import os
from playwright.sync_api import sync_playwright
url=os.getenv('EXPLORER_URL','http://127.0.0.1:8152/')
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
    p=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce',service_workers='block')
    p.set_default_timeout(60000)
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(url+'?vehicle=trax-lt-awd')
    def report():
        p.click('#diagnoseNav')
        p.click('#scanLaunch')
        p.click('#scanDemo')
        p.select_option('#trendChannel','st')
        p.locator('.trend input').press('End')
        assert 'Sample 6 of 6' in p.inner_text('.trend')
    report()
    p.click('#reportCase')
    assert 'Simulated CSV' in p.input_value('#v3Symptoms')
    assert 'P0171' in p.input_value('#v3Title')
    report()
    p.click('#reportService')
    assert '21.8%' in p.input_value('#serviceNotes')
    p.fill('#serviceCost','32.25')
    p.fill('#serviceMileage','12000')
    p.click('#serviceSave')
    assert '$32.25' in p.inner_text('#serviceTotals')
    p.goto(url)
    assert p.input_value('#variant')=='trax-lt-awd'
    p.click('#serviceLaunch')
    assert '$32.25' in p.inner_text('#serviceRows')
    p.click('#garageLaunch')
    p.click('#garageBackup summary')
    with p.expect_download() as dl:
        p.click('#backupAll')
    assert 'Simulated CSV' in dl.value.path().read_text()
    p.click('#garageClose')
    p.click('#diagnoseNav')
    p.click('#casesNav')
    assert '21.8%' in p.input_value('#v3Symptoms')
    assert not errors,errors
    print('Trend, case, service costs, persistence, backup and last workspace passed')
    b.close()
