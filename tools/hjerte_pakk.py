# Bruk: python3 tools/hjerte_pakk.py   (kjøres fra rotmappen)
# Henter hjertet, klaffene og de store karene ut av organs.json og modeller/ og pakker dem i hjerte.json/hjerte.bin,
# så fysiologisiden slipper å laste hele organmodellen. Regner også ut landemerker til animasjonen:
# midtpunkt i hvert kammer, klaffenes sentrum, retning og radius, hjertets lengdeakse (basis -> apex).
import json, numpy as np
from nettpakke import Kropp, Pakke, lettere, utsnitt
K = Kropp('.'); D = K.org
IDS = ['hoyre-forkammer', 'hoyre-hjertekammer', 'venstre-forkammer', 'venstre-hjertekammer', 'papillemusklene',
       'trikuspidalklaffen', 'mitralklaffen', 'pulmonalklaffen', 'aortaklaffen', 'kransarteriene', 'hjertets-vener',
       'aorta', 'lungearterien', 'lungevenene', 'ovre-hulvene', 'nedre-hulvene']
CUT = {'aorta': 1.215, 'nedre-hulvene': 1.215}          # de lange karene kuttes like under hjertet
P3 = Pakke()
out, V = [], {}
for d in D['organs']:
    if d['id'] not in IDS: continue
    v, f, a = K.organ(d['geo']['p'])
    if d['id'] in CUT:
        v, f, a = utsnitt(v, f, a, (v[f][:, :, 1] > CUT[d['id']]).all(1))
    V[d['id']] = v
    out.append({k: d[k] for k in ('id', 'no', 'la', 'kind', 'f')} | {'geo': P3.legg(d['id'], *lettere(v, f, a, 14000))})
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
print(P3.skriv('hjerte.bin') // 1024, 'KB'); print(json.dumps(L, indent=0)[:1500])
