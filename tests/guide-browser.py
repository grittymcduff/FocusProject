"""Check guide navigation, real model controls, and restoration of the user's view."""
import os
from playwright.sync_api import sync_playwright
url = os.getenv('EXPLORER_URL', 'http://127.0.0.1:8123/')
state = """()=>JSON.stringify({scope,selected,hidden:[...hidden],history,body,cut,labels,explode,yaw,pitch,zoom,pan,presentation,query:$('search').value,tab:document.querySelector('main').dataset.mobileTab})"""
with sync_playwright() as runtime:
    browser = runtime.chromium.launch(executable_path=os.getenv('CHROMIUM', '/usr/bin/chromium'),
                                      args=['--enable-unsafe-swiftshader'])
    for profile, width in [('trax-lt-awd', 390), ('rs', 1280), ('model-t', 360)]:
        page = browser.new_page(viewport={'width':width,'height':844},has_touch=width<500)
        page.set_default_timeout(60000)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto(url+'?vehicle='+profile+'&view=showroom')
        page.evaluate("()=>{hidden.add(2);history.push(2);zoom=1.2;pan=[8,10];$('search').value='door';ui()}")
        before = page.evaluate(state)
        page.click('#howTo')
        assert page.locator('#guide').is_visible()
        assert ('simulated readings' in page.inner_text('#guideHome')) == (profile!='model-t')
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth && $('guide').scrollWidth<=$('guide').clientWidth")
        page.locator('#guideTopics summary').first.click()
        page.click('#guideStart')
        page.wait_for_function('!raf')
        assert page.is_visible('#guideScene #gpuCanvas' if page.evaluate('!!gfxActive()') else '#guideScene #c')
        assert not page.is_visible('#vehicleWire')
        if os.getenv('SCREEN_DIR'):
            page.screenshot(path=os.path.join(os.environ['SCREEN_DIR'],profile+'-guide.png'))
        page.click('#guideTools button')
        assert page.evaluate('presentation.left || presentation.right')
        page.click('#guideNext')
        assert page.evaluate("presentation.mode==='bay' && presentation.hood")
        page.click('#guideNext')
        page.locator('#guideTools input').press('Home')
        assert page.evaluate('explode===0')
        page.click('#guideNext')
        if page.evaluate('!!gfxActive()'):
            page.locator('#guideTools input').press('End')
            assert page.evaluate('gfx.pose && gfx.angle===719')
        page.click('#guideNext')
        assert page.evaluate("isolated.has(selected) && visible(parts[selected])")
        page.click('#guideTools button')
        assert page.evaluate('isolated===null')
        page.click('#guidePrev')
        page.click('#guideNext')
        page.click('#guideNext')
        page.wait_for_selector('#view #stage',state='attached')
        assert page.evaluate(state)==before
        page.click('#diagnoseNav')
        page.click('#issueLaunch')
        page.fill('#issueSearch','oil')
        page.click('#howTo')
        page.click('#guideStart')
        page.keyboard.press('Escape')
        page.wait_for_selector('#view #stage',state='attached')
        assert page.is_visible('#issueLibrary') and page.input_value('#issueSearch')=='oil'
        assert not errors, errors
        print(profile,width,'passed',flush=True)
        page.close()
    browser.close()
