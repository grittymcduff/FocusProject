"""Close Chromium completely between passes using a disposable browser profile."""
import os,tempfile
from playwright.sync_api import sync_playwright
url=os.getenv('EXPLORER_URL','http://127.0.0.1:8543/')+'?vehicle=rs'
with tempfile.TemporaryDirectory() as profile,sync_playwright() as pw:
 errors=[]
 def start():
    ctx=pw.chromium.launch_persistent_context(profile,executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'],viewport={'width':390,'height':844},service_workers='block',reduced_motion='reduce')
    page=ctx.pages[0]
    page.set_default_timeout(20000)
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(url)
    return ctx,page
 ctx,p=start()
 p.click('#garageLaunch')
 assert p.locator('#garage:modal').count()==0 and p.is_visible('#destinations')
 assert not p.is_visible('main')
 for nickname,code in [('One','P0301'),('Two','P0171')]:
    p.fill('#carAlias',nickname)
    p.click('#carMatches button')
    p.fill('#story',nickname+' observation')
    if nickname=='One':
        p.once('dialog',lambda d:d.accept())
        p.set_input_files('#topScanReport',{'name':'fault.csv','mimeType':'text/csv','buffer':b'ECU,Code,Fault Status\nPCM,P0301,Pending'})
        p.locator('#scannerLabels').wait_for()
    else:
        p.fill('#scanCodes',code)
    p.click('#scanExplain')
    if nickname=='Two':
        p.set_input_files('#scanFile',{'name':'sample.csv','mimeType':'text/csv','buffer':b'Engine RPM,STFT (%),LTFT (%)\n800,4,2\n900,5,3\n1000,2,1'})
        p.wait_for_function("document.getElementById('scanResult').textContent.includes('3 samples')")
    assert 'Saved on this device' in p.inner_text('#resumeStatus'),p.inner_text('#resumeStatus')
    p.click('#garageBack')
 p.click('#diagnoseNav')
 p.fill('#scanCodes','P0299')
 p.click('#scanExplain')
 ctx.close()
 ctx,p=start()
 p.click('#garageLaunch')
 assert p.locator('#savedCars small').count()==2
 for nickname,code in [('Two','P0171'),('One','P0301')]:
    p.locator('#savedCars .garageRow').filter(has_text=nickname).locator('button').first.click()
    assert p.input_value('#story')==nickname+' observation'
    assert p.input_value('#scanCodes')==code
    assert 'Resumed' in p.inner_text('#resumeStatus')
    assert 'What the readings suggest' in p.inner_text('#scanResult')
    if nickname=='Two':
        assert '3 samples' in p.inner_text('#scanResult')
        assert not p.inner_text('#scannerLabels')
    else:
        assert 'PCM · Status Pending' in p.inner_text('#scanResult')
        assert 'Verify recurrence' in p.inner_text('#scanResult')
        p.fill('#scanCodes','P0301 P0171')
        p.click('#scanExplain')
        assert 'PCM · Status Pending' in p.inner_text('#scanResult')
        assert 'Manual additions · P0171' in p.inner_text('#scanResult')
        p.reload()
        p.click('#garageLaunch')
        p.locator('#savedCars .garageRow').filter(has_text=nickname).locator('button').first.click()
        assert 'Verify recurrence' in p.inner_text('#scanResult')
        assert 'Manual additions · P0171' in p.inner_text('#scannerLabels')
        p.fill('#scanCodes','P0171')
        p.fill('#scanCodes','P0301 P0171')
        assert not p.inner_text('#scannerLabels')
        p.fill('#scanCodes','P0302')
        assert not p.inner_text('#scannerLabels')
    p.click('#garageBack')
 p.click('#diagnoseNav')
 assert p.input_value('#scanCodes')=='P0299'
 p.click('#scanDemo')
 p.click('#scanClear')
 assert p.is_enabled('#topScanReport') and p.is_enabled('#scanFile')
 assert not p.input_value('#scanCodes')
 p.reload()
 p.click('#diagnoseNav')
 assert p.input_value('#scanCodes')=='P0299'
 # Force a different revision and ensure the stale form cannot overwrite it.
 key='explorer-resume-v1:model:rs'
 p.evaluate("k=>localStorage.setItem(k,localStorage.getItem(k)+' ')",key)
 p.fill('#scanCodes','P0302')
 assert 'another tab' in p.inner_text('#resumeStatus')
 assert p.evaluate("k=>JSON.parse(localStorage.getItem(k)).values.scanCodes",key)=='P0299'
 p.reload()
 p.click('#diagnoseNav')
 p.evaluate("()=>{Storage.prototype.setItem=()=>{throw new Error('quota')}}")
 p.fill('#scanCodes','P0101')
 assert 'Could not autosave' in p.inner_text('#resumeStatus')
 p.click('#exploreNav')
 assert p.is_visible('#stage')
 assert not errors,errors
 ctx.close()
 print('Browser restart, separate saved cars, CSV, catalog report and simulation isolation passed')
