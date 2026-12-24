'use strict';
const $=id=>document.getElementById(id),desk=$('desk'),team=location.pathname.startsWith('/team/');
const practice=!team&&new URLSearchParams(location.search).get('practice')==='1';
const sandbox={cars:[],entries:[]};
const stages=['Open','Investigating','Awaiting follow-up','Closed'];
const vehicleKey='explorer-car-v1:',entryKey='explorer-entry-v1:',removed='explorer-removed-v1:';
const uuid=()=>crypto.randomUUID(),date=t=>new Date(t).toLocaleString();
let profiles={},cars=[],entries=[],user,dirty=false,filter='',search='',view='Technician',saving=false;
function el(tag,text,cls){
 const n=document.createElement(tag);
 if(text!=null)n.textContent=text;
 if(cls)n.className=cls;
 return n;
}
function box(cls,...nodes){const n=el('div',null,cls);n.append(...nodes);return n}
function btn(title,fn,cls){
 const b=el('button',title,cls);b.type='button';b.onclick=()=>run(fn);return b;
}
function link(title,url){
 const a=el('a',title);a.href=url;a.target='_blank';a.rel='noopener noreferrer';return a;
}
function notify(s=''){$('message').textContent=s}
async function run(fn){
 try{notify();await fn()}catch(e){notify(e.message||'Unable to complete request. Check storage or connection.')}
}
function fold(title,...children){const d=el('details');d.append(el('summary',title),...children);return d}
function field(title,id,type='text',value=''){
 const l=el('label',title),n=el(Array.isArray(type)?'select':type==='textarea'?'textarea':'input');
 if(Array.isArray(type))for(const v of type)n.add(new Option(v,v));
 else if(type!=='textarea')n.type=type;
 n.id=id;n.name=id;n.maxLength=type==='textarea'?2000:100;
 if(type==='number'){n.min=0;n.step='any'}
 if(value!==''||!Array.isArray(type))n.value=value;
 l.append(n);return l;
}
const val=id=>$(id).value.trim();
function required(id){
 if(!val(id)||!$(id).checkValidity()){$(id).focus();throw Error('Check '+$(id).parentElement.firstChild.textContent)}
 return val(id);
}
function reset(...nodes){$("paper").replaceChildren();desk.replaceChildren(...nodes);window.scrollTo(0,0);dirty=false;notify()}
function leave(){return !dirty||confirm('Discard unsaved changes on this page?')}
window.onbeforeunload=e=>{if(dirty){e.preventDefault();e.returnValue=''}};
desk.oninput=e=>{if(e.target.closest('[data-edit]'))dirty=true};
const edit=(...nodes)=>{const n=el('section');n.dataset.edit='';n.append(...nodes);return n};
const label=c=>[c.alias,c.name,'#'+c.id.slice(0,6)].filter(Boolean).join(' · ');
async function api(path,body){
 const res=await fetch('/api/'+path,{method:body?'POST':'GET',headers:{'Content-Type':'application/json','X-Pilot':'1'},body:body?JSON.stringify(body):undefined,cache:'no-store'});
 const data=await res.json();
 if(!res.ok)throw Error(data.error||'Request failed');
 return data;
}
function localState(){
 const cars=[],entries=[];
 for(const key of Object.keys(localStorage)){
  if(key.startsWith(vehicleKey)){
   const id=key.slice(vehicleKey.length);
   if(localStorage.getItem(removed+id))continue;
   const c=JSON.parse(localStorage.getItem(key));
   if(c.id===id&&typeof c.name==='string')cars.push(c);
  }else if(key.startsWith(entryKey)){
   const [car,id]=key.slice(entryKey.length).split(':');
   const r=JSON.parse(localStorage.getItem(key));
   if(!['sample','demo','csvDemo'].includes(r.origin))entries.push({...r,car,id});
  }
 }
 return {cars,entries};
}
async function read(){
 const data=practice?sandbox:team?await api('state'):localState();
 cars=data.cars;entries=data.entries.sort((a,b)=>b.at-a.at);
}
function orders(){
 const grouped=new Map();
 for(const r of entries){
  if(!r.workOrder||!cars.some(c=>c.id===r.car))continue;
  const key=r.car+'/'+r.workOrder.id;
  if(!grouped.has(key))grouped.set(key,[]);
  grouped.get(key).push(r);
 }
 return [...grouped.values()].map(rows=>{
  rows.sort((a,b)=>b.workOrder.rev-a.workOrder.rev);
  const last=rows[0],o=last.workOrder,car=cars.find(c=>c.id===last.car);
  return {car,rows,id:o.id,rev:o.rev,stage:o.stage,at:last.at,
   conflict:new Set(rows.map(r=>r.workOrder.rev)).size!==rows.length,
   info:Object.assign({},...rows.slice().reverse().map(r=>r.pilot||{}))};
 }).sort((a,b)=>b.at-a.at);
}
function latest(id,car){return orders().find(o=>o.id===id&&o.car.id===car.id)}
function saveLocal(payload){
 const {car,entry}=payload;
 if(!entry){
  if(localStorage.getItem(vehicleKey+car.id))throw Error('Duplicate vehicle identity.');
  localStorage.setItem(vehicleKey+car.id,JSON.stringify(car));return;
 }
 const state=localState(),saved=state.cars.find(c=>c.id===car.id);
 if(!saved||JSON.stringify(saved)!==JSON.stringify(car))throw Error('Vehicle changed. Reopen this vehicle.');
 const rows=state.entries.filter(r=>r.car===car.id&&r.workOrder?.id===entry.workOrder.id);
 if(rows.length!==entry.workOrder.rev-1||rows.some(r=>r.workOrder.rev>=entry.workOrder.rev))throw Error('Order changed. Copy your notes and reload before saving.');
 localStorage.setItem(entryKey+car.id+':'+entry.id,JSON.stringify(entry));
}
async function write(payload){
 if(saving)throw Error('A save is already in progress.');
 saving=true;
 try{
  if(practice){if(payload.entry)sandbox.entries.push(payload.entry);else sandbox.cars.push(payload.car)}
  else if(team)await api('write',payload);
  else if(navigator.locks)await navigator.locks.request('pilot-orders',()=>saveLocal(payload));
  else saveLocal(payload);
  dirty=false;await read();
 }finally{saving=false}
}
function download(name,text){
 const a=el('a');a.download=name;a.href=URL.createObjectURL(new Blob([text],{type:'application/json'}));a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000);
}
async function board(){
 if(!leave())return;
 await read();
 const all=orders(),list=el('div'),stats=box('stats'),toolbar=box('bar');
 const title=el('h1','Service desk','grow');
 reset(box('bar',title,btn('Refresh',board),...(user?.role==='reviewer'?[]:[btn('+ New intake',()=>intake(),'primary')])),
  el('p',cars.length+' vehicles · '+all.filter(o=>o.stage!=='Closed').length+' active orders · All makes','muted'),stats,toolbar,list);
 const find=field('Find an order','search','search',search);
 find.className='grow';find.lastChild.placeholder='Vehicle, order, concern or technician';
 const roles=field('Workspace','view',['Technician','Advisor'],view);
 toolbar.append(find,roles,btn('All stages',()=>{filter='';draw()}));
 function draw(){
  list.replaceChildren();stats.replaceChildren();
  for(const stage of stages){
   const b=btn(stage,()=>{filter=filter===stage?'':stage;draw()});
   b.prepend(el('span',all.filter(o=>o.stage===stage).length,'number'));
   b.setAttribute('aria-pressed',filter===stage);stats.append(b);
  }
  for(const o of all){
   const i=o.info,concern=i.concern||o.rows.at(-1).text.split('\n')[1]||'Journal order';
   if((filter&&filter!==o.stage)||![label(o.car),i.tech,i.ro,o.id,concern].join(' ').toLowerCase().includes(search.toLowerCase()))continue;
   list.append(box('row',box('',el('small',(i.ro||'#'+o.id.slice(0,8))+' · '+o.stage+' · '+date(o.at)),el('h3',label(o.car)),el('p',concern),el('small',o.conflict?'Conflicting revisions • review required':view==='Advisor'?i.next||'Follow-up not recorded':i.tech||'Unassigned')),btn('Open order',()=>order(o))));
  }
  if(!list.childElementCount)list.append(el('p',all.length?'No matching orders. Try another stage or search.':'Start a new intake or open a saved garage vehicle.','notice'));
 }
 find.lastChild.oninput=e=>{search=e.target.value;draw()};
 roles.lastChild.onchange=e=>{view=e.target.value;draw()};draw();
 const roster=fold('Vehicles · '+cars.length);
 for(const c of cars)roster.append(box('bar',el('span',label(c),'grow'),...(user?.role==='reviewer'?[]:[btn('New order',()=>intake(c))]),...garageLinks(c)));
 desk.append(roster,metrics(all),el('p','Use de-identified pilot records. Verify vehicle, evidence and permissions before service. Views are presentation choices.','muted'));
 if(!team&&!practice)desk.append(box('bar',link('My Garage • VIN lookup and backups','index.html#pilot-intake'),link('Try a practice order','pilot.html?practice=1')));
 if(practice)desk.prepend(el('p','SIMULATION · Practice changes disappear on reload. No garage access.','notice'));
}
function garageLinks(c){
 if(team||practice)return [];
 const url='index.html?garage='+encodeURIComponent(c.id)+(c.profile?'&vehicle='+encodeURIComponent(c.profile):'');
 return [link('Garage & diagnostics',url+'#pilot-record'),...(c.profile?[link('3D workshop',url)]:[])];
}
function intake(selected){
 const pick=field('Vehicle','car',['New vehicle']),create=box('grid',field('Year, make and model','name'),field('Nickname or unit','alias'),field('Powertrain','power',['unknown','gas','hybrid','diesel','electric','other']));
 for(const c of cars)pick.lastChild.add(new Option(label(c),c.id));
 const catalog=field('Exact workshop match','profile',['Custom · no model']);
 for(const p of Object.values(profiles))catalog.lastChild.add(new Option(p.name,p.id));
 create.prepend(catalog);
 const form=edit(pick,create,box('grid',field('Repair order reference','ro'),field('Assigned technician','tech'),field('Odometer','mileage','number'),field('Units','units',['mi','km'])),field('Reported concern','concern','textarea'),field('Next contact or follow-up','next'));
 const evidence=field('Attach a saved journal entry','attach',['None']);
 form.append(evidence,box('bar',btn('Open work order',submit,'primary')));
 reset(box('bar',btn('← Service desk',board),el('h1','Vehicle intake')),el('p','Confirm the configuration in person. Use a unit number instead of personal details or a VIN.','muted'),form);
 function refresh(){
  create.hidden=cars.some(c=>c.id===val('car'));
  evidence.lastChild.length=1;
  for(const r of entries.filter(r=>r.car===val('car')&&!r.workOrder))evidence.lastChild.add(new Option(date(r.at)+' · '+r.text.slice(0,70),r.id));
  evidence.hidden=evidence.lastChild.length===1;
 }
 if(selected)$('car').value=selected.id;
 $('car').onchange=refresh;refresh();
 $('profile').onchange=()=>{
  const p=profiles[val('profile')];
  $('name').value=p?.name||'';$('name').readOnly=!!p;$('power').parentNode.hidden=!!p;
 };
 async function submit(){
  const concern=required('concern'),ro=val('ro');
  if(ro&&orders().some(o=>o.info.ro?.toLowerCase()===ro.toLowerCase()))throw Error('That order reference already exists.');
  if(!$('mileage').checkValidity())throw Error('Check the odometer.');
  let car=cars.find(c=>c.id===val('car'));
  const r=entries.find(r=>r.id===val('attach')&&r.car===car?.id&&!r.workOrder);
  if(!car){
   const name=required('name'),profile=profiles[val('profile')]?.id||null;
   if(!/^\d{4} .+ .+/.test(name)||/\b[A-HJ-NPR-Z0-9]{17}\b/i.test(name))throw Error('Enter year, make and model without a VIN.');
   car={id:uuid(),name,alias:val('alias'),profile,powertrain:profile?'unknown':val('power')};
   if(cars.some(c=>c.name===name&&c.alias===car.alias)&&!confirm('Same name and nickname already exist. Create a separate vehicle?'))return;
   await write({car});
   $('car').add(new Option(label(car),car.id));$('car').value=car.id;refresh();dirty=true;
  }
  await append({car,id:uuid(),rev:0},'Open',{concern,ro,tech:val('tech'),mileage:val('mileage'),units:val('units'),next:val('next')},r);
 }
}
const captions={concern:'Concern',ro:'Reference',tech:'Technician',mileage:'Odometer',next:'Next step',note:'Update',owner:'Owner explanation',finding:'Inspection',area:'Area',observed:'Observation',code:'Code',module:'Module',when:'Capture time',frame:'Freeze frame',adapter:'Adapter / firmware',platform:'Vehicle market / browser / OS',reference:'Independent tool or source',check:'Scanner review',difference:'Comparison notes',paired:'Paired tool observations',outcome:'Review',before:'Baseline minutes',after:'Pilot minutes',result:'Confirmed outcome',source:'Evidence source',verification:'Reference review'};
async function append(o,stage,data,attachment){
 const workOrder={id:o.id,rev:o.rev+1,stage};
 const lines=[(practice?'SIMULATION · ':'')+'Work order #'+o.id.slice(0,8)+' · '+stage+' · Update '+workOrder.rev];
 for(const [k,v] of Object.entries(data)){
  if(captions[k]&&v)lines.push(captions[k]+' · '+v+(k==='mileage'?' '+data.units:''));
 }
 if(data.photo)lines.push('Inspection photo attached • view in Pilot');
 if(attachment){
  workOrder.evidenceId=attachment.id;
  if(Array.isArray(attachment.held))workOrder.held=attachment.held;
  lines.push('Journal evidence · '+(attachment.origin||'Unknown source')+' · '+date(attachment.at),attachment.text);
 }
 const c=o.car,power=/\b(Tesla|Nissan Ariya)\b/i.test(c.name)?'electric':c.powertrain||'unknown';
 const entry={id:uuid(),car:c.id,workOrder,pilot:data,origin:'manual',at:Date.now(),configuration:(c.profile||'custom')+':'+power,text:lines.join('\n')};
 await write({car:c,entry});
 order(latest(o.id,c));notify('Saved update '+workOrder.rev+'.');
}
function image(uri){
 const img=el('img');img.alt='Inspection evidence';
 if(typeof uri==='string'&&uri.startsWith('data:image/jpeg;base64,'))img.src=uri;
 return img;
}
async function photo(file){
 if(!file)return '';
 if(!['image/jpeg','image/png','image/webp'].includes(file.type)||file.size>8000000)throw Error('Choose a JPEG, PNG or WebP under 8 MB.');
 const bitmap=await createImageBitmap(file),canvas=el('canvas'),factor=Math.min(1,900/Math.max(bitmap.width,bitmap.height));
 canvas.width=Math.max(1,Math.round(bitmap.width*factor));canvas.height=Math.max(1,Math.round(bitmap.height*factor));
 canvas.getContext('2d').drawImage(bitmap,0,0,canvas.width,canvas.height);bitmap.close();
 const data=canvas.toDataURL('image/jpeg',.76);
 if(data.length>500000)throw Error('Use a smaller inspection image.');
 return data;
}
// A paired worksheet is not a protocol decoder. The operator aligns measurements.
function comparePairs(text){
 const {headers,data}=parseCSV(text,true);
 const expected=['Sample','Channel','Unit','Scanner','Reference','Source'];
 if(headers.join('|')!==expected.join('|')||data.length>1000)throw Error('Use the six template columns in order with 1–1000 rows.');
 const groups=new Map(),seen=new Set();
 for(const [sample,channel,unit,a,b,source] of data){
  if(source!==(practice?'Simulation':'Observed'))throw Error('Check the source. Practice accepts Simulation and regular orders require Observed.');
  if(!/^\d{1,8}$/.test(sample)||!channel||channel.length>48||!unit||unit.length>16)throw Error('Check sample, channel and unit.');
  const row=JSON.stringify([Number(sample),channel.toLowerCase()]);
  if(seen.has(row))throw Error('Duplicate sample and channel.');
  seen.add(row);
  const g=groups.get(channel)||{unit,n:0,gaps:0,total:0,max:0};
  if(g.unit!==unit)throw Error('Separate channels with different units.');
  groups.set(channel,g);
  if(groups.size>12)throw Error('Compare up to 12 channels at a time.');
  if([a,b].some(v=>v!==''&&!/^[+-]?(?:\d+\.?\d*|\.\d+)$/.test(v)))throw Error('Use decimal readings or leave gaps blank.');
  if(!a||!b){g.gaps++;continue}
  const delta=Math.abs(Number(a)-Number(b));
  if(!Number.isFinite(g.total+delta))throw Error('Invalid reading range.');
  g.n++;g.total+=delta;g.max=Math.max(g.max,delta);
 }
 const fmt=v=>Number(v.toPrecision(5));
 return [...groups].map(([name,g])=>name+' ('+g.unit+') · '+g.n+' pairs · '+g.gaps+' gaps'+(g.n?' · mean absolute difference '+fmt(g.total/g.n)+' · maximum '+fmt(g.max):' · no comparison')).join('\n');
}
function comparisonFields(form){
 const upload=field('Paired CSV worksheet (optional)','pairs','file');
 const help=fold('Worksheet format',el('p','Align simultaneous readings from both tools in the same unit and confirm vehicle identity first. Keep the six columns in this order. Use whole sample numbers. Leave missing measurements blank. Up to 1,000 rows.'),
  el('pre','Sample,Channel,Unit,Scanner,Reference,Source'),el('p','Required Source for this workspace · '+(practice?'Simulation':'Observed')+'. The label is supplied by you and cannot verify a physical connection.'));
 const output=el('pre','','muted');
 form.append(help,upload,output);
 const input=upload.lastChild;
 input.accept='.csv,.tsv';let token=0;
 input.onchange=async()=>{
  const seq=++token,file=input.files[0];
  output.textContent='';input.dataset.summary='';input.setCustomValidity('');
  if(!file)return;
  input.setCustomValidity('Wait for the comparison.');
  try{
   if(file.size>500000)throw Error('Use a worksheet under 500 KB.');
   const data=await file.text();
   if(seq!==token||!input.isConnected)return;
   const summary=comparePairs(data);
   input.dataset.summary=summary;input.setCustomValidity('');
   output.textContent=summary+'\nNo pass threshold inferred. Record the independent review below.';
  }catch(e){
   if(seq!==token)return;
   input.setCustomValidity(e.message);output.textContent=e.message;
  }
 };
}

