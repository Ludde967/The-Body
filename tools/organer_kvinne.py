# Bruk: python organer_kvinne.py <dump.pkl> <ny-dump.pkl>
# Kjøres mellom organer_hent_fra_blender.py og organer_pakk.py.
#
# 1. Endetarmen: Z-Anatomy kaller endetarmen og analkanalen «Sigmoid colon», og den S-formede slyngen ligger nederst i
#    «Descending colon». Vi deler nettene etter høyde, så hver del blir sitt eget organ (GEN:Rectum, GEN:Anal canal,
#    GEN:Sigmoid colon, GEN:Descending colon).
# 2. De kvinnelige kjønnsorganene finnes ikke i Z-Anatomy (modellen er en mann). De modelleres her som glatte flater
#    (rør og legemer med varierende tverrsnitt) etter vanlige mål fra anatomiatlas, og plasseres i det samme bekkenet.
# 3. Kvinneutgaver av urinblæren, endetarmen og sigmoideum (GENF:...): disse organene presses litt til side der
#    livmoren, livmorhalsen og skjeden trenger plass, slik de gjør hos en kvinne.
#
# Koordinater: meter, Y opp, Z fram (anteriort), X mot kroppens venstre side. Venstre side lages og speiles til høyre.
import pickle, sys, numpy as np
from scipy.spatial import cKDTree

D = pickle.load(open(sys.argv[1], 'rb')); OUT = sys.argv[2]
rng = np.random.default_rng(7)

# ---------- Geometrihjelp ----------
def spline(P, n):
    """Catmull-Rom gjennom kontrollpunktene, n jevnt fordelte punkter (etter buelengde)."""
    P = np.asarray(P, float); P = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]])
    pts = []
    for i in range(1, len(P)-2):
        p0, p1, p2, p3 = P[i-1], P[i], P[i+1], P[i+2]
        for t in np.linspace(0, 1, 40, endpoint=False):
            pts.append(.5*((2*p1) + (-p0+p2)*t + (2*p0-5*p1+4*p2-p3)*t*t + (-p0+3*p1-3*p2+p3)*t**3))
    pts.append(P[-2]); pts = np.array(pts)
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
    u = np.linspace(0, s[-1], n)
    return np.stack([np.interp(u, s, pts[:, k]) for k in range(3)], 1), s[-1]

def noise3(p, f, seed):
    """Glatt, billig støy (sum av sinuser) for litt ujevn, levende overflate."""
    r = np.random.default_rng(seed); out = np.zeros(len(p))
    for _ in range(6):
        d = r.normal(size=3); d /= np.linalg.norm(d); ph = r.uniform(0, 6.28); k = f * r.uniform(.6, 1.6)
        out += np.sin(p @ d * k + ph)
    return out / 6

def loft(P, a, b, W=(1, 0, 0), n=48, nth=32, rough=0.0, seed=0, sq=2.0):
    """Lukket flate rundt en kurve. a(t) = halv bredde langs W, b(t) = halv tykkelse (t fra 0 til 1).
    Endene lukkes i et punkt, så a og b bør gå mot 0 der (se round_ends). sq > 2 gir et mer firkantet tverrsnitt."""
    C, L = spline(P, n + 2); C = C[1:-1]
    T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True)
    Wv = np.tile(np.asarray(W, float), (n, 1))
    Wv = Wv - (Wv*T).sum(1, keepdims=True)*T; Wv /= np.linalg.norm(Wv, axis=1, keepdims=True)
    N = np.cross(T, Wv)
    th = np.linspace(0, 2*np.pi, nth, endpoint=False); c, s = np.cos(th), np.sin(th)
    ce = np.sign(c)*np.abs(c)**(2/sq); se = np.sign(s)*np.abs(s)**(2/sq)
    V = []
    ts = np.linspace(0, 1, n)
    for i, t in enumerate(ts):
        ring = C[i] + np.outer(ce*a(t), Wv[i]) + np.outer(se*b(t), N[i])
        V.append(ring)
    V = np.concatenate(V)
    if rough:
        nrm = (V - np.repeat(C, nth, 0)); ln = np.linalg.norm(nrm, axis=1, keepdims=True); nrm = nrm/np.maximum(ln, 1e-12)
        V = V + nrm * (noise3(V, 900, seed)[:, None] * rough * ln)   # ujevnhet i andel av radien
    F = []
    for i in range(n-1):
        for j in range(nth):
            p, q = i*nth + j, i*nth + (j+1) % nth
            F += [[p, p+nth, q], [q, p+nth, q+nth]]
    # lokk i hver ende
    V = np.vstack([V, C[0], C[-1]]); i0, i1 = len(V)-2, len(V)-1
    for j in range(nth):
        F.append([i0, j, (j+1) % nth]); k = (n-1)*nth; F.append([i1, k+(j+1) % nth, k+j])
    F = np.array(F)
    return orient(V, F)

