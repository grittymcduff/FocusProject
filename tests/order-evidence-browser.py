"""Exercise a saved report, draft recovery and simulation exclusion."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-webgl'])
    p=b.new_page(viewport={'width':390,'height':844},service_workers='block')
    p.set_default_timeout(15000)
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(os.environ['EXPLORER_URL']+'?vehicle=rs')
    p.click('#garageLaunch')
    p.click('#carMatches button')
    p.fill('#garageNote','Check cold start')
    p.on('dialog',lambda d:d.accept())
    p.set_input_files('#topScanReport',{'name':'status.csv','mimeType':'text/csv','buffer':b'DTC,Status\nP0301 P0171,History\nP0302,Pending'})
    p.wait_for_function("document.getElementById('scanCodes').value.includes('P0302')")
    p.click('#scanExplain')
    def check_warning():
        for audience in ['tech','owner']:
            p.select_option('#reportAudience',audience)
            banner=p.inner_text('#workshopPrint strong')
            assert 'Scanner status review · P0301, P0171.' in banner and 'P0302' not in banner,banner
    p.get_by_text('Technician report',exact=True).click()
    check_warning()
    p.get_by_text('Close preview').click()
    p.get_by_text('Save report and prepare work order',exact=True).click()
    assert p.input_value('#garageNote')=='Check cold start'
    assert 'P0301' in p.inner_text('#orderPreview')
    p.reload()
    p.click('#garageLaunch')
    p.locator('#savedCars .garageRow button').first.click()
    p.click('#noteRecovery summary')
    p.get_by_text('Resume draft').click()
    assert p.input_value('#orderEvidence')
    p.click('#orderSave')
    assert not p.input_value('#orderEvidence')
    p.click('#orderPrint')
    check_warning()
    report=p.inner_text('#workshopPrint')
    assert all(s in report for s in ['Journal evidence','P0301','Check cold start'])
    p.get_by_text('Close preview').click()
    p.click('#scanDemo')
    assert not p.get_by_text('Save report and prepare work order').count()
    p.get_by_text('Save report to journal',exact=True).click()
    assert p.locator('#orderEvidence option').count()==2
    assert not errors,errors
    print('Report attachment, draft restart, printed evidence and demo exclusion passed')
    b.close()
