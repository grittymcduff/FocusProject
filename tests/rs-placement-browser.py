"""Road RS handedness in vehicle and screen coordinates, including exploded parts."""
import os
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
    p=b.new_page(viewport={'width':1280,'height':900},service_workers='block')
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(os.getenv('EXPLORER_URL','http://localhost:8231/')+'?vehicle=rs&view=transmission')
    p.wait_for_timeout(800)
    assert 'Partial coverage' in p.text_content('#modelAudit')
    assert 'Bore' in p.text_content('#modelAudit')
    print(p.evaluate("[scope,selected,yaw,pitch,origin,scale,parts.filter(visible).length]"))
    p.locator('#stage').screenshot(path='/tmp/rs-side.png')
    assert p.evaluate("""()=>{
      const find=n=>parts.find(p=>p.name===n), box=find('MMT6 manual transaxle'),shaft=find('Transmission input shaft');
      const crank=find('Crankshaft • main axis'), left=find('Front left wheel / tire');
      if(selected!==box.id||!visible(box)||pos(box)[0]>=0||pos(find('Timing cover'))[0]<=0)return false;
      if(pos(find('Steering wheel rim'))[0]>=0||pos(left)[0]>=pos(box)[0])return false;
      for(const i of [1,2])if(Math.abs(pos(crank)[i]-pos(shaft)[i])>1e-6)return false;
      const screen=p=>project(pos(p))[0];
      if(screen(box)>=screen(crank)||screen(left)>=screen(box))return false;
      const gears=parts.filter(p=>/^Gear pair|^Transmission (input|output)|^Clutch |^MMT6|^Front differential/.test(p.name));
      return gears.length===19&&gears.every(p=>p.p[0]<0&&p.e[0]<=0&&p.m.v.every(v=>vertex(p,v)[0]<0));
    }"""
    ),errors
    p.evaluate("$('visBay').click()")
    assert p.evaluate("project(pos(parts.find(p=>p.name==='MMT6 manual transaxle')))[0]>project(pos(parts.find(p=>p.name==='Timing cover')))[0]")
    p.evaluate("$('visUnder').click()")
    assert p.evaluate("visible(parts.find(p=>p.name==='MMT6 manual transaxle'))")
    p.evaluate("setScope('drive')")
    assert p.evaluate("parts.filter(p=>p.roadDrive).every(visible)")
    assert not errors,errors
    print('RS gearbox side, input axis, front view, underbody and drivetrain passed')
    b.close()
