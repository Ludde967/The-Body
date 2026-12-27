"""Lager de lette modellene til «Hele kroppen» (kropp.html): muskler, blodårer og nerver.
Skjelettet og organene bruker de lette filene som allerede finnes i modeller/.

  python3 tools/kropp_pakk.py      (trenger numpy, scipy, fast-simplification, trimesh og embreex)

Skriver modeller/kropp-*.bin og kropp.json. Kjør på nytt når muscles.*, vessels.* eller nerves.* endres."""
import gzip, json, pathlib, sys
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from nettpakke import Pakke
from nettverktoy import sveis, areal, forenkle, skygge
from scipy.spatial import cKDTree
R = pathlib.Path(__file__).resolve().parent.parent

def raa(fil):
    b = (R/fil).read_bytes(); return gzip.decompress(b) if b[:2] == b'\x1f\x8b' else b
def nett(b, g):
    q = np.frombuffer(b, np.uint16, g['v']*3, g['p']).reshape(-1, 3); mn, mx = np.array(g['mn']), np.array(g['mx'])
    f = np.frombuffer(b, np.uint32 if g.get('i32') else np.uint16, g['n'], g['i']).reshape(-1, 3).astype(np.int64)
    return mn + q/65535*(mx-mn), f
def lett(v, f, andel, minst=80, tap=.10):
    """Forenkler, men gir seg før tynne deler forsvinner (mål: flaten skal ikke krympe mer enn tap)."""
    v, f = sveis(v, f, 1e-5); A = areal(v, f); mal = max(int(len(f)*andel), minst)
    while mal < len(f)*.85:
        w, g = forenkle(v, f, mal, 4)
        if len(g) and areal(w, g) > A*(1-tap): return w, g
        mal = int(mal*1.35)
    return v, f
def fakta(d, felt): return {k: d[k] for k in ('id', 'no', 'la', 'region', 'sub', 'lag', 'kind', 'alt', *felt) if d.get(k)}

ut = {}
# Muskler: bare høyre side lagres. Siden speiler den til venstre.
M = json.loads((R/'muscles.json').read_text()); b = raa('muscles.bin'); P = Pakke(); L = []; deler = []
for d in M['muscles'] + [dict(id=f'pynt{i}', pynt=1, paired=x.get('mirror'), geo=x['geo']) for i, x in enumerate(M['decor'])]:
    g = d['geo']; v, f = nett(b, g); w, h = lett(v, f, .24, 120); i = cKDTree(v).query(w)[1]
    t = np.frombuffer(b, np.uint8, g['v'], g['t'])[i] if 't' in g else np.full(len(w), 255, np.uint8)
    fd = np.frombuffer(b, np.int8, g['v']*3, g['d']).reshape(-1, 3)[i].astype(int) + 127 if 'd' in g else np.tile([127, 254, 127], (len(w), 1))
    tv = np.round(np.frombuffer(b, np.int16, g['v'], g['a'])[i]/10).astype(int) + 32768 if 'a' in g else np.round(w[:, 0]*1e4).astype(int) + 32768  # plass på tvers av fibrene, i 0,1 mm
    deler.append((d, w, h, t, np.clip(fd, 0, 254), tv))
bv, bf = nett(b, M['bones']); V = [bv]; F = [bf]; n = len(bv)
for d, w, h, *_ in deler:
    for s in ((1, -1) if d.get('paired') else (1,)): V.append(w*[s, 1, 1]); F.append((h if s > 0 else h[:, ::-1]) + n); n += len(w)
V, F = np.concatenate(V), np.concatenate(F)
for d, w, h, t, fd, tv in deler:
    o = skygge(w, h, .035, 32, (V, F)); o = np.round(np.clip(.25 + o*.95, 0, 1)*252)
    P.legg(d['id'], w, h, {'o': o, 't': t, 'fx': fd[:, 0], 'fy': fd[:, 1], 'fz': fd[:, 2], 'tl': tv & 255, 'th': tv >> 8}, 1e-4)
    L.append({**(dict(id=d['id'], pynt=1) if d.get('pynt') else fakta(d, 'oefn')), 'par': 1 if d.get('paired') else 0})
ut['muskler'] = dict(fil='modeller/kropp-muskler.bin', deler=L, nett=P.nett, b=P.skriv(R/'modeller/kropp-muskler.bin')); print('muskler', sum(g['n']*(1+x['par']) for g, x in zip(P.nett.values(), L))//3, ut['muskler']['b'])

for navn, fil, liste, felt, a1, a2 in (('aarer', 'vessels', 'vessels', 'fup', .28, .16), ('nerver', 'nerves', 'nerves', 'fumsp', .28, .5)):
    D = json.loads((R/f'{fil}.json').read_text()); b = raa(f'{fil}.bin'); P = Pakke(); L = []; tri = 0
    for d in D[liste]:
        for s in ((None,) if 'p' in d['geo'] else ('h', 'v')):
            v, f = lett(*nett(b, d['geo'][s] if s else d['geo']), a1); tri += len(f); P.legg(d['id'] + (f'-{s}' if s else ''), v, f, {}, 1e-4)
        L.append({**fakta(d, felt), 'par': 0 if 'p' in d['geo'] else 1})
    for i, d in enumerate(D['small']):
        v, f = lett(*nett(b, d['geo']), a2, 200, .25); tri += len(f); P.legg(f'pynt{i}', v, f, {}, 1e-4); L.append(dict(id=f'pynt{i}', pynt=1, par=0, region=d['region'], kind=d.get('kind', 'liten')))
    ut[navn] = dict(fil=f'modeller/kropp-{navn}.bin', deler=L, nett=P.nett, b=P.skriv(R/f'modeller/kropp-{navn}.bin')); print(navn, tri, ut[navn]['b'])
(R/'kropp.json').write_text(json.dumps(ut, ensure_ascii=False, separators=(',', ':'))); print('kropp.json', (R/'kropp.json').stat().st_size)
