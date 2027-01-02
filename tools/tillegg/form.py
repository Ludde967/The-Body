"""Enkle former til det som ikke finnes i Z-Anatomy: rør langs en linje, knuter og myke kurver. Mål i meter."""
import numpy as np
from scipy.interpolate import CubicSpline
def kurve(pts, n=80, mm=True):
    p = np.array(pts, float) / (1000 if mm else 1); t = np.r_[0, np.cumsum(np.maximum(np.linalg.norm(np.diff(p, axis=0), axis=1), 1e-9)**.5)]
    return CubicSpline(t, p)(np.linspace(0, t[-1], n))
def jevn(p, steg):
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; i = np.r_[True, np.diff(d) > 1e-9]; d, p = d[i], p[i]; n = max(2, int(d[-1]/steg)+1); s = np.linspace(0, d[-1], n)
    return np.stack([np.interp(s, d, p[:, k]) for k in range(3)], 1)
def ror(p, r, n=10, lukk=True):
    """Rør langs p. r er ett tall eller én radius per punkt."""
    p = np.asarray(p, float); r = np.broadcast_to(np.asarray(r, float), len(p)); s = np.diff(p, axis=0); s /= np.maximum(np.linalg.norm(s, axis=1), 1e-12)[:, None]
    t = np.r_[s[:1], s[:-1]+s[1:], s[-1:]]; t /= np.maximum(np.linalg.norm(t, axis=1), 1e-12)[:, None]
    u = np.cross(t[0], [0, 0, 1.] if abs(t[0][2]) < .9 else [1., 0, 0]); u /= np.linalg.norm(u); V, F = [], []; a = np.arange(n)*2*np.pi/n
    for i in range(len(p)):
        u = u - t[i]*(u@t[i]); u /= np.linalg.norm(u); w = np.cross(t[i], u); V.append(p[i] + r[i]*(np.cos(a)[:, None]*u + np.sin(a)[:, None]*w))
    V = np.concatenate(V + [p[:1]-t[:1]*r[0]*.6, p[-1:]+t[-1:]*r[-1]*.6]); j = np.arange(n); k = (j+1) % n; m = len(p)
    for i in range(m-1): F += [np.c_[i*n+j, i*n+k, (i+1)*n+k], np.c_[i*n+j, (i+1)*n+k, (i+1)*n+j]]
    if lukk: c = m*n; F += [np.c_[k, j, np.full(n, c)], np.c_[c-n+j, c-n+k, np.full(n, c+1)]]
    else: V = V[:-2]
    return V, np.concatenate(F)
def kule(c, r, n=16, m=10):
    """Ellipsoide med senter c og halvakser r."""
    c = np.asarray(c, float); r = np.broadcast_to(np.asarray(r, float), 3); th = np.linspace(0, np.pi, m+1)[1:-1]; ph = np.arange(n)*2*np.pi/n
    V = [[0, 1, 0]] + [[np.sin(t)*np.cos(f), np.cos(t), np.sin(t)*np.sin(f)] for t in th for f in ph] + [[0, -1, 0]]; F = []; j = np.arange(n); k = (j+1) % n
    F += [np.c_[np.zeros(n, int), 1+k, 1+j]]
    for i in range(m-2): a = 1+i*n; F += [np.c_[a+j, a+k, a+n+k], np.c_[a+j, a+n+k, a+n+j]]
    a = 1+(m-2)*n; F += [np.c_[a+j, a+k, np.full(n, a+n)]]
    return c + np.array(V)*r, np.concatenate(F)
def slaa(d):
    o = 0; V, F = [], []
    for v, f in d: V.append(v); F.append(np.asarray(f)+o); o += len(v)
    return np.concatenate(V), np.concatenate(F)
speil = lambda m: (m[0]*[-1, 1, 1], m[1][:, ::-1])
def enhet(v): v = np.asarray(v, float); return v/np.linalg.norm(v)
def ramme(akse, side=(1, 0, 0)):
    """Tre akser: (ut til siden, opp, akse)."""
    a = enhet(akse); s = np.asarray(side, float); s = enhet(s - a*(s@a)); return s, np.cross(a, s), a