function order(o){
 const {info:i,car:c}=o;
 const heading=el('h1',i.ro||'Order #'+o.id.slice(0,8));
 const actions=box('bar',btn('← Service desk',board),...garageLinks(c));
 const history=el('section'),left=box(''),right=box('');
 const caution=[...new Set(o.rows.flatMap(r=>r.workOrder.held||[]))];
 reset(actions,heading,el('h2',label(c)),box('bar',el('span',o.stage,'badge'),el('small',(i.tech||'Unassigned')+' · '+o.rev+(o.rev===1?' update':' updates'))),
  el('p',i.concern||o.rows.at(-1).text.split('\n')[1]||'See history'),box('columns',left,right));
 if(caution.length)left.append(el('p','Verify scanner status before ranking · '+caution.join(', '),'notice'));
 const preview=el('div');
 history.append(el('h2','Order history'));
 for(const r of o.rows){
  const row=fold('#'+r.workOrder.rev+' · '+r.workOrder.stage+' · '+date(r.at)+(r.actor?' · '+r.actor:''),el('pre',r.text));
  if(r.pilot?.photo)row.append(image(r.pilot.photo));
  history.append(row);
 }
 history.children[1].open=true;
 function report(owner){
  const paper=$('paper');paper.replaceChildren(el('strong',practice?'SIMULATION • Fictional training data':'Saved evidence • Verify before use'),el('h2',owner?'Vehicle owner summary':'Technician handoff'),el('p',label(c)),el('p',(i.ro||o.id.slice(0,8))+' · '+o.stage+' · '+date(o.at)));
  if(caution.length)paper.append(el('p','Confirm current scanner status · '+caution.join(', ')));
  if(owner){
   paper.append(el('p','Reported concern · '+(i.concern||'See service advisor')));
   for(const r of [...o.rows].reverse()){
    if(r.pilot?.owner)paper.append(el('p',date(r.at)+' · '+r.pilot.owner));
   }
   paper.append(el('p','Next step · '+(i.next||'Confirm follow-up with the shop.')),el('p','This summary omits internal notes and photographs. Ask for the complete record and verification before authorizing repairs.'));
  }else for(const r of [...o.rows].reverse()){
   paper.append(el('pre',date(r.at)+' · '+(r.actor||'Local entry')+'\n'+r.text));
   if(r.pilot?.photo)paper.append(image(r.pilot.photo));
  }
  paper.append(el('p','Pilot record • No repair authorization or determination of roadworthiness.'));
  preview.replaceChildren(...Array.from(paper.children,n=>n.cloneNode(true)),btn('Print saved report',()=>window.print()));
 }
 const reports=el('section');reports.append(el('h2','Saved reports'),box('bar',btn('Owner preview',()=>report(true)),btn('Technician preview',()=>report(false))),preview);
 right.append(reports,resources(c),history);
 if(view==='Advisor')report(true);
 if(user?.role==='reviewer'){left.append(el('p','Read-only history.','notice'));report(false);return}
 if(o.conflict){left.append(el('p','Conflicting revisions. Review the full history before further changes.','notice'));return}
 const editor=edit(el('h2','Record an update'));
 left.append(editor);
 const kind=field('Activity','kind',['Progress','Inspection','Freeze frame','Scanner comparison','Reference check','Pilot review']);
 const form=box(''),stage=field('Stage','stage',stages,o.stage);
 editor.append(box('grid',kind,stage),form);
 let changed=false;
 form.oninput=()=>changed=true;
 let previous='Progress';
 function render(){
  if(changed&&!confirm('Discard unsaved activity details?')){$('kind').value=previous;return}
  previous=val('kind');changed=false;form.replaceChildren();
  const f=(id,type,value)=>field(captions[id],id,type,value);
  switch(previous){
   case 'Progress':{
    const attach=field('Journal evidence','attach',['None']);
    for(const r of entries.filter(r=>r.car===c.id&&!r.workOrder))attach.lastChild.add(new Option(date(r.at)+' · '+r.text.slice(0,55),r.id));
    form.append(f('tech','text',i.tech||''),f('note','textarea'),f('owner','textarea'),f('next','text',i.next||''));
    if(attach.lastChild.length>1)form.append(attach);
    break;
   }
   case 'Inspection':
    form.append(f('area'),f('finding',['Not checked','Observed','Needs review','No issue observed']),f('observed','textarea'),field('Optional image under 8 MB','photo','file'),el('small','Use an authorized, de-identified image. Resized JPEG copies are stored with the order.'),box('',''),f('owner','textarea'));
    $('photo').parentElement.nextElementSibling.nextElementSibling.id='imagePreview';
    $('photo').accept='image/jpeg,image/png,image/webp';
    $('photo').onchange=async e=>{
     const n=$('imagePreview');
     n.replaceChildren();const file=e.target.files[0];
     if(file)await run(async()=>{const uri=await photo(file);if(e.target.files[0]===file)n.append(image(uri))});
    };break;
   case 'Freeze frame':
    form.append(el('p','Transcribe one scanner snapshot. Keep its timestamp, module and units. No live connection or automatic diagnosis.','notice'),
     box('grid',f('code'),f('module'),f('when'),f('source')),field('RPM','rpm','number'),box('grid',field('Coolant temperature','ect','number'),field('Temperature unit','tempUnit',['°C','°F'])),
     box('grid',field('Speed','speed','number'),field('Speed unit','speedUnit',['km/h','mph'])),box('grid',field('Short trim (%)','short','number'),field('Long trim (%)','long','number')),f('observed','textarea'),el('p','','muted'));
    for(const k of ['ect','short','long'])$(k).removeAttribute('min');
    form.lastChild.id='interpret';
    form.oninput=()=>{changed=true;$('interpret').textContent=frame()};break;
   case 'Scanner comparison':
    comparisonFields(form);
    form.append(el('p','Record an actual read-only comparison. A match applies only to this session. Never clear codes or write settings.','notice'),f('adapter'),f('platform'),f('reference'),f('check',['Not tested','Unavailable','Mismatch','Observed agreement']),f('difference','textarea'));
    break;
   case 'Reference check':
    form.append(f('area'),f('source'),f('verification',['Unconfirmed','Discrepancy','Observed agreement']),f('observed','textarea'),el('small','Cite exact vehicle, figure, page and photo. Local observations do not certify the shared model.'));
    break;
   case 'Pilot review':
    form.append(f('outcome',['Inconclusive','Consistent','Missed finding','Misleading suggestion']),f('result','textarea'),f('reference'),box('grid',f('before','number'),f('after','number')),el('small','Compare equivalent tasks. Only paired times contribute to the summary.'));break;
  }
  if(previous!=='Freeze frame')form.oninput=()=>changed=true;
 }
 $('kind').onchange=render;render();
 function frame(){
  const values=[];
  for(const id of ['rpm','ect','speed','short','long']){
   if(!val(id))continue;
   const unit={rpm:'rpm',ect:val('tempUnit'),speed:val('speedUnit'),short:'%',long:'%'}[id];
   values.push(id+' '+val(id)+' '+unit);
  }
  if(val('short')&&val('long'))values.push('Trim sum '+(+val('short')+ +val('long')).toFixed(1)+'% • same bank only, verify before interpreting');
  return values.join(' · ');
 }
 async function commit(){
  const data={activity:previous};
  for(const input of form.querySelectorAll('input,textarea,select')){
   if(!input.checkValidity())throw Error('Check '+input.parentNode.firstChild.textContent);
   if(input.id==='pairs'){if(input.dataset.summary)data.paired=input.dataset.summary;continue}
   if(input.id!=='photo'&&input.id!=='attach')data[input.id]=val(input.id);
  }
  const fields={'Progress':['note'],'Inspection':['area','observed'],'Freeze frame':['code','module','when','source'],'Scanner comparison':['adapter','platform','reference','difference'],'Reference check':['area','source','observed'],'Pilot review':['result','reference']};
  fields[previous].forEach(required);
  if(previous==='Freeze frame'){
   data.code=data.code.toUpperCase();
   if(!/^[PCBU][0-3][0-9A-F]{3}$/.test(data.code))throw Error('Use a five-character DTC.');
   data.frame=frame();if(!data.frame&&!data.observed)throw Error('Include a measurement or observation.');
  }
  const r=$('attach')&&entries.find(r=>r.car===c.id&&r.id===val('attach')&&!r.workOrder);
  const stage=val('stage');
  if(previous==='Inspection')data.photo=await photo($('photo').files[0]);
  await append(o,stage,data,r);
 }
 editor.append(box('bar',btn('Save update',commit,'primary')));
}
function resources(c){
 const p=profiles[c.profile],holder=el('section'),refs=fold('Placement evidence · '+(p?.landmarks.length||0)+' references');
 holder.append(el('h2','Vehicle references'),el('p','Exact fit, wiring, routing and service procedures remain unverified. Check the exact configuration.','warn'),refs);
 for(const [part,scope,url] of p?.landmarks||[])refs.append(box('',link(part,url),el('p',scope,'muted')));
 if(!p?.landmarks.length)refs.append(el('p','No indexed placement references for this configuration.'));
 if(p?.reference)refs.append(link('Configuration reference',p.reference));
 holder.append(box('bar',link('NHTSA VIN check','https://www.nhtsa.gov/recalls'),link('Manufacturer communications','https://www.nhtsa.gov/nhtsa-datasets-and-apis#manufacturer-communications')));
 if(/\bford\b/i.test(c.name))holder.append(link('Ford recalls and programs','https://www.ford.com/support/recalls/'));
 const results=box('');
 const lookup=btn('Review US model listings',async()=>{
  results.replaceChildren(el('p','Loading…'));
  const index=await (await fetch('service-data/index.json')).json();
  const norm=c.name.toUpperCase().replace(/\bCHEVY\b/,'CHEVROLET').replace(/[^A-Z0-9]/g,'');
  const options=Object.keys(index.labels).filter(k=>norm.startsWith(k)).sort((a,b)=>b.length-a.length);
  results.replaceChildren(el('p','US snapshot · '+Object.values(index.sources).map(([d])=>d.join('-')).sort().at(-1)+' · Confirm model and VIN. A listing does not establish applicability.'));
  if(!options.length||norm.includes('FOCUSRSRX')){results.append(el('p','No supported listing found. Check the official sources above.'));return}
  const sel=field('Confirm family','family',['Select listing']);
  const choices=new Map();
  for(const k of options)for(const [key,title] of Object.entries({[k]:index.labels[k],...index.variants[k]}))choices.set(key,title);
  for(const [key,title] of choices)sel.lastChild.add(new Option(title,key));
  const rows=box('');results.append(sel,rows);
  sel.lastChild.onchange=()=>run(async()=>{
   const key=sel.lastChild.value;rows.replaceChildren();
   if(!choices.has(key))return;
   const [recalls,docs]=await (await fetch('service-data/'+encodeURIComponent(key)+'.json')).json();
   if(sel.lastChild.value!==key||!rows.isConnected)return;
   const items=[];
   for(const [id,[d,num,part,summary]] of Object.entries(recalls))items.push(['Recall',id,d,num,part,summary]);
   for(const [id,[d,num,type,program,parts,summary]] of Object.entries(docs))items.push([type,id,d,num,program,parts.join(', '),summary]);
   const q=field('Filter by DTC, bulletin or symptom','lookup','search'),list=box('');
   const draw=()=>{
    const matches=items.filter(r=>r.join(' ').toLowerCase().includes(val('lookup').toLowerCase()));
    list.replaceChildren(el('small',matches.length+' matches · first 20 shown. Refine search to narrow results.'));
    for(const [type,id,d,num,...text] of matches.slice(0,20))list.append(fold([type,id,num,d].filter(Boolean).join(' · '),el('p',text.join(' '))));
   };
   rows.replaceChildren(q,list);q.lastChild.oninput=draw;draw();
  });
 });
 holder.append(lookup,results);return holder;
}
function metrics(all){
 const reviews=all.filter(o=>o.info.outcome),pairs=reviews.filter(o=>o.info.before&&o.info.after);
 const delta=pairs.reduce((n,o)=>n+Number(o.info.before)-Number(o.info.after),0);
 const panel=fold('Pilot evaluation · '+reviews.length+' reviewed orders',
  el('p','Latest review per order. Self-reported observations only. Review misses and misleading suggestions individually.'),
  el('p',pairs.length?pairs.length+' paired observations · mean baseline minus pilot time '+(delta/pairs.length).toFixed(1)+' minutes':'No paired observations.'));
 for(const k of ['Consistent','Missed finding','Misleading suggestion','Inconclusive'])panel.append(el('p',k+' · '+reviews.filter(o=>o.info.outcome===k).length));
 if(!practice)panel.append(btn('Export anonymous metrics',()=>download('pilot-metrics.json',JSON.stringify(reviews.map(({info:i})=>({outcome:i.outcome,baselineMinutes:i.before,pilotMinutes:i.after})),null,2))));
 return panel;
}
async function init(){
 const response=await fetch('pilot-data.json');
 if(!response.ok)throw Error('Unable to open the vehicle reference index. Reload when connected.');
 profiles=await response.json();
 if(practice){
  $('mode').textContent='SIMULATION • No live readings • Unsaved practice session';
  $('mode').className='notice';
  const car={id:uuid(),name:profiles.rs.name,profile:'rs',alias:'Training'};
  sandbox.cars.push(car);
  sandbox.entries.push({id:uuid(),car:car.id,at:Date.now(),workOrder:{id:uuid(),rev:1,stage:'Open'},pilot:{ro:'DEMO-01',concern:'Rough idle after cold start',next:'Review scanner evidence'},text:'SIMULATION · Fictional P0171 report. Verify the conditions before suggesting a cause.'});
 }else if(team){
  $('home').hidden=true;
  $('mode').textContent='Shared pilot database · Use de-identified cases only.';
  user=await api('session');
  if(!user.name){
   const login=edit(el('h2','Staff sign in'),field('Username','username'),field('Password','password','password'),btn('Sign in',async()=>{
    await api('login',{name:required('username'),password:$('password').value});location.reload();
   },'primary'));
   reset(login);return;
  }
  $('account').append(user.name+' · '+user.role+' ',btn('Sign out',async()=>{if(leave()){await api('logout',{});location.reload()}}));
  view=user.role==='advisor'?'Advisor':'Technician';
 }else{
  $('mode').textContent='Personal workspace · My Garage on this browser only. Back up before clearing site data.';
  window.addEventListener('storage',e=>{if(!e.key||e.key.startsWith('explorer-'))notify('Garage changed in another tab. Refresh before editing.')});
 }
 await board();
}
run(init);
