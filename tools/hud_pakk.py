"""Lager huden til «Hele kroppen» (kropp.html): hudoverflaten med kroppsregionene, øynene, håret og neglene.

  python3 tools/hud_pakk.py hud-full.npz      (trenger numpy, scipy og numba)

hud-full.npz er hudområdene og øynene fra Z-Anatomy uten forenkling: <navn>|v (punkter, meter, y opp) og <navn>|f (trekanter).
Skriver modeller/hud-mann.bin, modeller/hud-kvinne.bin og hud.json. Z-Anatomy har bare en mannskropp, så kvinnekroppen er formet ut fra den."""
import json, pathlib, re, sys
import numpy as np, numba as nb
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix, diags, identity
from scipy.sparse.linalg import spsolve
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from nettpakke import Pakke
from hud_regioner import REGIONER
R = pathlib.Path(__file__).resolve().parent.parent
D = np.load(sys.argv[1], allow_pickle=False); NAVN = sorted({k[:-2] for k in D.files if k.endswith('|v')})
hent = lambda n: (D[n+'|v'].astype(float), D[n+'|f'].astype(np.int64))

def sveis(v, f, tol):
    """Slår sammen punkter som ligger naermere enn tol."""
    par = cKDTree(v).query_pairs(tol, output_type='ndarray'); n = len(v); g = coo_matrix((np.ones(len(par)), (par[:, 0], par[:, 1])), (n, n))
    from scipy.sparse.csgraph import connected_components
    k, m = connected_components(g, directed=False); w = np.zeros((k, 3)); np.add.at(w, m, v); return w/np.bincount(m)[:, None], m[f], m
def normaler(v, f):
    c = np.cross(v[f[:, 1]]-v[f[:, 0]], v[f[:, 2]]-v[f[:, 0]]); n = np.zeros_like(v); [np.add.at(n, f[:, i], c) for i in range(3)]; return n/np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]
def naboer(f, n):
    e = np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]); e = np.r_[e, e[:, ::-1]]; A = coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), (n, n)).tocsr(); A.data[:] = 1; return A
def snitt_nabo(A): return diags(1/np.maximum(np.asarray(A.sum(1)).ravel(), 1)) @ A
def rand(f):
    e = np.sort(np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), 1); u, c = np.unique(e, axis=0, return_counts=True); return u[c == 1]

@nb.njit(cache=True)
def zbuffer(p, f, N, lo, sk):
    z = np.full((N, N), -1e9)
    for t in range(len(f)):
        a, b, c = p[f[t, 0]], p[f[t, 1]], p[f[t, 2]]; ax, ay = (a[0]-lo)*sk, (a[1]-lo)*sk; bx, by = (b[0]-lo)*sk, (b[1]-lo)*sk; cx, cy = (c[0]-lo)*sk, (c[1]-lo)*sk
        d = (bx-ax)*(cy-ay) - (by-ay)*(cx-ax)
        if abs(d) < 1e-12: continue
        for y in range(max(0, int(min(ay, by, cy))), min(N-1, int(max(ay, by, cy))+1)+1):
            for x in range(max(0, int(min(ax, bx, cx))), min(N-1, int(max(ax, bx, cx))+1)+1):
                u = ((x-ax)*(cy-ay) - (y-ay)*(cx-ax))/d; w = ((bx-ax)*(y-ay) - (by-ay)*(x-ax))/d
                if u >= -1e-3 and w >= -1e-3 and u+w <= 1.001:
                    h = a[2] + u*(b[2]-a[2]) + w*(c[2]-a[2])
                    if h > z[y, x]: z[y, x] = h
    return z