def orient(V, F):
    vol = np.einsum('ij,ij->i', V[F[:, 0]], np.cross(V[F[:, 1]], V[F[:, 2]])).sum()
    return (V, F if vol > 0 else F[:, ::-1].copy())

def round_ends(f, e0=.12, e1=.12, p=.5):
    """Gjør en radiusfunksjon rund i endene (som en halvkule)."""
    def g(t):
        k = 1.0
        if t < e0: k = (1 - (1 - t/e0)**2)**p
        if t > 1 - e1: k = (1 - (1 - (1-t)/e1)**2)**p
        return f(t) * max(k, 0)
    return g

def ellipsoid(c, axes, R, n=28, nth=32, rough=0.0, seed=0):
    """Ellipsoide med halvakser axes=(langs R[0], R[1], R[2])."""
    R = np.asarray(R, float); R /= np.linalg.norm(R, axis=1, keepdims=True)
    c = np.asarray(c, float); A, B, Cc = axes
    P = [c - R[0]*A, c + R[0]*A]
    sh = lambda t: np.sqrt(max(0, 1 - (2*t-1)**2))
    return loft(P, lambda t: B*sh(t), lambda t: Cc*sh(t), W=R[1], n=n, nth=nth, rough=rough, seed=seed)

def merge(*ms):
    vs, fs, o = [], [], 0
    for v, f in ms: vs.append(v); fs.append(f + o); o += len(v)
    return np.concatenate(vs), np.concatenate(fs)

def mirror(m):
    v, f = m; v = v.copy(); v[:, 0] *= -1; return v, f[:, ::-1].copy()

def lerp(*pts):
    """Stykkevis lineær radiusprofil: lerp((0, r0), (.5, r1), (1, r2))."""
    ts, rs = zip(*pts); return lambda t: float(np.interp(t, ts, rs))

def put(name, m):
    v, f = m; D[name] = (v.astype(np.float32), f.astype(np.int32), np.zeros(len(f), np.uint8))

def split(src, below, name_lo, name_hi, overlap=.003):
    # Delene overlapper litt, så den taggete snittkanten ikke viser et hull mellom dem
    v, f, tf = D[src]; y = v[f][:, :, 1]; lo = y.min(1) < below + overlap; hi = y.max(1) > below - overlap
    for name, m in ((name_lo, lo), (name_hi, hi)):
        used = np.unique(f[m]); remap = -np.ones(len(v), np.int64); remap[used] = np.arange(len(used))
        D[name] = (v[used], remap[f[m]].astype(np.int32), tf[m])

# ---------- 1. Endetarmen, analkanalen og sigmoideum ----------
# Analkanalen begynner der endetarmen passerer bekkenbunnen (øverst i den ytre lukkemuskelen, y = 0,822).
split('Sigmoid colon', .822, 'GEN:Anal canal', 'GEN:Rectum')
# Den nedadstigende tykktarmen svinger inn mot midten når den krysser bekkeninngangen: herfra er det sigmoideum.
split('Descending colon', .955, 'GEN:Sigmoid colon', 'GEN:Descending colon')

