# Bruk: python3 tools/fys_pakk.py   (kjøres fra rotmappen)
# Lager små 3D-pakker til fysiologileksjonene (lunger.json/.bin og nyrer.json/.bin) ved å hente
# de aktuelle organene og et utsnitt av skjelettet ut av organs.json/organs.bin.
# Samme format som hjerte.json: parts[] med id, navn, type og geo (punkter som uint16, indekser, furer).
import json, gzip, numpy as np
D = json.load(open('organs.json')); B = gzip.decompress(open('organs.bin', 'rb').read())
def read(g):
    q = np.frombuffer(B, np.uint16, g['v']*3, g['p']).reshape(-1, 3)
    mn, mx = np.array(g['mn']), np.array(g['mx']); v = mn + q / 65535 * (mx - mn)
    f = np.frombuffer(B, np.uint32 if g['i32'] else np.uint16, g['n'], g['i']).reshape(-1, 3).astype(np.int64)
    c = np.frombuffer(B, np.int8, g['v'], g['c']).astype(np.float64) / 127 if 'c' in g else np.zeros(len(v))
    return v, f, c
def crop(v, f, c, lo, hi):
    keep = ((v[f] >= lo) & (v[f] <= hi)).all(2).all(1); f = f[keep]
    used = np.unique(f); remap = -np.ones(len(v), np.int64); remap[used] = np.arange(len(used))
    return v[used], remap[f], c[used]
def pack(name, items, bone_box=None, land=None):
    buf = bytearray()
    def align():
        while len(buf) % 4: buf.append(0)
    def put(v, f, c):
        mn, mx = v.min(0), v.max(0); rng = np.maximum(mx - mn, 1e-9)
        q = np.round((v - mn) / rng * 65535).astype(np.uint16); i32 = len(v) > 65535
        align(); p = len(buf); buf.extend(q.tobytes()); align(); i = len(buf); buf.extend(f.astype(np.uint32 if i32 else np.uint16).tobytes())
        cc = len(buf); buf.extend(np.round(c * 127).astype(np.int8).tobytes())
        return dict(p=p, i=i, v=len(v), n=int(f.size), i32=i32, mn=[round(float(x), 6) for x in mn], mx=[round(float(x), 6) for x in mx], c=cc)
    org = {d['id']: d for d in D['organs']}; parts = []; V = {}
    for id, box in items:
        d = org[id]; g = d['geo']
        for side, gg in ([(None, g)] if 'p' in g else list(g.items())):
            v, f, c = read(gg)
            if box: v, f, c = crop(v, f, c, *box)
            pid = id if side is None else f'{id}-{side}'; V[pid] = v
            parts.append({'id': pid, 'no': d['no'] + ('' if side is None else (', høyre' if side == 'h' else ', venstre')), 'la': d['la'], 'kind': d['kind'], 'geo': put(v, f, c)})
    if bone_box:
        v, f, c = read(D['bones']); v, f, c = crop(v, f, c, *bone_box)
        parts.append({'id': 'skjelett', 'no': 'Skjelettet', 'la': '', 'kind': 'bein', 'geo': put(v, f, c)})
    L = {k: [round(float(x), 5) for x in fn(V)] for k, fn in (land or {}).items()}
    json.dump({'parts': parts, 'land': L}, open(name + '.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    z = gzip.compress(bytes(buf), 9); open(name + '.bin', 'wb').write(z)
    print(name, len(parts), 'deler,', len(z) // 1024, 'kB')
INF = 9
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