def skygge(v, f, vn, n=72, N=900):
    """Hvor mye av himmelen hvert punkt ser. Kroppen tegnes fra n retninger, og punktene som er skjult, får skygge."""
    k = np.arange(n) + .5; fi = np.arccos(1 - 2*k/n); th = np.pi*(1+5**.5)*k; d = np.c_[np.cos(th)*np.sin(fi), np.cos(fi), np.sin(th)*np.sin(fi)]; c = (v.max(0)+v.min(0))/2
    sett = np.zeros(len(v)); tot = np.zeros(len(v))
    for r in d:
        a = np.cross(r, [0, 1, 0] if abs(r[1]) < .9 else [1, 0, 0]); a /= np.linalg.norm(a); p = (v-c) @ np.c_[a, np.cross(r, a), r]; lo = p[:, :2].min() - .01; sk = (N-2)/(p[:, :2].max() + .01 - lo)
        z = zbuffer(p, f, N, lo, sk); w = np.maximum(vn @ r, 0); q = p + 0; i = np.clip(np.round((q[:, :2]-lo)*sk).astype(int), 0, N-1); s = z[i[:, 1], i[:, 0]] < p[:, 2] + .0035; sett += w*s; tot += w
    return sett/np.maximum(tot, 1e-9)
def furer(v, f, vn, runder):
    L = snitt_nabo(naboer(f, len(v))); d = np.einsum('ij,ij->i', L@v - v, vn); return L@(L@d) if runder else d

HAAR = ('HUD:Hairs of head', 'HUD:Hairs of eyebrow.l', 'HUD:Hairs of eyebrow.r'); VIPP = ('HUD:Eyelashes.l', 'HUD:Eyelashes.r'); BORT = ('HUD:Pubic hairs',)
NEGL = [n for n in NAVN if 'Nail plate' in n]
HUD = [n for n in NAVN if n.startswith('HUD:') and n not in HAAR + VIPP + BORT and n not in NEGL]

def slaa(l):
    V, F, n = [], [], 0
    for a in l: v, f = hent(a); V.append(v); F.append(f+n); n += len(v)
    return np.concatenate(V), np.concatenate(F)
def ytre(a):
    """Hudområdene er 3 mm tykke skall: først ytterflaten, så den samme flaten lenger inne, til slutt kantene. Bare ytterflaten trengs."""
    v, f = hent(a); k = len(v)//2; d = np.linalg.norm(v[k:2*k]-v[:k], axis=1); return (v[:k], f[(f < k).all(1)]) if len(v) % 2 == 0 and np.ptp(d) < 2e-5 else (v, f)
base = lambda n: re.sub(r'\.[lr]$', '', n[4:])
def kotan(v, f):
    """Cotangens-laplace med vekter som aldri er negative."""
    n = len(v); W = coo_matrix((n, n)).tocsr()
    for i in range(3):
        a, b, c = f[:, i], f[:, (i+1) % 3], f[:, (i+2) % 3]; x, y = v[b]-v[a], v[c]-v[a]
        w = np.clip(np.einsum('ij,ij->i', x, y)/np.maximum(np.linalg.norm(np.cross(x, y), axis=1), 1e-12), .02, 8)/2; W = W + coo_matrix((np.r_[w, w], (np.r_[b, c], np.r_[c, b])), (n, n)).tocsr()
    return diags(1/np.maximum(np.asarray(W.sum(1)).ravel(), 1e-12)) @ W - identity(n)
def glatt(v, f, fri, orden=2):
    """Legger de frie punktene på den jevneste flaten som passer med resten."""
    L = kotan(v, f); S = (L if orden == 1 else L @ L).tocsr(); i = np.where(fri)[0]; j = np.where(~fri)[0]; A = S[i]; e = 1e-5 # litt feste i den gamle plassen, så løse biter ikke driver av sted
    ut = v.copy(); ut[i] = spsolve((A[:, i] + e*identity(len(i))).tocsc(), e*v[i] - A[:, j] @ v[j]); return ut
