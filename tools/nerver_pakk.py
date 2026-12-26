# Bruk: python nerver_pakk.py <dump.pkl> <utmappe>   (krever numpy, scipy, fast_simplification)
# Lager rør av senterlinjene med tykkelsen fra nerver_definisjoner.py, tegner nervene som mangler i Z-Anatomy, og pakker alt til nerves.json + nerves.bin.
import pickle, os, sys, json, gzip, numpy as np, fast_simplification as fs
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nerver_definisjoner import O
from organer_definisjoner import FRONTAL, PARIETAL, TEMPORAL, OCCIPITAL
L, D = pickle.load(open(sys.argv[1], 'rb')); OUT = sys.argv[2]
MIR = np.array([-1., 1, 1]); BONE_RATIO = .1
SIDES = {'h': '.r', 'v': '.l'}

# ---------- Rør ----------
def spline(pts, n=60):   # myk kurve gjennom punkter i millimeter
    p = np.array(pts, float) / 1000; t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1) ** .5)]
    return CubicSpline(t, p)(np.linspace(0, t[-1], n))
def rdp(p, tol):
    keep = np.zeros(len(p), bool); keep[[0, -1]] = True; st = [(0, len(p) - 1)]
    while st:
        a, b = st.pop()
        if b - a < 2: continue
        d = p[b] - p[a]; q = p[a+1:b] - p[a]; l = d @ d
        w = q - np.outer(np.clip(q @ d / l, 0, 1), d) if l > 0 else q
        e = np.linalg.norm(w, axis=1); i = e.argmax()
        if e[i] > tol: i += a + 1; keep[i] = True; st += [(a, i), (i, b)]
    return p[keep]
def tube(p, r):   # r i meter
    p = p[np.r_[True, np.linalg.norm(np.diff(p, axis=0), axis=1) > 1e-6]]
    if len(p) < 2: return None
    p = rdp(p, max(.00012, r * .07)); n = 10 if r > .0015 else 8 if r > .0008 else 6
    s = np.diff(p, axis=0); s /= np.linalg.norm(s, axis=1)[:, None]
    t = np.r_[s[:1], s[:-1] + s[1:], s[-1:]]; t /= np.maximum(np.linalg.norm(t, axis=1), 1e-9)[:, None]
    u = np.cross(t[0], [0, 0, 1.] if abs(t[0][2]) < .9 else [1., 0, 0]); u /= np.linalg.norm(u); V, F = [], []
    a = np.arange(n) * 2 * np.pi / n
    for i in range(len(p)):
        u = u - t[i] * (u @ t[i]); u /= np.linalg.norm(u); w = np.cross(t[i], u)
        V.append(p[i] + r * (np.cos(a)[:, None] * u + np.sin(a)[:, None] * w))
    V = np.concatenate(V + [p[:1] - t[:1] * r * .6, p[-1:] + t[-1:] * r * .6]); j = np.arange(n); k = (j + 1) % n
    for i in range(len(p) - 1): F += [np.c_[i*n+j, i*n+k, (i+1)*n+k], np.c_[i*n+j, (i+1)*n+k, (i+1)*n+j]]
    c = len(p) * n; F += [np.c_[k, j, np.full(n, c)], np.c_[c-n+j, c-n+k, np.full(n, c+1)]]
    return V, np.concatenate(F)
def join(parts):
    off, vs, f_ = 0, [], []
    for v, f in parts: vs.append(v); f_.append(f + off); off += len(v)
    return np.concatenate(vs), np.concatenate(f_)
def weld(v, f, tol=1e-5):
    _, idx, inv = np.unique(np.round(v / tol).astype(np.int64), axis=0, return_index=True, return_inverse=True); f2 = inv.reshape(-1)[f]
    ok = (f2[:,0]!=f2[:,1]) & (f2[:,1]!=f2[:,2]) & (f2[:,0]!=f2[:,2]); return v[idx].astype(np.float64), f2[ok]
def simplify(v, f, target):
    if len(f) <= target: return v, f
    v2, f2 = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_reduction=1 - target/len(f), agg=5); return v2.astype(np.float64), f2
def mirror(m): return m[0] * MIR, m[1][:, ::-1]

