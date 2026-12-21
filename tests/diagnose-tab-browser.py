import os
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--enable-unsafe-swiftshader'])
 p=b.new_page(viewport={'width':1300,'height':800},reduced_motion='reduce',service_workers='block')
 p.set_default_timeout(20000)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto(os.getenv('EXPLORER_URL','http://127.0.0.1:8475/'))
 p.click('#diagnoseNav')
 p.fill('#scanCodes','P0301 P0171')
 p.wait_for_selector('#correlations output',state='attached')
 assert 'P0301 · P0171' in p.locator('#diagnosticSuggestions button').first.inner_text()
 p.click('#scanExplain')
 p.evaluate("$('diagnoseCenter').scrollTop=230")
 p.click('#exploreNav')
 p.click('#diagnoseNav')
 assert p.input_value('#scanCodes')=='P0301 P0171'
 assert 'What the readings suggest' in p.inner_text('#scanResult')
 assert abs(p.evaluate("$('diagnoseCenter').scrollTop")-230)<5
 assert not p.locator(':modal').count()
 p.set_viewport_size({'width':390,'height':844})
 p.evaluate("document.querySelector('#diagnoseCenter').scrollTop=0")
 p.wait_for_selector('#garageAnalysis #diagnosticSuggestions')
 assert p.evaluate("$('diagnoseCenter').scrollWidth<=$('diagnoseCenter').clientWidth")
 p.locator('#diagnosticSuggestions button').first.click()
 assert p.is_visible('#issueLibrary')
 p.click('#diagnoseNav')
 assert p.input_value('#scanCodes')=='P0301 P0171'
 p.click('#garageLaunch')
 assert p.is_visible('#garage') and not p.locator(':modal').count()
 assert not errors,errors
 print('Diagnose tab, ranking, report persistence and navigation passed')
