"""Import review with synthetic tab-separated scanner data."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
    p=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce',service_workers='block')
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(os.getenv('EXPLORER_URL','http://127.0.0.1:8152/'))
    p.click('#diagnoseNav')
    p.click('#scanLaunch')
    def upload(csv):
        p.set_input_files('#scanFile',dict(name='test.tsv',mimeType='text/tab-separated-values',buffer=csv.replace(',', '\t').encode()))
    upload('RPM,Speed [mph],ECT [°F],STFT,Other,Data source\n900,10,194,1,1,Demo\n850,,194,1,2,Demo')
    p.click('#scanCoverage summary')
    review=p.inner_text('#scanCoverage')
    assert '1/2 readings' in review and 'Unused columns · STFT, Other' in review,review
    p.select_option('#trendChannel','speed')
    assert '16.09' in p.inner_text('.trend')
    p.locator('.trend input').press('End')
    assert 'Missing' in p.inner_text('.trend')
    p.click('#scanClear')
    upload('RPM,Speed (mph)\nrpm,km/h\n900,15')
    p.wait_for_function("document.getElementById('scanImportStatus').textContent.includes('Conflicting')")
    assert not p.is_visible('.trend')
    upload('RPM,Speed,ECT\nrpm,mph,F\n900,10,194')
    p.wait_for_selector('#trendChannel')
    p.select_option('#trendChannel','ect')
    assert '90.00' in p.inner_text('.trend')
    p.fill('#expectedSamples','1')
    p.click('#scanExplain')
    before=p.inner_text('#scanResult')
    upload('RPM,Speed (mph)\nrpm,km/h\n900,15')
    p.get_by_text('Current readings unchanged.',exact=False).wait_for()
    assert p.inner_text('#scanResult')==before and p.input_value('#expectedSamples')=='1'
    upload('RPM,Speed (mph)\n'+'700,5\n'*3001)
    p.get_by_text('New recording too large',exact=False).wait_for()
    p.reload()
    p.click('#diagnoseNav')
    p.click('#scanLaunch')
    assert p.input_value('#expectedSamples')=='1'
    p.evaluate("()=>{Storage.prototype.setItem=()=>{throw Error('quota')}}")
    upload('RPM,Speed (mph)\n800,5\n900,5')
    p.get_by_text('Previous recording kept.',exact=False).wait_for()
    assert not errors,errors
    print('Mobile TSV, chart gaps, header review, conflict and unit row checks passed')
    b.close()
