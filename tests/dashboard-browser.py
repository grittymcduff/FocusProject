"""Standalone phone playback with isolated, synthetic CSV readings."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
app=(root/'index.html').read_text()
assert (root/'dashboard-csv.js').read_text()==app[app.index('function assertLogProfile'):app.index('function profileChecklist')]+app[app.index('function parseCSV'):app.index('function mappings')]
url=os.getenv('EXPLORER_URL','http://127.0.0.1:8877/')
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
 c=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
 p=c.new_page()
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.set_default_timeout(6000)
 p.goto(url+'dashboard.html')
 p.wait_for_function("document.querySelector('#offline').textContent.includes('cached')")
 assert p.locator('main button').count()==6,errors
 p.click('#demo')
 p.click('#play')
 p.wait_for_function("document.querySelector('#seek').value>0")
 p.click('#settings')
 p.check('#metric')
 p.check('#night')
 p.click('#options button')
 p.locator('main button').first.click()
 p.get_by_text('Module voltage',exact=True).last.click()
 p.select_option('#vehicle','escape20-awd')
 assert 'No recording' in p.text_content('#source')
 def load(csv):
  p.set_input_files('#file',dict(name='obd.csv',mimeType='text/csv',buffer=csv.encode()))
  p.wait_for_function("document.querySelector('#message').textContent || document.querySelector('#source').textContent==='CSV replay'")
 load('Time (sec),Engine RPM (rpm),Vehicle speed (MPH),Engine coolant temperature (°F),Short term fuel trim - Bank 1 (%),Long term fuel trim - Bank 1 (%),Calculated load (%)\n0,800,0,212,1,2,12\n0.2,1000,10,,3,4,25')
 assert p.locator('main strong').all_text_contents()==['0','800','100','12.0','1.0','2.0'],p.inner_text('body')
 p.click('#play')
 p.wait_for_function("document.querySelector('#seek').value==='1'")
 assert p.locator('main strong').all_text_contents()[:3]==['16','1000','—']
 for width,height in [(390,844),(844,390),(320,568),(1280,800)]:
  p.set_viewport_size(dict(width=width,height=height))
  print(width,p.evaluate('[document.body.scrollWidth,document.body.scrollHeight]'))
  assert p.evaluate('document.body.scrollWidth<=innerWidth')
  assert p.evaluate("document.body.scrollHeight<=innerHeight")
  if width==390:p.screenshot(path='/tmp/db17.png')
 load('Time (s),RPM,Selected vehicle profile\n0,800,rs')
 assert 'different' in p.inner_text('#message')
 load('RPM,Vehicle speed (mph)\n900,20\n1000,25')
 assert '1 row/s' in p.inner_text('#message')
 c.set_offline(True)
 p.reload()
 assert p.input_value('#vehicle')=='escape20-awd'
 p.select_option('#vehicle','rs')
 assert 'Module voltage' in p.inner_text('main')
 assert p.is_checked('#night')
 p.click('#demo')
 assert 'Simulation' in p.text_content('#source')
 assert not errors,errors
 print('Ford playback, isolation, settings, offline launch passed')
 b.close()
