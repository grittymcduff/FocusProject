"""Verify manual evidence, bulletin gates and source-isolated sensor comparisons."""
import os
from playwright.sync_api import sync_playwright

with sync_playwright() as runtime:
    browser = runtime.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),
                                      args=['--enable-unsafe-swiftshader'])
    page = browser.new_page(viewport={'width':390,'height':844})
    page.set_default_timeout(90000)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(os.getenv('EXPLORER_URL','http://127.0.0.1:8123/')+'?vehicle=rogue-sl-awd')
    page.click('#diagnoseNav')
    page.click('#issueLaunch')
    page.select_option('#cvtCode','P17F1')
    page.check('#cvtT32')
    page.check('#cvtJudder')
    assert 'incomplete' in page.inner_text('#cvtResult')
    page.check('#cvtStored')
    assert 'match the historical' in page.inner_text('#cvtResult')
    page.click('#issueClearEvidence')
    assert not page.is_checked('#cvtStored')
    page.fill('#issueCodes','P0335 P0116')
    page.click('#issueApply')
    page.click('#issueMatches .issueExplore')
    assert page.is_visible('#diagnosticFocus')
    assert page.evaluate('diagnosticParts.size>=2 && diagnosticParts.has(selected)')
    page.select_option('#diagnosticFocus select',index=1)
    assert page.evaluate('selected===Number(document.querySelector("#diagnosticFocus select").value)')
    page.click('#diagnosticFocus button')
    assert page.evaluate('diagnosticParts.size===0')
    page.evaluate("setModelTelemetry('fixture',{rpm:900,st:2})")
    page.click('#sensorBaseline')
    page.evaluate("setModelTelemetry('fixture',{rpm:1050,st:4})")
    assert 'Δ +150' in page.text_content('#sensorLocate')
    page.evaluate("setModelTelemetry('other',{rpm:1200})")
    assert 'Δ' not in page.text_content('#sensorLocate')
    assert not errors, errors
    print('Nissan prerequisites, related parts, comparison and source isolation passed')
    browser.close()