def dreid(profil, c, R, a0=0., a1=360., n=72, bolge=None, luft=1e-5):
    """Dreier en lukket profil [(radius, høyde)] rundt aksen R[2]. a0..a1 i grader; er den åpen, lukkes snittflatene. bolge(vinkel, punkt) kan endre radius."""
    import trimesh; from shapely.geometry import Polygon
    p = np.array(profil, float); hel = abs(a1-a0) >= 359.9; A = np.radians(np.linspace(a0, a1, n+1)); m = len(p); V = []
    for a in A:
        r = p[:, 0] + (bolge(a, p) if bolge else 0); V.append(np.asarray(c) + np.outer(r*np.cos(a), R[0]) + np.outer(r*np.sin(a), R[1]) + np.outer(p[:, 1], R[2]))
    V = np.concatenate(V); i = np.arange(n)[:, None]*m; j = np.arange(m); k = (j+1) % m
    F = [np.concatenate([np.stack([i+j, i+m+j, i+m+k], -1).reshape(-1, 3), np.stack([i+j, i+m+k, i+k], -1).reshape(-1, 3)])]
    q = np.roll(p, -1, 0); ut = (p[:, 0]*q[:, 1]-q[:, 0]*p[:, 1]).sum()*np.linalg.det(np.array(R, float)) > 0; F = [F[0] if ut else F[0][:, ::-1]]    # utsiden vender ut når profilen går mot klokken
    if not hel:
        for a, s in ((A[0], 1), (A[-1], -1)):
            q = p.copy(); q[:, 0] += bolge(a, p) if bolge else 0; g = Polygon(q).buffer(0); t = np.sin(a)*np.asarray(R[0])-np.cos(a)*np.asarray(R[1])
            for g1 in getattr(g, 'geoms', [g]): w, f = trimesh.creation.triangulate_polygon(g1, engine='earcut'); X = np.asarray(c) + np.outer(w[:, 0]*np.cos(a), R[0]) + np.outer(w[:, 0]*np.sin(a), R[1]) + np.outer(w[:, 1], R[2]) + t*s*luft; z = np.cross(X[f[:, 1]]-X[f[:, 0]], X[f[:, 2]]-X[f[:, 0]])@(t*s) < 0; f = f.copy(); f[z] = f[z][:, ::-1]; F.append(f+len(V)); V = np.r_[V, X]
    return V, np.concatenate(F)
def bue(r, t0, t1, n=30, z=0.):
    """Punkter på en sirkel: t er vinkelen fra aksen i grader. Gir (radius, høyde)."""
    t = np.radians(np.linspace(t0, t1, n)); return np.c_[r*np.sin(t), r*np.cos(t)+z]
def prisme(poly, z0, z1, n=2, luft=2e-3):
    """Trekker et polygon (x, y) ut langs z. Lokkene får egne punkter, så kantene blir skarpe."""
    import trimesh; from shapely.geometry import Polygon
    p = np.array(poly, float); q = Polygon(p).buffer(0); p = np.array(q.exterior.coords)[:-1]
    if q.exterior.is_ccw is False: p = p[::-1]
    m = len(p); Z = np.linspace(z0, z1, n); V = np.concatenate([np.c_[p, np.full(m, z)] for z in Z]); j = np.arange(m); k = (j+1) % m; F = [np.r_[np.c_[i*m+j, i*m+k, (i+1)*m+k], np.c_[i*m+j, (i+1)*m+k, (i+1)*m+j]] for i in range(n-1)]
    w, f = trimesh.creation.triangulate_polygon(q, engine='earcut'); o = len(V); a = np.cross(np.r_[w[f[0][1]]-w[f[0][0]], 0], np.r_[w[f[0][2]]-w[f[0][0]], 0])[2] > 0; f = f if a else f[:, ::-1]
    return np.r_[V, np.c_[w, np.full(len(w), z1+luft)], np.c_[w, np.full(len(w), z0-luft)]], np.concatenate(F+[f+o, f[:, ::-1]+o+len(w)])
