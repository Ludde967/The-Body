"""Gjør bildene fra tools/bilder.mjs om til WebP i bilder/: mappekortene på petrolgrønn bakgrunn, kroppen på
forsiden lag for lag, og løse figurer uten bakgrunn.
    python3 tools/bilder_webp.py [/tmp/bilder]
"""
import pathlib, sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

INN = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/tmp/bilder')
UT = pathlib.Path(__file__).resolve().parent.parent / 'bilder'

def apne(navn):
    im = Image.open(INN / f'{navn}.png').convert('RGBA')
    if 'muskler' not in navn: return im
    # Musklene er lyserøde i 3D-visningen, så de skiller seg ut. På bildene får de fargen til ekte muskel.
    m = ImageEnhance.Brightness(ImageEnhance.Color(im.convert('RGB')).enhance(.82)).enhance(.84); m.putalpha(im.getchannel('A'))
    return m

def bakgrunn(b, h):
    """Petrolgrønn som på operasjonsduken, lysere bak motivet."""
    y, x = np.mgrid[0:h, 0:b]; d = np.clip(np.hypot((x / b - .5) / .75, (y / h - .42) / .8), 0, 1)[..., None] ** 1.3
    return Image.fromarray((np.array([22, 98, 102]) * (1 - d) + np.array([6, 46, 51]) * d).round().astype('uint8')).convert('RGBA')

def lagre(im, navn, b, h, q=84): im.resize((b, h), Image.LANCZOS).save(UT / f'{navn}.webp', quality=q, method=6)
def kort(im, navn): lagre(Image.alpha_composite(bakgrunn(*im.size), im).convert('RGB'), navn, 960, 640)

# Mappekortene, 3:2
DYBDE = ['organer-alle', 'matens-reise', 'hjerne', 'oyet', 'oret', 'nesen', 'munnen', 'huden', 'hjertet', 'lungene', 'fordoyelsen', 'nyrene', 'hormoner', 'kjonnsorganer', 'ledd', 'lymfe',
  'fordoyelsen-hele', 'magesekken', 'hormoner-alle', 'mannens-organer', 'tungen', 'tykktarmen', 'leveren', 'strupehodet', 'hjernekamrene', 'hjernestammen', 'lillehjernen', 'ryggmargen', 'urinblaeren', 'skjoldbruskkjertelen', 'binyrene', 'kvinnens-organer', 'livmoren', 'testikkelen', 'prostata',
  'neglen', 'spiseroret', 'endetarmen', 'galleblaeren', 'bukspyttkjertelen', 'bukhinnen', 'mellomgulvet', 'blodareveggen', 'hjernehinnene', 'hjernens-blodarer', 'nervecellen', 'nerven', 'autonome-nervesystemet', 'biskjoldbruskkjertlene', 'brystet', 'lyskekanalen', 'lymfeknuten', 'milten', 'brisselen', 'mandelen', 'beinmargen', 'blodcellene', 'beinvevet', 'muskelfiberen']
for n in ['skjelett', 'muskler', 'organer', 'fysiologi', 'lunger', 'nyrer', 'blodarer', 'nerver', *DYBDE]: kort(apne(n), n)

# Oppgaver: hånden med nummererte nåler, slik de ser ut i oppgavene
im = apne('hand'); im.paste((0, 0, 0, 0), (1124, 0, 1200, 530)); d = ImageDraw.Draw(im)  # lårbeinet i kanten
skrift = ImageFont.load_default(34)
for nr, (x, y), (tx, ty) in [('1', (885, 70), (560, 110)), ('2', (866, 246), (440, 310)), ('3', (824, 506), (540, 540))]:
    d.line([(x, y), (tx, ty)], fill='#ffffff', width=3); d.ellipse([x-7, y-7, x+7, y+7], fill='#ffffff')
    d.ellipse([tx-32, ty-32, tx+32, ty+32], fill='#ffc533' if nr == '2' else '#ffffff'); d.text((tx, ty), nr, fill='#12181b', font=skrift, anchor='mm')
kort(im, 'oppgaver'); lagre(im, 'figur-hand', 1200, 800)

# Hjertet uten bakgrunn, til forsiden og fysiologien
lagre(apne('fysiologi').crop((300, 0, 1000, 800)), 'figur-hjerte', 700, 800)

# Kroppen på forsiden: samme utsnitt i alle lagene, så de ligger nøyaktig oppå hverandre
LAG = {n: apne('lag-' + n) for n in ['skjelett', 'muskler', 'organer', 'blodarer', 'nerver']}
for n, im in LAG.items():
    for b, h, slutt in [(1200, 1425, ''), (720, 855, '-liten')]: im.resize((b, h), Image.LANCZOS).save(UT / f'lag-{n}{slutt}.webp', quality=74, alpha_quality=40, method=6)

# To lag i samme kropp, ett på hver side av midtlinjen
def todelt(a, b, navn):
    im = LAG[b].copy(); im.paste(LAG[a].crop((0, 0, 800, 1900)), (0, 0)); kort(im.crop((140, 0, 1460, 880)), navn)
todelt('muskler', 'skjelett', 'anatomi'); todelt('blodarer', 'muskler', 'kropp')

# Regionene, og kroppen på oversikten: skjelett på den ene halvdelen og muskler på den andre
for n in ['hodet', 'halsen', 'armen', 'brystkassen', 'buken', 'ryggen', 'bekkenet', 'beinet']: kort(apne('region-' + n), 'region-' + n)
def halvt(a, b): im = a.copy(); m = im.width//2; im.paste(b.crop((m, 0, im.width, im.height)), (m, 0)); return im
mus = apne('region-kropp-muskler'); lagre(halvt(apne('region-kropp-skjelett'), mus), 'region-kropp', 760, 1120)
im = halvt(apne('region-kropp-hud'), mus); kort(im.crop((60, 0, 700, 427)).resize((1200, 800), Image.LANCZOS), 'regioner')

# Ikonet i fanen: hjertet
im = apne('fysiologi').crop((330, 0, 930, 600)); Image.alpha_composite(bakgrunn(600, 600), im).convert('RGB').resize((96, 96), Image.LANCZOS).save(UT / 'ikon.png')
