"""Check provenance and matched-condition gates using synthetic CSV fixtures."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
    p=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce',service_workers='block')
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(os.getenv('EXPLORER_URL','http://127.0.0.1:8152/')+'?vehicle=rs')
    p.click('#diagnoseNav')
    p.click('#compareNav')
    p.click('#v3Demo')
    review=p.locator('#compareReview')
    print(review.inner_text(),flush=True)
    assert 'Simulation only' in review.inner_text() and 'percentage points' in review.inner_text()
    def upload(slot,src,count=4):
        csv='RPM,STFT,LTFT,Vehicle Speed,Coolant Temp,Fuel Control Status,Data source\n'+('800,2,1,0,90,Closed Loop,'+src+'\n')*count
        p.set_input_files('#v3File'+slot,dict(name=slot+'.csv',mimeType='text/csv',buffer=csv.encode()))
        p.wait_for_function("s=>document.getElementById('v3LogMsg').textContent.includes('Log '+s+' imported')",arg=slot)
    upload('B','test')
    assert 'Different data sources' in review.inner_text()
    upload('A','test')
    assert 'Confirm that' in review.inner_text()
    p.check('#compareConfirmed')
    assert '0.0 percentage points' in review.inner_text()
    p.uncheck('#v3Warm')
    assert not p.is_checked('#compareConfirmed')
    p.check('#compareConfirmed')
    assert 'Enable warm' in review.inner_text()
    p.check('#v3Warm')
    upload('B','test',2)
    p.check('#compareConfirmed')
    assert 'Found 4 and 2' in review.inner_text() and 'percentage points' not in review.inner_text()
    def measured(slot,header,row):
        text=header+',Fuel Control Status,Data source\n'+(row+',Closed Loop,test\n')*4
        p.evaluate("document.getElementById('v3LogMsg').textContent=''")
        p.set_input_files('#v3File'+slot,dict(name=slot+'.csv',mimeType='text/csv',buffer=text.encode()))
        p.wait_for_function("document.getElementById('v3LogMsg').textContent.includes('imported')")
    measured('A','RPM,STFT (%),LTFT (%),Speed (km/h),ECT (C)','800,2,1,0,90')
    header='RPM,STFT [fraction],LTFT (%),Speed [mph],ECT [°F]'
    measured('B',header,'800,0.02,1,0,194')
    p.select_option('#v3TrimUnits','100')
    p.check('#compareConfirmed')
    assert '0.0 percentage points' in review.inner_text(),review.inner_text()
    assert 'ST fraction' in p.inner_text('#compareSources')
    measured('B',header,'800,0.02,1,0,95')
    p.check('#compareConfirmed')
    assert 'Found 4 and 0' in review.inner_text()
    measured('B',header,'800,0.02,1,0.4,194')
    p.check('#compareConfirmed')
    assert 'Found 4 and 0' in review.inner_text()
    measured('B',header.replace('[mph]','[knots]'),'800,0.02,1,0,194')
    assert 'unsupported unit' in review.inner_text()
    assert not p.is_visible('#v3Charts') and not p.inner_text('#v3Table')
    assert not errors,errors
    print('Comparison checks passed')
    b.close()
