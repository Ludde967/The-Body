"""Former til vev på nært hold: snittflater med hull, skaller bak en snittflate, celler strødd utover et område og åpnede celler. Mål i mm. Snittflaten vender mot deg (z = 0)."""
import numpy as np
from shapely.geometry import Polygon, Point
from .form import kurve, ror, kule, slaa, dreid, enhet, EGEN
RZ = (np.array([1., 0, 0]), np.array([0, 1., 0]), np.array([0, 0, 1.]))
K = lambda p, n=40: kurve(np.array(p, float), n, False)
def oval(P, n=120): p = np.array(P, float); q = np.c_[p, np.zeros(len(p))]; c = K(np.r_[q[-2:], q, q[:3]], n*2); d = np.linalg.norm(c[:, :2]-p[0], axis=1); h = len(c)//2; i = d[:h].argmin(); j = h+d[h:].argmin(); return c[i:j, :2]
def trekanter(g):
    """Trekanter av et polygon som kan ha hull, med forsiden mot +z."""
    import trimesh; L = []
    for q in getattr(g, 'geoms', [g]):
        if q.geom_type != 'Polygon' or q.area < .002: continue
        w, f = trimesh.creation.triangulate_polygon(q, engine='earcut'); a, b = w[f[:, 1]]-w[f[:, 0]], w[f[:, 2]]-w[f[:, 0]]; f = f.copy(); m = a[:, 0]*b[:, 1]-a[:, 1]*b[:, 0] < 0; f[m] = f[m][:, ::-1]; L.append((q, w, f))
    return L
def hel(g, z0, z1, luft=.012):
    """Trekker et polygon med hull ut langs z, med skarpe kanter."""
    M = []
    for q, w, f in trekanter(g):
        M += [(np.c_[w, np.full(len(w), z1+luft)], f), (np.c_[w, np.full(len(w), z0-luft)], f[:, ::-1])]
        for r in [q.exterior, *q.interiors]:
            c = np.array(r.coords); m = len(c); j = np.arange(m-1); f2 = np.r_[np.c_[j, j+1, j+1+m], np.c_[j, j+1+m, j+m]]; M.append((np.r_[np.c_[c, np.full(m, z0)], np.c_[c, np.full(m, z1)]], f2 if r.is_ccw == (r == q.exterior) else f2[:, ::-1]))
    return slaa(M)
def kappe(p, dyp, c=None, n=18, slutt=1.):
    """Rundt skall bak snittflaten: omrisset p (x, y) krymper mot c mens det går bakover."""
    p = np.asarray(p, float); c = p.mean(0) if c is None else np.asarray(c, float); a = np.linspace(0, np.pi/2*slutt, n); m = len(p); V = np.concatenate([np.c_[c+(p-c)*np.cos(x), np.full(m, -dyp*np.sin(x))] for x in a]); j = np.arange(m); k = (j+1) % m
    F = np.concatenate([np.r_[np.c_[i*m+j, (i+1)*m+k, i*m+k], np.c_[i*m+j, (i+1)*m+j, (i+1)*m+k]] for i in range(n-1)]); q = np.roll(p, -1, 0); ccw = (p[:, 0]*q[:, 1]-q[:, 0]*p[:, 1]).sum() > 0
    return V, F if ccw else F[:, ::-1]
