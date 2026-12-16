"""Review mixed records for one vehicle without modifying them."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader'])
    p=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce',service_workers='block')
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(os.getenv('EXPLORER_URL','http://127.0.0.1:8152/'))
    before=p.evaluate("""()=>{
      const put=(k,v)=>localStorage.setItem(k,JSON.stringify(v));
      for(const alias of ['Alpha','Bravo']){
       const id=crypto.randomUUID(),suffix=':garage:'+id;
       put(garagePrefix+id,{id,name:'Focus RS',profile:'rs',alias});
       for(let i=0;i<16;i++)put(entryPrefix+id+':'+crypto.randomUUID(),{at:Date.now()-i*1000,text:alias+' observation '+i});
       put(serviceStorageKey('rs')+suffix,{schema:1,profileId:'rs',entries:[{id:'x',date:'2025-10-01',title:'Inspection',type:'Inspection',mileage:123,due:456,cents:2490,notes:alias+' service'}]});
       put(caseStorageKey('rs')+suffix,{cases:[{id:'c',title:'Investigation',profileId:'rs',status:'Resolved',updated:'2025-09-01T12:00:00Z',symptoms:'Simulated CSV',tests:[{name:'Reading',state:'Completed',note:alias+' P0171'}]}]});
      }
      return exportGarage()
    }""")
    p.click('#garageLaunch')
    p.click('#fleet > summary')
    assert p.locator('#fleetRows details').count()==2
    alpha=p.locator('#fleetRows details').filter(has_text='Alpha')
    alpha.locator('summary').click()
    alpha.locator('input').first.fill('400')
    alpha.locator('input').last.fill('28')
    assert '2.0 weeks' in alpha.inner_text() and 'Bravo' not in alpha.inner_text()
    p.click('#fleet > summary')
    p.locator('#savedCars button').filter(has_text='Alpha').click()
    p.fill('#healthMiles','400')
    assert '56 mi remaining' in p.inner_text('#healthDashboard')
    p.fill('#healthMiles','456')
    assert '1 of 1 reminder thresholds reached' in p.inner_text('#healthDashboard')
    p.click('#ownerHistory > summary')
    panel=p.locator('#ownerHistory')
    panel.get_by_text('Showing 15 of 18',exact=True).wait_for()
    panel.get_by_text('Show more',exact=True).click()
    assert '18 of 18' in panel.inner_text() and 'Bravo' not in panel.text_content()
    p.fill('#historyQuery','p0171')
    assert '1 of 1' in panel.inner_text()
    p.select_option('#historyKind','Mentions simulation')
    panel.locator('details summary').click()
    assert 'Alpha P0171' in panel.inner_text()
    p.select_option('#historyKind','Service')
    assert 'No matching' in panel.inner_text()
    p.fill('#historyQuery','')
    panel.locator('details summary').click()
    assert '$24.90' in panel.inner_text()
    assert p.evaluate("exportGarage()")==before and not errors,errors
    print('History search, filters, pagination, case notes, costs and vehicle isolation passed')
    b.close()
