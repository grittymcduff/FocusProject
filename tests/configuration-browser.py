"""Verify separate diagnostic checkpoints, legacy fallback and stale tab protection."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-webgl'])
    ctx=b.new_context(service_workers='block',reduced_motion='reduce')
    errors=[]
    def garage():
        p=ctx.new_page()
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.on('dialog',lambda d:d.accept())
        p.set_default_timeout(16000)
        p.goto(os.environ['EXPLORER_URL'])
        p.click('#garageLaunch')
        return p
    a=garage()
    a.fill('#carQuery','2016 Ford Focus')
    a.click('#carCustom')
    a.select_option('#ownerPower','gas')
    a.fill('#scanCodes','P0301')
    a.click('#scanExplain')
    a.get_by_text('Save report to journal',exact=True).click()
    a.evaluate("""()=>{
        const k=Object.keys(localStorage).find(k=>k.endsWith(':custom:gas'));
        localStorage.setItem(k.split(':custom:')[0],localStorage.getItem(k));localStorage.removeItem(k);
    }""")
    a.close()
    a=garage()
    a.locator('#savedCars button').first.click()
    assert a.input_value('#scanCodes')=='P0301'
    c=garage()
    c.locator('#savedCars button').first.click()
    c.select_option('#ownerPower','diesel')
    assert c.input_value('#scanCodes')==''
    assert c.locator('#orderEvidence option').count()==1
    c.fill('#scanCodes','P0087')
    a.fill('#scanCodes','P0171')
    assert 'configuration changed' in a.inner_text('#resumeStatus')
    a.fill('#garageNote','Stale text')
    a.click('#garageSave')
    assert a.input_value('#garageNote')=='Stale text'
    assert 'Reopen' in a.inner_text('#garageMessage')
    c.select_option('#ownerPower','gas')
    assert c.input_value('#scanCodes')=='P0301'
    assert c.locator('#orderEvidence option').count()==2
    c.select_option('#ownerPower','diesel')
    assert c.input_value('#scanCodes')=='P0087'
    assert not errors,errors
    print('Legacy checkpoint, powertrain isolation, stale tab and evidence gates passed')
    b.close()
