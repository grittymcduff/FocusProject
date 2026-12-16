"""Two tabs share a case store and independently edit one case."""
import os, json
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
    context=browser.new_context(viewport={'width':390,'height':844},reduced_motion='reduce',service_workers='block')
    errors=[]
    def open_cases():
        p=context.new_page()
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(os.getenv('EXPLORER_URL','http://127.0.0.1:8152/')+'?vehicle=rs')
        p.click('#diagnoseNav')
        p.click('#casesNav')
        return p
    a=open_cases()
    a.fill('#v3Title','Shared')
    b=open_cases()
    assert b.input_value('#v3Title')=='Shared'
    a.fill('#v3Title','Newer saved version')
    b.wait_for_selector('#caseWarning',state='visible')
    b.fill('#v3Title','Separate draft')
    original=b.input_value('#v3CaseSelect')
    b.click('#v3New')
    b.select_option('#v3CaseSelect',original)
    assert 'Unsaved' in b.inner_text('#v3CaseSelect option:checked')
    assert 'Saving paused' in b.inner_text('#caseWarning')
    assert b.evaluate("JSON.parse(localStorage.getItem(caseStorageKey('rs'))).cases[0].title")=='Newer saved version'
    assert not b.evaluate("window.dispatchEvent(new Event('beforeunload',{cancelable:true}))")
    with b.expect_download() as download:
        b.click('#caseRecovery')
    assert json.loads(download.value.path().read_text())['case']['title']=='Separate draft'
    b.close()
    recovered=open_cases()
    row=recovered.locator('#caseSnapshots details').filter(has_text='Separate draft')
    row.locator('summary').click()
    row.get_by_text('Restore as new case').click()
    assert recovered.input_value('#v3Title')=='Separate draft'
    assert 'Newer saved version' in recovered.inner_text('#v3CaseSelect')
    assert recovered.locator('#caseSnapshots details').count()==1
    assert not errors,errors
    print('Two-tab conflict warning, saved version isolation and draft export passed')
    browser.close()
