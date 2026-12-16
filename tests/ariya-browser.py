"""US Ariya EV workshop and journal tests on synthetic data."""
import os,json
from playwright.sync_api import sync_playwright
url=os.getenv('EXPLORER_URL','http://127.0.0.1:8152/')
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
 p=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce',service_workers='block')
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.set_default_timeout(16000)
 p.goto(url+'?vehicle=ariya')
 assert p.is_visible('#evModel') and '87 kWh' in p.inner_text('#evStats')
 assert p.locator("#campaigns details").count()==4
 p.click("#campaigns > summary")
 p.locator("#campaigns details summary").first.click()
 assert "23V131000" in p.inner_text("#campaigns") and "steering wheel" in p.inner_text("#campaigns").lower()
 p.click("#campaigns > summary")
 assert not p.is_visible('#scanDemo') and p.is_visible('#rawCSV')
 assert p.evaluate("$('garage').scrollWidth<=$('garage').clientWidth")
 assert 'Partial coverage' in p.text_content('#evAudit')
 frames=set()
 for mode in ['Body','Battery','AWD','Front drive','Rear drive','Brakes']:
  p.locator('#evModes').get_by_text(mode,exact=True).click()
  frames.add(p.evaluate("$('evModel').toDataURL()"))
 assert len(frames)==6
 p.select_option("#evFlow","drive")
 assert p.inner_text("#evPause")=="Play flow"
 static=p.evaluate("evModel.toDataURL()")
 p.click("#evPause")
 p.wait_for_function("s=>evModel.toDataURL()!==s",arg=static)
 p.select_option("#evFlow","regen")
 assert p.evaluate("evModel.toDataURL()")!=static
 assert p.evaluate("$('garage').scrollWidth<=$('garage').clientWidth")
 p.select_option('#evContext',label='DC quick charge')
 p.fill('#evNote','Example charge interruption')
 p.get_by_text('Add to My garage',exact=True).click()
 assert '130 kW' in p.inner_text('#evPrompt')
 p.get_by_text('Save EV observation',exact=True).click()
 assert 'Example charge interruption' in p.text_content('#garageRecords')
 p.get_by_text('Trip energy estimate',exact=True).click()
 p.fill('#evSOC','75')
 p.fill('#evEfficiency','3')
 assert '52.2 kWh' in p.inner_text('#evEstimate')
 assert 'ENGAGE+' in p.evaluate('exportGarage()')
 p.goto(url+'?vehicle=rs')
 p.click('#garageLaunch')
 p.locator('#savedCars button').first.click()
 assert 'Example charge interruption' in p.text_content('#garageRecords')
 assert p.is_visible('#evModel') and not p.is_visible('#powerField')
 assert p.locator("#campaigns details").count()==4
 p.click("#campaigns > summary")
 p.locator("#campaigns details summary").first.click()
 assert "23V131000" in p.inner_text("#campaigns") and "steering wheel" in p.inner_text("#campaigns").lower()
 p.click("#campaigns > summary")
 p.click('#garageBack')
 p.fill('#carQuery','2023 Nissan Ariya ENGAGE +e4ORCE')
 assert 'ENGAGE+' in p.inner_text('#carMatches')
 p.click('#garageClose')
 p.set_viewport_size({'width':1280,'height':920})
 p.select_option('#variant','ariya')
 assert p.is_visible('#evModel')
 assert p.locator("#campaigns details").count()==4
 p.click("#campaigns > summary")
 p.locator("#campaigns details summary").first.click()
 assert "23V131000" in p.inner_text("#campaigns") and "steering wheel" in p.inner_text("#campaigns").lower()
 p.click("#campaigns > summary")
 assert not errors,errors
 print('Ariya views, EV gates, energy, saved observations, backup, selection and reload passed')
 b.close()