def stro(g, r, rng, n=99999, luft=2.05, kant=1., forsok=60):
    """Tilfeldige punkter i polygonet g med minst luft*r mellom."""
    gi = g.buffer(-r*kant); x0, y0, x1, y1 = gi.bounds if not gi.is_empty else (0, 0, 0, 0); s = r*luft; R = {}; P = []
    if gi.is_empty: return np.zeros((0, 2))
    from shapely import contains_xy
    q = rng.uniform((x0, y0), (x1, y1), (int(min(4e5, (x1-x0)*(y1-y0)/s**2*forsok))+10, 2)); q = q[contains_xy(gi, q[:, 0], q[:, 1])]
    for p in q:
        i, j = int(p[0]//s), int(p[1]//s)
        if all((p-P[k]) @ (p-P[k]) >= s*s for a in (-1, 0, 1) for b in (-1, 0, 1) for k in R.get((i+a, j+b), ())): R.setdefault((i, j), []).append(len(P)); P.append(p)
        if len(P) >= n: break
    return np.array(P).reshape(-1, 2)
def celler(P, r, z=0., fl=.6, n=9, m=6, rng=None, jit=.12):
    """Én liten kule per punkt (x, y)."""
    rng = rng or np.random.default_rng(1); return [kule((p[0], p[1], z if np.isscalar(z) else z[i]), np.array([1, 1, fl])*r*rng.uniform(1-jit, 1+jit), n, m) for i, p in enumerate(P)]
def skaal(c, r, t=.3, dyp=1., n=48, kant=None):
    """Halv kuleskall som er åpent mot deg."""
    r = np.broadcast_to(np.asarray(r, float), 2); a = np.radians(np.linspace(90, 180, 26)); u = np.c_[np.sin(a), np.cos(a)*dyp]; i = u*(r.mean()-t)/r.mean(); u[:, 0] = np.maximum(u[:, 0], 1e-3); i[:, 0] = np.maximum(i[:, 0], 1e-3)
    v, f = dreid(np.r_[u, i[::-1]]*r.mean(), (0, 0, 0), RZ, 0, 360, n); v = v*[r[0]/r.mean(), r[1]/r.mean(), 1]; return v+np.array([c[0], c[1], c[2] if len(c) > 2 else 0]), f
def klump(c, r, rng, n=40, m=26, uro=.12, f=3.):
    """Kule med ujevn, myk overflate."""
    v, t = kule((0, 0, 0), 1, n, m); k = rng.normal(0, f, (7, 3)); p = rng.uniform(0, 6.3, 7); s = 1+uro*np.sin(v@k.T+p).mean(1)*1.8; return np.asarray(c)+v*s[:, None]*np.broadcast_to(np.asarray(r, float), 3), t
def tema():
    """Felles verktøy for temafiler med flere områder: gir listene, d, t, py, omr og utvalg."""
    class T_: pass
    X = T_(); X.O, X.PYNT, X.R, X.S, X.G, X.STD = [], [], '', '', {}, dict(tett=9e5, minst=600, mest=9000, steg=3e-5)
    def omr(r, s, la='', om='', felt=()): X.R, X.S = r, s; X.G[s] = dict(la=la, om=om, felt=[list(f) for f in felt])
    def d(id, no, la, kind, z, f, p, x='', alt=(), mid=True, **kw): X.O.append(dict(id=id, no=no, la=la, region=X.R, sub=X.S, kind=kind, z=z if isinstance(z, list) else [z], f=f, p=p, x=x, alt=list(alt), mid=mid, **{**({'valg': EGEN} if 'egen:' in str(z) else {}), **kw}))
    def t(id, no, la, kind, f, p, x='', alt=(), **k): d(id, no, la, kind, 'egen:'+id, f, p, x, alt, **k)
    def py(z, kind, **k): X.PYNT.append(dict(z=['egen:'+z] if isinstance(z, str) else z, kind=kind, region=X.R, **{**({'valg': EGEN} if isinstance(z, str) else {}), **k}))
    def utvalg(egne, *r): o = [x for x in X.O if x['region'] in r]; u = {x['sub'] for x in o}; return o, [x for x in X.PYNT if x['region'] in r], {k: v for k, v in X.G.items() if k in u}, X.STD, egne
    X.omr, X.d, X.t, X.py, X.utvalg = omr, d, t, py, utvalg; return X
def verktoy(U, rng):
    """T(b, id, former…) legger en del på plass i meter. lapp lager et ujevnt, rundt omriss."""
    def T(b, id, *X): X = [x for y in X for x in (y if isinstance(y, list) else [y])]; v, f = slaa(X); U['egen:'+id] = ((v+np.asarray(b, float))*1e-3, f)
    def lapp(c, r, n=60, uro=.06, ph=0., bol=0, dyb=0.): a = np.linspace(0, 2*np.pi, n, endpoint=False); p = rng.uniform(0, 6.3, 3); q = 1+uro*(np.sin(2*a+p[0])+.6*np.sin(3*a+p[1])+.4*np.sin(5*a+p[2]))+dyb*np.cos(bol*a+ph); r = np.broadcast_to(r, 2); return Polygon(np.c_[c[0]+r[0]*q*np.cos(a), c[1]+r[1]*q*np.sin(a)]).buffer(0)
    return T, lapp
