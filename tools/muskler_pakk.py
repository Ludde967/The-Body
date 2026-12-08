# Bruk: python muskler_pakk.py <utmappe> 0.15 2000 0.12  (forenklingsgrad for muskler, maks trekanter per del, grad for skjelettet)
import pickle, os, sys, json, gzip, base64, numpy as np, fast_simplification as fs
from scipy.spatial import cKDTree
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from muskler_definisjoner import M, DECOR_TENDON
X = pickle.load(open(os.environ.get('DUMP', '/tmp/work/dump.pkl'), 'rb')); D, INS = X['D'], X['ins']
OUT = sys.argv[1]
MUSCLE_RATIO, MUSCLE_MIN, MUSCLE_MAX = float(sys.argv[2]), 160, int(sys.argv[3])
BONE_RATIO = float(sys.argv[4])

def weld(v, f, tol=1e-6):
    q = np.round(v / tol).astype(np.int64)
    _, idx, inv = np.unique(q, axis=0, return_index=True, return_inverse=True)
    inv = inv.reshape(-1)
    f2 = inv[f]; ok = (f2[:,0]!=f2[:,1]) & (f2[:,1]!=f2[:,2]) & (f2[:,0]!=f2[:,2])
    return v[idx], f2[ok], idx, ok

def simplify(v, f, target):
    v, f, idx, ok = weld(v, f)
    if len(f) <= target: return v, f, idx, ok
    red = 1 - target / len(f)
    v2, f2 = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_reduction=red, agg=7)
    return v2, f2, idx, ok

def tendon_attr(v_orig, f_orig, tf, v_new):
    # vertex value: share of tendon faces around the vertex, mapped to new vertices by nearest original vertex
    acc = np.zeros(len(v_orig)); cnt = np.zeros(len(v_orig))
    for k in range(3): np.add.at(acc, f_orig[:,k], tf); np.add.at(cnt, f_orig[:,k], 1)
    val = np.where(cnt > 0, acc / np.maximum(cnt, 1), 0)
    _, nn = cKDTree(v_orig).query(v_new)
    return np.clip(np.round(val[nn] * 255), 0, 255).astype(np.uint8)

buf = bytearray()
def align():
    while len(buf) % 4: buf.append(0)
def put(v, f, t=None, fib=None, acr=None):
    v = np.asarray(v, np.float64); f = np.asarray(f, np.int64)
    mn = v.min(0); mx = v.max(0); rng = np.maximum(mx - mn, 1e-9)
    q = np.round((v - mn) / rng * 65535).astype(np.uint16)
    align(); p = len(buf); buf.extend(q.tobytes())
    i32 = len(v) > 65535
    align(); i = len(buf); buf.extend(f.astype(np.uint32 if i32 else np.uint16).tobytes())
    g = dict(p=p, i=i, v=len(v), n=int(f.size), i32=i32, mn=[round(float(x), 6) for x in mn], mx=[round(float(x), 6) for x in mx])
    if t is not None: g['t'] = len(buf); buf.extend(t.tobytes())
    if acr is not None: align(); g['a'] = len(buf); buf.extend(np.clip(np.round(acr / 1e-5), -32767, 32767).astype(np.int16).tobytes())
    if fib is not None: align(); g['d'] = len(buf); buf.extend(np.clip(np.round(fib * 127), -127, 127).astype(np.int8).tobytes())
    return g

def gather(names, ratio, lo, hi, tendon=True):
    vs, fs_, ts = [], [], []; off = 0; tris = 0
    for n in names:
        v, f, tf = D[n]
        target = int(min(len(f), max(lo, min(hi, len(f) * ratio))))
        vo, fo, idx, ok = weld(v.astype(np.float64), f)
        tfo = tf[ok]
        v2, f2, _, _ = simplify(vo, fo, target) if len(fo) > target else (vo, fo, None, None)
        t = tendon_attr(vo, fo, tfo.astype(float), v2) if tendon else None
        vs.append(v2); fs_.append(f2 + off); ts.append(t); off += len(v2); tris += len(f2)
    v = np.concatenate(vs); f = np.concatenate(fs_); t = np.concatenate(ts) if tendon else None
    gather.parts = vs
    return v, f, t

def across_field(parts, target=None):
    # Koordinat på tvers av fibrene, i meter. Fibrene blir linjer der denne er konstant.
    # Med kjent feste: vinkelen rundt festet ganget med avstanden, så fibrene stråler ut fra festet
    # (vifteformede muskler). Ellers: avstand langs muskelens bredderetning.
    out = []
    for v in parts:
        c = v.mean(0); w, U = np.linalg.eigh(np.cov((v - c).T)); ax, wd = U[:, -1], U[:, -2]
        if target is not None and np.linalg.norm(target - c) > 1e-3:
            if np.dot(c - target, ax) < 0: ax = -ax
            r = v - target; R = np.linalg.norm(c - target)
            out.append(R * np.arctan2(r @ wd, np.maximum(r @ ax, 1e-4)))
        else:
            out.append((v - c) @ wd)
    return np.concatenate(out)

