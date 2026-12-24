"""Guide-only practice case on an unrelated vehicle and the road Focus."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-webgl'])
    for vehicle,width in [('model-t',360),('rs',1280)]:
        p=b.new_page(viewport={'width':width,'height':840},reduced_motion='reduce',service_workers='block')
        p.set_default_timeout(9000)
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(os.getenv('EXPLORER_URL','http://localhost:8531/')+'?vehicle='+vehicle)
        p.click('#howTo')
        before=p.evaluate('JSON.stringify([localStorage,variant,selected,scope])')
        p.click('#shopDemoStart')
        assert 'Sample 1 of 6' in p.inner_text('#shopDemo'),errors
        assert p.evaluate("$('guide').scrollWidth<=$('guide').clientWidth")
        p.locator('#shopDemo input').press('End')
        assert 'Sample 6 of 6' in p.inner_text('#shopDemo')
        p.click('#shopNext')
        p.click('#shopConflict')
        assert 'Excluded from suggested checks' in p.inner_text('#shopDemo')
        assert '21.8%' in p.inner_text('#shopDemo')
        p.click('#shopNext')
        p.click('#shopReport')
        p.select_option('#reportAudience','owner')
        assert 'SIMULATION' in p.inner_text('#workshopPrint')
        assert 'P0174' in p.inner_text('#workshopPrint')
        p.keyboard.press('Escape')
        p.click('#shopNext')
        assert p.is_visible('#guideHome')
        p.click('#guideClose')
        assert p.evaluate('JSON.stringify([localStorage,variant,selected,scope])')==before
        assert not errors,errors
        p.close()
        print(vehicle,'practice case and isolation passed')
    b.close()
