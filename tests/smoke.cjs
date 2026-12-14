// Node-only structural/calculation smoke tests; not a browser or GPU benchmark.
// Run: node tests/smoke.cjs
const fs=require('node:fs');const path=require('node:path');
function run(html){
 const scripts=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]);if(scripts.length!==5)throw Error('Expected 5 scripts');for(const s of scripts)new Function(s);
 const s=scripts[0],start=s.indexOf('const palette='),end=s.indexOf('function inScope('),a=s.indexOf('function triangulateModel('),b=s.indexOf('function gpuEngine(');if([start,end,a,b].some(x=>x<0))throw Error('Model functions missing');
 const result=new Function(s.slice(start,end)+'\n'+s.slice(a,b)+`
 variant='rs';build();let rs=triangulateModel(parts),count=parts.length,turbo=parts.filter(p=>p.g==='turbo').length;
 if(count!==774||turbo!==51||rs.out.length!==rs.total*7||rs.out.some(v=>!Number.isFinite(v)))throw Error('RS mesh invalid');
 let p=parts.find(p=>p.name==='Piston 1 • crown & skirt');if(Math.abs(enginePose(p,0,true).d[1]-enginePose(p,180,true).d[1]-.36)>1e-8)throw Error('Piston stroke mismatch');
 for(let a of [0,90,180,270,360,540,719])for(let p of parts){let t=enginePose(p,a,true);if(![...t.d,t.a,t.sy].every(Number.isFinite)||t.sy<=0)throw Error('Invalid animation pose');}
 variant='rx';build();let rx=triangulateModel(parts);if(parts.length!==745||parts.some(p=>p.g==='pcv')||rx.out.some(v=>!Number.isFinite(v)))throw Error('RX mesh invalid');
 return {rs:count,rx:parts.length,turbo,rsTriangles:rs.total/3,rxTriangles:rx.total/3};`)();
 if(!s.includes('gl.RGBA8')||!s.includes('gl.FRAMEBUFFER_COMPLETE')||!s.includes('precision highp int;'))throw Error('GPU pick/precision guard missing');
 for(let i=1;i<=774;i++){let r=i%256,g=Math.floor(i/256)%256,b=Math.floor(i/65536);if(r+g*256+b*65536!==i)throw Error('ID round trip');}
 return result;
}
console.log('Focus smoke tests passed:',run(fs.readFileSync(path.join(__dirname,'..','index.html'),'utf8')));
