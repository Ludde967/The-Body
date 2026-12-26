# Bruk: python blodarer_pakk.py <dump.pkl> <utmappe>   (krever numpy, scipy, fast_simplification)
# Forenkler rørene og pakker alt til vessels.json + vessels.bin. Navngitte årer får hvert sitt nett. Resten slås sammen per område og slag.
import pickle, os, sys, json, gzip, numpy as np, fast_simplification as fs
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blodarer_definisjoner import O, ORGANS, SKIP, TOP_ONLY
D = pickle.load(open(sys.argv[1], 'rb')); OUT = sys.argv[2]
MIN_KEY, DENS_KEY, DENS_SMALL, BONE_RATIO = 260, 1.15e6, 5.5e5, .1   # trekanter per åre, trekanter per kvadratmeter

def weld(v, f, tol=1e-5):
    q = np.round(v / tol).astype(np.int64)
    _, idx, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); inv = inv.reshape(-1)
    f2 = inv[f]; ok = (f2[:,0]!=f2[:,1]) & (f2[:,1]!=f2[:,2]) & (f2[:,0]!=f2[:,2])
    return v[idx].astype(np.float64), f2[ok]
def area(v, f): return np.linalg.norm(np.cross(v[f[:,1]]-v[f[:,0]], v[f[:,2]]-v[f[:,0]]), axis=1).sum() / 2
def length(v): return np.linalg.norm(v.max(0) - v.min(0))
def simplify(v, f, target):
    if len(f) <= target: return v, f
    v2, f2 = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_reduction=1 - target/len(f), agg=5)
    return v2.astype(np.float64), f2
def join(parts):
    off, vs, fs_ = 0, [], []
    for v, f in parts: vs.append(v); fs_.append(f + off); off += len(v)
    return np.concatenate(vs), np.concatenate(fs_)
def vessel(n, dens, lo):
    v, f = weld(*D[n]); u, i = np.unique(f, return_inverse=True); v, f = v[u], i.reshape(-1, 3); return simplify(v, f, int(max(lo, area(v, f) * dens, length(v) * (3200 if lo >= MIN_KEY else 1100))))

buf = bytearray()
def align():
    while len(buf) % 4: buf.append(0)
def put(v, f):
    used, inv = np.unique(f, return_inverse=True); v = v[used]; f = inv.reshape(-1, 3)
    mn = v.min(0); mx = v.max(0); rng = np.maximum(mx - mn, 1e-9)
    align(); p = len(buf); buf.extend(np.round((v - mn) / rng * 65535).astype(np.uint16).tobytes())
    i32 = len(v) > 65535
    align(); i = len(buf); buf.extend(f.astype(np.uint32 if i32 else np.uint16).tobytes())
    return dict(p=p, i=i, v=len(v), n=int(f.size), i32=i32, mn=[round(float(x), 6) for x in mn], mx=[round(float(x), 6) for x in mx])

from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
for n in TOP_ONLY:   # del opp i sammenhengende rør, behold det øverste
    v, f = weld(*D[n]); e = np.r_[f[:, :2], f[:, 1:]]
    _, lab = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), (len(v), len(v))), directed=False)
    top = lab[v[:, 1].argmax()]; m = lab[f[:, 0]] == top
    D[n] = (v, f[m]); D[n + ' (gren) vein'] = (v[lab != top], (np.cumsum(lab != top) - 1)[f[~m]])
used, vessels, tot = set(), [], 0
for d in O:
    e = {k: d[k] for k in ('id', 'no', 'la', 'region', 'sub', 'kind', 'f', 'u', 'p', 'x', 'alt')}
    if d['puls']: e['puls'] = 1
    def pack(names):
        global tot
        used.update(names); v, f = join([vessel(n, DENS_KEY, MIN_KEY) for n in names]); tot += len(f); return put(v, f)
    e['geo'] = {s: pack(n) for s, n in d['parts'].items()} if isinstance(d['parts'], dict) else pack(d['parts'])
    vessels.append(e)

# Årene uten navn: område fra den navngitte åren som ligger nærmest, farge fra navnet
from scipy.spatial import cKDTree
P, L = [], []
for d in O:
    for n in (sum(d['parts'].values(), []) if isinstance(d['parts'], dict) else d['parts']):
        q = D[n][0][::7]; P.append(q); L += [d['region']] * len(q)
tree = cKDTree(np.concatenate(P)); L = np.array(L)
organ = {n for n, *_ in ORGANS}; groups = {}
for n in D:
    if n in used or n in organ or n.startswith('BONE:') or SKIP.search(n): continue
    low = n.lower(); vein = any(w in low for w in ('vein', 'vena', 'venous', 'sinus'))
    lung = 'lung' in low or 'pulmonary' in low
    kind = ('lungevene' if vein else 'lungearterie') if lung else ('vene' if vein else 'arterie')
    r, c = np.unique(L[tree.query(D[n][0][::11])[1]], return_counts=True)
    groups.setdefault((r[c.argmax()], kind), []).append(vessel(n, DENS_SMALL, 60))
small = []; st = 0
for (r, k), parts in sorted(groups.items()):
    v, f = join(parts); st += len(f); small.append(dict(kind=k, region=str(r), geo=put(v, f)))
organs = []
for n, kind, r in ORGANS:
    v, f = weld(*D[n]); organs.append(dict(kind=kind, region=r, geo=put(*simplify(v, f, 5000))))
bones = put(*join([simplify(*(w := weld(*D[k])), int(max(30, len(w[1]) * BONE_RATIO))) for k in D if k.startswith('BONE:')]))
raw = gzip.compress(bytes(buf), 9, mtime=0)
open(OUT + '/vessels.bin', 'wb').write(raw)
json.dump(dict(vessels=vessels, small=small, organs=organs, bones=bones), open(OUT + '/vessels.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('navngitte', len(vessels), 'trekanter', tot, '| uten navn', sum(map(len, groups.values())), 'trekanter', st, '| bein', bones['n']//3, '| bytes', len(raw))
