import os
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--enable-unsafe-swiftshader'])
 p=b.new_page(viewport={'width':390,'height':844},service_workers='block')
 p.set_default_timeout(15000)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 prompts=[]
 p.on('dialog',lambda d:(prompts.append(d.message),d.accept()))
 url=os.getenv('EXPLORER_URL','http://127.0.0.1:8478/')
 p.goto(url+'?vehicle=escape20-awd')
 p.click('#garageLaunch')
 p.click('#carMatches button')
 p.fill('#scanCodes','p0087')
 p.get_by_text('Report format help',exact=True).click()
 p.get_by_text('Use one vehicle per file.',exact=False).wait_for()
 p.get_by_text('Report format help',exact=True).click()
 result=p.locator('#correlations')
 result.get_by_text('Topic only · P0087 → fuel pump',exact=False).first.wait_for()
 assert '21S38' in result.text_content()
 for field,val in [('Labor hours','2'),('Hourly rate','120'),('Parts and fees','80'),('Quoted repair or operation','Synthetic job')]:
  result.get_by_label(field).fill(val)
 result.get_by_text('Save quote to vehicle journal').click()
 assert 'Quote saved' in result.inner_text()
 def upload(name,body):
  p.set_input_files('#topScanReport',{'name':name,'mimeType':'text/plain','buffer':body.encode()})
 upload('example.csv','Module,DTC,Description,Status\nPCM,P032F:00,Ignore P0001,Pending\nTCM,P032F,Duplicate,History')
 result.get_by_text('Possible configuration conflicts',exact=False).wait_for()
 assert p.input_value('#scanCodes')=='P032F'
 assert 'PCM · Status Pending' in p.inner_text('#scannerLabels')
 assert 'TCM · Status History' in p.inner_text('#scannerLabels')
 p.click('#scanExplain')
 assert 'TCM · Status History' in p.inner_text('#scanResult')
 assert 'Mixed status labels' in p.inner_text('#scanResult')
 assert 'Mixed status labels' in p.inner_text('#scannerLabels')
 for filename,body,codes in [
  ('shared.csv','Module,DTC,Status\nPCM,P0301 P0171,History','P0301 P0171'),
  ('conflict.xml','<report><fault code="P0302" status="History"><Status>Active</Status></fault></report>','P0302'),
  ('columns.csv','DTC,Code,Status\nP0303,P0171,Active','P0303 P0171'),
  ('shared.xml','<report><fault status="Stored"><Code>P0304</Code><Code>P0171</Code></fault></report>','P0304 P0171')]:
  upload(filename,body)
  p.wait_for_function("codes=>document.getElementById('scanCodes').value===codes",arg=codes)
  p.click('#scanExplain')
  assert p.inner_text('#scannerLabels').count('Shared or conflicting status')==len(codes.split())
  if filename=="conflict.xml": assert "ambiguous (History / Active)" in p.inner_text("#scannerLabels")
  assert not p.locator('#scanResult').get_by_text('Highlight related parts in 3D').count()
 upload('old.csv','Module,Code,Status\nPCM,P0301,History')
 p.wait_for_function("document.getElementById('scanCodes').value==='P0301'")
 p.click('#scanExplain')
 assert 'excluded from ranked checks' in p.inner_text('#scanResult')
 assert not p.locator('#scanResult').get_by_text('Highlight related parts in 3D').count()
 p.fill('#scanCodes','P0301 P0171')
 p.click('#scanExplain')
 assert 'excluded from ranked checks' in p.inner_text('#scanResult')
 assert 'Manual additions · P0171' in p.inner_text('#scannerLabels')
 p.fill('#scanCodes','P0302')
 p.click('#scanExplain')
 assert 'excluded from ranked checks' not in p.inner_text('#scanResult')
 upload('modules.xml','''<report>
  <ECU name="PCM" status="Active"><Faults><Fault code="P0301"><Status value="History"/></Fault></Faults></ECU>
  <Module status="Inactive"><Name>TCM</Name><DTC status="Pending">P0700</DTC><DTC>P0701</DTC>
   <ECU><Fault code="P0702"/></ECU><Fault module="ABS" code="C0001"/></Module>
  <Module name="BCM" dtcStatus="History"><DTC>B0001</DTC></Module><Fault code="P0303"/></report>''')
 p.wait_for_function("document.getElementById('scanCodes').value.includes('P0303')")
 labels=p.inner_text('#scannerLabels')
 for row in ['P0301 · Module PCM · Status History','P0700 · Module TCM · Status Pending',
             'P0701 · Module TCM · Status unknown','P0702 · Module unknown · Status unknown',
             'C0001 · Module ABS','B0001 · Module BCM · Status History','P0303 · Module unknown']:
  assert row in labels,labels
 p.click('#scanExplain')
 assert 'excluded from ranked checks' in p.inner_text('#scanResult')
 upload('scan.xml','<report><fault code="P0087" module="PCM" status="Stored"/><DTC>P0087</DTC></report>')
 result.get_by_text('Synthetic job',exact=False).wait_for()
 assert '$320.00' in result.inner_text()
 assert 'PCM · Status Stored' in p.inner_text('#scannerLabels')
 assert 'History' not in p.inner_text('#scannerLabels')
 for header,tag,warning in [
  ('Selected vehicle profile','rs','different selected vehicle profile'),
  ('Garage vehicle ID','other','another garage entry'),
  ('Explorer export samples','2','sample count or order mismatch'),
  ('Explorer sample number','3','sample count or order mismatch')]:
  upload('conflict.csv',f'DTC,{header}\nP0301,{tag}')
  p.get_by_text(warning,exact=False).wait_for()
  assert p.input_value('#scanCodes')=='P0087'
  assert 'PCM · Status Stored' in p.inner_text('#scannerLabels')
 count=len(prompts)
 for name,body,warning in [
  ('type.xml','<report><Source type="Demo"/><DTC>P0301</DTC></report>','Simulation report excluded'),
  ('wrapped.xml','<report><ReportSource><Value>Demo</Value></ReportSource><DTC>P0301</DTC></report>','Simulation report excluded'),
  ('named.xml','<report><field name="RecordingSource" value="Synthetic"/><DTC>P0301</DTC></report>','Simulation report excluded'),
  ('mixed.xml','<report vin="ABC"><VIN><Value>DEF</Value></VIN><DTC>P0301</DTC></report>','Conflicting VIN fields.'),
  ('ambiguous.xml','<report><Source value="PCM">Demo</Source><DTC>P0301</DTC></report>','Ambiguous report metadata'),
  ('nested.xml','<report><Source><Unknown>Demo</Unknown></Source><DTC>P0301</DTC></report>','Unsupported nested report metadata'),
  ('profile.xml','<report SelectedVehicleProfile="rs"><DTC>P0301</DTC></report>','different vehicle profile'),
  ('garage.xml','<report xmlns:x="urn:test"><DTC>P0301</DTC><x:garage_vehicle_id>other</x:garage_vehicle_id></report>','different garage entry'),
  ('vin.xml','<report vin="ABC"><DTC>P0301</DTC><VIN>DEF</VIN></report>','Conflicting VIN fields.'),
  ('vin.csv','VIN,DTC\nABC,P0301\nDEF,P0302','Conflicting VIN fields.')]:
  upload(name,body)
  p.get_by_text(warning,exact=False).wait_for()
  assert len(prompts)==count and p.input_value('#scanCodes')=='P0087'
  assert 'PCM · Status Stored' in p.inner_text('#scannerLabels')
 upload('single.xml','<report ><selectedVehicleProfile><Value>escape20-awd</Value></selectedVehicleProfile><field key="VIN" value="1ABCDEFGH12345678"/><fault code="P0087" module="PCM" status="Stored"/></report>')
 p.get_by_text('Report codes imported locally.',exact=False).wait_for()
 assert 'ending 345678' in prompts[-1] and '1ABCDEFGH' not in prompts[-1]
 upload('demo.csv','Data_Source,DTC\nSynthetic,P0301')
 p.get_by_text('Simulation report excluded',exact=False).wait_for()
 assert p.input_value('#scanCodes')=='P0087'
 upload('mixed.csv','Source,DTC\nPCM,P0301\nDemo,P0303')
 p.get_by_text('Separate different data sources',exact=False).wait_for()
 upload('demo.xml','<report origin="sample"><fault code="P0302"/></report>')
 p.get_by_text('Simulation report excluded',exact=False).wait_for()
 assert 'PCM · Status Stored' in p.inner_text('#scannerLabels')
 upload('bad.xml','<report><DTC>P0300')
 p.get_by_text('Malformed XML',exact=False).wait_for()
 assert p.input_value('#scanCodes')=='P0087'
 p.click('#scanClear')
 assert not result.text_content()
 assert not p.inner_text('#scannerLabels')
 assert p.evaluate("$('garage').scrollWidth<=$('garage').clientWidth")
 p.goto(url+'?vehicle=rs')
 p.click('#diagnoseNav')
 p.click('#scanLaunch')
 p.fill('#scanCodes','P0301')
 result.get_by_text('Possible configuration conflicts',exact=False).wait_for()
 assert 'Focus ST' in result.text_content() and 'Synthetic job' not in result.text_content()
 assert not errors,errors
 print('Automatic correlation, configuration conflicts, report parsing, quote retrieval, isolation and clearing passed')
 b.close()
