const fs=require('fs'),assert=require('node:assert/strict');
const html=fs.readFileSync(require('path').join(__dirname,'../index.html'),'utf8');
const block=(a,b)=>html.slice(html.indexOf(a),html.indexOf(b,html.indexOf(a)));
new Function('assert',block('const palette=','function inScope(')+block('function triangulateModel(','function gpuEngine(')+`
for(const id of Object.keys(VEHICLES)){
 variant=id;build();buildEngineDetail();buildPresentation();
 const report=modelAudit();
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
`)(assert)
console.log('All engine models checked, mirrored gearbox and changed wheelbase detected');
