"""Check vehicle context on mobile and desktop, with and without WebGL."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 for key,width in [('rs',1320),('escape20-awd',390)]:
  b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader' if width>500 else '--disable-webgl'])
  p=b.new_page(viewport={'width':width,'height':840},reduced_motion='reduce',service_workers='block')
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_default_timeout(15000)
  p.goto(os.getenv('EXPLORER_URL','http://localhost:8449/')+'?vehicle='+key)
  if width<500:p.click('#mobileNav [data-mobile-tab=parts]')
  p.fill('#search','wrist pin')
  p.locator('#parts .item').first.click()
  assert p.is_visible('#wireMap') and 'wrist pin' in p.inner_text('#wireName')
  state='JSON.stringify([scope,selected,yaw,pitch,pan,zoom,explode,cut,isolated,[...hidden]])'
  before=p.evaluate(state)
  p.click('#wireFold')
  assert not p.is_visible('#wireMap')
  p.click('#wireFold')
  p.click('#wireExpand')
  assert p.is_visible('#stage #wireMap')
  p.wait_for_timeout(300)
  def pixels():return p.evaluate("$('wireMap').toDataURL()")
  start=pixels()
  p.click('.wireViews button:text("Top")')
  p.wait_for_timeout(180)
  assert pixels()!=start
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  p.click('#wireExpand')
  assert p.is_visible('#locatorDock #wireMap') and p.evaluate(state)==before
  p.locator('#parts .item').nth(1).click()
  assert p.evaluate("$('wireName').textContent===parts[selected].name")
  if width<500:p.click('#mobileNav [data-mobile-tab=model]')
  p.click('#wireQuick')
  p.keyboard.press('Escape')
  assert not p.is_visible('#stage #wireMap')
  p.evaluate('reset()')
  assert not p.is_visible('#wireQuick') and not p.is_visible('#partLocator')
  assert not errors,errors
  print(key,'locator passed',flush=True)
  b.close()
