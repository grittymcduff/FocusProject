"""Restart a disposable browser and recover competing drafts independently."""
import os,tempfile
from playwright.sync_api import sync_playwright
url=os.getenv('EXPLORER_URL','http://localhost:8527/')+'?vehicle=rs'
with tempfile.TemporaryDirectory() as folder,sync_playwright() as pw:
    def launch():
        return pw.chromium.launch_persistent_context(folder,executable_path='/usr/bin/chromium',args=['--disable-webgl'],service_workers='block')
    def open_car(ctx,new=False):
        p=ctx.new_page()
        p.set_default_timeout(12000)
        p.goto(url)
        p.click('#garageLaunch')
        p.click('#carMatches button' if new else '#savedCars .garageRow button:first-child')
        return p
    ctx=launch()
    a=open_car(ctx,True)
    a.fill('#garageNote','Initial concern')
    a.click('#workOrders summary')
    a.click('#orderSave')
    a.select_option('#orderStage','Investigating')
    a.fill('#garageNote','First technician')
    assert 'Draft saved' in a.inner_text('#noteState')
    other=open_car(ctx)
    other.fill('#garageNote','Second technician')
    assert 'First technician' not in other.inner_text('#garageRecords')
    ctx.close()
    ctx=launch()
    p=open_car(ctx)
    assert p.locator('#noteRecovery details').count()==2
    row=p.locator('#noteRecovery details').filter(has_text='First technician')
    row.locator('summary').click()
    row.get_by_text('Resume draft').click()
    assert p.input_value('#orderStage')=='Investigating'
    assert p.input_value('#orderPick')
    p.click('#orderSave')
    assert 'Saved update 2' in p.inner_text('#orderFeedback')
    assert p.locator('#noteRecovery details').count()==1
    p.click('#noteRecovery summary')
    p.get_by_text('Resume draft').click()
    assert p.input_value('#garageNote')=='Second technician'
    p.click('#garageSave')
    assert not p.locator('#noteRecovery details').count()
    assert 'Second technician' in p.text_content('#garageRecords')
    ctx.close()
    print('Browser restart, concurrent draft recovery, order association and cleanup passed')
