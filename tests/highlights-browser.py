"""Exercise default animation, synchronized controls and release navigation."""
import os
from playwright.sync_api import sync_playwright
url=os.getenv('EXPLORER_URL','http://127.0.0.1:8123/')
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
    for width,query,reduced in [(1360,'',False),(390,'?vehicle=trax-lt-awd',False),(390,'?vehicle=model-t',True),(1280,'?vehicle=f150-2020&view=showroom',False)]:
        page=browser.new_page(viewport={'width':width,'height':920},reduced_motion='reduce' if reduced else 'no-preference')
        page.set_default_timeout(90000)
        errors=[]
        page.on('pageerror',lambda e:(errors.append(str(e)),print(e,flush=True)))
        page.goto(url+query)
        assert page.evaluate("!!gfxActive() && $('whatsNew').nextElementSibling===$('howTo') && $('quickMotion').nextElementSibling===$('sensorOverlayToggle')")
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
        assert page.is_visible('#quickMotion')
        if reduced or 'view=' in query:
            assert page.evaluate('!gfx.motion')
            if reduced:
                assert not page.is_visible('#sensorOverlayToggle')
                page.click('#quickMotion')
                page.wait_for_function('gfx.angle>0')
                page.click('#quickMotion')
            else:
                assert page.evaluate("presentation.mode==='showroom'")
        else:
            page.wait_for_function('gfx.motion && gfx.angle>0')
            assert page.inner_text('#quickMotion')=='Stop animation'
            if width<500:
                assert page.evaluate("$('quickMotion').getBoundingClientRect().top < $('stage').getBoundingClientRect().top < $('tools').getBoundingClientRect().top")
            if os.getenv('SCREEN_DIR'):
                page.screenshot(path=os.path.join(os.environ['SCREEN_DIR'],str(width)+'-running.png'))
            page.click('#quickMotion')
            page.wait_for_function('!raf')
            angle=page.evaluate('gfx.angle')
            page.wait_for_timeout(150)
            assert page.evaluate('!gfx.motion && gfx.angle')==angle
            assert page.inner_text('#quickMotion')=='Start animation'
            page.click('#sensorOverlayToggle')
            assert page.evaluate('modelTelemetryOn && !gfx.motion')
            page.click('#quickMotion')
            page.wait_for_function('gfx.motion && gfx.angle!=='+str(angle))
            page.evaluate("$('gfxMotion').click()")
            assert page.inner_text('#quickMotion')=='Start animation'
        if os.getenv('SCREEN_DIR'):
            page.screenshot(path=os.path.join(os.environ['SCREEN_DIR'],str(width)+'-controls.png'))
        page.click('#whatsNew')
        assert page.locator('#featureList section').count()>=10
        page.click('#releaseIndex')
        assert page.is_visible('#releaseList') and '9.1' in page.inner_text('#releaseList')
        assert page.evaluate("$('highlights').scrollWidth<=$('highlights').clientWidth")
        if os.getenv('SCREEN_DIR'):
            page.screenshot(path=os.path.join(os.environ['SCREEN_DIR'],str(width)+'-releases.png'))
        page.click('#highlightsDemo')
        assert page.is_visible('#guideScene')
        page.keyboard.press('Escape')
        page.wait_for_selector('#view #stage',state='attached')
        assert not errors,errors
        print(width,query or 'home','passed',flush=True)
        page.close()
    browser.close()
