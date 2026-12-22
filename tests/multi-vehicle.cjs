// Node-only V6 structural tests. Browser, GPU and hardware tests remain separate.
// Run: node tests/multi-vehicle.cjs
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'..','index.html'),'utf8');
const scripts=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
assert.equal(scripts.length,5);scripts.forEach(s=>new Function(s));
const s=scripts[0],a=s.indexOf('const palette='),b=s.indexOf('function inScope('),c=s.indexOf('function triangulateModel('),d=s.indexOf('function gpuEngine(');
const test=new Function('assert',s.slice(a,b)+'\n'+s.slice(c,d)+`
const ids=Object.keys(VEHICLES);assert.equal(ids.length,16);assert.equal(new Set(ids.map(caseStorageKey)).size,16);assert.deepEqual(manufacturerGroups().map(g=>[g.name,g.profiles.length]),[['Chevrolet',1],['Ford',11],['Nissan',2],['Volvo',2]]);assert.equal(caseStorageKey('rs'),'focus-workshop-cases-v3');
const summary={};
for(let id of ids){variant=id;build();let p=vehicleProfile(),mesh=triangulateModel(parts);
assert(parts.every((x,i)=>x.id===i));assert(mesh.out.every(Number.isFinite));assert.equal(mesh.out.length,mesh.total*7);
assert.equal(parts.filter(x=>/^Piston \\d+ • crown/.test(x.name)).length,p.cylinders);
if(id==='rs')assert.equal(parts.length,774);if(id==='rx')assert.equal(parts.length,745);
if(p.family==='escape'){assert.equal(parts.some(x=>x.g==='turbo'),p.turbo);assert.equal(parts.some(x=>x.g==='hybrid'),p.hybrid);assert.equal(parts.some(x=>x.name.startsWith('Propeller shaft')),p.drivetrain==='AWD');assert.equal(parts.some(x=>x.name.startsWith('Charge inlet')),p.plugIn);if(p.hybrid)assert(parts.filter(x=>x.g==='hybrid').every(x=>x.description.includes('HIGH VOLTAGE')));}
if(p.family==='rogue'){assert(parts.some(x=>x.name.startsWith('CVT variable pulley')));assert(!parts.some(x=>x.g==='turbo'||x.g==='hybrid'));assert.equal(parts.some(x=>x.name.startsWith('Propeller shaft')),p.drivetrain==='AWD')}if(p.family==='xc60'){assert(parts.some(x=>x.g==='turbo'));assert.equal(parts.some(x=>x.name.startsWith('48-V battery')),p.mildHybrid);assert.equal(parts.some(x=>x.name.startsWith('Rear electric drive motor')),p.electricRear);assert.equal(parts.some(x=>x.name.startsWith('Propeller shaft')),!p.electricRear)}
for(let angle of [0,90,180,240,360,480,540,719])for(let part of parts){let pose=enginePose(part,angle,true);assert([...pose.d,pose.a,pose.sy].every(Number.isFinite));assert(pose.sy>0);}
if(p.family!=='focus'&&!fordLayout(p))for(let route of Object.values(escapeFlowPaths(p)))for(let edge of route.edges)for(let name of edge)assert(parts.some(x=>x.name.includes(name)));
summary[id]={parts:parts.length,triangles:mesh.total/3};
}
assertCaseProfile({},'rs');assertCaseProfile({profileId:'escape15-fwd'},'escape15-fwd');assert.throws(()=>assertCaseProfile({},'escape15-fwd'));assert.throws(()=>assertCaseProfile({profileId:'rs'},'escape15-fwd'));
let tagged={headers:['RPM','Selected vehicle profile'],data:[['800','escape15-fwd']]};
assert.equal(assertLogProfile(tagged,'escape15-fwd'),true);assert.throws(()=>assertLogProfile(tagged,'rs'));assert.equal(assertLogProfile({headers:['RPM'],data:[['800']]},'rs'),false);
return summary;`);
console.log('Multi-vehicle smoke passed:',test(assert));
const obd=scripts[4].slice(0,scripts[4].indexOf('function liveWorkshop('));
new Function('assert',obd+`
assert.equal(obdDecode('0C',[0x0c,0x80]),800);assert.equal(obdDecode('06',[128]),0);
assert.deepEqual(obdParse('7E8 04 41 0C 0C 80','0C',2),[12,128]);assert.equal(obdParse('7E9 04 41 0C 0C 80','0C',2),null);
assert.deepEqual(obdSupported(0,[128,0,0,1]),['01','20']);
for(let cmd of ['04','0902','2E1234','3101','ATSH123','220123'])assert.equal(obdAllowed(cmd),false);
assert.equal(obdAllowed('010C'),true);
let r=obdSummary([{loop:2,ect:90,speed:0,rpm:800,st:5,lt:15}]);assert.equal(r[0].n,1);assert(Math.abs(r[0].total-20.75)<1e-8);
`)(assert);
console.log('Generic OBD smoke passed');
new Function('assert',obd+String.raw`
assert.deepEqual(parseDTC('7E8 06 43 02 01 71 03 00','03'),['P0171','P0300']);
assert.deepEqual(parseDTC('7E8 02 47 00','07'),[]);
assert.deepEqual(parseDTC('7E8 4A 01 04 20','0A'),['P0420']);
assert.equal(parseDTC('NO DATA','0A'),null);
assert.deepEqual(parseDTC('7E8 10 0A 43 04 01 71 03 00\n7E8 21 04 20 02 99','03'),['P0171','P0300','P0420','P0299']);
assert.equal(parseDTC('7E9 02 43 00','03'),null);
for(let x of ['7E8 10 0A 43 04 01 71 03 00','7E8 04 43 02 01 71','7E8 10 0A 43 04 01 71 03 00\n7E8 22 04 20 02 99','7E8 02 43 00\n7E8 04 43 01 01 71'])assert.throws(()=>parseDTC(x,'03'));
for(let c of ['03','07','0A','010C'])assert.equal(obdAllowed(c),true);
for(let c of ['04','14FFFFFF','2E1234','ATSH123','3101','0902'])assert.equal(obdAllowed(c),false);
let base={loop:2,ect:90,speed:0};
let rows=[...Array.from({length:3},()=>({...base,rpm:800,st:5,lt:15})),...Array.from({length:3},()=>({...base,rpm:2000,st:1,lt:3}))];
assert(liveCorrelation(rows).some(s=>s.includes('Idle-dominant')));
assert.equal(liveCorrelation(rows.map(r=>({...r,loop:1}))).length,0);
let koeo=Array.from({length:3},()=>({rpm:0,speed:0,map:100,baro:101,marker:'KOEO'}));
assert(liveCorrelation(koeo).some(s=>s.includes('1.0 kPa')));
assert.equal(liveCorrelation(koeo.map(r=>({...r,marker:'Unmarked'}))).length,0);
`)(assert);
console.log('DTC and live correlation smoke passed');