def bygg():
    hvor = {z: i for i, r in enumerate(REGIONER) for z in r[3]}; V, F, G, O, n = [], [], [], [], 0
    for k, a in enumerate(HUD): v, f = ytre(a); V.append(v); F.append(f+n); G.append(np.full(len(f), hvor[base(a)])); O.append(np.full(len(f), k)); n += len(v)
    v, f, _ = sveis(np.concatenate(V), np.concatenate(F), 3.5e-4); G, O = np.concatenate(G), np.concatenate(O)
    ok = (f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 2] != f[:, 0]); f, G, O = f[ok], G[ok], O[ok]; _, i = np.unique(np.sort(f, 1), axis=0, return_index=True); return v, f[i], G[i], O[i]
def sy(v, f, merker, tol):
    """Syr sammen åpne kanter som ligger inntil hverandre, men som har ulike punkter: kanten deles der den andre siden har et punkt."""
    for runde in range(3):
        r = rand(f); ny, gamle = [], set(); pkt = np.unique(r); T = cKDTree(v[pkt]); hvem = {}
        for t in np.where(np.isin(f, pkt).sum(1) > 1)[0]:
            for i in range(3): hvem[tuple(sorted((f[t, i], f[t, (i+1) % 3])))] = t
        for a, b in r:
            t = hvem[(a, b)]
            if t in gamle: continue
            d = v[b]-v[a]; l = d @ d; q = pkt[T.query_ball_point((v[a]+v[b])/2, l**.5/2 + tol)]; q = q[(q != a) & (q != b) & ~np.isin(q, f[t])]
            if not len(q) or l < 1e-12: continue
            u = (v[q]-v[a]) @ d/l; av = np.linalg.norm(v[q]-v[a]-u[:, None]*d, axis=1); ok = (av < tol) & (u*l**.5 > 3e-4) & ((1-u)*l**.5 > 3e-4); q = q[ok][np.argsort(u[ok])]
            if not len(q): continue
            i = next(i for i in range(3) if {f[t, i], f[t, (i+1) % 3]} == {a, b}); x, y, z = f[t, i], f[t, (i+1) % 3], f[t, (i+2) % 3]; kj = [x, *(q if x == a else q[::-1]), y]
            gamle.add(t); ny += [(t, (kj[k], kj[k+1], z)) for k in range(len(kj)-1)]
        if not ny: break
        hold = np.ones(len(f), bool); hold[list(gamle)] = False; fra = np.array([n[0] for n in ny]); f = np.r_[f[hold], np.array([n[1] for n in ny])]; merker = [np.r_[m[hold], m[fra]] for m in merker]
        # de åpne punktene som nå ligger inntil hverandre, blir ett
        pkt = np.unique(rand(f)); mal = np.arange(len(v)); par = cKDTree(v[pkt]).query_pairs(tol, output_type='ndarray'); nabo = {tuple(e) for e in np.sort(np.r_[f[:, :2], f[:, 1:], f[:, ::2]], 1).tolist()}
        for a, b in pkt[par][np.argsort(np.linalg.norm(v[pkt[par[:, 0]]]-v[pkt[par[:, 1]]], axis=1))] if len(par) else []:
            if mal[a] == a and mal[b] == b and tuple(sorted((a, b))) not in nabo: mal[b] = a
        f = mal[f]; ok = (f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 2] != f[:, 0]); f = f[ok]; merker = [m[ok] for m in merker]
    return f, merker
def tett(v, f, merker, hoyst=.05):
    """Lukker små hull (omkrets under hoyst) med en vifte av trekanter. Øyeåpninger og nesebor er større og blir stående."""
    rett = {(a, b) for t in f for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0]))}; neste = {}
    for a, b in rett:
        if (b, a) not in rett: neste.setdefault(b, []).append(a)
    ny, nv, fra = [], [], []; kant = {}
    for k, t in enumerate(f):
        for a in t: kant[a] = k
    sett = set()
    for s in list(neste):
        if s in sett: continue
        l, p = [s], s
        while True:
            q = [x for x in neste.get(p, []) if x == s or x not in l]
            if not q: l = None; break
            p = s if s in q and len(l) > 2 else q[0]
            if p == s: break
            l.append(p)
            if len(l) > 40: l = None; break
        if not l or len(l) < 3: continue
        sett.update(l); omkrets = np.linalg.norm(v[l]-v[np.roll(l, -1)], axis=1).sum()
        if omkrets > hoyst: continue
        c = len(v) + len(nv); nv.append(v[l].mean(0))
        for a, b in zip(l, l[1:]+l[:1]): ny.append((a, b, c)); fra.append(kant[a])
    if not ny: return v, f, merker
    return np.r_[v, nv], np.r_[f, ny], [np.r_[m, m[fra]] for m in merker]

