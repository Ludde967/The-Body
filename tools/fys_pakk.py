# Bruk: python3 tools/fys_pakk.py   (kjøres fra rotmappen)
# Lager små 3D-pakker til fysiologileksjonene (lunger.json/.bin og nyrer.json/.bin) ved å hente
# de aktuelle organene og et utsnitt av skjelettet ut av organs.json og modeller/.
# Samme format som hjerte.json: parts[] med id, navn, type og geo (se nettpakke.py).
import json, numpy as np
from nettpakke import Kropp, Pakke, lettere, utsnitt
K = Kropp('.')
def crop(m, lo, hi): return utsnitt(*m, ((m[0][m[1]] >= lo) & (m[0][m[1]] <= hi)).all(2).all(1))
def pack(name, items, bone_box=None, land=None, maks=150000):
    P = Pakke(); D = K.org; nett = []
    org = {d['id']: d for d in D['organs']}; parts = []; V = {}
    for id, box in items:
        d = org[id]; g = d['geo']
        for side, gg in ([(None, g['p'])] if 'p' in g else list(g.items())):
            m = K.organ(gg)
            if box: m = crop(m, *box)
            pid = id if side is None else f'{id}-{side}'; V[pid] = m[0]; nett.append(m)
            parts.append({'id': pid, 'no': d['no'] + ('' if side is None else (', høyre' if side == 'h' else ', venstre')), 'la': d['la'], 'kind': d['kind']})
    tot = sum(len(m[1]) for m in nett)
    for p, m in zip(parts, nett): p['geo'] = P.legg(p['id'], *lettere(*m, max(400, int(len(m[1])*min(1, maks/tot)))))
    if bone_box:                                                # skjelettet er bare en svak ramme, så det slås sammen og forenkles
        B = [K.knokkel(b) for b in K.bein['bones']] + [K.knokkel({'m': d['m'], 'sp': sp}) for d in K.bein['decor'] if d['kind'] == 'cart' for sp in ((0, 1) if d['sp'] else (0,))]
        B = [m for m in (crop(lettere(*m, max(300, len(m[1])//8)), *bone_box) if len(m[1]) else m for m in B if (m[0].max(0) > bone_box[0]).all() and (m[0].min(0) < bone_box[1]).all()) if len(m[1])]
        n = np.cumsum([0] + [len(m[0]) for m in B]); m = (np.concatenate([m[0] for m in B]), np.concatenate([m[1] + k for m, k in zip(B, n)]), {k: np.concatenate([m[2][k] for m in B]) for k in 'oc'})
        parts.append({'id': 'skjelett', 'no': 'Skjelettet', 'la': '', 'kind': 'bein', 'geo': P.legg('skjelett', *m, steg=1e-4)})
    L = {k: [round(float(x), 5) for x in fn(V)] for k, fn in (land or {}).items()}
    json.dump({'parts': parts, 'land': L}, open(name + '.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    print(name, len(parts), 'deler,', P.skriv(name + '.bin') // 1024, 'kB')
pack('lunger', [(i, None) for i in ['luftroret', 'bronkiene', 'hoyre-overlapp', 'midtlappen', 'hoyre-underlapp', 'venstre-overlapp', 'venstre-underlapp', 'mellomgulvet',
                                      'hoyre-forkammer', 'hoyre-hjertekammer', 'venstre-forkammer', 'venstre-hjertekammer']] + [('aorta', (np.array([-1, 1.2, -1]), np.array([1, 2, 1]))), ('lungearterien', None)],
     bone_box=(np.array([-.165, 1.02, -.2]), np.array([.165, 1.5, .2])),
     land={'center': lambda V: np.concatenate([V[k] for k in V if 'lapp' in k or 'overlapp' in k or 'underlapp' in k]).mean(0),
           'top': lambda V: np.concatenate([V[k] for k in V if 'lapp' in k]).max(0),
           'bottom': lambda V: np.concatenate([V[k] for k in V if 'lapp' in k]).min(0),
           'dia': lambda V: V['mellomgulvet'].mean(0)})
pack('nyrer', [(i, None) for i in ['nyren', 'nyrebekkenet', 'urinlederen', 'urinblaeren']] + [('aorta', (np.array([-1, .85, -1]), np.array([1, 1.24, 1]))), ('nedre-hulvene', (np.array([-1, .85, -1]), np.array([1, 1.24, 1])))],
     bone_box=(np.array([-.22, .78, -.2]), np.array([.22, 1.24, .2])),
     land={'center': lambda V: np.concatenate([V['nyren-h'], V['nyren-v'], V['urinblaeren']]).mean(0),
           'kh': lambda V: V['nyren-h'].mean(0), 'kv': lambda V: V['nyren-v'].mean(0), 'blaere': lambda V: V['urinblaeren'].mean(0)})
