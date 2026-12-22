"""Local image overlay, part picking, motion and privacy on desktop and phone."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
url=os.getenv('EXPLORER_URL','http://localhost:8431/')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
 for key,width in [('rs',1280),('escape20-awd',390)]:
  p=b.new_page(viewport={'width':width,'height':884},service_workers='block',reduced_motion='reduce')
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(url+'?vehicle='+key+'&view=bay')
  p.set_default_timeout(16000)
  p.click("#photoCompare")
  if width<500:p.click('#mobileNav [data-mobile-tab=controls]')
  panel=p.locator('#visualPanel .referenceViewer')
  assert panel.locator('summary').is_visible()
  f=panel.locator('input[type=file]')
  requests=[]
  p.on('request',lambda r:requests.append(r.url))
  f.set_input_files(str(Path(__file__).resolve().parents[1]/'dial-192.png'))
  overlay=p.locator('#stage .refImage')
  p.wait_for_function("document.querySelector('#stage .refImage').width===192")
  panel.get_by_label('Photo opacity').press('End')
  assert overlay.evaluate("e=>e.style.opacity==='1'")
  panel.get_by_text('Reset alignment').click()
  panel.get_by_text('Frame engine bay').click()
  assert overlay.is_visible() and overlay.evaluate("e=>getComputedStyle(e).pointerEvents==='none'&&e.style.opacity==='0.48'")
  assert p.evaluate('!!gfxActive()&&assemblyReport.checks.every(c=>c.ok)')
  if key=='rs':
   assert p.evaluate("""()=>{
    const pose=n=>enginePose(parts.find(p=>p.name===n),180,true);
    return Math.abs(pose('Gear pair 1 • output').a+Math.PI/3.23)<1e-7 &&
     Math.hypot(...pose('Cam sprocket I tooth 1').d)>.4;
   }""")
  if width<500:p.click('#mobileNav [data-mobile-tab=controls]')
  panel.locator('summary').click()
  overlay.wait_for(state='hidden')
  panel.locator('summary').click()
  panel.get_by_text('Remove photo').click()
  assert overlay.evaluate('e=>e.hidden&&e.width===1')
  f.set_input_files({'name':'bad.png','mimeType':'image/png','buffer':b'bad'})
  panel.get_by_text('Could not read',exact=False).wait_for()
  assert not errors and not requests,(errors,requests)
  print(key,'photo comparison and motion passed',flush=True)
  p.close()
 for key,count in [('trax-lt-awd',9),('f150',10),('f150-2020',7)]:
  p=b.new_page(service_workers='block',reduced_motion='reduce')
  p.goto(url+'?vehicle='+key+'&view=bay')
  assert p.locator('#servicePoints option').count()==count+1
  assert p.evaluate('''()=>{
   const menu=$('servicePoints');
   for(let i=1;i<menu.options.length;i++){
    menu.selectedIndex=i;
    const id=Number(menu.value);
    menu.onchange();
    if(selected!==id||!visible(parts[id]))return false;
   }
   return assemblyReport.checks.every(c=>c.ok);
  }'''),key
  p.evaluate("select(null)")
  p.locator('#stage').screenshot(path='/tmp/'+key+'-v18.png')
  p.close()
  print(key,'landmarks passed',flush=True)
 b.close()