# ---------- 2. Kvinnelige kjønnsorganer ----------
X = np.array([1., 0, 0])
# Livmorens akse: fra ytre mormunn (E) opp og fram over urinblæren (antevertert og antefleksjonert, vanligst).
E = np.array([0, .858, -.035]); u = np.array([0, .75, .66]); u /= np.linalg.norm(u)
def U(s, x=0.0, d=0.0):  # punkt langs livmoraksen: s meter fra E, x til siden, d fram (vinkelrett på aksen)
    nrm = np.cross(X, u)   # peker fram og ned
    return E + u*s + X*x - nrm*d

# Livmorhalsen (cervix), ca. 3 cm lang og 2,5 cm bred, med ytre mormunn ned i skjeden
cervix = loft([U(-.002), U(.012), U(.031)], round_ends(lerp((0, .0112), (.6, .0125), (1, .0128)), .2, .08),
              round_ends(lerp((0, .0105), (.6, .0115), (1, .0118)), .2, .08), W=X, n=40, nth=36, rough=.04, seed=1)
# Livmorlegemet (corpus) med fundus: pæreformet, ca. 5 cm langt, 4,5 cm bredt og 3 cm tykt, flatere foran
def corp_a(t): return float(np.interp(t, [0, .15, .5, .7, 1], [.0128, .0155, .0215, .0235, .0235]))
def corp_b(t): return float(np.interp(t, [0, .15, .5, .7, 1], [.0118, .0126, .0145, .0145, .014]))
corpus = loft([U(.026), U(.045), U(.064), U(.077)], round_ends(corp_a, .02, .36, .5), round_ends(corp_b, .02, .36, .5), W=X,
              n=60, nth=40, rough=.03, seed=2, sq=2.15)
put('GEN:Cervix uteri', cervix); put('GEN:Corpus uteri', corpus)

# Eggstokken (ovarium): mandelformet, ca. 3 x 2 x 1 cm, i fordypningen på sideveggen av bekkenet
OV_C = np.array([.051, .901, -.016])
ov_R = [np.array([.22, .95, -.2]), np.array([0, .2, 1.]), np.array([1., -.2, 0])]
ov_R[1] = np.cross(ov_R[2], ov_R[0]); ov_R[2] = np.cross(ov_R[0], ov_R[1])
ovary = ellipsoid(OV_C, (.0155, .0095, .0065), ov_R, n=34, nth=34, rough=.12, seed=3)
# små folliklerhumper i overflaten
ov_v, ov_f = ovary
for k in range(9):
    d = rng.normal(size=3); d /= np.linalg.norm(d); cpos = OV_C + d*np.array([.012, .012, .008])
    w = np.exp(-np.sum((ov_v - cpos)**2, 1) / (2*.0025**2))
    ov_v = ov_v + (ov_v - OV_C) / np.linalg.norm(ov_v - OV_C, axis=1, keepdims=True) * w[:, None] * .0012
ovary = (ov_v, ov_f)
OV_LO = OV_C - ov_R[0]/np.linalg.norm(ov_R[0])*.013   # nedre (mediale) pol, der eggstokkens bånd fester
put('GEN:Ovary.l', ovary); put('GEN:Ovary.r', mirror(ovary))

# Egglederen (tuba uterina): ca. 10 cm. Smal isthmus fra livmorhornet, vid ampulla som buer over eggstokken,
# og en trakt (infundibulum) med frynser (fimbriae) som ligger mot eggstokken.
CORNU = U(.064, .019, -.002)
tube_P = [CORNU, CORNU + [.012, .002, -.001], [.043, .912, .001], [.055, .918, -.007], [.063, .915, -.019], [.064, .905, -.029], [.059, .895, -.033]]
tube = loft(tube_P, round_ends(lerp((0, .0017), (.25, .0017), (.5, .0032), (.85, .0038), (1, .0058)), .03, .04, .6),
            round_ends(lerp((0, .0017), (.25, .0017), (.5, .0030), (.85, .0036), (1, .0055)), .03, .04, .6), W=X, n=70, nth=18, rough=.08, seed=4)