const vis=new Function('assert',s.slice(a,b)+'\n'+s.slice(c,d)+String.raw`
const result={};
function check(ok,label){if(!ok)throw Error(variant+': '+label)}
for(let id of Object.keys(VEHICLES)){
 variant=id;build();const original=parts.length;buildPresentation();const p=vehicleProfile(),v=parts.filter(x=>x.presentation),m=triangulateModel(parts);
 check(parts.every(x=>x.name.trim()&&x.description.trim()&&groups[x.g]),"named parts with descriptions");
 check(parts.every((x,i)=>x.id===i),'IDs');check(m.out.every(Number.isFinite),'finite mesh');check(m.out.length===m.total*7,'mesh stride');
 if(!fordLayout(p)){check(v.filter(x=>x.name.includes("clamp band")).length===(id==="escape20-awd"?8:p.turbo?6:4),"hose clamps");check(v.filter(x=>x.name.startsWith("Loom spur")).length===4,"loom branches");
 check(v.filter(x=>x.name.endsWith("CV bellows")).length===(p.drivetrain==="AWD"?8:4),"driven axle boots");}else{
 check(parts.some(x=>x.name==='Rear axle housing'),'rear axle');
 if(id==='model-t'){
 check(parts.filter(x=>x.name.includes('wooden spoke')).length===48,'wood wheels');
 check(!parts.some(x=>/caliper|brake disc|Injector|Coolant pump|PCV/.test(x.name)),'period systems');
 }else check(v.filter(x=>x.name.startsWith('Bed rib')).length>6,'pickup box');
 }
 const track=parts.find(x=>x.name==="Front right wheel / tire").p[0]*2;check(track<2*visualProfile().width,"track inside fenders");if(p.family==="rogue")check(Math.abs(track/5-62.8/106.5)<1e-8,"Rogue track ratio");
 check(v.filter(part=>part.name.includes("paired spoke")).length===(id==="rs"?20:0),"RS split wheels");
 if(id==='trax-lt-awd'){
  check(Math.abs(track/5-60.6/100.6)<1e-8,'Trax track');
  check(Math.abs((visualProfile().tail-visualProfile().nose)/5-167.2/100.6)<1e-8,'Trax length');
  check(parts.filter(x=>x.name.endsWith(' rotor')).length===4,'AWD disc brakes');
  for(const n of ['Propeller shaft','Rear drive coupling','6-speed automatic','Trax lower grille'])check(parts.some(x=>x.name.startsWith(n)),n);
 }
 if(id==="rs"){
  for(const feature of ["Hexagonal intake surround","Upper grille","Rear diffuser","Rear aerodynamic spoiler","Engine undertray","Rear transverse silencer","Representative battery enclosure","Intake grille rim","Auxiliary gauge pod","Shift boot"])check(v.some(part=>part.name===feature),feature);
  check(v.filter(part=>part.name.startsWith("Exhaust tip")).length===2,"dual outlets");
  check(v.filter(part=>part.name.includes("lug face")).length===20,"RS lug geometry");
  check(v.filter(part=>part.name.startsWith("Fog optic")).length===6,"RS fog optics");
  check(v.filter(part=>part.name.startsWith("Shift boot blue stitch")).length===12,"RS shifter stitching");
  const tire=parts.find(part=>part.name==="Front left wheel / tire");check(Math.abs(Math.max(...tire.m.v.map(v=>v[1]))-.6723)<.001,"RS tire silhouette");
 }
 if(!fordLayout(p)){check(v.filter(x=>x.name.includes('bumper corner')).length===4,'corner closures');check(v.filter(x=>x.name.startsWith('Vent vane')).length===12,'dash vents');}
 check(v.some(x=>x.g==='cabin'),'cabin');check(v.some(x=>x.g==='bay'),'bay');check(v.some(x=>x.paintable),'paint');check(v.some(x=>x.name.includes('charge pipe'))===p.turbo,'turbo pipe');
 for(let key of ['hood','hatch','left','right','rearLeft','rearRight']){
 let panels=v.filter(x=>x.hinge===key);if(fordLayout(p)&&!(id==='model-t'?['hood','right','rearLeft','rearRight']:['hood','left','right','hatch']).includes(key)){check(!panels.length,'absent hinge');continue}
 check(panels.length>=(key==='hood'?1:2),'hinge parts '+key);check(panels.every(x=>JSON.stringify(x.p)===JSON.stringify(panels[0].p)),'shared pivot '+key);
 presentation[key]=true;
 for(let panel of panels){let r=visualRotation(panel);check(r.a!==0||r.b!==0,'hinge angle');for(let x of panel.m.v){let y=visualRotate(x,r.a,r.b);check(y.every(Number.isFinite),'finite hinge');check(Math.abs(Math.hypot(...y)-Math.hypot(...x))<1e-7,'rigid hinge')}}
 presentation[key]=false;
 }
 scope='vehicle';presentation.mode='showroom';check(v.filter(presentationEligible).every(x=>x.g==='shell'||x.g==='cabin'||x.g==='brake'||(id==='rs'&&x.underfloor)),'showroom filter');presentation.hood=true;check(v.filter(presentationEligible).some(x=>x.g==='bay'),'open hood');presentation.hood=false;
 presentation.mode='xray';check(v.some(presentationGhost),'xray');presentation.detail=false;check(v.every(x=>!presentationEligible(x)),'legacy detail hidden');check(parts.filter(x=>x.legacyShell).every(presentationEligible),'legacy shell');presentation.detail=true;presentation.mode='technical';
 const paint=v.find(x=>x.paintable);presentation.paint='#a83a37';assert.equal(visualColor(paint),'#a83a37');presentation.paint=null;
 result[id]={original,presentation:v.length,triangles:m.total/3};
}
return result;
`);console.log('V7 presentation smoke passed:',vis(assert));

