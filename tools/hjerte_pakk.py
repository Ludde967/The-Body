# Bruk: python3 tools/hjerte_pakk.py   (kjøres fra rotmappen)
# Henter hjertet, klaffene og de store karene ut av organs.json/organs.bin og pakker dem i hjerte.json/hjerte.bin,
# så fysiologisiden slipper å laste hele organmodellen. Regner også ut landemerker til animasjonen:
# midtpunkt i hvert kammer, klaffenes sentrum, retning og radius, hjertets lengdeakse (basis -> apex).
import json, gzip, numpy as np
D = json.load(open('organs.json')); B = gzip.decompress(open('organs.bin', 'rb').read())
IDS = ['hoyre-forkammer', 'hoyre-hjertekammer', 'venstre-forkammer', 'venstre-hjertekammer', 'papillemusklene',
       'trikuspidalklaffen', 'mitralklaffen', 'pulmonalklaffen', 'aortaklaffen', 'kransarteriene', 'hjertets-vener',
       'aorta', 'lungearterien', 'lungevenene', 'ovre-hulvene', 'nedre-hulvene']
CUT = {'aorta': 1.215, 'nedre-hulvene': 1.215}          # de lange karene kuttes like under hjertet
def read(g):
    q = np.frombuffer(B, np.uint16, g['v']*3, g['p']).reshape(-1, 3)
    mn, mx = np.array(g['mn']), np.array(g['mx']); v = mn + q / 65535 * (mx - mn)
    f = np.frombuffer(B, np.uint32 if g['i32'] else np.uint16, g['n'], g['i']).reshape(-1, 3).astype(np.int64)
    c = np.frombuffer(B, np.int8, g['v'], g['c']).astype(np.float64) / 127 if 'c' in g else np.zeros(len(v))
    return v, f, c
buf = bytearray()
def align():
    while len(buf) % 4: buf.append(0)
def put(v, f, c):
    mn, mx = v.min(0), v.max(0); rng = np.maximum(mx - mn, 1e-9)
    q = np.round((v - mn) / rng * 65535).astype(np.uint16)
    align(); p = len(buf); buf.extend(q.tobytes()); align(); i = len(buf); buf.extend(f.astype(np.uint16).tobytes())
    cc = len(buf); buf.extend(np.round(c * 127).astype(np.int8).tobytes())
    return dict(p=p, i=i, v=len(v), n=int(f.size), mn=[round(float(x), 6) for x in mn], mx=[round(float(x), 6) for x in mx], c=cc)
out, V = [], {}
for d in D['organs']:
    if d['id'] not in IDS: continue
    v, f, c = read(d['geo'])
    if d['id'] in CUT:
        keep = (v[f][:, :, 1] > CUT[d['id']]).all(1); f = f[keep]
        used = np.unique(f); remap = -np.ones(len(v), np.int64); remap[used] = np.arange(len(used))
        v, c, f = v[used], c[used], remap[f]
    V[d['id']] = v
    out.append({k: d[k] for k in ('id', 'no', 'la', 'kind', 'f')} | {'geo': put(v, f, c)})
P = lambda a: [round(float(x), 5) for x in a]
def valve(id, toward, inflow=None):
    v = V[id]; c = v.mean(0); w, e = np.linalg.eigh(np.cov((v - c).T)); n = e[:, 0]
    if inflow is not None: n = inflow / np.linalg.norm(inflow)     # seilklaffene: strømmen går fra forkammer mot ventrikkel
    if np.dot(n, toward - c) < 0: n = -n
    r = np.linalg.norm((v - c) - np.outer((v - c) @ n, n), axis=1)
    return dict(c=P(c), n=P(n), r=round(float(np.percentile(r, 92)), 5))
cen = {k: V[k].mean(0) for k in IDS}
lv, rv = cen['venstre-hjertekammer'], cen['hoyre-hjertekammer']
base = (V['mitralklaffen'].mean(0) + V['trikuspidalklaffen'].mean(0)) / 2
d = np.linalg.norm(V['venstre-hjertekammer'] - base, axis=1); apex = V['venstre-hjertekammer'][d.argmax()]
axis = (apex - base) / np.linalg.norm(apex - base)
aoTop = V['aorta'][V['aorta'][:, 1].argmax()]; paTop = V['lungearterien'][np.argmax(V['lungearterien'] @ np.array([0, 1, 0]))]
L = dict(base=P(base), apex=P(apex), axis=P(axis), len=round(float(np.linalg.norm(apex - base)), 5),
    ra=P(cen['hoyre-forkammer']), la=P(cen['venstre-forkammer']), rv=P(rv), lv=P(lv),
    tri=valve('trikuspidalklaffen', rv, rv - cen['hoyre-forkammer']), mit=valve('mitralklaffen', lv, lv - cen['venstre-forkammer']),
    pul=valve('pulmonalklaffen', cen['lungearterien'] + np.array([0, .02, 0])), aor=valve('aortaklaffen', aoTop),
    svc=P(cen['ovre-hulvene']), ivc=P(cen['nedre-hulvene']), pv=P(cen['lungevenene']), aoTop=P(aoTop), paTop=P(paTop),
    center=P(np.concatenate([V[k] for k in IDS[:4]]).mean(0)))
json.dump({'parts': out, 'land': L}, open('hjerte.json', 'w'), ensure_ascii=False, separators=(',', ':'))
open('hjerte.bin', 'wb').write(gzip.compress(bytes(buf), 9))
print(len(buf), 'byte ->', len(gzip.compress(bytes(buf), 9)), 'gzip'); print(json.dumps(L, indent=0)[:1500])
