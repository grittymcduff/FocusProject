"""Regression for the low three-quarter wireframe view and assembled corner locations."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    for vehicle,width in [('rs',1370),('escape15-fwd',1370),('escape20-awd',390)]:
        b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-webgl' if width<500 else '--enable-unsafe-swiftshader'])
        p=b.new_page(viewport={'width':width,'height':840},reduced_motion='reduce',service_workers='block')
        p.set_default_timeout(30000)
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(os.getenv('EXPLORER_URL','http://localhost:8541/')+'?vehicle='+vehicle+'&view=chassis')
        assert p.evaluate("scope==='vehicle'&&!cut&&pitch===.12")
        p.wait_for_function('mainWire&&!raf')
        assert p.evaluate('explode===0&&parts.filter(p=>visible(p)&&p.name.endsWith("coil spring")).length===4')
        assert p.evaluate('modelAudit().checks.every(c=>c.ok)')
        assert 'unverified' in p.inner_text('#layoutNotice')
        p.locator('#stage').screenshot(path='/tmp/chassis-'+vehicle+'.png')
        snap="parts.filter(p=>visible(p)&&p.g==='susp').map(p=>[p.id,...pos(p)])"
        before=p.evaluate(snap)
        p.click('#wireToggle')
        p.wait_for_function('!mainWire&&!raf')
        assert p.evaluate(snap)==before
        p.click('#wireToggle')
        p.evaluate("()=>{yaw=1.57;pitch=0;render()}")
        p.wait_for_function('mainWire&&!raf')
        p.locator('#stage').screenshot(path='/tmp/chassis-side-'+vehicle+'.png')
        assert p.evaluate(snap)==before and not errors,errors
        print(vehicle,'wire, rotation, assembled mounts passed',flush=True)
        b.close()