# ---------- Nerver som er tegnet eller rettet for dette prosjektet (alt tegnes på høyre side og speiles når det er likt) ----------
near = lambda p, q: np.linalg.norm(p - np.array(q) / 1000, axis=1).argmin()
med, uln, mus = (L[n + ' nerve.r'][0] for n in ('Median', 'Ulnar', 'Musculocutaneous'))
im, iu = near(med, (-135.8, 1372.3, -15.5)), near(uln, (-130, 1367.7, -6.9))
# N. musculocutaneus starter midt i overarmen i Z-Anatomy. Den føres opp langs n. medianus til fasciculus lateralis.
i2 = near(med, mus[0] * 1000); lead = med[im:i2]; w = np.linspace(0, 1, len(lead))[:, None] ** 1.0
lead = lead + (mus[0] - med[i2]) * w + np.array([-.0035, .002, .001]) * np.sin(np.pi * w)
OWN = {
  'lateralis': ([spline([(-111, 1399, -14), (-118, 1392, -13), (-127, 1381.5, -14), med[im] * 1000])],) * 2,
  'medialis': ([uln[:iu + 1]],) * 2,
  'medianus': ([med[im:], spline([uln[iu] * 1000, (-134, 1364, -9), (-141, 1358, -14), med[near(med, (-146, 1355, -17))] * 1000])],) * 2,
  'ulnaris': ([uln[iu:]],) * 2,
  'musculocutaneus': ([np.r_[lead, mus]],) * 2,
  # Ut av bekkenet under m. piriformis, medialt for n. ischiadicus, og inn i dypsiden av m. gluteus maximus
  'gluteus-inferior': ([spline([(-21, 932, -40), (-31, 921, -38), (-42, 907, -44), (-50, 893, -60), (-60, 878, -76), (-72, 862, -84)]), spline([(-50, 893, -60), (-62, 890, -74), (-80, 890, -84), (-92, 893, -86)]),
                        spline([(-50, 893, -60), (-51, 880, -72), (-50, 864, -80), (-54, 848, -84)])],) * 2,
}
dia = D['Diaphragm'][0]
def on_dia(pts):   # legger grenene på oversiden av mellomgulvet
    out = []
    for x, z in pts:
        q = dia[np.hypot(dia[:, 0] - x/1000, dia[:, 2] - z/1000) < .007]; out.append((x, q[:, 1].max() * 1000 + 1, z))
    return out
def phrenic(neck, chest, fans):
    P = [spline(neck + chest, 160)]; e = P[0][-1] * 1000
    P += [spline([(-17, 1522, -13), (-25, 1510, -6), (-28, 1494, -1), (-30.5, 1478, 3)]), spline([(-24, 1484, -13), (-31, 1476, -5), (-34, 1466, 3), (-36, 1455, 8)])]
    if neck[0][0] > 0: P[1:] = [p * MIR for p in P[1:]]
    return P + [spline([e, *on_dia(f)], 40) for f in fans]
OWN['phrenicus'] = (
  phrenic([(-16, 1507, -13), (-24, 1495, -5), (-30, 1479, 3), (-35, 1455, 8.5), (-37, 1436, 10.5), (-33, 1421, 10)], [(-31, 1407, 9), (-32, 1385, 18), (-33, 1368, 24), (-35, 1350, 27), (-38.5, 1330, 29), (-40, 1300, 30), (-41, 1275, 30), (-42, 1262, 30)],
          [[(-50, 34), (-60, 42), (-68, 54)], [(-50, 24), (-62, 14), (-72, 4)], [(-40, 38), (-34, 52), (-28, 62)]]),
  phrenic([(16, 1507, -13), (24, 1495, -5), (30, 1479, 3), (35, 1455, 8.5), (37, 1436, 10.5), (33, 1421, 10)], [(33, 1407, 9), (36, 1388, 14), (39, 1367, 24), (49, 1350, 29), (62, 1333, 29), (74, 1310, 29), (85.5, 1285, 29), (86, 1262, 29), (83, 1242, 30)],
          [[(84, 38), (82, 50), (76, 60)], [(86, 20), (88, 8), (86, -4)], [(92, 34), (100, 38), (104, 44)]]))
# N. laryngeus recurrens mangler. Venstre n. vagus går tvers gjennom aortabuen i Z-Anatomy og føres derfor på utsiden av den.
OWN['recurrens'] = (
  [spline([(-17, 1437, 0), (-22, 1430, 4), (-28, 1423, 7.5), (-29, 1414, 6), (-27, 1409.5, -1), (-23, 1413, -8), (-16, 1424, -9), (-11.5, 1440, -3.5), (-11.5, 1454, 0), (-10.5, 1467, 0)], 120)],
  [spline([(35.5, 1380, 3), (34, 1366, 3), (28, 1356.5, -2), (20, 1355, -9), (12, 1361, -18), (10.5, 1375, -22), (10.5, 1392, -14), (10.5, 1420, -6.5), (11.5, 1452, 0), (10.5, 1467, 0)], 120)])
vl = L['Vagus nerve (X).l']; top = vl[2][:near(vl[2], (17, 1455, 2))]
vl[2] = np.r_[top, spline([top[-1] * 1000, (18.5, 1440, 1.5), (25, 1420, 9), (33, 1402, 10), (35.8, 1385, 5), (35.5, 1370, -4), (31, 1356, -15), (20, 1348, -27), (5.2, 1346.6, -42.5)], 120)]

# ---------- Pakking ----------
buf = bytearray()
def align():
    while len(buf) % 4: buf.append(0)