def smooth_dirs(d, f, it=12):
    # jevner ut fiberretningen over nabopunkter, så fibrene blir rette og parallelle
    n = len(d); e = np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]); e = np.concatenate([e, e[:, ::-1]])
    for _ in range(it):
        acc = d.copy(); np.add.at(acc, e[:, 0], d[e[:, 1]])
        d = acc / np.maximum(np.linalg.norm(acc, axis=1, keepdims=True), 1e-9)
    return d

def fibers(parts, target=None):
    # Fiberretning per punkt: hovedaksen til hver del (PCA). Har muskelen et kjent feste,
    # bøyes retningen mot festet, slik at vifteformede muskler får fibre som samles mot senen.
    out = []
    for v in parts:
        c = v.mean(0); w, U = np.linalg.eigh(np.cov((v - c).T)); ax = U[:, -1]
        d = np.tile(ax, (len(v), 1))
        if target is not None:
            if np.dot(target - c, ax) < 0: ax = -ax; d = -d
            to = target - v; dist = np.linalg.norm(to, axis=1, keepdims=True)
            ext = np.sqrt(w[-1]) * 2 + 1e-6
            k = np.clip(dist / ext - .15, 0, 1) * .8  # nær festet: følg hovedaksen
            d = (1 - k) * d + k * to / np.maximum(dist, 1e-9)
        d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
        out.append(d)
    return np.concatenate(out)

# Utspring og feste
MAP = {'Biceps brachii muscle':['biceps-brachii'],'Biceps femoris muscle':['biceps-femoris'],'Deltoid muscle':['deltoideus'],
  'Erector spinae':['iliocostalis','longissimus','spinalis'],'Flexor carpi ulnaris':['flexor-carpi-ulnaris'],'Extensor carpi ulnaris':['ecu'],
  'Flexor digitorum superficialis':['fds'],'Iliopsoas muscle':['iliacus','psoas-major'],'Lateral pterygoid muscle':['pterygoideus-lateralis'],
  'Levator ani':['levator-ani'],'Masseter':['masseter'],'Pectoralis major muscle':['pectoralis-major'],'Pronator teres':['pronator-teres'],
  'Quadriceps femoris muscle':['rectus-femoris','vastus-lateralis','vastus-medialis','vastus-intermedius'],
  'Patellar ligament':['rectus-femoris','vastus-lateralis','vastus-medialis','vastus-intermedius'],
  'Triceps brachii muscle':['triceps-brachii'],'Triceps surae muscle':['gastrocnemius','soleus','akillessenen'],'Adductor pollicis':['adductor-pollicis'],
  'Common extensor tendon':['extensor-digitorum','ecrb','edm','ecu'],'Common flexor tendon':['flexor-carpi-radialis','palmaris-longus','flexor-carpi-ulnaris','fds','pronator-teres'],
  'Trochanteric insertion':['obturator-internus','gemellus-superior','gemellus-inferior']}
part2id = {}
for m in M:
    for p in m['parts']: part2id[p] = m['id']
by = {}
for base, lst in INS.items():
    ids = MAP.get(base) or ([part2id[base]] if base in part2id else [])
    if not ids: print('INS unmapped', base); continue
    for k, name in lst:
        for i in ids: by.setdefault((i, k), []).append('INS:' + name)
muscles = []; tot = 0
for m in M:
    names = [p + ('.r' if m['paired'] else '') for p in m['parts']]
    names = [n for n in names if n in D]
    if not names: print('SKIP', m['id']); continue
    v, f, t = gather(names, MUSCLE_RATIO, MUSCLE_MIN, MUSCLE_MAX); parts = gather.parts
    en = by.get((m['id'], 'e')); target = np.concatenate([D[n][0] for n in en]).mean(0) if en else None
    fib = smooth_dirs(fibers(parts, target), f); acr = across_field(parts, target)
    tot += len(f) * (2 if m['paired'] else 1)
    e = {k: m[k] for k in ('id','no','la','region','sub','lag','o','e','f','n','alt','paired')}
    e['geo'] = put(v, f, t, fib, acr); muscles.append(e)

for e in muscles:
    e['ins'] = {}
    for k in 'oe':
        names = by.get((e['id'], k))
        if names:
            v, f, _ = gather(names, 1.0, 10, 100000, tendon=False)
            e['ins'][k] = put(v, f)

for n in DECOR_TENDON: pass
decor = []
for n in DECOR_TENDON:
    key = n + '.r' if n + '.r' in D else n
    v, f, t = gather([key], MUSCLE_RATIO, MUSCLE_MIN, MUSCLE_MAX, tendon=False)
    decor.append(dict(kind='tendon', mirror=key.endswith('.r'), geo=put(v, f)))
    tot += len(f) * (2 if key.endswith('.r') else 1)

# Skjelett som bakgrunn: ett sammenslått nett
bn = [k for k in D if k.startswith('BONE:')]
v, f, _ = gather(bn, BONE_RATIO, 40, 5000, tendon=False)
bones = put(v, f); print('bone tris', len(f))

raw = gzip.compress(bytes(buf), 9)
open(OUT + '/muscles.b64.txt', 'w').write(base64.b64encode(raw).decode())
json.dump({'muscles': muscles, 'decor': decor, 'bones': bones}, open(OUT + '/muscles.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('muscle tris drawn', tot, 'bytes', len(buf), 'gz', len(raw), 'count', len(muscles), 'with ins', sum(1 for e in muscles if e['ins']))