def plate2(pts, t, n=40):
    """Lukket bånd med tykkelse t rundt en 2D-kurve (kan være én tykkelse per punkt)."""
    from scipy.interpolate import CubicSpline
    p = np.array(pts, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; u = np.linspace(0, s[-1], n); c = CubicSpline(s, p); q, d = c(u), c(u, 1); d /= np.linalg.norm(d, axis=1)[:, None]; h = np.broadcast_to(np.interp(u, np.linspace(0, s[-1], np.size(t)), np.ravel(t)), n)[:, None]/2; N = np.c_[-d[:, 1], d[:, 0]]
    return np.r_[q+N*h, (q-N*h)[::-1]]
def dytt(m, flytt, skala=1e-3): return np.asarray(flytt, float) + np.asarray(m[0], float)*skala, m[1]
EGEN = dict(tett=9e9, mest=200000, glatt=0)
def klipp(v, f, s):
    """Beholder delen av nettet der s < 0, og deler trekantene langs s = 0, så kanten blir glatt."""
    v = list(np.asarray(v, float)); n0 = len(v); ny = {}; F = []
    def kant(a, b):
        k = (min(a, b), max(a, b))
        if k not in ny: t = s[k[0]]/(s[k[0]]-s[k[1]]); ny[k] = len(v); v.append(v[k[0]]*(1-t)+v[k[1]]*t)
        return ny[k]
    inne = s < 0; m = inne[f].sum(1); F += f[m == 3].tolist()
    for t in f[(m == 1) | (m == 2)]:
        i = [j for j in range(3) if inne[t[j]]]
        if len(i) == 1: a = i[0]; F.append([t[a], kant(t[a], t[(a+1) % 3]), kant(t[a], t[(a+2) % 3])])
        else: a = ({0, 1, 2}-set(i)).pop(); b, c = t[(a+1) % 3], t[(a+2) % 3]; p, q = kant(t[a], b), kant(t[a], c); F += [[p, b, c], [p, c, q]]
    F = np.array(F); u, h = np.unique(F, return_inverse=True); return np.array(v)[u], h.reshape(-1, 3)
kryss = lambda a, b: a[:, 0]*b[:, 1]-a[:, 1]*b[:, 0]
def snitt_plan(m, n, p0, luft=2e-5, splitt=None):
    """Skjærer et nett med planet gjennom p0 med normal n, beholder siden bort fra n og lukker snittflaten. splitt (linje i mm i planet) gir skallet og hver del av snittflaten for seg."""
    import trimesh; from shapely.geometry import LineString; from shapely.ops import polygonize, unary_union
    from nettverktoy import sveis
    v, f = sveis(np.asarray(m[0], float), np.asarray(m[1]), 1e-6); n = enhet(n); s = (v-np.asarray(p0))@n; s = np.where(np.abs(s) < 1e-9, 1e-9, s)
    if (s < 0).all(): return v, f
    if (s > 0).all(): return None
    v, f = klipp(v, f, s); paa = np.abs((v-p0)@n) < 1e-8; e = np.sort(f[:, [0, 1, 1, 2, 2, 0]].reshape(-1, 2), axis=1); u, k = np.unique(e, axis=0, return_counts=True); e = u[(k == 1) & paa[u].all(1)]
    a = enhet(np.cross(n, [0, 1, 0] if abs(n[1]) < .9 else [1, 0, 0])); b = np.cross(n, a); q = np.c_[(v-p0)@a, (v-p0)@b]*1e3; i, j = np.unique(e, return_counts=True); fri = list(i[j == 1]); ekstra = []
    while len(fri) > 1:                                                     # nettet kan ha åpninger: kobler de løse endene to og to
        t = np.linalg.norm(q[fri][:, None]-q[fri][None], axis=2)+np.eye(len(fri))*1e9; x, y = np.unravel_index(t.argmin(), t.shape); ekstra.append([fri[x], fri[y]]); fri = [z for j, z in enumerate(fri) if j not in (x, y)]
    e = np.r_[e, np.array(ekstra, int).reshape(-1, 2)]; P, R = q[e[:, 0]], q[e[:, 1]]; L = []
    for g in polygonize(unary_union([LineString([x, y]) for x, y in zip(P, R) if np.linalg.norm(x-y) > 1e-7]+([LineString(splitt)] if splitt is not None else []))):
        c = g.representative_point(); y = (P[:, 1] > c.y) != (R[:, 1] > c.y)
        if (c.x < (R[y, 0]-P[y, 0])*(c.y-P[y, 1])/(R[y, 1]-P[y, 1])+P[y, 0]).sum() % 2 == 0: continue
        w, t = trimesh.creation.triangulate_polygon(g, engine='earcut'); k = kryss(w[t[:, 1]]-w[t[:, 0]], w[t[:, 2]]-w[t[:, 0]]) < 0; t = t.copy(); t[k] = t[k][:, ::-1]; L.append((g, (np.asarray(p0)+w[:, :1]*a*1e-3+w[:, 1:]*b*1e-3+n*luft, t)))
    return slaa([(v, f)]+[x for _, x in L]) if splitt is None else ((v, f), L)
def treff(m, o, r):
    """Første punkt der strålen fra o i retning r treffer nettet."""
    v, f = m; a, e1, e2 = v[f[:, 0]], v[f[:, 1]]-v[f[:, 0]], v[f[:, 2]]-v[f[:, 0]]; r = enhet(r); h = np.cross(r, e2); d = (e1*h).sum(1); d = np.where(np.abs(d) < 1e-16, 1e-16, d); s = np.asarray(o)-a; u = (s*h).sum(1)/d; q = np.cross(s, e1); w = q@r/d; t = (e2*q).sum(1)/d
    i = (u >= 0) & (w >= 0) & (u+w <= 1) & (t > 1e-6); return np.asarray(o)+r*t[i].min() if i.any() else None
def tett_hull(v, f, naer, ringer=9):
    """Lukker åpningen nærmest punktet naer med en flate som følger bøyningen rundt."""
    from collections import defaultdict; from scipy.sparse import coo_matrix, diags; from scipy.sparse.linalg import spsolve
    e = np.r_[f[:, :2], f[:, 1:], f[:, [2, 0]]]; kjent = set(map(tuple, e.tolist())); nx = {b: a for a, b in e.tolist() if (b, a) not in kjent}; L = []
    while nx:
        s = next(iter(nx)); p = [s]
        while p[-1] in nx: p.append(nx.pop(p[-1]))
        if p[0] == p[-1] and len(p) > 4: L.append(p[:-1])
    l = np.array(min(L, key=lambda p: np.linalg.norm(v[p].mean(0)-naer))); m = len(l); c = v[l].mean(0); n = len(v); j = np.arange(m); k = (j+1) % m; R = [l]; ny = []
    for i in range(1, ringer): R.append(n+len(ny)+j); ny += list(c+(v[l]-c)*(1-i/ringer))
    mid = n+len(ny); ny.append(c); F = [np.r_[np.c_[a[j], a[k], b[k]], np.c_[a[j], b[k], b[j]]] for a, b in zip(R, R[1:])]+[np.c_[R[-1][j], R[-1][k], np.full(m, mid)]]; V = np.r_[v, ny]; G = np.r_[f, np.concatenate(F)]
    a = np.r_[G[:, 0], G[:, 1], G[:, 2]]; b = np.r_[G[:, 1], G[:, 2], G[:, 0]]; w = 1/(np.linalg.norm(V[a]-V[b], axis=1)+1e-5); A = coo_matrix((w, (a, b)), (len(V),)*2).tocsr(); A = A+A.T; d = np.asarray(A.sum(1)).ravel(); B = A@diags(np.zeros(len(V)))+diags(np.ones(len(V)))-diags(1/np.maximum(d, 1e-9))@A
    Q = (B.T@B).tocsr(); i = np.arange(n, len(V)); o = np.arange(n); V[i] = spsolve(Q[i][:, i].tocsc(), -(Q[i][:, o]@V[o])); return V, G
