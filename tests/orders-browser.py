"""Manual orders remain isolated, printable and append-only across reloads."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--disable-webgl'])
    ctx=b.new_context(viewport={'width':390,'height':844},service_workers='block',reduced_motion='reduce')
    url=os.getenv('EXPLORER_URL','http://localhost:8526/')+'?vehicle=rs'
    errors=[]
    def start():
        p=ctx.new_page()
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_default_timeout(12000)
        p.goto(url)
        p.click('#garageLaunch')
        return p
    p=start()
    for name in ['First','Second']:
        p.fill('#carAlias',name)
        p.click('#carMatches button')
        p.click('#workOrders summary')
        assert p.locator('#orderPick option').count()==1
        p.fill('#garageNote',name+' concern')
        p.click('#orderSave')
        assert 'Saved update 1' in p.inner_text('#orderFeedback'),p.inner_text('#orderFeedback')
        p.click('#garageBack')
    p.close()
    def reopen():
        p=start()
        p.locator('#savedCars .garageRow').filter(has_text='First').locator('button').first.click()
        p.get_by_text('Work orders · 1 open / 1 total').click()
        assert 'First concern' in p.inner_text('#orderLog')
        assert 'Second concern' not in p.inner_text('#orderLog')
        return p
    p=reopen()
    stale=reopen()
    p.fill('#garageNote','Owner follow-up completed')
    p.select_option('#orderStage','Closed')
    p.click('#orderSave')
    assert 'Saved update 2' in p.inner_text('#orderFeedback')
    assert '0 open / 1 total' in p.inner_text('#ownerSummary')
    stale.fill('#garageNote','Retain this draft')
    stale.click('#orderSave')
    assert 'changed' in stale.inner_text('#orderFeedback')
    assert stale.input_value('#garageNote')=='Retain this draft'
    p.click('#orderPrint')
    text=p.inner_text('#workshopPrint')
    assert text.index('First concern')<text.index('Owner follow-up completed')
    assert 'Second concern' not in text
    assert p.evaluate("JSON.parse(exportGarage()).entries.filter(([k,v])=>JSON.parse(v)?.workOrder).length") == 3
    assert not errors,errors
    print('Order isolation, reopen, close, stale save, print and backup passed')
    b.close()
