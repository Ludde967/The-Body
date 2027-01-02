"""Felles pakking av 3D-nett for siden. Leses av nett.js i nettleseren.

Et nett lagres som bytestrømmer som komprimerer godt med gzip:
  - punktene sorteres i den rekkefølgen trekantene bruker dem, og lagres som forskjell fra forrige punkt
  - trekantene lagres som avstand fra det nyeste punktet (0 = nytt punkt)
  - lave og høye byte ligger hver for seg
Hvert nett kan i tillegg ha én eller flere byte-verdier per punkt (skygge, furer, senevev).
"""
import gzip, numpy as np

def rekkefolge(f, nv, cache=24):
    """Tipsify: gir trekantene en rekkefølge der naboer kommer etter hverandre (raskere å tegne og mindre fil)."""
    f = np.asarray(f, np.int64); nt = len(f)
    start = np.zeros(nv + 1, np.int64); np.add.at(start, f.ravel() + 1, 1); start = np.cumsum(start)
    adj = np.argsort(f.ravel(), kind='stable') // 3
    live = np.diff(start).tolist(); start = start.tolist(); adj = adj.tolist(); F = f.tolist()
    ct = [0] * nv; done = bytearray(nt); ut = []; dead = []; t = cache + 1; i = 0; v = 0
    while v >= 0:
        cand = []
        for a in range(start[v], start[v+1]):
            k = adj[a]
            if done[k]: continue
            done[k] = 1; ut.append(k)
            for w in F[k]:
                dead.append(w); cand.append(w); live[w] -= 1
                if t - ct[w] > cache: ct[w] = t; t += 1
        best, m = -1, -1
        for w in cand:
            if live[w] > 0:
                p = t - ct[w] if t - ct[w] + 2 * live[w] <= cache else 0
                if p > m: m, best = p, w
        if best < 0:
            while dead:
                w = dead.pop()
                if live[w] > 0: best = w; break
            while best < 0 and i < nv:
                if live[i] > 0: best = i
                i += 1
        v = best
    return f[ut]

class Pakke:
    def __init__(s): s.buf = bytearray(); s.nett = {}
    def _put(s, b): p = len(s.buf); s.buf.extend(b); return p
    def legg(s, navn, v, f, attr=None, steg=5e-5, omr=None):
        """steg: avrunding i meter (0,05 mm). attr: {navn: uint8/int8 per punkt}."""
        v = np.asarray(v, np.float64); f = np.asarray(f, np.int64); attr = attr or {}
        # omr: nummeret på området hver trekant hører til. Områdene legges etter hverandre, og starten på hvert står i «d».
        f = rekkefolge(f, len(v)) if omr is None else np.concatenate([rekkefolge(f[omr == i], len(v)) for i in range(omr.max()+1)]); flat = f.ravel()
        _, forst = np.unique(flat, return_index=True); orden = flat[np.sort(forst)]
        ny = np.full(len(v), -1, np.int64); ny[orden] = np.arange(len(orden)); f = ny[f]; v = v[orden]
        mn = np.round(v.min(0), 6); q = np.round((v - mn) / steg).astype(np.int64)
        d = np.diff(q, axis=0, prepend=np.zeros((1, 3), np.int64)); z = ((d << 1) ^ (d >> 63)).astype(np.uint32)
        assert z.max() < 65536, navn
        z = z.T.ravel().astype(np.uint16)
        flat = f.ravel(); hwm = np.maximum.accumulate(np.r_[-1, flat])[:-1] + 1; c = (hwm - flat).astype(np.uint32)
        wide = c.max() > 65535
        g = dict(v=len(v), n=len(flat), s=steg, mn=[float(x) for x in mn], mx=[round(float(x), 6) for x in v.max(0)], p=s._put((z & 255).astype(np.uint8).tobytes() + (z >> 8).astype(np.uint8).tobytes()))
        g['i'] = s._put(b''.join(((c >> k) & 255).astype(np.uint8).tobytes() for k in ((0, 8, 16) if wide else (0, 8))))
        if wide: g['w'] = 1
        if omr is not None: g['d'] = np.r_[0, np.cumsum(np.bincount(omr))].tolist()
        for k, a in attr.items():
            a = np.asarray(a)[orden].astype(np.uint8); g[k] = s._put(np.diff(a, prepend=np.uint8(0)).astype(np.uint8).tobytes())
        s.nett[navn] = g; return g
    def skriv(s, fil):
        raw = gzip.compress(bytes(s.buf), 9, mtime=0); open(fil, 'wb').write(raw); return len(raw)

