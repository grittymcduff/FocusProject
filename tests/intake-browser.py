"""Trace an underboost finding and return to the issue target."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
 for key in ['rs','escape20-awd']:
  p=b.new_page(service_workers='block',reduced_motion='reduce')
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_default_timeout(25000)
  p.goto(os.getenv('EXPLORER_URL','http://localhost:8431/')+'?vehicle='+key)
  p.click('#diagnoseNav')
  p.click('#issueLaunch')
  p.fill('#issueCodes','P0299')
  p.click('#issueApply')
  p.click('#issueMatches .issueExplore')
  before=p.evaluate('selected')
  p.click('#traceIntake')
  assert p.evaluate("gfx.flow==='air'&&scope==='engine'&&parts.filter(visible).length>=5")
  p.click('#traceIntake')
  assert p.evaluate("[selected,isolated,gfx.flow]")==[before,None,'off']
  p.click('#traceIntake')
  p.get_by_text('Clear highlights',exact=True).click()
  assert p.evaluate("!isolated&&gfx.flow==='off'&&!diagnosticParts.size")
  assert not errors,errors
  print(key,'P0299 passed',flush=True)
  p.close()
 b.close()