Cend, _ = spline(tube_P, 200); tip = Cend[-1]; tdir = (Cend[-1] - Cend[-6]); tdir /= np.linalg.norm(tdir)
b1 = np.cross(tdir, X); b1 /= np.linalg.norm(b1); b2 = np.cross(tdir, b1)
fims = [tube]
for k in range(16):
    ang = k/16*2*np.pi + rng.uniform(-.15, .15); rad = b1*np.cos(ang) + b2*np.sin(ang)
    L = rng.uniform(.0035, .006); base = tip - tdir*.002 + rad*.0046
    curl = np.cross(tdir, rad) * rng.uniform(-.6, .6)
    pts = [base, base + (tdir*.8 + rad*.45)*L*.45, base + (tdir*.55 + rad*.65 + curl)*L*.8, base + (tdir*.2 + rad*.9 + curl*1.4)*L]
    r0 = rng.uniform(.0011, .0015)
    fims.append(loft(pts, round_ends(lerp((0, r0), (1, r0*.75)), .08, .3), round_ends(lerp((0, r0*.55), (1, r0*.4)), .08, .3), W=np.cross(tdir, rad), n=14, nth=10))
# den lengste frynsen (fimbria ovarica) når helt ned til eggstokken
OV_TOP = OV_C + ov_R[0]/np.linalg.norm(ov_R[0])*.012 + np.array([.006, 0, -.006])
fims.append(loft([tip - tdir*.002, (tip + OV_TOP)/2 + [.004, 0, -.002], OV_TOP], round_ends(lerp((0, .0013), (1, .0009)), .08, .15),
                 round_ends(lerp((0, .0009), (1, .0006)), .08, .15), W=X, n=18, nth=10))
tube = merge(*fims)
put('GEN:Uterine tube.l', tube); put('GEN:Uterine tube.r', mirror(tube))

# Eggstokkens eget bånd (lig. ovarii proprium): fra nedre pol av eggstokken til livmoren, like under egglederen
lig_ov = loft([OV_LO + [-.003, 0, .002], (OV_LO + U(.058, .021, .006))/2 + [0, -.002, .002], U(.058, .02, .006)],
              round_ends(lerp((0, .0022), (1, .002)), .08, .08), round_ends(lerp((0, .0016), (1, .0015)), .08, .08), W=[0, 1, 0], n=24, nth=14)
put('GEN:Ovarian ligament.l', lig_ov); put('GEN:Ovarian ligament.r', mirror(lig_ov))
# Det runde livmorbåndet (lig. teres uteri): fra livmorhornet fram gjennom lyskekanalen til de store kjønnsleppene
lig_rt = loft([U(.062, .02, -.007), [.035, .9, .028], [.052, .889, .042], [.048, .874, .049], [.034, .861, .054], [.022, .851, .06], [.016, .843, .064]],
              round_ends(lerp((0, .0016), (.6, .0014), (1, .001)), .03, .05), round_ends(lerp((0, .0016), (.6, .0014), (1, .001)), .03, .05), W=X, n=50, nth=12)
put('GEN:Round ligament.l', lig_rt); put('GEN:Round ligament.r', mirror(lig_rt))

# Skjeden (vagina): 7 til 9 cm, flat (H-formet) fordi for- og bakveggen ligger mot hverandre, vid øverst rundt livmorhalsen
vag_P = [[0, .7905, -.0045], [0, .80, -.0115], [0, .815, -.0195], [0, .832, -.0265], [0, .848, -.0315], [0, .862, -.037], [0, .872, -.041]]
vagina = loft(vag_P, round_ends(lerp((0, .0085), (.15, .011), (.6, .0125), (.85, .0145), (1, .0145)), .03, .14, .6),
              round_ends(lerp((0, .0035), (.2, .0045), (.6, .0052), (.85, .0095), (1, .0105)), .03, .14, .6), W=X, n=60, nth=40, rough=.05, seed=5, sq=2.6)
