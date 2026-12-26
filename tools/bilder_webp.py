"""Gjør bildene fra tools/bilder.mjs om til WebP i bilder/: utsnitt, farger, og bildet på forsiden der
musklene, skjelettet og organene settes sammen til én kropp etter avstanden til hvert punkt.
    python3 tools/bilder_webp.py [/tmp/bilder]
"""
import pathlib, sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

INN = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/tmp/bilder')
UT = pathlib.Path(__file__).resolve().parent.parent / 'bilder'
apne = lambda n: Image.open(INN / f'{n}.png').convert('RGB')

TOMT = 0xfe0000   # ingenting der, bare bakgrunnen

def lagre(im, navn, b, h):
    im.resize((b, h), Image.LANCZOS).save(UT / f'{navn}.webp', quality=84, method=6)

def avstand(navn):
    d = np.asarray(apne(navn + '-dybde')).astype(np.uint32)
    return (d[..., 0] << 16) + (d[..., 1] << 8) + d[..., 2]

def muskler(navn):
    """Musklene er lyserøde i 3D-visningen, så de skiller seg ut. På bildene får de fargen til ekte muskel."""
    im = apne(navn); m = ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(.82)).enhance(.8)
    return Image.composite(im, m, Image.fromarray((avstand(navn) >= TOMT).astype('uint8') * 255))

# Mappekortene, 3:2
for n in ['skjelett', 'organer', 'fysiologi', 'lunger', 'nyrer', 'blodarer', 'nerver']: lagre(apne(n), n, 960, 640)
lagre(muskler('muskler'), 'muskler', 960, 640)

# Oppgaver: hånden med nummererte nåler, slik de ser ut i oppgavene
im = apne('hand'); d = ImageDraw.Draw(im); d.rectangle([1124, 0, 1200, 530], fill=im.getpixel((5, 5)))  # lårbeinet i kanten
skrift = ImageFont.load_default(34)
for nr, (x, y), (tx, ty) in [('1', (885, 70), (560, 110)), ('2', (834, 234), (440, 310)), ('3', (844, 506), (540, 540))]:
    d.line([(x, y), (tx, ty)], fill='#ffffff', width=3); d.ellipse([x-7, y-7, x+7, y+7], fill='#ffffff')
    d.ellipse([tx-32, ty-32, tx+32, ty+32], fill='#ffc533' if nr == '2' else '#ffffff'); d.text((tx, ty), nr, fill='#12181b', font=skrift, anchor='mm')
lagre(im, 'oppgaver', 960, 640)

# Hele kroppen: muskler på den ene siden, skjelett med organene bak ribbeina på den andre
sk, org, mu = (np.asarray(x) for x in (apne('hel-skjelett'), apne('hel-organer'), muskler('hel-muskler')))
kropp = np.where((avstand('hel-skjelett') <= avstand('hel-organer'))[..., None], sk, org).copy()
midt = kropp.shape[1] // 2
kropp[:, :midt] = mu[:, :midt]
kropp = Image.fromarray(kropp)
lagre(kropp.crop((400, 160, 1600, 1660)), 'forside', 1040, 1300)
lagre(kropp.crop((400, 160, 1600, 1660)), 'forside-liten', 640, 800)
lagre(kropp.crop((430, 190, 1570, 950)), 'anatomi', 960, 640)

# Ikonet i fanen: hjertet
apne('fysiologi').crop((330, 0, 930, 600)).resize((96, 96), Image.LANCZOS).save(UT / 'ikon.png')