const architectureTest=new Function('assert',s.slice(a,b)+'\n'+s.slice(c,d)+`
assert.equal(Object.keys(ENGINE_ARCHITECTURES).length,12);
assert.equal(Object.keys(ENGINE_IDS).length,Object.keys(VEHICLES).length);
assert.throws(()=>engineArchitecture({id:'missing',cylinders:4}));
let summary={};
for(let id of Object.keys(VEHICLES)){variant=id;build();let p=vehicleProfile(),a=engineArchitecture(),d=engineDimensions();assert.equal(a.cyl,p.cylinders);assert(a.source.startsWith('https://'));assert(d.throwRadius>0);assert.equal(d.phase.length,p.cylinders);
if(p.family!=='focus'){if(fordLayout(p))buildEngineDetail();else assert(parts.some(x=>x.name===a.name+' • sculpted cover concept'));assert.equal(parts.some(x=>x.name.startsWith('High-pressure fuel pump')),a.injection.includes('direct'));assert.equal(parts.filter(x=>x.name.includes('• port')&&x.name.startsWith('Injector ')).length,a.injection.includes('port')?p.cylinders:0);
let piston=parts.find(x=>x.name==='Piston 1 • crown & skirt');assert(Math.abs(Math.hypot(...sub(enginePose(piston,0,true).d,enginePose(piston,180,true).d))-2*d.throwRadius)<1e-8);}
summary[id]=ENGINE_IDS[id];}
assert.equal(summary['rogue-sl-fwd'],summary['rogue-sl-awd']);assert(summary['xc60-b5-awd']!==summary['xc60-t8-awd']);return summary;
`);console.log('Engine onboarding smoke passed:',architectureTest(assert));

