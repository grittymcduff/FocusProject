function assertLogProfile(log,id,carId=null){
 const column=name=>{
  const ids=log.headers.map((h,i)=>h.trim().toLowerCase()===name?i:-1).filter(i=>i>=0);
  if(ids.length>1)throw Error('Duplicate vehicle identity column.');
  return ids[0]??-1;
 };
 const i=column('selected vehicle profile'),car=column('garage vehicle id');
 if(car>=0&&log.data.some(r=>String(r[car]||'').trim()!==(carId||'')))throw Error('This CSV belongs to another garage entry. Open the original vehicle.');
 if(i<0)return false;
 if(log.data.some(r=>String(r[i]||'').trim()!==id))throw Error('CSV contains a missing or different selected vehicle profile. Select its original vehicle before importing.');
 return true;
}
function parseCSV(text,raw=false){
 function checkExport(headers,data){
  const indices=name=>headers.flatMap((h,i)=>h.trim().toLowerCase()===name?[i]:[]);
  const totals=indices('explorer export samples'),order=indices('explorer sample number');
  if(totals.length&&(totals.length!==1||data.some(r=>r[totals[0]]!==String(data.length))))
   return 'Recording length mismatch. The export sample count is inconsistent with the '+data.length+' imported samples. Reload the original export before interpreting fuel patterns.';
  if(order.length&&(order.length!==1||data.some((r,i)=>r[order[0]]!==String(i+1))))
   return 'Recording sequence mismatch. Samples may be missing, duplicated or reordered. Reload the original export.';
  return '';
 }
 text=text.replace(/^\uFEFF/,'');let lines=text.split(/\r?\n/).slice(0,30),head=raw?lines[0].replace(/"(?:[^"]|"")*"/g,''):lines.find(s=>/rpm|engine speed/i.test(s)&&/trim|stft|ltft|time|afr|lambda/i.test(s))||lines[0];let sep=[',',';','\t'].sort((a,b)=>head.split(b).length-head.split(a).length)[0];
 let rows=[],r=[],v='',quote=false;for(let i=0;i<text.length;i++){let c=text[i];if(c==='"'){if(quote&&text[i+1]==='"'){v+='"';i++}else quote=!quote}else if(!quote&&c===sep){r.push(v.trim());v=''}else if(!quote&&(c==='\n'||c==='\r')){if(c==='\r'&&text[i+1]==='\n')i++;r.push(v.trim());if(r.some(Boolean)||(raw&&r.length>1))rows.push(r);
 if(raw&&rows.length>50001)throw Error('Use a shorter recording.');
 r=[];v=''}else v+=c}if(quote)throw Error('Unclosed quoted field');r.push(v.trim());if(r.some(Boolean)||(raw&&r.length>1))rows.push(r);
 if(raw){
  const [headers,...data]=rows;
  if(!headers||!data.length)throw Error('Include a header followed by readings.');
  if(headers.length>128||data.length>50000||headers.length*data.length>500000)throw Error('Use a smaller recording or fewer channels.');
  if(data.some(r=>r.length!==headers.length))throw Error('Uneven column counts. Keep missing cells empty.');
  return {headers,data,skipped:0,incompleteEnd:checkExport(headers,data)};
 }
 let h=rows.findIndex(r=>r.some(c=>/rpm|engine speed/i.test(c))&&r.some(c=>/trim|stft|ltft|time|afr|lambda/i.test(c)));if(h<0)h=rows.findIndex(r=>r.length>1&&r.some(c=>/[a-z]/i.test(c)));if(h<0)throw Error('No header found');let headers=rows[h];
 const candidate=rows[h+1];
 const unitRow=candidate?.length===headers.length&&candidate.some(Boolean)&&candidate.every(v=>!v||/^(?:rpm|%|°?[CF]|mph|km\/h|kph|kpa|psi|bar|v|s|sec|ms|hz|g\/s|kg\/h|a|kw|°|ratio|fraction|percent)$/i.test(v))?candidate:null;
 const start=h+(unitRow?2:1);
 const last=rows.at(-1);
 let incompleteEnd=last.length<headers.length&&last.some(c=>c!==''&&Number.isFinite(Number(c)))
  ?'Possible incomplete recording. The last row has '+last.length+' of '+headers.length+' columns. Earlier readings remain visible. Finish exporting and reload before comparing or interpreting fuel patterns.':'';
 const data=[],breaks=new Set();
 for(let i=start;i<rows.length;i++){
  const row=rows[i];
  if(row.length===headers.length&&row.some(c=>c!==''&&Number.isFinite(Number(c))))data.push(row);
  else if(data.length)breaks.add(data.length);
 }
 incompleteEnd=checkExport(headers,data)||incompleteEnd;
 if(!data.length)throw Error('No numeric data');return{headers,data,breaks,unitRow,incompleteEnd,skipped:rows.length-start-data.length};
}
