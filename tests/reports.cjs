const assert=require('node:assert/strict');
const src=require('fs').readFileSync(require('path').join(__dirname,'../index.html'),'utf8');
const part=(start,end)=>src.slice(src.indexOf(start),src.indexOf(end,src.indexOf(start)));
new Function('assert',[
 part('function assertLogProfile(', '\n}')+'}',
 part('function parseCSV(', 'function mappings('),
 part('function obdSummary(', 'const DTC_MODES'),
 part('const DTC_HINTS=', '\n'),
 part('const scanUnits=', 'const garage=installGarage()'),
 `
 const header='Engine RPM,STFT (%),LTFT (%),Coolant Temp (F),Vehicle Speed (km/h),Fuel Control Status,Data source,Selected vehicle profile';
 const csv=[header,...[800,801,810,1800,1900,2000].map(n=>[n,n<1000?16:-1,5,194,0,'Closed loop','SYNTHETIC DEMO','rs'].join(','))].join('\\n');
 const log=parseCSV(csv), scan=readScan(log,'rs');
 assert.equal(scan.rows[0].ect,90);assert.match(scan.source,/Simulated/);
 assert.equal(scan.origin,'csvDemo');
 assert.equal(readScan(parseCSV(csv.replaceAll('SYNTHETIC DEMO','Vehicle PCM')),'rs').origin,'csv');
 assert.throws(()=>readScan({headers:[...log.headers,'Data source'],data:log.data},'rs'),/Duplicate data source/);
 assert.equal(readScan(parseCSV(csv.replace('Data source','Data_Source').replaceAll('SYNTHETIC DEMO','Sample')),'rs').origin,'csvDemo');
 const cut=readScan(parseCSV(csv+'\\n850,1'),'rs');
 assert.equal(cut.rows.length,6);
 assert.match(cut.warnings[0],/2 of 8 columns/);
 assert.deepEqual(explainScan('','',cut).ranked,[]);
 assert.deepEqual(explainScan('P0171','',cut).ranked,['lean']);
 assert.equal(parseCSV(csv+'\\nEnd of data').incompleteEnd,'');
 const marked=csv.split('\\n').map((row,i)=>row+','+(i?'6':'Explorer export samples'));
 assert.equal(parseCSV(marked.join('\\n')).incompleteEnd,'');
 const short=readScan(parseCSV(marked.slice(0,-1).join('\\n')),'rs');
 assert.match(short.incompleteEnd,/length mismatch/);
 assert.match(explainScan('P0301 P0171','',scan).lines.join(' '),/Misfire and lean evidence overlap/);
 const shuffled=['RPM,Explorer sample number,Explorer export samples','800,2,2','900,1,2'].join('\\n');
 for(const raw of [true,false])assert.match(parseCSV(shuffled,raw).incompleteEnd,/sequence mismatch/);
 const r=explainScan('P0171 P0171','',scan);
 assert.equal(r.ranked[0],'lean');assert.equal(r.codes.length,1);
 assert.match(r.lines.join(' '),/21.8% at idle/);
 assert.throws(()=>readScan(log,'rx'));
 const specific={headers:[...log.headers,'Garage vehicle ID'],data:log.data.map(row=>[...row,'one'])};
 assert.throws(()=>readScan(specific,'rs','two'));
 assert.equal(readScan(specific,'rs','one').rows.length,6);
 assert.throws(()=>readScan(parseCSV(csv.replace('LTFT','STFT')),'rs'));
 assert.throws(()=>readScan(parseCSV(csv.replace('SYNTHETIC DEMO','Vehicle PCM')),'rs'));
 const split=readScan(parseCSV('RPM,STFT,LTFT,ECT,Speed,IAT,Unused\\nrpm,%,%,°F,mph,F,\\n900,0,2,194,10,68,3\\n950,,2,194,0,68,4'),'rs');
 assert.equal(split.rows[0].ect,90);
 assert.equal(split.rows[0].iat,20);
 assert.equal(split.rows[0].speed,16.09344);
 assert.equal(split.rows[0].st,0);
 assert.equal(split.rows[1].st,undefined);
 assert.deepEqual(split.ignored,['Unused']);
 assert(split.channels.some(x=>x.includes('1/2 readings')));
 assert.throws(()=>readScan(parseCSV('RPM,Speed (mph)\\nrpm,km/h\\n900,20'),'rs'),/Conflicting/);
 assert.throws(()=>readScan(parseCSV('RPM,STFT [%],STFT (%)\\n900,1,1'),'rs'),/Ambiguous/);
 const partial=readScan(parseCSV(csv.replaceAll('Closed loop','Closed loop (feedback fault)')),'rs');
 assert.deepEqual(explainScan('','',partial).ranked,[]);
 const missing=readScan(parseCSV(csv.replaceAll(',0,Closed loop',',,Closed loop')),'rs');
 assert.match(explainScan('','',missing).lines.join(' '),/Insufficient/);
 assert.throws(()=>explainScan('PZZZZ','',scan));
 assert.match(explainScan('P1234','',partial).lines.join(' '),/No verified/);
 const triage=(states,symptom='')=>explainScan('P0301',symptom,partial,{cylinders:4},{P0301:states});
 assert.deepEqual(triage(['History','INACTIVE']).ranked,[]);
 assert.deepEqual(triage(['History'],'lean').ranked,['lean']);
 assert.deepEqual(triage(['History','Active']).ranked,['misfire']);
 assert.match(triage(['Pending']).lines.join(' '),/Verify recurrence/);
 assert.match(triage(['Permanent']).lines.join(' '),/repair history/);
 assert.deepEqual(triage(['History','unknown']).ranked,[]);
 assert.deepEqual(triage(['ambiguous']).ranked,[]);
 assert.deepEqual(triage(['ambiguous'],'lean').ranked,['lean']);
 assert.deepEqual(triage(['Stored']).ranked,['misfire']);
 const manual={id:'rs',cylinders:4,transmission:'6-speed manual',turbo:true};
 for(const code of ['P0174','P0175','P0430','P0305','P0312','P0700']){
  const conflict=explainScan(code,'',partial,manual);
  assert.deepEqual(conflict.ranked,[]);
  assert(conflict.lines.some(line=>line.includes(code)&&line.includes('Excluded')));
 }
 assert.deepEqual(explainScan('P0174 P0301','',partial,manual).ranked,['misfire']);
 assert.deepEqual(explainScan('P0174','',partial,{id:'f150-2020'}).ranked,['lean']);
 assert.deepEqual(explainScan('P0117','',partial,manual).ranked,['temperatureSignal']);
 assert.match(explainScan('P0308','',partial,{cylinders:4}).lines.join(' '),/exceeds/);
 `].join('\n'))(assert);
console.log('CSV identity, units, screening, missing data and generic DTC tests passed');
