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
    for slot in 'AB':
        p.set_input_files('#v3File'+slot,dict(name='other.csv',mimeType='text/csv',buffer=b'RPM,Selected vehicle profile\n900,ariya'))
        p.get_by_text('Previous logs remain unchanged.',exact=False).wait_for()
        assert not p.is_checked('#compareConfirmed')
        p.check('#compareConfirmed')
        assert '0.0 percentage points' in review.inner_text()
        p.evaluate("document.getElementById('v3LogMsg').textContent=''")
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
    measured('B','RPM,STFT,LTFT,Speed,ECT,Actual AFR,Commanded Lambda,Fuel Rail Pressure Actual gauge (kPa),Fuel Rail Pressure Desired absolute (kPa)','800,0.02,0.01,0,90,14,1,100,100')
    p.select_option('#v3ChartLog','B')
    assert 'Mixture difference unavailable' in p.inner_text('#compareSources')
    assert 'Rail error unavailable' in p.inner_text('#v3CursorData')
    assert 'Mixture pair unavailable' in p.inner_text('#v3CursorData')
    assert p.is_visible('#v3Table')
    measured('B','RPM,STFT,LTFT,Speed,ECT,Actual AFR,Commanded AFR,Fuel Rail Pressure Actual gauge (kPa),Fuel Rail Pressure Desired gauge (kPa)','800,0.02,0.01,0,90,14,13,110,100')
    assert 'AFR actual/command' in p.inner_text('#v3CursorData')
    assert 'Rail error 10' in p.inner_text('#v3CursorData')
    measured('A','RPM,STFT B1,LTFT B1,Speed,ECT','800,0.02,0.01,0,90')
    measured('B','RPM,STFT B1,STFT B2,LTFT B2,Speed,ECT','800,0.02,0.04,0.01,0,90')
    card=p.locator('[data-log-slot="B"]')
    st=card.locator('[data-key="st"]')
    assert st.input_value()=='-1' and 'Multiple matches' in card.inner_text()
    st.select_option('3')
    assert 'assigned to both' in review.inner_text()
    assert st.get_attribute('aria-invalid')=='true' and not p.is_visible('#v3Charts')
    st.select_option('1')
    assert 'different banks' in review.inner_text()
    st.select_option('2')
    assert 'different fuel-trim banks' in review.inner_text()
    assert not p.is_visible('#compareConfirmed')
    card.get_by_text('Reset mappings',exact=True).click()
    assert st.input_value()=='-1' and p.is_visible('#v3Charts')
    assert p.locator('[data-log-slot="A"] [data-key="st"]').input_value()=='1'
    p.click('#trimQuality summary')
    quality=p.locator('#trimQuality')
    assert 'Log B · 0 of 4' in quality.inner_text()
    p.select_option('#v3TrimUnits','1')
    csv='RPM,STFT,LTFT,Speed,ECT,Fuel Control Status,Data source\n'+\
        '800,1,2,0,40,Closed Loop,test\n800,1,2,0,90,,test\n800,1,2,,90,Closed Loop,test\n'+\
        '800,1,2,12,90,Closed Loop,test\n1200,1,2,0,90,Closed Loop,test\n800,,2,0,90,Closed Loop,test\n'+\
        '800,0,0,0,90,Closed Loop,test\n2000,0,0,0,90,Closed Loop,test\n999,1'
    p.set_input_files('#v3FileB',dict(name='gaps.csv',mimeType='text/csv',buffer=csv.encode()))
    quality.get_by_text('Log B · 2 of 8 imported samples counted',exact=True).wait_for()
    assert 'Log B · Possible incomplete recording' in review.inner_text()
    assert p.locator('#compareConsent').is_hidden()
    assert '1 additional row skipped' in quality.inner_text()
    assert 'Fuel-control status missing' in quality.inner_text()
    quality.get_by_text('1 · Speed missing',exact=False).click()
    assert p.input_value('#v3ChartLog')=='B' and p.input_value('#v3Cursor')=='2'
    assert 'Sample 3' in p.inner_text('#v3CursorData') and 'Speed missing' in p.inner_text('#v3CursorData')
    p.uncheck('#v3Warm')
    assert 'Log B · 3 of 8' in quality.inner_text() and 'Preview only' in quality.inner_text()
    assert 'Preview only' in p.inner_text('#v3Finding')
    csv='RPM,STFT (%),LTFT (%),Vehicle Speed (km/h),Coolant Temp (C),Fuel Control Status,Data source\n'+\
        '800,1,2,0,75,2,test\n2000,1,2,0,75,Closed Loop,test\n800,1,2,0.2,90,2,test\n'+\
        '800,1,2,0,74,2,test\n800,150,2,0,90,2,test\n800,1,2,0,90,1,test'
    p.set_input_files('#v3FileB',dict(name='filters.csv',mimeType='text/csv',buffer=csv.encode()))
    p.click('#v3ReportFilters')
    quality.get_by_text('Log B · 2 of 6 imported samples counted',exact=True).wait_for()
    assert 'incomplete recording' not in review.inner_text()
    assert p.evaluate("text=>obdSummary(readScan(parseCSV(text),'rs').rows).map(g=>g.n)",csv)==[1,1]
    rows=['800,1,2,0,90,2,test']*1201
    rows[101]='2500,1,2,0,90,2,test'
    rows[301]='800,,2,0,90,2,test'
    rows.insert(600,'800,1')
    data='\n'.join([csv.splitlines()[0],*rows])
    p.set_input_files('#v3FileB',dict(name='long.csv',mimeType='text/csv',buffer=data.encode()))
    p.wait_for_function("()=>document.querySelector('#v3Cursor').max==='1200'")
    rpm=p.locator('#v3Plot [data-channel=rpm]').get_attribute('d')
    trim=p.locator('#v3Plot [data-channel=total]').get_attribute('d')
    assert rpm.count('M')==2 and trim.count('M')==4
    assert 'L165.65 10 ' in rpm
    assert p.is_disabled('#gapPrev')
    p.click('#gapNext')
    assert p.input_value('#v3Cursor')=='301'
    assert 'Gap 1 of 2 · Sample 302 · Unavailable combined trim' in p.inner_text('#gapStatus')
    p.click('#gapNext')
    assert p.input_value('#v3Cursor')=='600' and p.is_disabled('#gapNext')
    assert 'Rows skipped' in p.inner_text('#gapStatus')
    p.click('#gapPrev')
    assert p.input_value('#v3Cursor')=='301'
    p.click('#v3Demo')
    assert p.is_hidden('#gapControls')
    assert not errors,errors
    print('Comparison checks passed')
    b.close()
