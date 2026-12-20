import os
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--enable-unsafe-swiftshader'])
 p=b.new_page(viewport={'width':390,'height':844},service_workers='block')
 p.set_default_timeout(15000)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.on('dialog',lambda d:d.accept())
 url=os.getenv('EXPLORER_URL','http://127.0.0.1:8478/')
 p.goto(url+'?vehicle=escape20-awd')
 p.click('#garageLaunch')
 p.click('#carMatches button')
 p.fill('#scanCodes','p0087')
 result=p.locator('#correlations')
 result.get_by_text('Topic only · P0087 → fuel pump',exact=False).first.wait_for()
 assert '21S38' in result.text_content()
 for field,val in [('Labor hours','2'),('Hourly rate','120'),('Parts and fees','80'),('Quoted repair or operation','Synthetic job')]:
  result.get_by_label(field).fill(val)
 result.get_by_text('Save quote to vehicle journal').click()
 assert 'Quote saved' in result.inner_text()
 def upload(name,body):
  p.set_input_files('#topScanReport',{'name':name,'mimeType':'text/plain','buffer':body.encode()})
 upload('example.csv','Module,DTC,Description\nPCM,P032F:00,Ignore P0001\nPCM,P032F,Duplicate')
 result.get_by_text('Possible configuration conflicts',exact=False).wait_for()
 assert p.input_value('#scanCodes')=='P032F'
 upload('scan.xml','<report><fault code="P0087"/><DTC>P0087</DTC></report>')
 result.get_by_text('Synthetic job',exact=False).wait_for()
 assert '$320.00' in result.inner_text()
 upload('bad.xml','<report><DTC>P0300')
 p.get_by_text('Malformed XML',exact=False).wait_for()
 assert p.input_value('#scanCodes')=='P0087'
 p.click('#scanClear')
 assert not result.text_content()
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
