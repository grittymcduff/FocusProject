const fs=require('node:fs'),assert=require('node:assert/strict'),path=require('node:path');
const src=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
const [choices,lookup,build]=new Function(src.slice(src.indexOf('const popularUS='),src.indexOf('function garageMatches('))+'return [popularChoices,fleetReferences,partialAssembly]')();
const rows=['Vehicle,Assembly,Figure or generation,Engine or layout,Source,Electrical coverage,Unconfirmed'];
let reviewed=0;
for(const {name,years} of choices(''))for(const year of years){
 const label=year+' '+name,refs=lookup(label);
 if(!refs.length){rows.push(label+',Pending,,,,Pending,Configuration and geometry and wiring');continue}
 reviewed++;
 const figures=[],titles=[],links=[];
 for(const ref of refs){
  figures.push(ref.figure||ref.title);links.push(ref.url);titles.push(ref.figure?ref.title:'EV');
  const {blocks,routes}=build(ref,false);
  if(ref.layout){
   assert.equal(name,'Mazda CX-5');
   assert.equal(ref.url,'https://www.mazdausa.com/static/manuals/'+year+'/cx-5/contents/07030300.html');
   assert.equal(blocks.length,8);
   const x=n=>blocks.find(b=>b.name===n).x;
   assert(x('Oil dipstick')<x('Oil filler')&&x('Battery')<x('Fuse housing'));
   assert.equal(x('Cooling system cap')>x('Engine coolant reservoir'),ref.layout==='mazdaT');
   assert.equal(refs.length,year<=2021?3:2);
  }else if(ref.figure){
   assert(ref.url.includes('/'+year+'/'+year+'-nissan-'));
   assert.equal(new Set(blocks.map(b=>b.number)).size,blocks.length);
   for(const n of ['Battery','Fuse housing','Brake fluid reservoir','Air cleaner'])assert(blocks.some(b=>b.name===n&&b.x>50),label+' '+n);
   assert(blocks.some(b=>b.name==='Engine coolant reservoir'&&b.x<50));
   assert.equal(routes.length,0);
   assert.equal(ref.title,name==='Nissan Sentra'?'MR20DD':name==='Nissan Kicks'?(year<2025?'HR16DE':'MR20DD'):year===2020?'QR25DE':ref.figure==='WAA0302X'?'PR25DD':'KR15DDT');
  }else{
   assert.equal(ref.modern,year>=(name.endsWith('Y')?2025:2024));
   assert.equal(blocks.filter(b=>b.name==='Wheel').length,4);
   assert(!blocks.some(b=>b.name==='Front drive'));
   assert(build(ref,true).blocks.some(b=>b.name==='Front drive'));
   assert.equal(routes.length,2);assert.equal(build(ref,true).routes.length,3);
   assert.deepEqual(routes[0].at(-1),[94,name.endsWith('Y')?59:57]);
  }
 }
 rows.push([label,refs[0].figure?'Partial bay':'Partial EV',figures.join(' | '),titles.join(' | '),links.join(' | '),refs[0].layout?'Battery and fuse housing only':refs[0].figure?'Fuse housing only':'Approximate HV paths','Trim and dimensions and harness routing and pinouts'].join(','));
}
assert.equal(rows.length,364);assert.equal(reviewed,41);
assert.equal(lookup('2022 Nissan Rogue').length,2);
for(const label of ['2027 Tesla Model Y','2024 Nissan Rogue Sport','2019 Nissan Sentra'])assert.equal(lookup(label).length,0);
const file=path.join(__dirname,'../FLEET.csv'),csv=rows.join('\n')+'\n';
if(process.argv.includes('--write'))fs.writeFileSync(file,csv);
assert(fs.readFileSync(file,'utf8')===csv,'Refresh FLEET.csv after reviewing evidence');
console.log('363 intake records, 41 partial layouts, configuration boundaries and HV routes passed');
