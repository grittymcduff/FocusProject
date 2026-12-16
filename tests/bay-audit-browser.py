"""Confirm every mapped callout selects the visible part in the assembled bay."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
 p=b.new_page(reduced_motion='reduce',service_workers='block')
 errors=[]
 p.on('pageerror',lambda e: errors.append(str(e)))
 p.set_default_timeout(20000)
 url=os.getenv('EXPLORER_URL','http://localhost:8431/')
 for i,key in enumerate(['rs','escape20-awd','escape15-fwd','escape15-awd','escape-hev-fwd','escape-hev-awd','escape-phev-fwd']):
  p.set_viewport_size({'width':390 if i%2 else 1366,'height':880})
  p.goto(url+'?vehicle='+key+'&view=bay')
  assert p.locator('#fordLocations option').count()==9,(key,errors)
  assert p.evaluate('assemblyReport.checks.every(c=>c.ok)')
  for n in range(1,9):
   p.evaluate("""n=>{const select=$('fordLocations');select.selectedIndex=n;select.onchange()}""",n)
   assert p.evaluate("presentation.mode==='bay' && selected===Number($('fordLocations').value) && visible(parts[selected])"),(key,n)
  p.wait_for_timeout(350)
  if i<3 or i==6:p.locator('#stage').screenshot(path='/tmp/audit-'+key+'.png')
  print(key,'passed',flush=True)
 assert not errors,errors
 b.close()
