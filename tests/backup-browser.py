"""Exercise migration in a private, empty browser context."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--disable-webgl'])
    page=browser.new_page(service_workers='block')
    page.goto(os.getenv('EXPLORER_URL','http://127.0.0.1:8152/'))
    page.evaluate("""()=>{
      const id=crypto.randomUUID(),suffix=':garage:'+id;
      const put=(k,v)=>localStorage.setItem(k,JSON.stringify(v));
      put(garagePrefix+id,{id,name:'Focus RS',profile:'rs',alias:'Test'});
      put(entryPrefix+id+':'+crypto.randomUUID(),{at:42,text:'preserve me'});
      put(serviceStorageKey('rs')+suffix,{schema:1,profileId:'rs',entries:[]});
      put(caseStorageKey('rs')+suffix,{cases:[{id:'case',profileId:'rs',title:'example',tests:[]}]});
      localStorage.setItem(removedPrefix+id,'1');
      put('unrelated',true);
      const backup=exportGarage(),data=JSON.parse(backup);
      if(data.entries.length!==5)throw Error(backup);
      for(const [k] of data.entries)localStorage.removeItem(k);
      restoreGarage(backup,()=>false);
      if(garageRead(id,true))throw Error('Canceled import wrote records');
      for(const pair of [['unrelated','0'],data.entries[0]]){
        let rejected=false;
        try{restoreGarage(JSON.stringify({...data,entries:[...data.entries,pair]}),()=>true)}catch{rejected=true}
        if(!rejected||garageRead(id,true))throw Error('invalid import');
      }
      restoreGarage(backup,()=>true);
      if(garageRead(id)||!garageRead(id,true)||data.entries.some(([k,v])=>localStorage.getItem(k)!==v))throw Error('round trip');
      put(garagePrefix+id,{id,alias:'changed',name:'Focus RS',profile:'rs'});
      try{restoreGarage(backup,()=>true);throw Error('accepted conflict')}catch(e){if(!e.message.includes('Conflicting'))throw e}
      if(garageRead(id,true).alias!=='changed')throw Error('overwrite');
    }""")
    browser.close()
    print('Garage backup, cancellation, malformed input, restore and conflict checks passed')
