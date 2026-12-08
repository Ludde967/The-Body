# Bruk: python organer_pakk.py <dump.pkl> <utmappe>
# Forenkler nettene, regner ut hvor overflaten er innhul (furer, groper) og pakker alt til organs.json + organs.bin.
import pickle, os, sys, json, gzip, base64, numpy as np, fast_simplification as fs
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from organer_definisjoner import O, DECOR
D = pickle.load(open(sys.argv[1], 'rb')); OUT = sys.argv[2]
PART_MAX, ORGAN_MAX, DECOR_MAX, BONE_RATIO = 9000, 18000, 1000, .1

def weld(v, f, tol=1e-5):
    q = np.round(v / tol).astype(np.int64)
    _, idx, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); inv = inv.reshape(-1)
    f2 = inv[f]; ok = (f2[:,0]!=f2[:,1]) & (f2[:,1]!=f2[:,2]) & (f2[:,0]!=f2[:,2])
    return v[idx].astype(np.float64), f2[ok], ok

def simplify(v, f, target):
    if len(f) <= target: return v, f
    v2, f2 = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_reduction=1 - target/len(f), agg=7)
    return v2.astype(np.float64), f2

def subdivide(v, f):
    # Deler hver trekant i fire (midtpunkt på kantene)
    e = np.sort(np.concatenate([f[:,[0,1]], f[:,[1,2]], f[:,[2,0]]]), axis=1)
    ue, inv = np.unique(e, axis=0, return_inverse=True); inv = inv.reshape(-1)
    mid = (v[ue[:,0]] + v[ue[:,1]]) / 2; n = len(v)
    a, b, c = f[:,0], f[:,1], f[:,2]; m = len(f)
    ab, bc, ca = inv[:m] + n, inv[m:2*m] + n, inv[2*m:] + n
    f2 = np.concatenate([np.c_[a,ab,ca], np.c_[ab,b,bc], np.c_[ca,bc,c], np.c_[ab,bc,ca]])
    return np.concatenate([v, mid]), f2

def taubin(v, f, it=4, lam=.5, mu=-.53):
    # Glatter ut kantete flater uten at formen krymper. Kanten av åpne flater holdes fast.
    e = np.sort(np.concatenate([f[:,[0,1]], f[:,[1,2]], f[:,[2,0]]]), axis=1)
    ue, cnt = np.unique(e, axis=0, return_counts=True)
    fixed = np.zeros(len(v), bool); fixed[ue[cnt == 1].ravel()] = True
    ee = np.concatenate([ue, ue[:,::-1]]); deg = np.bincount(ee[:,0], minlength=len(v)).astype(float)
    for _ in range(it):
        for k in (lam, mu):
            acc = np.zeros_like(v); np.add.at(acc, ee[:,0], v[ee[:,1]])
            d = acc / np.maximum(deg, 1)[:,None] - v; d[fixed] = 0; d[deg == 0] = 0
            v = v + k * d
    return v

def vnormals(v, f):
    n = np.zeros_like(v); fn = np.cross(v[f[:,1]]-v[f[:,0]], v[f[:,2]]-v[f[:,0]])
    for k in range(3): np.add.at(n, f[:,k], fn)
    return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)

def cavity(v, f):
    # Innhulhet per punkt: hvor mye naboene ligger over flaten (langs normalen), delt på kantlengden. Jevnes ut litt.
    n = vnormals(v, f); e = np.concatenate([f[:,[0,1]], f[:,[1,2]], f[:,[2,0]]]); e = np.concatenate([e, e[:,::-1]])
    acc = np.zeros_like(v); cnt = np.zeros(len(v)); np.add.at(acc, e[:,0], v[e[:,1]]); np.add.at(cnt, e[:,0], 1)
    L = acc / np.maximum(cnt, 1)[:,None] - v
    el = np.zeros(len(v)); np.add.at(el, e[:,0], np.linalg.norm(v[e[:,1]]-v[e[:,0]], axis=1)); el /= np.maximum(cnt, 1)
    c = (L * n).sum(1) / np.maximum(el, 1e-9)
    for _ in range(3):
        a = np.zeros(len(v)); np.add.at(a, e[:,0], c[e[:,1]]); c = .5*c + .5*a/np.maximum(cnt, 1)
    s = np.percentile(np.abs(c), 95) + 1e-9
    return np.clip(c / s, -1, 1)