const detailTest=new Function('assert',s.slice(a,b)+'\n'+s.slice(c,d)+`
const flags=new Float32Array(80);[1,1,0,2,1].forEach((x,i)=>flags[i*16+7]=x);assert.deepEqual(drawRanges({bounds:[0,3,6,9,12].map(first=>({first})),total:15},flags),[[{start:0,end:6},{start:12,end:15}],[{start:9,end:12}]]);
const sweep=sweptTube([[0,0,0],[0,1,0],[1,1,0]],.1);assert.equal(sweep.f.length,48);for(let j=0;j<5;j++){const ring=sweep.v.slice(j*12,j*12+12),center=mul(ring.reduce(add),1/12);for(const v of ring)assert(Math.abs(Math.hypot(...sub(v,center))-.1)<1e-8);if(j)assert(dot(sub(ring[0],ring[6]),sub(sweep.v[j*12-12],sweep.v[j*12-6]))>0)}
let summary={};assert.equal(Object.keys(ENGINE_DETAIL_PROFILES).length,Object.keys(ENGINE_ARCHITECTURES).length);
for(const id of Object.keys(ENGINE_ARCHITECTURES))assert.notEqual(referenceScope(id),"Source review pending.");
assert.match(referenceDimensions(VEHICLES['trax-lt-awd']),/1364/);
assert.match(referenceDimensions(VEHICLES.rs),/2261/);assert.match(referenceDimensions(VEHICLES["rogue-sl-fwd"]),/2488/);assert.match(referenceDimensions(VEHICLES.rx),/pending/);
for(let id of Object.keys(VEHICLES)){variant=id;build();let original=parts.slice();let n=buildEngineDetail();let p=vehicleProfile(),detail=parts.filter(x=>x.engineDetail);
assert(n>=100);assert.equal(n,detail.length);assert(original.every((x,i)=>parts[i]===x));assert(parts.every((x,i)=>x.id===i));
for(let g of ['bottom','top','timing','air','oil','cool','pcv','electrical'])assert.equal(detail.some(x=>x.g===g),!(id==='model-t'&&g==='pcv'),id+' '+g);
assert.equal(detail.some(x=>x.g==='turbo'),p.turbo);
assert.equal(detail.filter(x=>x.name.endsWith("tapered scroll")).length,p.turbo?2:0);
assert.equal(detail.filter(x=>x.name.startsWith('Curved intake runner envelope')).length,p.cylinders);
// The transverse pin and crank journal must stay coaxial with their respective rod ends.
for(let cylinder=1;cylinder<=p.cylinders;cylinder++){
 const find=name=>parts.find(part=>part.name===name);
 const pin=find('Piston '+cylinder+' • wrist pin'),journal=find('Crankpin '+cylinder),rod=find('Connecting rod '+cylinder);
 const extent=k=>Math.max(...pin.m.v.map(v=>Math.abs(v[k])));
 assert(extent(0)>3*extent(2),'wrist pin axis');
 for(const clip of parts.filter(part=>part.name.startsWith('Piston '+cylinder+' • pin retaining clip'))){
  assert(Math.abs(Math.abs(clip.p[0]-pin.p[0])-.26)<1e-8);
  assert.equal(clip.p[2],pin.p[2]);
 }
 const half=Math.max(...rod.m.v.map(v=>v[1]));
 for(let angle=0;angle<=720;angle+=15){
  const pose=enginePose(rod,angle,true),center=add(rod.p,pose.d);
  const eye=find("Rod "+cylinder+" • small end");assert.deepEqual(add(eye.p,enginePose(eye,angle,true).d),add(pin.p,enginePose(pin,angle,true).d));
  const tilt=pose.a+(rod.bank||0),axis=[0,Math.cos(tilt),Math.sin(tilt)];
  for(const [end,sign] of [[pin,1],[journal,-1]]){
   const actual=add(center,mul(axis,sign*half*pose.sy));
   const expected=add(end.p,enginePose(end,angle,true).d);
   assert(Math.hypot(...sub(actual,expected))<1e-7,id+' rod alignment '+angle);
  }
 }
}
assert(detail.every(x=>x.description.includes('not OEM CAD')));
for(let x of detail){assert(x.m.v.every(v=>v.every(Number.isFinite)));assert(x.m.f.every(f=>f.length>=3&&f.every(i=>Number.isInteger(i)&&i>=0&&i<x.m.v.length)));let q=enginePose(x,360,true);assert([...q.d,q.a,q.sy].every(Number.isFinite));}
buildPresentation();
if(fordLayout(p)){
 const delta=name=>{const part=parts.find(x=>x.name===name);return visualRotate(enginePose(part,450,true).d,-(part.bank||0),0)[1]};
 const lift=delta('Intake valve 1A • head');
 assert.equal(lift,id==='model-t'?.1:-.1);
 assert.equal(delta('Intake valve 1A • spring'),lift/2);
 assert.equal(delta('Intake valve 1A • follower'),id==='f150-2020'?-.1:.1);
 assert.equal(detail.filter(x=>x.name.endsWith('• spring')).length,p.cylinders*(id==='f150-2020'?4:2));
}
if(fordLayout(p))for(let route of Object.values(escapeFlowPaths(p)))for(let edge of route.edges)for(let name of edge)assert(parts.some(x=>x.name.includes(name)),name);
let m=triangulateModel(parts);assert(m.out.every(Number.isFinite));assert(m.total/3<150000);summary[id]={added:n,total:parts.length,triangles:m.total/3};}
return summary;
`);console.log('V7.3 detailed engine smoke passed:',detailTest(assert));

