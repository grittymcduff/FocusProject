// Node-only OBD protocol fixture tests; not a physical adapter test.
const OBD_PIDS={"11":{"key":"throttle","label":"Throttle position","unit":"%","n":1},"23":{"key":"rail","label":"DI rail gauge pressure","unit":"kPa","n":2},"24":{"key":"o2EqV","label":"Wide-range O₂ S1 ratio (voltage PID)","unit":"ratio","n":4},"33":{"key":"baro","label":"BARO absolute","unit":"kPa","n":1},"34":{"key":"o2Eq","label":"Wide-range O₂ S1 ratio (SAE)","unit":"ratio","n":4},"42":{"key":"voltage","label":"Control module voltage","unit":"V","n":2},"44":{"key":"cmdEq","label":"Commanded equivalence ratio (SAE)","unit":"ratio","n":2},"59":{"key":"railAbs","label":"Fuel rail absolute pressure","unit":"kPa","n":2},"03":{"key":"loop","label":"Fuel system status 1","unit":"","n":2},"04":{"key":"load","label":"Calculated load","unit":"%","n":1},"05":{"key":"ect","label":"Coolant temperature","unit":"°C","n":1},"06":{"key":"st","label":"STFT bank 1","unit":"%","n":1},"07":{"key":"lt","label":"LTFT bank 1","unit":"%","n":1},"0B":{"key":"map","label":"MAP absolute","unit":"kPa","n":1},"0C":{"key":"rpm","label":"Engine speed","unit":"RPM","n":2},"0D":{"key":"speed","label":"Vehicle speed","unit":"km/h","n":1},"0F":{"key":"iat","label":"Intake air temperature","unit":"°C","n":1},"2E":{"key":"purge","label":"Commanded EVAP purge","unit":"%","n":1}};
function obdDecode(pid,a){
 let x=a[0],word=x*256+(a[1]||0);switch(pid){
 case '03':return x;
 case '04':case '11':case '2E':return x*100/255;
 case '05':case '0F':return x-40;
 case '06':case '07':return (x-128)*100/128;
 case '0B':case '0D':case '33':return x;
 case '0C':return word/4;
 case '23':case '59':return word*10;
 case '42':return word/1000;
 case '44':case '34':case '24':return word/32768;
 default:throw Error('Unlisted PID');
 }}
function obdParse(text,pid,n){
 // Headers ON, CAN 11-bit PCM response 7E8 only, ELM auto-formatting.
 // Accept explicit single-frame length byte or ELM output with PCI stripped.
 let found=[];
 for(let raw of text.split(/[\r\n]+/)){
 let s=raw.trim().toUpperCase().replace(/>/g,'').trim();if(!s)continue;
 let compact=s.replace(/\s+/g,'');if(!/^7E8[0-9A-F]+$/.test(compact))continue;
 let tail=compact.slice(3);if(tail.length%2)continue;
 let a=tail.match(/../g).map(x=>parseInt(x,16));
 if(a[0]===0x41){/* auto-format stripped PCI */}
 else if(a[0]>=n+2&&a[0]<=7&&a[1]===0x41&&a.length>=a[0]+1)a=a.slice(1,1+a[0]);
 else continue;
 if(a[0]===0x41&&a[1]===parseInt(pid,16)&&a.length>=n+2)found.push(a.slice(2,2+n));
 }
 if(!found.length)return null;
 if(found.some(x=>x.some((v,i)=>v!==found[0][i])))throw Error('Conflicting PCM responses for '+pid);
 return found[0];
}
function obdSupported(start,bytes){
 const out=[];for(let i=1;i<=32;i++)if(bytes[(i-1)>>3]&(0x80>>((i-1)%8)))out.push((start+i).toString(16).toUpperCase().padStart(2,'0'));return out;
}
function obdSummary(rows){
 const good=r=>r.loop===2&&r.ect>=75&&r.speed===0&&Number.isFinite(r.rpm)&&Number.isFinite(r.st)&&Number.isFinite(r.lt)&&Number.isFinite(r.ect);
 const groups=[['Warm closed-loop stationary idle (500–1100 RPM)',r=>r.rpm>=500&&r.rpm<=1100],['Warm closed-loop stationary 1500–2500 RPM',r=>r.rpm>=1500&&r.rpm<=2500]];
 return groups.map(([label,test])=>{let a=rows.filter(r=>good(r)&&test(r));let avg=k=>a.length?a.reduce((s,r)=>s+r[k],0)/a.length:null;return{label,n:a.length,st:avg('st'),lt:avg('lt'),total:a.length?a.reduce((s,r)=>s+((1+r.st/100)*(1+r.lt/100)-1)*100,0)/a.length:null};});
}
function obdAllowed(command){
 return ['ATZ','ATE0','ATL0','ATS1','ATH1','ATSP6','ATCAF1','ATSH7E0','ATCRA7E8'].includes(command)||(/^01[0-9A-F]{2}$/.test(command)&&(['00','20','40'].includes(command.slice(2))||Object.prototype.hasOwnProperty.call(OBD_PIDS,command.slice(2))));
}
const assert=require('node:assert/strict');assert.deepEqual(obdParse('7E8 03 41 06 99 00 00 00 00\r>','06',1),[153]);assert.equal(obdParse('7E9 03 41 06 99','06',1),null);assert.equal(obdParse('NO DATA','06',1),null);assert.equal(obdDecode('0C',[31,64]),2000);assert.equal(obdDecode('06',[153]),19.53125);assert.deepEqual(obdSupported(0,[128,0,0,1]),['01','20']);assert(!obdAllowed('04'));assert(obdAllowed('0106'));assert(!obdAllowed('22F190'));assert(!obdAllowed('ATSH123'));console.log('OBD protocol fixture tests passed');
