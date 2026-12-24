"""Exercise placement cards with the actual assembled vehicle data."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--enable-unsafe-swiftshader'])
    page=b.new_page(service_workers='block', reduced_motion='reduce')
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    for vehicle,n in [('rs',6),('escape20-awd',0),('escape15-fwd',0),('escape15-awd',0),
                      ('escape-hev-fwd',8),('escape-hev-awd',8),('escape-phev-fwd',0),('trax-lt-awd',0)]:
        page.goto(os.getenv('EXPLORER_URL','http://localhost:8541/')+'?vehicle='+vehicle)
        assert page.evaluate("""() => {
          const r=modelAudit();
          if(!r.checks.every(c=>c.ok))throw Error('Failed placement check');
          return parts.map(p=>evidenceCard(p,partEvidence(p,r)))
            .filter(card=>card.querySelectorAll('a').length===2&&card.textContent.includes('Installation unverified')).length
        }""")==n,vehicle
        assert not errors,errors
        print(vehicle,n,flush=True)
    b.close()
