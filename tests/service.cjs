const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const read=f=>fs.readFileSync(path.join(__dirname,'..',f),'utf8');
const data=k=>JSON.parse(read('service-data/'+k+'.json'));
const {labels,counts,variants}=data('index');
for(const line of read('FLEET.csv').trim().split('\n').slice(1)){
 const key=line.split(',')[0].toUpperCase().replace(/[^A-Z0-9]/g,'');
 assert(labels[key]&&[key,...Object.keys(variants[key]||{})].some(k=>counts[k].some(Boolean)),key);
}
for(const [k,sizes] of Object.entries(counts)){
 const records=data(k);
 assert.deepEqual(records.map(rows=>Object.keys(rows).length),sizes);
 for(const [id,row] of Object.entries(records[1]))assert(/^\d+$/.test(id)&&row.length===6&&Array.isArray(row[4]),k);
}
assert(data('2023NISSANARIYA')[0]['23V131000']);
assert(Object.values(data('2021FORDESCAPE')[1]).some(row=>row[1]==='SSM 49571'));
console.log('Service records and variant coverage passed');
