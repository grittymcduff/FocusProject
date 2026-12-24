const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const read=name=>fs.readFileSync(path.join(__dirname,'..',name),'utf8');
const js=read('pilot.js');
const compare=new Function('practice',read('dashboard-csv.js')+js.slice(js.indexOf('function comparePairs'),js.indexOf('function comparisonFields'))+';return comparePairs');
const header='Sample,Channel,Unit,Scanner,Reference,Source\n';
const rows='1,Speed,mph,0,0,Observed\n2,Speed,mph,6,8,Observed\n3,Speed,mph,,3,Observed';
assert.match(compare(false)(header+rows),/2 pairs · 1 gaps · mean absolute difference 1 · maximum 2/);
assert.throws(()=>compare(true)(header+rows),/source/i);
assert.throws(()=>compare(false)(header+rows.replace('Observed','Simulation')),/source/i);
assert.throws(()=>compare(false)(header+rows.replace('2,','1,')),/Duplicate/);
assert.throws(()=>compare(false)(header+rows.replace('mph','km\/h')),/units/);
assert.throws(()=>compare(false)(header+rows.replace('6,8','oops,8')),/decimal/);
const profiles=JSON.parse(read('pilot-data.json'));
const register=read('COMPONENT_AUDIT.csv');
for(const p of Object.values(profiles))for(const [part,scope,url] of p.landmarks){
 assert(new URL(url).protocol==='https:');
 assert(register.includes('"'+p.id+'","')&&scope&&part);
}
console.log('Pilot references, paired units, gaps, zeroes, duplicates, source checks passed');