GRUPPER = [('Hodet', 'panne'), ('Halsen', 'under-haken'), ('Brystet', 'brystbein'), ('Magen', 'epigastriet'), ('Bekkenbunnen', 'kjonn'), ('Ryggen', 'ryggrad'), ('Setet og hoften', 'sete'), ('Armen', 'skulder'), ('Beinet', 'lar-trekant')] # første område i hver gruppe
IDS = [r[0] for r in REGIONER]; VORTE = np.array([.1026, 1.2775, .122])
def kvinne(v, f, G):
    """Kvinnekroppen: samme kropp, men kjønnsområdet er jevnet ut, og det er lagt til underhudsfett på bryst, hofter og sete. Alt flyttes utover, så musklene ikke stikker ut."""
    n = len(v); i = np.unique(f[G == IDS.index('kjonn')]); rest = np.zeros(n, bool); rest[np.unique(f[G != IDS.index('kjonn')])] = True; fri = np.zeros(n, bool); fri[i] = True; fri &= ~rest; fri[np.unique(rand(f))] = False
    L = (snitt_nabo(naboer(f, n)) - identity(n)).tocsr(); S = (L @ L).tocsr(); a, b = np.where(fri)[0], np.where(~fri)[0]; v = v.copy(); v[a] = spsolve(S[a][:, a].tocsc(), -(S[a][:, b] @ v[b]))
    K = snitt_nabo(naboer(f, n)); naer = fri | np.isin(np.arange(n), np.unique(f[G == IDS.index('anal')]))
    for _ in range(12): v[naer] = (v*.5 + (K @ v)*.5)[naer]
    vn = normaler(v, f); ut = np.zeros_like(v); foran = v[:, 2] > .02
    for s in (-1, 1):
        c = np.array([s*.083, 1.272]); dx, dy = (v[:, 0]-c[0])/.082, v[:, 1]-c[1]; q = dx**2 + np.where(dy > 0, dy/.115, dy/.062)**2; g = np.where(foran & (q < 1), (1-np.minimum(q, 1))**1.6, 0)
        ut += g[:, None]*.040*np.array([s*.16, -.16, 1])
    myk = lambda y, m, b: np.exp(-((y-m)/b)**2); arm = np.abs(v[:, 0]) > np.interp(v[:, 1], [.7, 1.0, 1.2, 1.35], [.20, .185, .17, .2])
    side = np.clip(np.abs(vn[:, 0]), 0, 1); bak = np.clip(-vn[:, 2], 0, 1); k = (.013*side*myk(v[:, 1], .87, .11) + .010*bak*myk(v[:, 1], .87, .08))*~arm
    for _ in range(4): k = K @ k
    for _ in range(2): ut = ut*.5 + (K @ ut)*.5
    return v + ut + vn*k[:, None]
RODME = {'handflate': .75, 'fingre-foran': .85, 'fingre-bak': .35, 'fotsale': .7, 'taer-under': .85, 'taer-over': .45, 'hel': .6, 'ore': .8, 'nese': .6, 'kinn': .5, 'kinnbein': .55, 'under-oyet': .5, 'oye': .45, 'munn': .35, 'kjonn': .7, 'anal': .7, 'albue-bak': .4, 'kne-foran': .35, 'hake': .3}
def rodme(v, f, reg):
    """Hvor mye blodet skinner gjennom huden: mest i håndflater, fotsåler, ører, nese og kinn."""
    r = np.array([RODME.get(i, 0) for i in IDS])[reg]; K = snitt_nabo(naboer(f, len(v)))
    for _ in range(3): r = r*.4 + (K @ r)*.6
    return byte(255*r)