// Mobile structural checks (real touch/browser validation separate).
for(const key of ['model','parts','details','controls'])assert(html.includes('data-mobile-tab="'+key+'"'));
for(const token of ['touch-action:pan-y','touch-action:none','46svh','pointercancel','onlostpointercapture','partListKey','installMobileNavigation()','aria-pressed','main[hidden]'])assert(html.includes(token));
console.log('Mobile navigation structural smoke passed');

const ia=s.indexOf('const ISSUE_LIBRARY='),ib=s.indexOf('function installIssueLibrary');
new Function('assert',s.slice(a,b)+'\n'+s.slice(ia,ib)+`for(let id of Object.keys(VEHICLES)){variant=id;build();buildEngineDetail();buildPresentation();let issues=vehicleIssues();assert(issues.length>=29);assert.equal(new Set(issues.map(i=>i.id)).size,issues.length);for(let i of issues){assert(i.check&&i.repair&&i.symptoms);assert(issueTargets(i).length,id+" "+i.id);if(i.source)assert(i.source.applies(vehicleProfile()))}}`)(assert);console.log('All issue entries and model anchors passed');

const guideStart=s.indexOf('const ISSUE_LIBRARY='),guideEnd=s.indexOf('function installIssueLibrary');
new Function('assert',s.slice(a,b)+'\n'+s.slice(guideStart,guideEnd)+'\n'+obd+String.raw`
assert(rogueBulletin(VEHICLES["rogue-sl-awd"],"P17F1","T32",true,true));for(const args of [["P17F0","S35",true,true],["P17F1","T32",true,false],["P17F0","T32",false,true]])assert(!rogueBulletin(VEHICLES["rogue-sl-fwd"],...args));assert.equal(issueEvidence(VEHICLES["escape15-fwd"],["P0304"],[]).length,0);assert(issueEvidence(VEHICLES.rs,["P0335"],[]).some(i=>i.id==="crankSignal"));
assert.deepEqual(issueEvidence(VEHICLES['model-t'],['P0301']),[]);
assert.deepEqual(issueEvidence(VEHICLES.f150,['P0307']),[]);
variant='f150';build();buildEngineDetail();buildPresentation();
const matches=issueEvidence(VEHICLES.f150,['P0306','P0305','P0306']);
const related=evidenceTargets(VEHICLES.f150,{profileId:variant,matches}).map(x=>x.name);
for(const n of [5,6])for(const name of ['Spark plug '+n,'Ignition lead '+n,'Injector '+n+' • port'])assert(related.includes(name),name);
assert(!related.includes('Spark plug 1'));
variant='f150-2020';build();buildEngineDetail();buildPresentation();
const modern=vehicleProfile(),topics=vehicleIssues();
assert(!topics.some(t=>/distributor|clutch|manual gearbox/i.test(JSON.stringify(t))));
const targets=evidenceTargets(modern,{profileId:variant,matches:issueEvidence(modern,['P0308'])}).map(x=>x.name);
for(const n of ['Spark plug 8','Ignition coil 8','Injector 8 • port','Direct injector 8'])assert(targets.includes(n),n);
assert.equal(parts.filter(x=>x.name.endsWith('brake disc')).length,4);
assert.equal(parts.filter(x=>x.name.includes('wishbone arm')).length,8);
assert.equal(parts.filter(x=>x.name.includes('camshaft')).length,4);
assert.equal(parts.filter(x=>x.name.endsWith('• head')).length,32);
assert.equal(new Set(parts.filter(x=>x.name.includes('wrist pin')).map(x=>x.bank)).size,2);

const good={loop:2,ect:90,speed:0};
const rows=[...Array.from({length:3},()=>({...good,rpm:800,st:5,lt:15})),...Array.from({length:3},()=>({...good,rpm:2000,st:1,lt:3}))];
assert(issueEvidence(VEHICLES.rs,[],rows).some(i=>i.id==='lean'));
assert.equal(issueEvidence(VEHICLES.rs,[],rows.map(r=>({...r,loop:1}))).length,0);
assert(issueEvidence(VEHICLES['rogue-sl-fwd'],['p17f0'],[]).some(i=>i.id==='cvt'));
assert.equal(issueEvidence(VEHICLES.rs,['P17F0'],[]).length,0);
assert.equal(issueEvidence(VEHICLES['rogue-sl-fwd'],['P0299'],[]).length,0);
assert.equal(issueEvidence(VEHICLES.rs,['PZZZZ'],[]).length,0);
assert(issueEvidence(VEHICLES.rs,['P0171','p0171'],[]).every(i=>i.reasons.length===1));
let record={schema:1,profileId:'rs',source:'demo',samples:[{time:0,st:5,lt:15},{time:1,st:null,lt:3}]};
let validated=validateRecording(record,'rs');assert(Math.abs(validated.samples[0].total-20.75)<1e-8);assert.equal(validated.samples[1].total,null);assert.equal(replaySnapshot(validated,99).index,1);assert.equal(replaySnapshot(validated,-9).index,0);
assert.throws(()=>validateRecording(record,'rx'));assert.throws(()=>validateRecording({...record,source:'unknown'},'rs'));assert.throws(()=>validateRecording({...record,samples:[{time:1},{time:0}]},'rs'));assert.throws(()=>validateRecording({...record,samples:[{time:0,st:'5'}]},'rs'));assert.throws(()=>validateRecording({...record,samples:[{time:0,st:1e308,lt:1e308}]},'rs'));
`)(assert);console.log('Evidence matching and replay validation passed');

