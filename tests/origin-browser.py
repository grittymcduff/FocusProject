"""Verify source tracking on a synthetic garage vehicle."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
    p=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce',service_workers='block')
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.set_default_timeout(45000)
    uid='01234567-1234-4567-8123-0123456789ab'
    p.add_init_script("""const testId='%s';localStorage.setItem('explorer-car-v1:'+testId,JSON.stringify({id:testId,name:'Focus RS',profile:'rs',alias:'Test'}))"""%uid)
    p.goto(os.getenv('EXPLORER_URL','http://127.0.0.1:8152/')+'?vehicle=rs&garage='+uid)
    def demo():
        p.click('#diagnoseNav')
        p.click('#scanLaunch')
        p.once('dialog',lambda d:d.accept())
        p.set_input_files('#topScanReport',{'name':'scan.csv','mimeType':'text/csv','buffer':b'Module,DTC,Status\nPCM,P0302,Pending'})
        p.locator('#scannerLabels').wait_for()
        p.click('#scanDemo')
        assert 'Pending' not in p.inner_text('#scanResult')
        assert not p.inner_text('#scannerLabels')
        assert p.is_disabled('#topScanReport') and p.is_disabled('#scanFile')
        p.click('#scanExplain')
        assert 'Simulation' in p.inner_text('#correlations')
        assert 'Repair estimate' not in p.inner_text('#correlations')
    demo()
    p.get_by_text('Save report to journal',exact=True).click()
    p.fill('#garageNote','Demo mentioned in a manual note')
    p.click('#garageSave')
    p.click('#reportCase')
    demo()
    p.click('#reportService')
    p.click('#serviceSave')
    p.evaluate("""id=>{
        const key=serviceStorageKey('rs')+':garage:'+id;
        const book=JSON.parse(localStorage.getItem(key));
        Object.assign(book.entries[0],{mileage:500,due:900,cents:10000});
        localStorage.setItem(key,JSON.stringify(book));
    }""",uid)
    p.reload()
    p.click('#garageLaunch')
    p.locator('#savedCars .garageRow button').first.click()
    overview=p.inner_text('#ownerSummary')
    assert '1 journal entry · 0 active cases · 0 service records' in overview,overview
    assert '3 simulation records excluded' in overview
    assert 'Logged expenses' not in overview and 'Highest recorded' not in overview and 'reminder at' not in overview
    p.get_by_text('Review simulations',exact=True).click()
    assert p.input_value('#historyOrigin')=='simulations'
    assert '3 of 3' in p.inner_text('#ownerHistory')
    p.select_option('#historyOrigin','sample')
    panel=p.locator('#ownerHistory')
    assert '3 of 3' in panel.inner_text(),panel.inner_text()
    p.select_option('#historyOrigin','manual')
    assert '1 of 1' in panel.inner_text() and 'manual note' in panel.inner_text()
    p.select_option('#historyKind','Mentions simulation')
    assert '1 of 1' in panel.inner_text()
    assert p.evaluate("JSON.parse(exportGarage()).entries.filter(([k,v])=>v.includes('sample')).length===3")
    p.click('#garageClose')
    p.click('#diagnoseNav')
    p.click('#compareNav')
    p.click('#v3Demo')
    p.click('#interpretA')
    assert 'Built-in simulation' in p.inner_text('#scanResult')
    assert not errors,errors
    print('Sample provenance in cases, service, journal, backup and manual-note isolation passed')
    b.close()
