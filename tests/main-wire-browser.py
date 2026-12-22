"""Rotate and pick through the working model's vehicle outline in both renderers."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 for key,width in [('rs',1366),('escape20-awd',390)]:
  b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader' if width>500 else '--disable-webgl'])
  p=b.new_page(viewport={'width':width,'height':850},reduced_motion='reduce',service_workers='block')
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_default_timeout(25000)
  p.goto(os.getenv('EXPLORER_URL','http://localhost:8502/')+'?vehicle='+key)
  def frame():
   p.evaluate('()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(true))))')
  frame()
  assert p.evaluate("mainWire&&explode===0&&getComputedStyle($('vehicleWire')).pointerEvents==='none'")
  assert p.evaluate('!!gfxActive()')==(width>500)
  def wire():return p.evaluate("$('vehicleWire').toDataURL()")
  start=wire()
  p.locator('#stage').screenshot(path='/tmp/main-wire-'+key+'.png')
  rect=p.locator('#c').bounding_box()
  x,y=rect['x']+rect['width']/2,rect['y']+rect['height']/2
  p.mouse.move(x,y);p.mouse.down();p.mouse.move(x-45,y+20,steps=3);p.mouse.up()
  frame()
  assert start!=wire()
  for name in ['Piston 1 • wrist pin','Piston 2 • wrist pin']:
   p.evaluate("""name=>{
    const part=parts.find(p=>p.name===name);
    isolated=new Set([part.id]);select(null);
   }""",name)
   frame()
   xy=p.evaluate("project(pos(parts[[...isolated][0]]))")
   p.mouse.click(rect['x']+xy[0],rect['y']+xy[1])
   frame()
   assert p.evaluate('parts[selected]?.name')==name,(name,xy,errors)
  p.evaluate("zoom=3;render()");frame()
  assert p.evaluate('Math.abs(project(pos(parts[selected]))[0]-W/2)<1')
  for enabled in [False,True]:
   p.click('#wireToggle');frame()
   assert p.is_visible('#vehicleWire')==enabled
   assert p.evaluate('parts[selected].name')==name
   assert p.evaluate('mountedEngine(parts[selected])')==enabled
  assert not errors,errors
  print(key,'main wireframe, picking, rotation, zoom and toggle passed',flush=True)
  b.close()