const serviceStart=s.indexOf('const SERVICE_TYPES='),serviceEnd=s.indexOf('function installServiceHistory');
new Function('assert',s.slice(a,b)+'\n'+s.slice(guideStart,guideEnd)+'\n'+s.slice(serviceStart,serviceEnd)+String.raw`
const keys=new Set();
for(let p of Object.values(VEHICLES)){variant=p.id;build();buildEngineDetail();buildPresentation();keys.add(serviceStorageKey(p.id));
 let snap={profileId:p.id,values:{rpm:800,map:34,ect:92,st:5,lt:15,purge:0,rail:null,throttle:4,o2Eq:1}};
 const scan={...snap,live:true,at:10};assert(telemetryAvailable(scan,p.id,12010,false));assert(!telemetryAvailable(scan,p.id,12011,false));assert(!telemetryAvailable(scan,p.id,11,true));assert(!telemetryAvailable(scan,"other",11,false));assert(telemetryAvailable(snap,p.id,20000,false));
 let sensors=sensorOverlayRows(p.id,snap);if(p.id==='model-t')assert.deepEqual(sensors,[]);else{assert(sensors.some(x=>x.key==='rpm'));if(p.family!=='pickup')assert(sensors.some(x=>x.key==='map'));}assert(!sensors.some(x=>x.key==='rail'));assert(sensors.every(x=>parts[x.target.id]===x.target));assert.equal(sensorOverlayRows('other',snap).length,0);
 const row={key:"rpm",value:950};assert.equal(channelDelta(row,snap,snap),150);assert.equal(channelDelta(row,snap,{...snap,source:"other"}),null);const ctx={profileId:p.id,matches:[{id:"misfire"},{id:"misfire"}]};const related=evidenceTargets(p,ctx);assert(related.length);assert.equal(new Set(related).size,related.length);assert.deepEqual(evidenceTargets(p,{...ctx,profileId:"other"}),[]);
 for(let issue of vehicleIssues(p)){let steps=guidedSteps(issue);assert.equal(steps.length,5);assert(steps.every(s=>s.text&&s.title))}
}
assert.equal(keys.size,Object.keys(VEHICLES).length);
let entry={id:'one',date:'2026-12-14',mileage:60000,type:'Maintenance',title:'Oil change',notes:'Local note',due:65000,issueId:null};
let book=validateServiceBook({schema:1,profileId:'rs',entries:[entry]},'rs');
assert.equal(mergeServiceBooks(book,book).entries.length,1);
assert.equal(mergeServiceBooks(book,validateServiceBook({...book,entries:[{...entry,id:'two'}]},'rs')).entries.length,2);
assert.throws(()=>mergeServiceBooks(book,validateServiceBook({...book,entries:[{...entry,title:'changed'}]},'rs')));
assert.throws(()=>validateServiceBook(book,'rx'));
for(let bad of [{...entry,date:'2026-02-30'},{...entry,mileage:-1},{...entry,due:50000},{...entry,title:''}])assert.throws(()=>validateServiceBook({...book,entries:[bad]},'rs'));
assert.throws(()=>validateServiceBook({...book,entries:[entry,entry]},'rs'));
`)(assert);console.log('V7.7 sensor overlays, service history and expanded guided investigations passed');