def put(v, f):
    used, inv = np.unique(f, return_inverse=True); v = v[used]; f = inv.reshape(-1, 3); mn = v.min(0); mx = v.max(0); rng = np.maximum(mx - mn, 1e-9)
    align(); p = len(buf); buf.extend(np.round((v - mn) / rng * 65535).astype(np.uint16).tobytes()); i32 = len(v) > 65535
    align(); i = len(buf); buf.extend(f.astype(np.uint32 if i32 else np.uint16).tobytes())
    return dict(p=p, i=i, v=len(v), n=int(f.size), i32=i32, mn=[round(float(x), 6) for x in mn], mx=[round(float(x), 6) for x in mx])
used = {'Median nerve', 'Ulnar nerve', 'Musculocutaneous nerve'}
def mesh(n, ratio=.35): m = weld(*D[n]); return simplify(*m, int(max(200, len(m[1]) * ratio)))
def part(n, side, r):
    sfx = SIDES.get(side, '')
    if n.startswith('egen:'): return [tube(p if side == 'h' or n[5:] in ('phrenicus', 'recurrens') else p * MIR, r) for p in OWN[n[5:]][side == 'v']]
    if n.startswith('mesh:'):
        n = n[5:]
        if n + sfx in D: return [mesh(n + sfx)]
        return [mesh(n) if side == 'h' else mirror(mesh(n))]   # finnes bare på høyre side
    used.add(n)
    if n.startswith('Olfactory'): return [tube(p, r if np.ptp(p[:, 2]) > .012 or np.ptp(p[:, 0]) > .012 else .00028) for p in L[n + sfx]]   # de tynne trådene gjennom silbeinet
    if n + sfx in L: return [tube(p, r) for p in L[n + sfx]]
    return [tube(p, r) for p in L[n]]                            # mangler sideendelse (én fotnerve heter bare navnet på høyre side)
nerves, tot = [], 0; P, lab = [], []
for d in O:
    e = {k: d[k] for k in ('id', 'no', 'la', 'region', 'sub', 'kind', 'f', 'u', 'm', 's', 'p', 'x', 'alt')}; r = d['r'] / 1000
    def pack(side):
        global tot
        v, f = join([t for n in d['parts'] for t in part(n, side, r) if t]); tot += len(f)
        q = v[::5]; P.append(q); lab.extend([d['region']] * len(q)); return put(v, f)
    e['geo'] = pack(None) if d['mid'] else {s: pack(s) for s in SIDES}
    nerves.append(e)

# Nervene uten navn: område fra den navngitte nerven som ligger nærmest
tree = cKDTree(np.concatenate(P)); lab = np.array(lab); groups = {}
for n, parts in L.items():
    if n.rsplit('.', 1)[0] in used or n in used or 'Ciliary' in n or 'Central canal' in n: continue
    q = np.concatenate(parts); g, c = np.unique(lab[tree.query(q[::5])[1]], return_counts=True)
    groups.setdefault(g[c.argmax()], []).extend(t for p in parts if (t := tube(p, .0013 if 'division' in n else .0007)))
small = [dict(region=str(r), geo=put(*join(t))) for r, t in sorted(groups.items())]

decor = []
def add(kind, region, names, target): decor.append(dict(kind=kind, region=region, geo=put(*simplify(*join([weld(*D[n]) for n in names]), target))))
both = lambda ns: [n + s for n in ns for s in ('.l', '.r') if n + s in D]
add('hjerne', 'hjerne', both(FRONTAL + PARIETAL + TEMPORAL + OCCIPITAL + ['Precentral gyrus']), 60000)
base = lambda n: n.rsplit('.', 1)[0] if n[-2:] in ('.l', '.r') else n
cb = [n for n in D if not n.startswith('BONE:') and any(w in n for w in ('vermis', 'Culmen', 'Declive', 'locculus', 'lobule', 'Tonsil of', 'cerebellum')) and base(n) not in PARIETAL and 'parietal' not in n and 'Paracentral' not in n]
print('lillehjernen', len(cb), 'deler'); add('lillehjerne', 'hjerne', cb, 26000)
add('hjernestamme', 'hode', both(['Midbrain', 'Pons', 'Medulla oblongata']), 9000)
add('hjerte', 'bryst', ['Left ventricle', 'Right ventricle', 'Left atrium', 'Right atrium', 'Superior vena cava', 'Pulmonary trunk'], 14000)
add('aorta', 'bryst', ['Ascending aorta', 'Aortic arch', 'Thoracic aorta', 'Brachiocephalic trunk', 'Right subclavian artery', 'Left subclavian artery'], 7000)
bones = put(*join([simplify(*(w := weld(*D[k])), int(max(30, len(w[1]) * BONE_RATIO))) for k in D if k.startswith('BONE:')]))
raw = gzip.compress(bytes(buf), 9, mtime=0)
open(OUT + '/nerves.bin', 'wb').write(raw)
json.dump(dict(nerves=nerves, small=small, decor=decor, bones=bones), open(OUT + '/nerves.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('navngitte', len(nerves), 'trekanter', tot, '| uten navn', sum(s['geo']['n']//3 for s in small), '| bakgrunn', sum(s['geo']['n']//3 for s in decor), '| bein', bones['n']//3, '| bytes', len(raw))