def sec_attr(vo, fo, tf, vn_):
    if not tf.any(): return None
    from scipy.spatial import cKDTree
    acc = np.zeros(len(vo)); cnt = np.zeros(len(vo))
    for k in range(3): np.add.at(acc, fo[:,k], tf); np.add.at(cnt, fo[:,k], 1)
    val = np.where(cnt > 0, acc/np.maximum(cnt, 1), 0); _, nn = cKDTree(vo).query(vn_)
    return np.clip(np.round(val[nn]*255), 0, 255).astype(np.uint8)

buf = bytearray()
def align():
    while len(buf) % 4: buf.append(0)
def put(v, f, cav=None, sec=None):
    v = np.asarray(v, np.float64); f = np.asarray(f, np.int64)
    mn = v.min(0); mx = v.max(0); rng = np.maximum(mx - mn, 1e-9)
    q = np.round((v - mn) / rng * 65535).astype(np.uint16)
    align(); p = len(buf); buf.extend(q.tobytes())
    i32 = len(v) > 65535
    align(); i = len(buf); buf.extend(f.astype(np.uint32 if i32 else np.uint16).tobytes())
    g = dict(p=p, i=i, v=len(v), n=int(f.size), i32=i32, mn=[round(float(x), 6) for x in mn], mx=[round(float(x), 6) for x in mx])
    if cav is not None: g['c'] = len(buf); buf.extend(np.round(cav*127).astype(np.int8).tobytes())
    if sec is not None: g['s'] = len(buf); buf.extend(sec.tobytes())
    return g

TUBES = {'arterie', 'vene', 'lungearterie', 'lungevene', 'urinvei', 'galle'}
DENSE = {'hjerne': 2.2, 'lillehjerne': 1.4, 'hjernestamme': 1.4, 'hjerte': 1.4, 'klaff': 1.2}
def budget(names, kind, cap):
    # Budsjettet følger overflatearealet (trekanter per kvadratmeter). Hjernen får mer, rør får mindre.
    a = 0.0
    for n in names:
        v, f = D[n][0].astype(np.float64), D[n][1]
        a += np.linalg.norm(np.cross(v[f[:,1]]-v[f[:,0]], v[f[:,2]]-v[f[:,0]]), axis=1).sum() / 2
    return int(min(cap, max(1600, 450 * len(names), a * 3.2e5 * DENSE.get(kind, 1.5 if kind in TUBES else 1))))
SMOOTH = {'hjerne', 'lillehjerne', 'hjernestamme', 'kjerne', 'hvit', 'csf'}
def gather(names, organ_max, part_max, with_cav=True, kind=''):
    tot = sum(len(D[n][1]) for n in names); scale = organ_max / max(tot, 1)
    vs, fs_, cs, ss = [], [], [], []; off = 0; anysec = False
    src = [D[n] for n in names]
    if kind in SMOOTH and len(src) > 1:   # hjernevindingene sveises sammen til én flate før glatting, så de blir runde
        o2 = np.cumsum([0] + [len(x[0]) for x in src])
        src = [(np.concatenate([x[0] for x in src]), np.concatenate([x[1] + o2[i] for i, x in enumerate(src)]), np.concatenate([x[2] for x in src]))]
    for v, f, tf in src:
        vo, fo, ok = weld(v, f); tfo = tf[ok].astype(float)
        target = int(max(60, min(part_max, len(fo)*scale)))
        vs_, fs2 = vo, fo
        if kind in SMOOTH:   # hjernen er kantete i kildemodellen: glatt den før forenklingen
            vs_ = taubin(vs_, fs2, it=30)
        while len(fs2) * 4 <= target * 2.5 and len(fs2) < 40000:   # grove nett: del opp og glatt, så forenkle til budsjettet
            vs_, fs2 = subdivide(vs_, fs2); vs_ = taubin(vs_, fs2)
        v2, f2 = simplify(vs_, fs2, target)
        s = sec_attr(vo, fo, tfo, v2) if tfo.any() else None; anysec |= s is not None
        vs.append(v2); fs_.append(f2 + off); off += len(v2)
        cs.append(cavity(v2, f2)); ss.append(s if s is not None else np.zeros(len(v2), np.uint8))
    v = np.concatenate(vs); f = np.concatenate(fs_)
    return v, f, np.concatenate(cs), (np.concatenate(ss) if anysec else None)

