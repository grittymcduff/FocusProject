"""Build the pilot reference index from the existing reviewed registers."""
import csv,json,subprocess,pathlib
root=pathlib.Path(__file__).resolve().parents[1]
profiles=json.loads(subprocess.check_output(['node','-e',"""
const s=require('fs').readFileSync('index.html','utf8');
console.log(JSON.stringify(Function(s.slice(s.indexOf('const escapeSource='),s.indexOf('const ENGINE_ARCHITECTURES='))+';return VEHICLES')()))
"""],cwd=root))
for p in profiles.values():
    p['landmarks']=[]
    p['name']=' • '.join(map(str,[p['year'],p['manufacturer'],p['model'],p['engine'],p['drivetrain']]))
for row in csv.DictReader((root/'COMPONENT_AUDIT.csv').open()):
    p=profiles.get(row['Vehicle'])
    if not p: continue
    for kind in ['Diagram','Photo']:
        url=row[kind+' URL']
        if url.startswith('https://'):
            item=[row['Part'],row[kind+' scope'],url]
            if item not in p['landmarks']:p['landmarks'].append(item)
(root/'pilot-data.json').write_text(json.dumps(profiles,ensure_ascii=False,indent=1)+'\n')
