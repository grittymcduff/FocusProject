import os
from playwright.sync_api import sync_playwright
url=os.getenv('EXPLORER_URL','http://127.0.0.1:8152/')
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
    p=b.new_page(viewport={'width':1366,'height':844}, reduced_motion='reduce',service_workers='block')
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(url)
    for width in (1366,768,390,320):
        p.set_viewport_size({'width':width,'height':844})
        p.wait_for_timeout(350)
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),width
        assert p.locator('#destinations button').count()==5
        if width<900:
            stage=p.locator('#stage').bounding_box()
            assert stage['height']>=422 and stage['height']+stage['y']<p.locator('#destinations').bounding_box()['y']
    p.click('#globalFind')
    p.fill('#findText','p0171')
    p.click('#result0')
    assert 'P0171' in p.inner_text('#scanResult')
    p.click('#garageClose')
    p.click('#globalFind')
    p.fill('#findText','piston')
    p.locator('#findResults button').filter(has_text='piston').first.click()
    assert p.evaluate('selected!==null')
    p.click('#exploreNav')
    p.click('#diagnoseNav')
    p.click('#casesNav')
    assert p.is_visible('#v3Title')
    p.click('#serviceLaunch')
    assert p.is_visible('#serviceHistory')
    p.click('#exploreNav')
    p.click('#liveLaunch')
    assert p.is_visible('#liveOBD')
    p.click('#exploreNav')
    assert p.is_visible('#stage') and not p.is_visible('#liveOBD')
    assert not errors,errors
    b.close()
    print('Workspace, viewport, navigation and search checks passed')
