const fs=require('fs'),assert=require('node:assert/strict');
const html=fs.readFileSync(require('path').join(__dirname,'../index.html'),'utf8');
const block=(a,b)=>html.slice(html.indexOf(a),html.indexOf(b,html.indexOf(a)));
const reports={};
new Function('assert','reports',block('const palette=','function inScope(')+block('function triangulateModel(','function gpuEngine(')+`
for(const id of Object.keys(VEHICLES)){
 variant=id;build();buildEngineDetail();buildPresentation();
 const report=modelAudit();
 reports[id]=report;
 if(id==='rx'){
  for(const [name] of rxPipePairs()){
   const pipe=parts.find(p=>p.name===name);
   for(const vertex of [pipe.m.v[0],pipe.m.v.at(-1)]){
    vertex[1]-=18;
    assert(modelAudit().checks.some(c=>!c.ok&&c.name.startsWith('Competition pipe ends')));
    vertex[1]+=18;
   }
  }
 }
 if(vehicleProfile().family==='escape'&&vehicleProfile().hybrid){
  const oil=parts.find(p=>p.name==='Oil filler cap appearance');
  const dip=parts.find(p=>p.name==='Dipstick pull loop');
  const swap=()=>{[oil.p[0],dip.p[0]]=[dip.p[0],oil.p[0]]};
  swap();
  assert(modelAudit().checks.some(c=>!c.ok&&c.name.startsWith('Hybrid filler D')));
  assert(!partEvidence(dip,modelAudit()).photoURL);
  swap();
  const cap=parts.find(p=>p.name==='High temperature coolant cap');
  const z=cap.p[2];cap.p[2]=-1;
  const bad=modelAudit().checks.filter(c=>!c.ok);
  assert(bad.some(c=>c.name.startsWith('High temperature cap C')));
  assert(bad.some(c=>c.name.startsWith('Coolant cap centers')));
  cap.p[2]=z;
 }
 if(!fordLayout()){
  for(const [part,prefix] of [['Rear right coil spring','Suspension · all spring'],['Front left damper rod','Suspension · dampers']]){
   const piece=parts.find(p=>p.name===part),y=piece.p[1];
   piece.p[1]+=1;
   assert(modelAudit().checks.some(c=>!c.ok&&c.name.startsWith(prefix)),id+' missed '+part);
   piece.p[1]=y;
  }
 }
 const radiator=parts.find(p=>p.name==='Radiator core');
 radiator.p[2]*=-1;
 assert(modelAudit().checks.some(c=>!c.ok&&c.name.startsWith('Radiator on')),id+' missed reversed cooling');
 radiator.p[2]*=-1;
 if(id==='rs'){
  const tank=parts.find(p=>p.name==='Expansion tank');
  const z=tank.p[2];tank.p[2]+=1;
  assert(modelAudit().checks.some(c=>!c.ok&&c.name.startsWith('Expansion tank aligned')));
  tank.p[2]=z;
  parts.push({...radiator,name:'Long coolant pipe A'});
  assert(modelAudit().checks.some(c=>!c.ok&&c.name.startsWith('Long coolant pipes')));
  parts.pop();
 }
 assert(report.sources.every(([label,url])=>label&&url.startsWith('https://')),id+' missing source link');
 for(const side of ['Front left','Front right','Rear left','Rear right']){
 const wheelIndex=parts.findIndex(p=>p.name===side+' wheel / tire');
 const [removed]=parts.splice(wheelIndex,1);
 assert(modelAudit().checks.some(c=>!c.ok&&c.name==='Four wheel positions'),id+' missed wheel loss');
 parts.splice(wheelIndex,0,removed);
 }
 const bad=report.checks.filter(c=>!c.ok);
 assert.deepEqual(bad,[],id+' model mismatch');
 // Existing profiles awaiting manufacturer data may stay visible with a warning.
 // New configurations must include reviewed comparisons before release.
 const backlog=['rx','model-t'];
 assert(report.pending.length&&report.sources.length,id+' lacks limitations or sources');
 if(backlog.includes(id))assert(!report.checks.some(c=>c.kind==='Manufacturer'));
 if(bodyTarget(vehicleProfile())){
  const part=parts.find(p=>p.g==='shell'&&p.presentation);
  const z=part.p[2];part.p[2]=20;
  assert(modelAudit().checks.some(c=>!c.ok&&c.name.startsWith('Finished shell length')),id+' missed body distortion');
  part.p[2]=z;
 }
 if(vehicleProfile().family==='escape'){
  const air=parts.find(p=>p.name.startsWith('Airbox outer'));
  air.p[0]*=-1;
  assert(modelAudit().checks.some(c=>!c.ok&&c.kind==='Manufacturer'),id+' missed reversed air filter');
  air.p[0]*=-1;
 }
 if(id==='rs'||id==='escape20-awd'){
  const battery=parts.find(p=>p.g==='bay'&&p.name==='Representative battery enclosure');
  const [x,y,z]=battery.p;
  battery.p[2]=-1;
  assert(modelAudit().checks.some(c=>!c.ok&&c.name.startsWith('Brake reservoir behind')),id);
  battery.p[2]=z;battery.p[0]=1.8;
  assert(modelAudit().checks.some(c=>!c.ok&&c.name.includes('service landmark order')),id);
  battery.p[0]=x;
 }
 if(id==='rs'){
  const gear=parts.find(p=>p.name==='Gear pair 1 • input');
  gear.m.v[0][1]=3;
  assert(modelAudit().checks.some(c=>!c.ok&&c.name.startsWith('Forward gear')));
 }
 if(!backlog.includes(id))assert(report.sources.length&&report.checks.some(c=>c.kind==='Manufacturer'),id+' lacks manufacturer evidence');
 if(id==='escape20-awd'){
   const wheel=parts.find(p=>p.name==='Front left wheel / tire');
   wheel.p[2]+=0.2;
   assert(modelAudit().checks.some(c=>!c.ok&&c.kind==='Manufacturer'));
 }
 if(id==='rs'){
   const box=parts.find(p=>p.name==='MMT6 manual transaxle');
   box.p[0]*=-1;
   assert(modelAudit().checks.some(c=>!c.ok&&c.name.startsWith('Transmission on')));
 }
}
`)(assert,reports)
const marker=/^const releaseAudits=.*;$/m;
const expected='const releaseAudits='+JSON.stringify(reports,null,0).replace(/</g,'\\u003c')+';';
assert(marker.test(html));
if(process.argv.includes('--write')){
 fs.writeFileSync(require('path').join(__dirname,'../index.html'),html.replace(marker,()=>expected));
}else assert(html.match(marker)[0]===expected,'Garage evidence stale. Review changes and run node tests/model-audit.cjs --write');
console.log('All engine models checked, mirrored gearbox and changed wheelbase detected');

// Exercise the separate electric renderer's actual wheel positions.
new Function('assert',block('const axle=109.3/2','const evReport=')+`
assert(matched);
for(let i=0;i<wheelSites.length;i++){
 const incomplete=wheelSites.filter((_,j)=>i!==j);
 assert(!completeWheels(incomplete));
 assert(!completeWheels([...incomplete,incomplete[0]]));
}
`)(assert);
