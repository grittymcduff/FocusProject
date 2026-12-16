"""Exercise six presets per profile. Alternate desktop and phone viewports."""
from io import BytesIO
from pathlib import Path
import os
from PIL import Image
from playwright.sync_api import sync_playwright

url = os.getenv('EXPLORER_URL', 'http://127.0.0.1:8123/')
out = Path(os.getenv('SCREEN_DIR', '/tmp/workshop-matrix'))
out.mkdir(exist_ok=True, parents=True)
modes = ['Show', 'Bay', 'Cabin', 'Under', 'Tech', 'Xray']
with sync_playwright() as runtime:
    browser = runtime.chromium.launch(executable_path=os.getenv('CHROMIUM', '/usr/bin/chromium'),
                                      args=['--enable-unsafe-swiftshader'])
    page = browser.new_page()
    page.set_default_timeout(90000)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(url)
    profiles = page.locator('#variant option').evaluate_all('opts=>opts.map(o=>o.value)')
    assert len(set(profiles)) == 17
    profiles.remove('ariya')  # Dedicated EV workshop exercised by ariya-browser.py
    assert profiles[profiles.index('f150')+1] == 'f150-2020'
    if os.getenv('TRAX'):
        profiles = ['trax-lt-awd', 'trax-lt-awd']
    if os.getenv('TRUCKS'):
        profiles = ['f150-2020','f150-2020','f150']
    if os.getenv('FORD_PAIR'):
        profiles = ['model-t', 'f150', 'f150', 'model-t']
    for i, profile in enumerate(profiles):
        mobile = (i + int(os.getenv('REVERSE_VIEWPORT', '0'))) % 2
        page.set_viewport_size({'width': 390 if mobile else 1280, 'height': 900})
        if page.input_value('#variant') != profile:
            page.select_option('#variant', profile)
            page.wait_for_url('**/*vehicle='+profile)
        else:
            page.goto(url+'?vehicle='+profile)
        assert page.input_value('#variant') == profile
        frames = set()
        for mode in modes:
            # Invoke the actual preset handler while leaving the mobile model tab open.
            page.evaluate("mode => document.getElementById('vis'+mode).click()", mode)
            page.wait_for_function("!raf && !!gfxActive()")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), profile
            shot = page.locator('#stage').screenshot()
            image = Image.open(BytesIO(shot)).convert('RGB')
            w,h = image.size
            crop = image.crop((w//4,h//4,3*w//4,3*h//4))
            assert max(b-a for a,b in crop.getextrema()) > 45, (profile,mode)
            pixels = crop.tobytes()
            assert pixels not in frames, (profile,mode)
            frames.add(pixels)
            image.save(out/f'{profile}-{w}-{mode}.png')
            assert not errors, errors
        if profile == 'trax-lt-awd':
            assert 'Chevrolet' in page.inner_text('#activeVehicle')
            assert 'FORScan' not in page.locator('#liveOBD').text_content()
            assert page.locator('#liveForScan').count() == 1
            assert page.locator('#variant option:checked').evaluate('o=>o.parentElement.label') == 'Chevrolet'
            page.click('#diagnoseNav')
            page.click('#issueLaunch')
            page.fill('#issueCodes', 'P0299')
            page.click('#issueApply')
            assert 'boost' in page.inner_text('#issueMatches').lower()
            page.fill('#issueSearch', 'Automatic transmission shift')
            assert page.get_by_text('View 6-speed automatic transaxle housing', exact=True).count() == 1
            page.fill('#issueSearch', 'AWD noise')
            topic = page.locator('#issueRows details').first
            topic.locator('summary').click()
            topic.get_by_text('View Rear differential housing', exact=True).click()
            assert page.evaluate("parts[selected].name==='Rear differential housing' && inScope(parts[selected])")
            assert not errors, errors
        if profile in ('model-t', 'f150', 'f150-2020'):
            classic = profile == 'model-t'
            modern = profile == 'f150-2020'
            assert page.locator('#liveOBD').count() == int(modern)
            assert page.locator('#visHatch').evaluate('b=>b.hidden') == classic
            assert page.locator('#visRearLeft').evaluate('b=>b.hidden') != classic
            assert page.locator('#visLeft').evaluate('b=>b.hidden') == classic
            assert page.locator('#gfxFlow option[value=pcv]').count() == int(not classic)
            page.click('#diagnoseNav')
            page.locator('#issueLaunch').click()
            assert page.locator('#issueEvidencePanel').is_visible() != classic
            if not classic:
                page.fill('#issueCodes', 'P0308' if modern else 'P0306')
                page.click('#issueApply')
                assert 'Misfire' in page.inner_text('#issueMatches')
                assert page.get_by_text('View Spark plug 8' if modern else 'View Spark plug 6',exact=True).count() == 1
                assert not page.get_by_text('View Spark plug 1',exact=True).count()
            page.fill('#issueSearch', 'magneto' if classic else 'Automatic shift concern' if modern else 'distributor')
            topic = page.locator('#issueRows details').first
            if not topic.evaluate('d=>d.open'):
                topic.locator('summary').click()
            topic.locator('button',has_text='View ').first.click()
            assert page.evaluate('selected !== null && inScope(parts[selected])')
            assert not errors, errors
        print(profile, w, len(frames), flush=True)
    browser.close()
