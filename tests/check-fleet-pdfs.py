"""Check source page identity using locally supplied OEM PDFs named as in FLEET.csv."""
import csv
from pathlib import Path
import subprocess
import sys

folder = Path(sys.argv[1])
pages = set()
with (Path(__file__).resolve().parents[1] / 'FLEET.csv').open() as stream:
    for row in csv.DictReader(stream):
        if not row['Source']:
            continue
        for link, figure in zip(row['Source'].split(' | '),row['Figure or generation'].split(' | '),strict=True):
            if link.endswith('.html'):
                continue  # Mazda HTML figures are checked separately.
            url, page = link.split('#page=')
            if link in pages:
                continue
            pdf = folder / Path(url).name
            text = subprocess.check_output(['pdftotext','-f',page,'-l',page,str(pdf),'-'],stderr=subprocess.DEVNULL).decode()
            expected = figure if row['Assembly']=='Partial bay' else 'High Voltage Power Cable'
            if expected not in ' '.join(text.split()):
                raise ValueError((link,expected))
            pages.add(link)
print(f'{len(pages)} distinct manufacturer pages matched. Inspect drawings manually for placement.')
