"""Build US model-family indexes from official NHTSA flat files. Run from repo root."""
import collections, csv, hashlib, json, re, sys, zipfile
from pathlib import Path
from urllib.request import urlretrieve

cache = Path(sys.argv[1])
cache.mkdir(exist_ok=True, parents=True)
out = Path('service-data')
out.mkdir(exist_ok=True)
def norm(s):
    return re.sub('[^A-Z0-9]', '', s.upper())
labels = [r['Vehicle'] for r in csv.DictReader(open('FLEET.csv'))]
labels += ['1996 Ford F-150','2015 Nissan Rogue','2016 Ford Focus','2017 Chevrolet Trax','2021 Ford Escape','2023 Nissan Ariya','2024 Volvo XC60']
targets = {norm(v):v for v in labels}
data = {k:[{},{}] for k in targets}
sources = {}
variants = collections.defaultdict(dict)
families = sorted(targets,key=len,reverse=True)
from functools import lru_cache
@lru_cache(None)
def match(year,make,model):
    key=norm(year+make+model)
    if key in targets:return key
    if not year.isdigit() or not 1996<=int(year)<=2026:return None
    for family in families:
        if not key.startswith(family):continue
        suffix=key[len(family):]
        if not re.fullmatch(r'(?:SD|SUPERDUTY|[1-6]500(?:HD)?|EV|PHEV|HEV|HYBRID|PLUGINHYBRID|HV|PRIME|LIGHTNING|ENERGI|HYBRIDELECTRIC|HYBRIDVEHICLE)',suffix):continue
        variants[family][key]=year+' '+make+' '+model
        data.setdefault(key,[{},{}])
        return key
    return None
files = ['rcl/FLAT_RCL_'+p+'_2010.zip' for p in ('PRE','POST')]
files += ['tsbs/TSBS_RECEIVED_'+p+'.zip' for p in ('1995-1999','2000-2004','2005-2009','2010-2014','2015-2019','2020-2024','2025-2026')]
for f in files:
    path = cache / Path(f).name
    url = 'https://static.nhtsa.gov/odi/ffdd/'+f
    if not path.exists():
        urlretrieve(url,path)
    z = zipfile.ZipFile(path)
    info, = z.infolist()
    sources[url] = [info.date_time[:3],hashlib.sha256(path.read_bytes()).hexdigest()]
    recall = f.startswith('rcl/')
    for raw in z.open(info):
        try:
            line=raw.decode('utf8')
        except UnicodeDecodeError:
            line=raw.decode('cp1252','replace')
        a=line.rstrip('\r\n').split('\t')
        if len(a)<(23 if recall else 14):continue
        if recall:
            if a[10]!='V':continue
            make,model,year=a[2:5]
        else:
            make,model,year=a[7:10]
        key=match(year,make,re.sub(r'^redundant +','',model,flags=re.I) if recall else model)
        if not key:continue
        recalls,docs=data[key]
        if recall:
            recalls[a[1]]=[a[15],a[5],a[6],*a[19:22]]
        else:
            doc=docs.setdefault(a[0],[a[4],a[3],a[6],a[5],[],a[13]])
            if a[10] and a[10] not in doc[4]:doc[4].append(a[10])
manifest={}
for key,(r,d) in data.items():
    body=json.dumps([r,d],ensure_ascii=False,separators=(',',':')).encode()
    (out/(key+'.json')).write_bytes(body)
    manifest[key]=[len(r),len(d)]
(out/'index.json').write_text(json.dumps(dict(sources=sources,counts=manifest,labels=targets,variants=variants),indent=2)+'\n')
print('counts',len(data),sum(len(r) for r,d in data.values()),sum(len(d) for r,d in data.values()))
print('empty',[k for k,(r,d) in data.items() if not r and not d])
print('unmatched',[k for k in targets if not any(data[k]) and k not in variants])
