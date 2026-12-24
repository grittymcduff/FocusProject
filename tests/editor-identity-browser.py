"""Exercise closed, renamed and repointed garage records from another tab."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-webgl'])
    ctx=b.new_context(service_workers='block',reduced_motion='reduce')
    base=os.getenv('EXPLORER_URL','http://localhost:8530/')+'?vehicle=rs'
    errors=[]
    def start(url):
        p=ctx.new_page()
        p.set_default_timeout(12000)
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(url)
        return p
    other=start(base)
    uid=other.evaluate("""()=>{const id=crypto.randomUUID();localStorage.setItem(garagePrefix+id,JSON.stringify({id,profile:'rs',name:'Focus RS'}));return id}""")
    target=base+'&garage='+uid
    p=start(target)
    p.click('#diagnoseNav')
    p.click('#casesNav')
    other.evaluate("""id=>{const key=garagePrefix+id;localStorage.setItem(key,JSON.stringify({...garageRead(id),alias:'Blue'}))}""",uid)
    p.fill('#v3Title','Saved before change')
    key=p.evaluate("caseStorageKey(variant)+recordSuffix")
    saved=p.evaluate("key=>localStorage.getItem(key)",key)
    assert 'Saved before change' in saved
    other.evaluate("""id=>localStorage.setItem(garagePrefix+id,JSON.stringify({...garageRead(id),profile:'rx'}))""",uid)
    p.wait_for_function("document.getElementById('caseWarning').textContent.includes('Garage vehicle changed')")
    p.fill('#v3Title','Preserve this draft')
    assert p.evaluate("key=>localStorage.getItem(key)",key)==saved
    assert 'Recovery copy saved' in p.inner_text('#caseWarning')
    p.click('#serviceLaunch')
    p.fill('#serviceTitle','Do not write')
    p.click('#serviceSave')
    assert 'Garage vehicle changed' in p.inner_text('#serviceStatus')
    assert p.input_value('#serviceTitle')=='Do not write'
    assert p.evaluate("localStorage.getItem(serviceStorageKey(variant)+recordSuffix)")==None
    other.evaluate("id=>localStorage.setItem(removedPrefix+id,'1')",uid)
    q=start(target)
    assert 'Garage link unavailable' in q.inner_text('#activeVehicle')
    q.click('#diagnoseNav')
    q.click('#casesNav')
    q.fill('#v3Title','Wrong link')
    assert 'Garage link unavailable' in q.inner_text('#caseWarning')
    q.click('#serviceLaunch')
    q.fill('#serviceTitle','Wrong vehicle')
    q.click('#serviceSave')
    assert 'Garage link unavailable' in q.inner_text('#serviceStatus')
    assert q.evaluate("!localStorage.getItem(serviceStorageKey(variant))&&!localStorage.getItem(caseStorageKey(variant))")
    assert not errors,errors
    print('Nickname, configuration changes, case recovery, maintenance and missing links passed')
    b.close()