def spatial_cavity(items):
    # Furer og kontaktflater mellom ulike nett (mellom hjernevindingene, mellom tarmslyngene, hjertets furer):
    # for hvert punkt ser vi på overflatepunkter innen noen millimeter, fra alle organene, og måler hvor mye de ligger over flaten.
    from scipy.spatial import cKDTree
    allv = np.concatenate([it[0] for it in items])
    vox = np.round(allv / .0015).astype(np.int64); _, first = np.unique(vox, axis=0, return_index=True)
    cloud = allv[first]; tree = cKDTree(cloud)
    for it in items:
        v, f = it[0], it[1]; n = vnormals(v, f); out = np.zeros(len(v))
        for R in (.004, .009):
            d, idx = tree.query(v, k=40, distance_upper_bound=R)
            ok = np.isfinite(d); idx = np.where(ok, idx, 0)
            h = ((cloud[idx] - v[:,None,:]) * n[:,None,:]).sum(2)
            out += np.where(ok, h, 0).sum(1) / np.maximum(ok.sum(1), 1) / R
        it[2] = out

organs = []; tot = 0; items = []   # items: [v, f, lokal furemål, sek, (organ, side)]
for org in O:
    if org.get('partsF'):   # egen geometri i kvinnemodellen
        names = org['partsF']; v, f, c, s = gather(names, budget(names, org['kind'], ORGAN_MAX), PART_MAX, kind=org['kind']); items.append([v, f, c, s, (org, 'F')])
    if isinstance(org['parts'], dict):
        for side, names in org['parts'].items():
            v, f, c, s = gather(names, budget(names, org['kind'], ORGAN_MAX // 2), PART_MAX, kind=org['kind']); items.append([v, f, c, s, (org, side)])
    else:
        v, f, c, s = gather(org['parts'], budget(org['parts'], org['kind'], ORGAN_MAX), PART_MAX, kind=org['kind']); items.append([v, f, c, s, (org, None)])
for n, kind, region, lag in DECOR:
    v, f, c, _ = gather([n], min(DECOR_MAX, budget([n], kind, DECOR_MAX)), DECOR_MAX, kind=kind); items.append([v, f, c, None, ((n, kind, region, lag), 'decor')])
local = [it[2].copy() for it in items]
# Kontaktflater regnes ut for kvinnemodellen og mannsmodellen hver for seg, så f.eks. prostata ikke lager furer i livmoren.
def sex_of(it):
    key, side = it[4]
    if side == 'decor': return ''
    if side == 'F' or key.get('sex') == 'f': return 'f'
    if key.get('sex') == 'm' or key.get('partsF'): return 'm'
    return ''
spatial_cavity([it for it in items if sex_of(it) != 'm'])
spatial_cavity([it for it in items if sex_of(it) != 'f'])   # felles organer får verdiene fra mannsmodellen, som før
sp = np.concatenate([it[2] for it in items]); scale_sp = np.percentile(np.abs(sp), 96) + 1e-9
by = {}
for it, lc in zip(items, local):
    cav = np.clip(np.maximum(it[2] / scale_sp, lc * .6), -1, 1)
    key, side = it[4]
    g = put(it[0], it[1], cav, it[3]); tot += len(it[1])
    if side == 'decor':
        n, kind, region, lag = key; by.setdefault('decor', []).append(dict(kind=kind, region=region, lag=lag, geo=g))
    else:
        e = by.setdefault(key['id'], {k: key[k] for k in ('id','no','la','region','sub','lag','kind','f','p','x','alt')})
        if key.get('sex'): e['sex'] = key['sex']
        if side == 'F': e['geoF'] = g
        elif side: e.setdefault('geo', {})[side] = g
        else: e['geo'] = g
organs = [by[o['id']] for o in O]; decor = by.get('decor', [])
bn = [k for k in D if k.startswith('BONE:')]
vs, fs_, off = [], [], 0
for k in bn:
    vo, fo, _ = weld(*D[k][:2]); v2, f2 = simplify(vo, fo, int(max(30, len(fo)*BONE_RATIO))); vs.append(v2); fs_.append(f2+off); off += len(v2)
bv, bf = np.concatenate(vs), np.concatenate(fs_)
bones = put(bv, bf); print('bone tris', len(bf))
raw = gzip.compress(bytes(buf), 9)
open(OUT + '/organs.bin', 'wb').write(raw)
json.dump({'organs': organs, 'decor': decor, 'bones': bones}, open(OUT + '/organs.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('organ tris', tot, 'bytes', len(buf), 'gz', len(raw), 'count', len(organs))