put('GEN:Vagina', vagina)

# Urinrøret hos kvinner: ca. 4 cm, fra blærehalsen ned og fram i forveggen av skjeden til åpningen foran skjedeåpningen
uret_f = loft([[0, .838, -.015], [0, .826, -.009], [0, .813, .001], [0, .8045, .0095], [0, .8005, .0145]],
              round_ends(lerp((0, .0034), (.5, .003), (1, .0027)), .04, .06), round_ends(lerp((0, .0034), (.5, .003), (1, .0027)), .04, .06), W=X, n=36, nth=16)
put('GEN:Urethra feminina', uret_f)

# Klitoris: glans, corpus med knekk (genu) og to crura langs de nedre skambeinsgrenene
glans = ellipsoid([0, .8105, .0345], (.0045, .0036, .0033), [[0, -.5, 1], [1, 0, 0], [0, 1, .5]], n=20, nth=24)
cl_body = loft([[0, .812, .036], [0, .8205, .0435], [0, .8265, .0415], [0, .8275, .033]],
               round_ends(lerp((0, .0032), (1, .0038)), .1, .1), round_ends(lerp((0, .0030), (1, .0036)), .1, .1), W=X, n=24, nth=18)
crus = loft([[.001, .8275, .032], [.008, .819, .019], [.016, .810, .003], [.023, .803, -.013], [.028, .7995, -.026]],
            round_ends(lerp((0, .0036), (.6, .003), (1, .0017)), .05, .15), round_ends(lerp((0, .0034), (.6, .0028), (1, .0015)), .05, .15), W=[0, 1, 0], n=40, nth=16)
put('GEN:Clitoris', merge(glans, cl_body, crus, mirror(crus)))
# Vestibulærløkene (bulbi vestibuli): svamplegemer på hver side av skjedeåpningen, under de små kjønnsleppene
bulb = loft([[.005, .8225, .027], [.0085, .813, .013], [.0105, .803, -.001], [.0105, .7955, -.012]],
            round_ends(lerp((0, .002), (.6, .0034), (1, .0036)), .12, .3), round_ends(lerp((0, .0035), (.6, .0058), (1, .0062)), .12, .3), W=X, n=36, nth=20, rough=.05, seed=6)
put('GEN:Bulb of vestibule.l', bulb); put('GEN:Bulb of vestibule.r', mirror(bulb))
# Bartholins kjertel (glandula vestibularis major): ertestor, bak vestibulærløken
bart = ellipsoid([.0098, .7915, -.0175], (.0048, .0038, .0034), [[0, .4, -1], [1, 0, 0], [0, 1, .4]], n=18, nth=20, rough=.15, seed=8)
put('GEN:Greater vestibular gland.l', bart); put('GEN:Greater vestibular gland.r', mirror(bart))

# De små kjønnsleppene (labia minora): tynne folder på hver side av forgården (vestibulum)
minor = loft([[.0022, .8195, .0405], [.0042, .8125, .0325], [.0058, .8015, .0175], [.0062, .7915, .0005], [.0052, .7865, -.0135], [.0025, .785, -.0205]],
             round_ends(lerp((0, .0015), (1, .0014)), .06, .1), round_ends(lerp((0, .004), (.25, .0068), (.7, .0066), (1, .0045)), .06, .1, .7),
             W=X, n=56, nth=18, rough=.15, seed=9)
put('GEN:Labium minus.l', minor); put('GEN:Labium minus.r', mirror(minor))
# De store kjønnsleppene (labia majora): fettputer dekket av hud, fra venusberget bak mot endetarmsåpningen
major = loft([[.008, .8445, .0615], [.0135, .8305, .0515], [.0158, .8135, .0345], [.016, .7975, .0125], [.0145, .7875, -.0065], [.0105, .7835, -.0205], [.0045, .7855, -.0295]],
             round_ends(lerp((0, .006), (.4, .0068), (.8, .0062), (1, .005)), .08, .16, .6), round_ends(lerp((0, .0065), (.4, .0088), (.8, .008), (1, .006)), .08, .16, .6),
             W=X, n=64, nth=28, rough=.05, seed=10, sq=2.2)