def byte(x): return np.clip(np.round(x), 0, 255).astype(np.uint8)
def verdier(v, f, n=72):
    """Innebygd skygge og furer, slik nett.js leser dem."""
    vn = normaler(v, f); K = snitt_nabo(naboer(f, len(v))); o = skygge(v, f, vn, n); o = o*.5 + (K @ o)*.5; d = np.einsum('ij,ij->i', K@v - v, vn); d = K @ d; return dict(o=byte(255*np.clip(o*1.04, 0, 1)), c=byte(127 + 127*np.clip(d/.0018, -1, 1)))
def rydd(v, f): b = np.unique(f); ny = np.full(len(v), -1); ny[b] = np.arange(len(b)); return v[b], ny[f], b
if __name__ == '__main__':
    v, f, G, O = bygg(); f, (G,) = sy(v, f, [G], .0012); f, (G,) = sy(v, f, [G], .002); v, f, (G,) = tett(v, f, [G]); v, f, _ = rydd(v, f); print('hud:', len(v), 'punkter', len(f), 'trekanter', len(rand(f)), 'åpne kanter')
    # hvert punkt får området som flest av trekantene rundt det hører til
    M = coo_matrix((np.ones(len(f)*3), (f.ravel(), np.repeat(G, 3))), (len(v), len(REGIONER))).tocsr(); reg = np.asarray(M.argmax(1)).ravel()
    ut = {}
    def lag(fil, nett):
        p = Pakke(); [p.legg(k, a, b, at, omr=G if k == 'hud' else None) for k, (a, b, at) in nett.items()]; print(fil, p.skriv(R/'modeller'/fil)//1024, 'kB'); return {'fil': 'modeller/'+fil, 'nett': p.nett}
    enkel = lambda l, o=True: (lambda a, b: (a, b, verdier(a, b, 30) if o else {}))(*slaa(l))
    d = {}
    d['mann'] = lag('hud-mann.bin', {'hud': (v, f, {**verdier(v, f), 't': rodme(v, f, reg)}), 'haar': enkel([HAAR[0]]), 'bryn': enkel(HAAR[1:]), 'vipper': enkel(VIPP, False), 'negler': enkel(NEGL, False),
        **{k: enkel([a+'.l', a+'.r'], False) for k, a in (('hvit', 'Sclera'), ('iris', 'Iris'), ('linse', 'Lens'), ('hornhinne', 'Cornea'))}})
    w = kvinne(v, f, G); d['kvinne'] = lag('hud-kvinne.bin', {'hud': (w, f, {**verdier(w, f), 't': rodme(v, f, reg)})})
    x = np.abs(v[:, 0]); regioner = []
    for i, r in enumerate(REGIONER):
        q = v[reg == i]; midt = np.abs(q[:, 0]).min() < .012; p = q if midt else q[q[:, 0] > 0]; regioner.append(dict(id=r[0], no=r[1], la=r[2], sub=[n for n, a in GRUPPER if IDS.index(a) <= i][-1], mn=p.min(0).round(4).tolist(), mx=p.max(0).round(4).tolist(), **({} if midt else {'par': 1})))
    j = np.argmin(np.linalg.norm(v[:, :2] - VORTE[:2], axis=1)); json.dump({'filer': d, 'regioner': regioner, 'vorte': {'mann': v[j].round(4).tolist(), 'kvinne': w[j].round(4).tolist()}}, open(R/'hud.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    print('hud.json', (R/'hud.json').stat().st_size//1024, 'kB', v[j], w[j])
