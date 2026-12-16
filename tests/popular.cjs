const assert=require('node:assert/strict');
const src=require('node:fs').readFileSync(require('node:path').join(__dirname,'../index.html'),'utf8');
const [groups,find]=new Function(src.slice(src.indexOf('const popularUS='),src.indexOf('function garageMatches('))+'return [popularUS,popularChoices]')();
assert.equal(new Set(groups.map(([g])=>g)).size,50);
const all=find('');
assert.equal(new Set(all.map(r=>r.name)).size,55);
const keys=new Set();
for(const [family,models] of groups){
 assert(new Set(Object.values(models).flat()).size>=3,family);
 for(const [name,years] of Object.entries(models))for(const year of years){
  assert(year>=2020&&year<=2026);
  const label=year+' '+name;
  assert(!keys.has(label));keys.add(label);
  assert(find(label).some(r=>r.name===name&&r.years.length===1&&r.years[0]===year),label);
 }
}
assert.equal(keys.size,363);
assert.equal(find('2023 Chevy Trax').length,0);
assert.equal(find('2024 Kia K4').length,0);
assert.equal(find('2025 Kia Forte').length,0);
assert.equal(find('2024 Grand Highlander')[0].name,'Toyota Grand Highlander');
console.log('50 sales groups, 55 model names and 363 unique quick picks passed');
