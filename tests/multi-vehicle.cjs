// Node-only V6 structural tests. Browser, GPU and hardware tests remain separate.
// Run: node tests/multi-vehicle.cjs
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'..','index.html'),'utf8');
const scripts=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
assert.equal(scripts.length,5);scripts.forEach(s=>new Function(s));
const s=scripts[0],a=s.indexOf('const palette='),b=s.indexOf('function inScope('),c=s.indexOf('function triangulateModel('),d=s.indexOf('function gpuEngine(');
const test=new Function('assert',s.slice(a,b)+'\n'+s.slice(c,d)+`
const ids=Object.keys(VEHICLES);assert.equal(ids.length,8);assert.equal(new Set(ids.map(caseStorageKey)).size,8);assert.equal(caseStorageKey('rs'),'focus-workshop-cases-v3');
const summary={};
for(let id of ids){variant=id;build();let p=vehicleProfile(),mesh=triangulateModel(parts);
assert(parts.every((x,i)=>x.id===i));assert(mesh.out.every(Number.isFinite));assert.equal(mesh.out.length,mesh.total*7);
assert.equal(parts.filter(x=>/^Piston \\d+ • crown/.test(x.name)).length,p.cylinders);
if(id==='rs')assert.equal(parts.length,774);if(id==='rx')assert.equal(parts.length,745);
if(p.family==='escape'){assert.equal(parts.some(x=>x.g==='turbo'),p.turbo);assert.equal(parts.some(x=>x.g==='hybrid'),p.hybrid);assert.equal(parts.some(x=>x.name.startsWith('Propeller shaft')),p.drivetrain==='AWD');assert.equal(parts.some(x=>x.name.startsWith('Charge inlet')),p.plugIn);if(p.hybrid)assert(parts.filter(x=>x.g==='hybrid').every(x=>x.description.includes('HIGH VOLTAGE')));}
for(let angle of [0,90,180,240,360,480,540,719])for(let part of parts){let pose=enginePose(part,angle,true);assert([...pose.d,pose.a,pose.sy].every(Number.isFinite));assert(pose.sy>0);}
if(p.family==='escape')for(let route of Object.values(escapeFlowPaths(p)))for(let edge of route.edges)for(let name of edge)assert(parts.some(x=>x.name.includes(name)));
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
