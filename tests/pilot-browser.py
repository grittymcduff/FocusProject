"""End-to-end multi-make pilot. Disposable data only."""
import os
from playwright.sync_api import sync_playwright
url=os.environ['EXPLORER_URL']
team='/team/' in url
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-webgl'])
 p=b.new_page(viewport={'width':390,'height':844},service_workers='block')
 p.set_default_timeout(7000)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 def click(text):p.get_by_role('button',name=text,exact=True).first.click()
 def fill(**values):
  for k,v in values.items():p.fill('#'+k,v)
 if not team:
  p.goto(url+'?vehicle=rs')
  with p.expect_popup() as popup:p.click('#pilotNav')
  p=popup.value
  p.set_default_timeout(7000)
  p.on('pageerror',lambda e:errors.append(str(e)))
 else:
  p.goto(url)
  fill(username='pilot',password=os.environ['TEST_PASSWORD'])
  click('Sign in')
 click('+ New intake')
 fill(name='2023 Nissan Ariya ENGAGE+',ro='PILOT-1',concern='Warning message',tech='T1',mileage='1200')
 click('Open work order')
 p.select_option('#kind','Freeze frame')
 fill(code='U0100',module='Test module',when='2026-12-01',source='Training fixture',speed='0',observed='Internal note')
 click('Save update')
 p.get_by_text('Saved update 2.',exact=True).wait_for()
 p.select_option('#kind','Inspection')
 fill(area='Exterior',observed='Sample image',owner='Discuss at pickup')
 p.set_input_files('#photo',{'name':'test.png','mimeType':'image/png','buffer':p.screenshot()})
 p.wait_for_selector('section[data-edit] img')
 click('Save update')
 p.get_by_text('Saved update 3.',exact=True).wait_for()
 click('Owner preview')
 assert 'Internal note' not in p.text_content('#paper') and 'Discuss at pickup' in p.text_content('#paper')
 click('Technician preview')
 assert 'Internal note' in p.text_content('#paper') and p.locator('#paper img').count()==1
 p.select_option('#kind','Scanner comparison')
 fill(adapter='Fixture only',platform='Test',reference='None available',difference='No hardware')
 click('Save update')
 p.get_by_text('Saved update 4.',exact=True).wait_for()
 p.select_option('#kind','Pilot review')
 fill(result='Unconfirmed',reference='Pilot fixture',before='10',after='9')
 p.select_option('#stage','Closed')
 click('Save update')
 p.get_by_text('Saved update 5.',exact=True).wait_for()
 p.reload()
 p.get_by_text('Pilot evaluation · 1 reviewed orders').click()
 assert '1.0 minutes' in p.inner_text('main')
 click('+ New intake')
 p.select_option('#profile','rs')
 fill(concern='Idle observation')
 click('Open work order')
 click('Review US model listings')
 p.select_option('#family','2016FORDFOCUS')
 p.wait_for_selector('#lookup')
 assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
 assert not errors,errors
 if not team:
  with p.expect_popup() as popup:p.get_by_text('Garage & diagnostics').click()
  g=popup.value
  g.wait_for_selector('#garageNote')
  assert 'Idle observation' in g.text_content('#garageRecords')
 else:click('Sign out')
 b.close()
 print('Pilot passed',url)