def les(fil, nett, attr=()):
    """Motsatt vei, til kontroll og til andre skript: {navn: (v, f, {attr})}."""
    b = np.frombuffer(gzip.decompress(open(fil, 'rb').read()), np.uint8); ut = {}
    for k, g in nett.items():
        n = g['v'] * 3; z = b[g['p']:g['p']+n].astype(np.int64) | b[g['p']+n:g['p']+2*n].astype(np.int64) << 8
        q = np.cumsum(((z >> 1) ^ -(z & 1)).reshape(3, -1), axis=1).T; m = g['n']; c = b[g['i']:g['i']+m].astype(np.int64)
        for j in range(1, 3 if g.get('w') else 2): c |= b[g['i']+m*j:g['i']+m*(j+1)].astype(np.int64) << 8*j
        f = np.empty(m, np.int64); h = 0
        for i, x in enumerate(c.tolist()):
            f[i] = h - x
            if x == 0: h += 1
        ut[k] = (q * g['s'] + g['mn'], f.reshape(-1, 3), {a: np.cumsum(b[g[a]:g[a]+g['v']], dtype=np.uint8) for a in attr if a in g})
    return ut

def forhand(bits): return np.clip(np.asarray(bits), 0, 255).astype(np.uint8)

class Kropp:
    """Leser det ferdige skjelettet, organene og blodårene med full detalj, til de små pakkene i oppgavene og fysiologien.
    hent(navn) gir (v, f, {'o': skygge, 'c': furer}) i kroppens koordinater."""
    def __init__(s, rot):
        import json, pathlib
        s.rot = pathlib.Path(rot); s.org = json.loads((s.rot/'organs.json').read_text()); s.bein = json.loads((s.rot/'bones.json').read_text())
        s.kar = json.loads((s.rot/'vessels.json').read_text()); s.lager = {}
        raa = (s.rot/'vessels.bin').read_bytes(); s.karb = gzip.decompress(raa) if raa[:2] == b'\x1f\x8b' else raa
    def _nett(s, filer, navn):
        for omr, d in filer.items():
            if omr in ('lett', 'ore') or navn not in d['nett']: continue
            k = d['fil']
            if k not in s.lager: s.lager[k] = les(s.rot/k, d['nett'], ('o', 'c'))
            v, f, a = s.lager[k][navn]; n = len(v)
            return v, f, {'o': a.get('o', np.full(n, 252, np.uint8)), 'c': a.get('c', np.full(n, 124, np.uint8))}
        raise KeyError(navn)
    def organ(s, navn): return s._nett(s.org['filer'], navn)
    def knokkel(s, b):
        v, f, a = s._nett(s.bein['filer'], b['m'])
        return (v*[-1, 1, 1], f[:, ::-1], a) if b.get('sp') else (v, f, a)
    def aare(s, g):
        q = np.frombuffer(s.karb, np.uint16, g['v']*3, g['p']).reshape(-1, 3); mn, mx = np.array(g['mn']), np.array(g['mx'])
        f = np.frombuffer(s.karb, np.uint32 if g.get('i32') else np.uint16, g['n'], g['i']).reshape(-1, 3).astype(np.int64)
        c = np.frombuffer(s.karb, np.int8, g['v'], g['c']).astype(float) if 'c' in g else np.zeros(g['v'])
        return mn + q/65535*(mx-mn), f, {'o': np.full(g['v'], 252, np.uint8), 'c': forhand(np.round((c/127*.5+.5)*248))}

def lettere(v, f, a, mal):
    """Forenkler et nett og tar med verdiene per punkt fra nærmeste punkt i originalen."""
    if len(f) <= mal: return v, f, a
    from scipy.spatial import cKDTree
    from nettverktoy import forenkle
    w, g = forenkle(v, f, mal); i = cKDTree(v).query(w)[1]
    return w, g, {k: x[i] for k, x in a.items()}

def utsnitt(v, f, a, behold):
    """Beholder trekantene der behold er sann."""
    f = f[behold]; brukt = np.unique(f); ny = np.full(len(v), -1, np.int64); ny[brukt] = np.arange(len(brukt))
    return v[brukt], ny[f], {k: x[brukt] for k, x in a.items()}
