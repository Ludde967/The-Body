#!/usr/bin/env python3
"""Lager mikroskop.json og bildene i bilder/mikroskop/ fra originalbildene fra Wikimedia Commons.

Bruk: python3 tools/mikroskop_lag.py <mappe med nedlastede bilder> <metadata.json>
Tekster, valg av bilde, utsnitt og merker står i tools/mikroskop_tekster.py.
Metadataene er hentet fra Commons (tittel, opphav, lisens), så kilden alltid følger bildet."""
import json, sys, urllib.parse
from pathlib import Path
from PIL import Image, ImageOps
sys.path.insert(0, str(Path(__file__).parent))
from mikroskop_tekster import MAPPER, LES, T, BILDE

ROT = Path(__file__).resolve().parent.parent
kilder, meta = Path(sys.argv[1]), json.load(open(sys.argv[2]))
ut = ROT / 'bilder' / 'mikroskop'; ut.mkdir(parents=True, exist_ok=True)
LURL = {'CC0': 'https://creativecommons.org/publicdomain/zero/1.0/'}
snitt = []
for id_, mappe, no, la, kort, f, kjenn in T:
    if id_ not in BILDE: print('uten bilde:', id_); continue
    b = BILDE[id_]; m = meta[b['fil']]
    im = ImageOps.exif_transpose(Image.open(kilder / b['fil'].replace(' ', '_'))).convert('RGB')
    if 'utsnitt' in b:
        x0, y0, x1, y1 = b['utsnitt']; im = im.crop((round(x0*im.width), round(y0*im.height), round(x1*im.width), round(y1*im.height)))
    im.save(ut / f'{id_}.webp', quality=82, method=6)
    ImageOps.fit(im, (720, 480), Image.LANCZOS, centering=b.get('midt', (.5, .5))).save(ut / f'{id_}-liten.webp', quality=78, method=6)
    side = 'https://commons.wikimedia.org/wiki/File:' + urllib.parse.quote(b['fil'].replace(' ', '_'))
    fri = m['lis'] == 'Public domain'
    snitt.append(dict(id=id_, mappe=mappe, no=no, la=la, kort=kort, f=f, kjenn=kjenn, alt=[n for m_ in b['merker'] for n in m_[2:4]], farging=b['farging'], w=im.width, h=im.height,
        merker=[dict(x=x, y=y, no=n, la=l, t=t) for x, y, n, l, t in b['merker']],
        kilde=dict(tittel=b['fil'].rsplit('.', 1)[0], url=side, av=b.get('av') or m['av'], lisens='Falt i det fri' if fri else m['lis'],
            lisensurl=side if fri else LURL.get(m['lis']) or m['lurl'], utsnitt='utsnitt' in b)))
brukt = {s['mappe'] for s in snitt}
json.dump(dict(mapper=[dict(id=a, no=b, la=c, om=d, bilde=e) for a, b, c, d, e in MAPPER if a in brukt], lesehjelp=LES, snitt=snitt),
    open(ROT / 'mikroskop.json', 'w'), ensure_ascii=False, separators=(',', ':'))
with open(ROT / 'ATTRIBUTION-Mikroskop.md', 'w') as f:
    f.write('# Kilder til mikroskopbildene\n\nAlle bildene er fra Wikimedia Commons. De er skalert ned og lagret som WebP, og noen er beskåret. Navnene ligger utenpå bildet på siden. Bilder under CC BY-SA deles videre under samme lisens.\n\n| Preparat | Bilde | Opphav | Lisens |\n|---|---|---|---|\n')
    for s in snitt: k = s['kilde']; f.write(f"| {s['no']} | [{k['tittel']}]({k['url'].replace('(', '%28').replace(')', '%29')}){', beskåret' if k['utsnitt'] else ''} | {k['av']} | [{k['lisens']}]({k['lisensurl'].replace('(', '%28').replace(')', '%29')}) |\n")
print(len(snitt), 'preparater,', round(sum(p.stat().st_size for p in ut.glob('*.webp')) / 1e6, 1), 'MB')
