const assert=require('node:assert/strict'),fs=require('node:fs');
const src=fs.readFileSync(require('node:path').join(__dirname,'../index.html'),'utf8');
const check=Function(src.slice(src.indexOf('function pairedChannels('),src.indexOf('function comparisonSettings('))+'return pairedChannels')();
const map={actual:0,command:1,rail:2,desired:3};
const good=['Actual Lambda','Commanded Lambda','Fuel Rail Pressure Actual gauge (kPa)','Fuel Rail Pressure Desired (kPag)'];
assert.equal(check(good,map).railKind,'kpa gauge');
assert.equal(check(good,map).mixtureKind,'lambda');
for(const bad of ['FRP target (kPa)','FRP desired (psig)','FRP desired absolute (kPa)','FRP desired (kPa) gauge absolute','FRP desired (V)','FRP target relative gauge (kPa)']){
 const out=check([...good.slice(0,3),bad],map);
 assert.equal(out.railKind,null,bad);assert.equal(out.mixtureKind,'lambda');
}
for(const bad of ['Commanded AFR','Lambda voltage','Commanded Lambda %','Lambda / AFR','Target']){
 const out=check([good[0],bad,...good.slice(2)],map);
 assert.equal(out.mixtureKind,null,bad);assert.equal(out.railKind,'kpa gauge');
}
assert.equal(check(good,{...map,command:0}).mixtureKind,null);
assert.equal(check(good,{...map,desired:2}).railKind,null);
console.log('Mixture, pressure reference, units and duplicate mapping checks passed');
