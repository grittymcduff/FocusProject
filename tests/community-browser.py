"""Exercise opt-in community lookups without sending private data."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--enable-unsafe-swiftshader'])
 p=b.new_page(viewport={'width':390,'height':844},service_workers='block')
 p.set_default_timeout(16000)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 calls=[]
 def respond(route):
    calls.append(route.request.url)
    route.fulfill(json={'items':[{'title':'P0301 on Focus','body':'Ford Focus 2016','tags':['ford'],'question_id':99,'accepted_answer_id':100},{'title':'P03010','body':'','question_id':999}]})
 p.route('https://api.stackexchange.com/**',respond)
 p.goto(os.getenv('EXPLORER_URL','http://127.0.0.1:8478/')+'?vehicle=rs')
 p.click('#garageLaunch')
 p.fill('#carAlias','SENSITIVE')
 p.click('#carMatches button')
 p.fill('#scanCodes','P0301')
 p.wait_for_selector('#correlations output',state='attached')
 panel=p.locator('#ownerResearch')
 panel.locator('summary').click()
 assert not calls
 assert 'P0301' in panel.locator('a').first.get_attribute('href')
 assert 'SENSITIVE' not in panel.inner_html()
 panel.get_by_text('Find mechanic discussions').click()
 panel.get_by_text('Read accepted answer',exact=False).wait_for()
 assert len(calls)==1 and 'P0301' in calls[0] and 'Focus' not in calls[0]
 assert 'P03010' not in panel.inner_text()
 p.get_by_text('Record repair outcome').click()
 p.get_by_label('Repair and retest notes').fill('Synthetic retest outcome')
 p.get_by_text('Save follow-up',exact=True).click()
 p.fill('#scanCodes','P0101')
 p.wait_for_selector('#correlations output',state='attached')
 assert 'Synthetic retest outcome' not in p.inner_text('#correlations')
 p.fill('#scanCodes','P0301')
 p.locator('#correlations').get_by_text('Synthetic retest outcome',exact=False).wait_for()
 assert not errors,errors
 print('Community consent, code and privacy filters, accepted answers and saved follow-up passed')
 b.close()
