"""Optional network check for HTML diagrams. Record changes for manual review."""
import csv
import hashlib
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urljoin

root = Path(__file__).resolve().parents[1]
manifest = []
with (root / 'FLEET.csv').open() as source:
    for row in csv.DictReader(source):
        if not row['Source'].endswith('.html'):
            continue
        url = row['Source'].split(' | ')[0]
        page = urlopen(url, timeout=20).read()
        assert b'Engine Compartment Overview' in page
        for figure in dict.fromkeys(row['Figure or generation'].split(' | ')):
            path = 'img/' + figure + '.png'
            assert path.encode() in page
            link = urljoin(url, path)
            image = urlopen(link, timeout=20).read()
            assert image.startswith(b'\x89PNG')
            manifest.append(hashlib.sha256(image).hexdigest()+'  '+link)
assert len(manifest)==8
assert manifest == (root/'tests/mazda-sources.sha256').read_text().splitlines()
print('Six Mazda manuals and eight reviewed drawings matched')
