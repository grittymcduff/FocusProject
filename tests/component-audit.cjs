const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const root=__dirname+'/../',src=fs.readFileSync(root+'index.html','utf8');
function section(a,b){
 const start=src.indexOf(a),end=src.indexOf(b,start);
 assert(start>=0&&end>start,a);
 return src.slice(start,end);
}
const rows=[['Vehicle','Assembly','Index','Part','Diagram scope','Diagram URL','Photo scope','Photo URL','Limit','Geometry SHA256','Review status']];
function record(vehicle,group,index,name,geometry,e={}){
 assert(name&&group&&vehicle);
 for(const url of [e.diagramURL,e.photoURL])if(url)assert.equal(new URL(url).protocol,'https:');
 const digest=geometry?crypto.createHash('sha256').update(JSON.stringify(geometry)).digest('hex'):'';
 rows.push([vehicle,group,index,name,e.diagram||'Unverified',e.diagramURL||'',e.photo||'Unverified',e.photoURL||'',e.limit||'Placement and routing unverified',digest,group==='Pending'?'No model':e.diagramURL&&e.photoURL?'Both references, installation unverified':e.diagramURL?'Missing photo':e.photoURL?'Missing diagram':'Missing diagram and photo']);
}
new Function('record','assert',section('const palette=','function drawCanvas(')+section('function installedVertices(','function installLocator(')+section('function triangulateModel(','function gpuEngine(')+`
for(const id of Object.keys(VEHICLES)){
 variant=id;build();buildEngineDetail();buildPresentation();
 const report=modelAudit(),profile=vehicleProfile();
 let front=Infinity,rear=-Infinity,photos=0,diagrams=0;
 for(const p of parts.filter(p=>p.presentation&&p.g==='shell')){
  for(const v of installedVertices(p)){front=Math.min(front,v[2]);rear=Math.max(rear,v[2])}
 }
 assert(front<rear,id);
 for(const p of parts){
  const vertices=installedVertices(p),e=partEvidence(p,report);
  assert(vertices.length&&vertices.every(v=>v.every(Number.isFinite)),id+' '+p.name);
  if(!p.legacyShell&&p.g!=='shell'&&!p.schematicOnly)
   assert(vertices.every(v=>v[2]>=front-.01&&v[2]<=rear+.01),id+' beyond body length '+p.name);
  if(e.photoURL)photos++;
  if(e.diagramURL)diagrams++;
  if(e.diagramURL&&p.bayTwin){
   const bay=parts.find(b=>b.g==='bay'&&b.name===p.bayTwin);
   assert.equal(e.diagramURL,partEvidence(bay,report).diagramURL);
   assert.match(e.diagram,/shared bay landmark/);
   assert(!partEvidence(p,{...report,checks:[]}).diagramURL);
  }
  if(profile.family==='xc60'&&e.diagramURL){
   assert.match(e.diagramURL,/volvocars.com/);
   assert.equal(e.diagramURL.includes('recharge-plug-in-hybrid'),!!profile.electricRear);
   assert(!partEvidence(p,{...report,checks:[]}).diagramURL);
  }
  record(id,p.g,p.id+1,p.name,[vertices.map(v=>v.map(n=>+n.toFixed(6))),p.m.f],e);
 }
 if(id==='rs')for(const side of ['left','right']){
  const height=end=>parts.find(p=>p.name===end+' door handle '+side).p[1];
  assert(Math.abs(height('Front')-height('Rear'))<.10,'Handle slope across doors');
 }
 assert.equal(photos,id==='rs'?21:id.startsWith('escape-hev-')?8:0,id+' photos');
 const shared=id==='rs'?2:profile.family==='rogue'?2:profile.family==='trax'?3:profile.family==='escape'?1:0;
 assert.equal(diagrams,shared+(profile.family==='xc60'?3:0)+fordLandmarks(profile).length+servicePoints(profile).filter(Boolean).length+(profile.family==='rogue'?roguePoints().length:0),id+' diagram links');
}
`)(record,assert);
const [choices,lookup,build]=new Function(section('const popularUS=','function garageMatches(')+'return [popularChoices,fleetReferences,partialAssembly]')();
for(const {name,years} of choices(''))for(const year of years){
 const label=year+' '+name,refs=lookup(label);
 if(!refs.length)record(label,'Pending',0,'No model',null,{limit:'No component inventory'});
 for(const ref of refs)for(const dual of ref.figure?[false]:[false,true]){
  const {blocks,routes}=build(ref,dual),group=ref.title+(ref.figure?'':dual?' dual example':' rear example');
  assert(blocks.length);
  blocks.forEach((b,i)=>record(label,group,i+1,b.name,b,{diagram:ref.figure?ref.figure+' item '+b.number+' (landmark only)':'Layout reference only',diagramURL:ref.url}));
  routes.forEach((r,i)=>record(label,group,i+1,'Illustrative HV path',r));
 }
}
// Ariya uses a dedicated canvas. Changes to its drawing invalidate the inventory.
const ev=section('const axle=109.3/2','const evReport=')+section('for(const {side,x} of wheelSites)','ctx.clearRect(0,0,1152,552)');
const components=['Body shell','Front fascia','Front light bar','Rear fascia','Rear light bar','Underfloor pack'];
for(const end of ['Front','Rear']){
 for(const item of ['axle','drive unit','electronics'])components.push(end+' '+item);
 for(const side of [-1,1])for(const item of ['tire','rim','disc','hub',...Array.from({length:5},(_,i)=>'spoke '+(i+1))])
  components.push(end+' side '+side+' '+item);
}
components.forEach((name,i)=>record('2023 Nissan Ariya ENGAGE+ e-4ORCE','Canvas',i+1,name,ev));
const csv=rows.map(row=>row.map(v=>'"'+String(v).replaceAll('"','""')+'"').join(',')).join('\n')+'\n';
const file=root+'COMPONENT_AUDIT.csv';
if(process.argv.includes('--write'))fs.writeFileSync(file,csv);
else assert(fs.readFileSync(file,'utf8')===csv,'Component inventory changed. Review evidence and geometry before regenerating.');
console.log(rows.length-1,'vehicle component and pending records');
