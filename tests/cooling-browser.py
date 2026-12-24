"""Exercise both Focus cooling variants and schematic-only parts."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
 p=b.new_page(viewport={'width':1500,'height':920},service_workers='block',reduced_motion='reduce')
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.set_default_timeout(25000)
 p.goto(os.getenv('EXPLORER_URL','http://localhost:8533/')+'?vehicle=rx')
 for key,count in [('rx',26),('rs',24)]:
  p.wait_for_function('id=>variant===id',arg=key)
  if key=='rx':
   p.click('[data-group=cool]')
   if p.evaluate('cut'):p.click('#cut')
  p.wait_for_function("scope==='cool' && !raf")
  assert p.evaluate('parts.filter(visible).length')==count
  assert p.evaluate("parts.filter(visible).filter(p=>p.name.startsWith('Long coolant pipe')).length")==count-24
  assert p.is_visible('#layoutNotice')
  positions="parts.filter(visible).map(p=>pos(p))"
  before=p.evaluate(positions)
  for enabled in [False,True]:
   p.click('#wireToggle')
   p.wait_for_function('!raf')
   assert p.evaluate('mainWire')==enabled
   assert p.evaluate(positions)==before
  if key=='rx':
   assert p.evaluate("assemblyReport.checks.some(c=>c.ok&&c.name.startsWith('Competition pipe ends'))")
  p.locator('#stage').screenshot(path='/tmp/'+key+'183.png')
  print(key,p.inner_text('#layoutNotice'),flush=True)
  if key=='rx':
   p.click('#layoutNotice button')
   p.wait_for_url('**/*vehicle=rs*')
   assert 'view=cooling' in p.url
 for name in ['EVAP charcoal canister','Low-pressure fuel pump']:
  p.evaluate("name=>{const p=parts.find(p=>p.name===name);setScope(p.g);select(p.id)}",name)
  p.wait_for_function('!raf')
  assert 'Schematic only' in p.inner_text('#layoutNotice')
  assert p.evaluate("!mainWire&&visible(parts[selected])&&$('partLocator').hidden")
  p.evaluate('select(null)')
  p.wait_for_function('!raf')
  assert p.evaluate('name=>mainWire&&!visible(parts.find(p=>p.name===name))',name)
 assert not errors,errors
 print('Cooling variants and schematic gates passed')
 b.close()