put('GEN:Labium majus.l', major); put('GEN:Labium majus.r', mirror(major))

# ---------- 3. Kvinneutgaver av naboorganene ----------
def vnormals(v, f):
    n = np.zeros_like(v); fn = np.cross(v[f[:, 1]]-v[f[:, 0]], v[f[:, 2]]-v[f[:, 0]])
    for k in range(3): np.add.at(n, f[:, k], fn)
    return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)

def dense(m, step=.0008):
    """Tett punktsky med normaler fra en flate (for avstandsmåling)."""
    v, f = m; n = vnormals(v, f); pts, nrm = [v], [n]
    a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]
    for w in ((1/3, 1/3, 1/3), (.6, .2, .2), (.2, .6, .2), (.2, .2, .6)):
        pts.append(a*w[0] + b*w[1] + c*w[2]); nn = n[f[:, 0]]*w[0] + n[f[:, 1]]*w[1] + n[f[:, 2]]*w[2]
        nrm.append(nn / np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-12))
    return np.concatenate(pts), np.concatenate(nrm)

def push_out(name, obstacles, margin=.0012, out_name=None, iters=40, smooth=6):
    """Skyver punktene i et organ ut av hindringene, med jevn overgang (forskyvningen glattes over flaten)."""
    v0, f, tf = D[name]; v0 = v0.astype(np.float64); v = v0.copy()
    P = np.concatenate([dense(m)[0] for m in obstacles]); Nn = np.concatenate([dense(m)[1] for m in obstacles]); tree = cKDTree(P)
    e = np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]); e = np.unique(np.sort(e, 1), axis=0); e = np.concatenate([e, e[:, ::-1]])
    deg = np.bincount(e[:, 0], minlength=len(v)).astype(float)
    for it in range(iters):
        _, idx = tree.query(v); s = ((v - P[idx]) * Nn[idx]).sum(1)
        bad = s < margin
        if not bad.any(): break
        v[bad] += Nn[idx[bad]] * (margin - s[bad])[:, None]
        d = v - v0
        for _ in range(smooth):
            acc = np.zeros_like(d); np.add.at(acc, e[:, 0], d[e[:, 1]]); avg = acc/np.maximum(deg, 1)[:, None]
            d = np.where(np.linalg.norm(avg, axis=1, keepdims=True) > np.linalg.norm(d, axis=1, keepdims=True), avg, .5*d + .5*avg)
        v = v0 + d
    _, idx = tree.query(v); s = ((v - P[idx]) * Nn[idx]).sum(1)
    print(f'{name}: flyttet {np.mean(np.linalg.norm(v-v0, axis=1) > 1e-4)*100:.0f} % av punktene, maks {np.linalg.norm(v-v0, axis=1).max()*1000:.1f} mm, gjenstående inntrengning {max(0, -s.min())*1000:.1f} mm')
    D[out_name or 'GENF:' + name.replace('GEN:', '')] = (v.astype(np.float32), f, tf)

inner = [cervix, corpus, vagina]
push_out('Urinary bladder', inner + [tube, mirror(tube), lig_rt, mirror(lig_rt)], out_name='GENF:Urinary bladder')
push_out('GEN:Rectum', inner, out_name='GENF:Rectum')
push_out('GEN:Sigmoid colon', inner + [ovary, mirror(ovary), tube, mirror(tube), lig_ov, mirror(lig_ov)], out_name='GENF:Sigmoid colon')

pickle.dump(D, open(OUT, 'wb'))
print('ok', sum(1 for k in D if k.startswith(('GEN:', 'GENF:'))), 'nye objekter')
