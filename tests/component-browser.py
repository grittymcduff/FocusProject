"""Check the visible evidence and download using the regular bay picker."""
import os
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM', '/usr/bin/chromium'), args=['--disable-webgl'])
    page = browser.new_page(service_workers='block', reduced_motion='reduce')
    page.set_default_timeout(12000)
    page.goto(os.getenv('EXPLORER_URL', 'http://localhost:8519/')+'?vehicle=rs&view=bay')
    page.select_option('#fordLocations', index=1, force=True)
    evidence = page.locator('#partEvidence')
    assert 'E213537 · A' in evidence.text_content()
    assert 'Photo · Unverified' in evidence.text_content()
    page.evaluate("document.getElementById('visShow').click();select(parts.find(p=>p.name==='Rear aerodynamic spoiler').id)")
    assert 'edetail_oem' in evidence.locator('a').get_attribute('href')
    assert 'Diagram · Unverified' in evidence.text_content()
    page.locator('#modelAudit').evaluate('box=>box.open=true')
    with page.expect_download() as result:
        page.locator('#modelAudit a[download]').evaluate('a=>a.click()')
    assert result.value.path().read_bytes() == open('COMPONENT_AUDIT.csv','rb').read()
    print('Diagram, photo, evidence reset and CSV passed')
    browser.close()
