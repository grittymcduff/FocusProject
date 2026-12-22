const assert=require('node:assert/strict');
const src=require('fs').readFileSync(require('path').join(__dirname,'../index.html'),'utf8');
const section=(a,b)=>src.slice(src.indexOf(a),src.indexOf(b,src.indexOf(a)));
new Function('assert',section('const palette=','function drawCanvas(')+section('function installedVertices(','function installLocator(')+`
for(const id of Object.keys(VEHICLES)){
 variant=id;build();buildEngineDetail();buildPresentation();
 const {edges,wheels}=locationShell();
 assert(edges.length>100,id);assert.equal(wheels.length,8);
 assert([...edges,...wheels].flat(2).every(Number.isFinite));
 for(const p of parts){
  scope='engine';explode=.82;presentation.hood=true;
  const v=installedVertices(p);
  scope='vehicle';explode=0;presentation.hood=false;
  for(const i of [0,v.length-1])assert(Math.hypot(...sub(v[i],vertex(p,p.m.v[i])))<1e-7,id+' '+p.name);
 }
 if(id==='rs')assert(installedVertices(parts.find(p=>p.name==='MMT6 manual transaxle')).every(v=>v[0]<0));
}
`)(assert);
console.log('All 16 wireframes and assembled positions passed');
