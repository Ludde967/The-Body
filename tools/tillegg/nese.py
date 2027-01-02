"""Nesen. Brusk, bein, slimhinne og de fleste hulrommene er fra Z-Anatomy. Neseskjellene, kjevehulen, luktnervene og utsnittet av lukteslimhinnen er tegnet for dette prosjektet."""
import numpy as np
from .form import EGEN
O = []
def d(id, no, la, region, sub, kind, z, f, p, x='', alt=(), mid=True, **kw): O.append(dict(id=id, no=no, la=la, region=region, sub=sub, kind=kind, z=z if isinstance(z, list) else [z], f=f, p=p, x=x, alt=list(alt), mid=mid, **{**({'valg': EGEN} if str(z).startswith('egen') else {}), **kw}))
I = [-1, .12, .25]; S = 'Brusk og bein i den ytre nesen'; R = 'ytre'
d('nesebeinet', 'Nesebeinet', 'Os nasale', R, S, 'bein', 'Nasal bone', 'Danner neseryggen øverst.', 'Mellom øynene.', 'Det beinet i ansiktet som brekker oftest.', ['os nasale'], False, fra=[.5, .2, 1])
d('sidebrusken', 'Sidebrusken', 'Cartilago nasi lateralis', R, S, 'brusk', 'Lateral process of nasal septal cartilage', 'Former midten av nesen.', 'Under nesebeinet.', '', [], False, fra=[.5, .2, 1])
d('nesevingebrusken', 'Nesevingebrusken', 'Cartilago alaris major', R, S, 'brusk2', 'Major alar cartilage', 'Holder neseboret åpent.', 'Rundt neseboret.', '', ['alarbrusken'], False, fra=[.5, -.1, 1])
S = 'Neseskilleveggen'
d('septumbrusken', 'Skilleveggsbrusken', 'Cartilago septi nasi', R, S, 'brusk3', 'Nasal septal cartilage', 'Deler nesen i to og støtter neseryggen.', 'Den fremre delen av skilleveggen.', 'En blodansamling her etter et slag må tømmes, ellers dør brusken og nesen synker inn (sadelnese).', ['septum nasi'], fra=I)
d('plogbeinet', 'Plogbeinet', 'Vomer', R, S, 'bein', 'Vomer', 'Den bakre, nedre delen av skilleveggen.', 'Bak brusken, ned mot ganen.', '', ['vomer'], fra=I)
S = 'Neseskjellene'; R = 'hule'
d('ovre-neseskjell', 'Øvre neseskjell', 'Concha nasalis superior', R, S, 'skjell1', 'egen:sk3', 'Ligger like ved luktområdet.', 'Øverst og bakerst i nesehulen. Del av silbeinet.', 'De bakre silbeinscellene tømmer seg under her.', ['concha nasalis superior'], False, fra=I)
d('midtre-neseskjell', 'Midtre neseskjell', 'Concha nasalis media', R, S, 'skjell2', 'egen:sk2', 'Varmer og fukter luften.', 'I midten. Del av silbeinet.', 'Under her (i midtre nesegang) tømmer pannehulen, kjevehulen og de fremre silbeinscellene seg. Det er derfor bihulebetennelse gir puss akkurat her.', ['concha nasalis media'], False, fra=I)
d('nedre-neseskjell', 'Nedre neseskjell', 'Concha nasalis inferior', R, S, 'skjell3', 'egen:sk1', 'Varmer og fukter luften. Svulmer opp når du er forkjølet.', 'Nederst. Et eget bein.', 'Tåregangen munner ut under her.', ['concha nasalis inferior'], False, fra=I)
S = 'Rundt nesehulen'
d('neseslimhinnen', 'Neseslimhinnen', 'Tunica mucosa nasi', R, S, 'slim', 'egen:slim', 'Flimmerhår og slim fanger støv og mikrober og frakter dem bakover til svelget.', 'Kler hele nesehulen.', 'Rikelig med blodårer. Derfor blør nesen lett.', ['neseslimhinne'], False, fra=[1, .1, .3], mikro=[['nese', 'flimmerepitel']])
d('bloete-gane', 'Den bløte ganen', 'Palatum molle', R, S, 'gane', 'Soft palate', 'Stenger mot nesen når du svelger.', 'Bak den harde ganen.', '', ['palatum molle'], fra=I)
d('oretrompeten', 'Åpningen til øretrompeten', 'Ostium pharyngeum tubae auditivae', R, S, 'tube', 'Auditory tube', 'Slipper luft til mellomøret.', 'På sideveggen av nesesvelget.', 'Hoven slimhinne ved forkjølelse tetter den og gir dott i øret.', ['tuba auditiva'], False, fra=I)
d('taaregangen', 'Tåregangen', 'Ductus nasolacrimalis', R, S, 'taare', 'Nasolacrimal duct', 'Fører tårer fra øyet ned i nesen.', 'Munner ut under det nedre neseskjellet.', '', ['ductus nasolacrimalis'], False, fra=I)
S = 'Bihulene'; R = 'bihuler'; B = [.55, .15, 1]
d('pannehulen', 'Pannehulen', 'Sinus frontalis', R, S, 'sinus1', 'Sinus of frontal bone', 'Gjør hodet lettere og varmer luften.', 'I pannebeinet, over øynene.', 'Betennelse gir smerter i pannen. Den kan i sjeldne tilfeller spre seg til hjernen.', ['sinus frontalis'], fra=B)
d('kjevehulen', 'Kjevehulen', 'Sinus maxillaris', R, S, 'sinus2', 'egen:maks', 'Den største bihulen.', 'I overkjeven, under øyet.', 'Åpningen sitter høyt, så den tømmer seg dårlig. Røttene til jekslene ligger like under gulvet, og tannverk kan derfor kjennes som bihulebetennelse.', ['sinus maxillaris'], False, fra=B)
d('silbeinscellene', 'Silbeinscellene', 'Cellulae ethmoidales', R, S, 'sinus3', ['Anterior cells of ethmoid bone', 'Middle cells of ethmoid bone', 'Posterior cells of ethmoid bone'], 'Mange små hulrom ved siden av hverandre.', 'Mellom nesen og øyehulen.', 'Veggen mot øyehulen er papirtynn. Betennelse hos barn kan spre seg til øyet.', ['cellulae ethmoidales', 'sinus ethmoidalis'], False, fra=B)
d('kilebeinshulen', 'Kilebeinshulen', 'Sinus sphenoidalis', R, S, 'sinus4', 'Sinus of sphenoid bone', 'Ligger rett under hypofysen.', 'I kilebeinet, bakerst i nesehulen.', 'Kirurger når hypofysen gjennom nesen og denne hulen.', ['sinus sphenoidalis'], fra=[.9, .2, .6])
S = 'Luktnerven'; R = 'lukt'
d('luktelappen', 'Luktelappen', 'Bulbus et tractus olfactorius', R, S, 'nerve', 'egen:bulbus', 'Første stasjon for lukt. Sender signaler rett til tinninglappen, uten å gå gjennom thalamus.', 'På undersiden av pannelappen, oppå silbeinet.', 'Den tette koblingen til hippocampus og amygdala gjør at lukter vekker minner.', ['bulbus olfactorius', 'tractus olfactorius'], False, fra=I)
d('luktetraadene', 'Luktetrådene', 'Fila olfactoria', R, S, 'nerve2', 'egen:fila', 'Nervefibrene fra luktecellene. Til sammen er de hjernenerve I.', 'Gjennom de små hullene i silplaten.', 'Kan rives av ved slag mot hodet, og da forsvinner luktesansen.', ['fila olfactoria', 'nervus olfactorius', 'n. olfactorius'], False, fra=I)
d('luktomraadet', 'Luktområdet', 'Regio olfactoria', R, S, 'lukt', 'egen:omraade', 'Området der luktecellene sitter.', 'I taket av nesehulen, på størrelse med et frimerke.', 'Når du snuser, sendes mer luft opp hit.', ['regio olfactoria'], False, fra=I)
S = 'Arteriene i nesen'; R = 'aarer'
L = lambda *n: [f'egen:{x}' for x in n]
d('a-sphenopalatina', 'A. sphenopalatina', 'Arteria sphenopalatina', R, S, 'arterie', L('spheno'), 'Gir mest blod til nesehulen.', 'Kommer inn bakerst, fra a. maxillaris.', 'Kilde til kraftige neseblødninger bakfra, oftest hos eldre.', ['arteria sphenopalatina', 'sphenopalatina'], False, fra=I, valg=EGEN)
d('aa-ethmoidales', 'Silbeinsarteriene', 'Arteriae ethmoidales anterior et posterior', R, S, 'arterie2', L('ethmo'), 'Gir blod til den øvre delen av nesen.', 'Kommer ned gjennom taket, fra a. ophthalmica.', 'De kommer fra a. carotis interna, mens resten av nesen får blod fra a. carotis externa.', ['a. ethmoidalis anterior', 'ethmoidales'], False, fra=I, valg=EGEN)
d('locus-kiesselbachi', 'Kiesselbachs område', 'Locus Kiesselbachi', R, S, 'kiessel', 'egen:kiessel', 'Her møtes fem arterier i et tett nett.', 'Foran og nederst på skilleveggen.', 'Ni av ti neseblødninger starter her. Klem sammen den myke delen av nesen i 10 til 15 minutter og len deg fram.', ['kiesselbachs plexus', 'littles område'], False, fra=I)
S = 'Lukteslimhinnen på nært hold'; R = 'nar'
def n(id, no, la, kind, f, p, x='', alt=(), **k): d(id, no, la, R, S, kind, 'egen:'+id, f, p, x, alt, **k)
n('lukteceller', 'Lukteceller', 'Cellulae neurosensoriae olfactoriae', 'gangl', 'Nerveceller med hår som fanger luktstoffer. Hver celle har bare én type mottaker.', 'I taket av nesehulen.', 'Fornyes hver måned eller to. Det er uvanlig for nerveceller. Vi har omtrent 400 typer mottakere.', ['luktecelle'])
n('luktehaar', 'Luktehår', 'Cilia olfactoria', 'cilie', 'Her fester luktstoffene seg. De må først løse seg i slimet.', 'I slimet på overflaten.')
n('stotteceller', 'Støtteceller', 'Epitheliocyti sustentantes', 'stotte', 'Gir næring og støtte til luktecellene.', 'Mellom luktecellene.', 'Covid-19 rammet trolig disse cellene, og derfor mistet mange luktesansen.')
n('basalceller', 'Basalceller', 'Epitheliocyti basales', 'basal', 'Stamceller som lager nye lukteceller.', 'Nederst i slimhinnen.')
n('bowmans-kjertel', 'Bowmans kjertel', 'Glandula olfactoria', 'kjertel', 'Lager slimet som luktstoffene løser seg i.', 'Under slimhinnen.', '', ['glandula olfactoria'])
n('silplaten', 'Silplaten', 'Lamina cribrosa', 'bein', 'Beinplaten som luktetrådene går gjennom.', 'Mellom nesehulen og hjernen.', 'Brudd her kan gi lekkasje av hjernevæske fra nesen.', ['lamina cribrosa'])
n('glomeruli', 'Luktekuler', 'Glomeruli olfactorii', 'glom', 'Alle lukteceller med samme mottaker ender i samme kule. Slik blir en lukt til et mønster.', 'I luktelappen.', '', ['glomeruli'])
n('mitralceller', 'Mitralceller', 'Neura mitralia', 'mitral', 'Sender signalet videre til hjernebarken.', 'I luktelappen.')
GRUPPER = {
 'Neseskjellene': dict(la='Conchae nasales', om='Tre buede plater på sideveggen gir stor overflate. Under hver av dem går en nesegang.', felt=[['Øvre gang', 'Bakre silbeinsceller'], ['Midtre gang', 'Pannehulen, kjevehulen og fremre silbeinsceller'], ['Nedre gang', 'Tåregangen']]),
 'Bihulene': dict(la='Sinus paranasales', om='Luftfylte hulrom i beina rundt nesen, kledd med slimhinne. Alle tømmer seg i nesehulen.', felt=[]),
 'Lukteslimhinnen på nært hold': dict(la='Regio olfactoria', om='Utsnittet er snudd slik det er i kroppen: nesehulen nederst og hjernen øverst. Signalet går oppover.', felt=[]),
 'Arteriene i nesen': dict(la='Arteriae nasi', om='Nesen får blod fra både a. carotis externa og a. carotis interna.', felt=[]),
}
STD = dict(tett=4e6, minst=900, mest=9000, steg=5e-6)
PYNT = [dict(z=['HUD:Nasal region', 'HUD:Philtrum'], mid=False, kind='hud', region='ytre'), dict(z=['Maxilla'], mid=False, kind='kjeve', region='bihuler'), dict(z=['egen:silbunn'], kind='kjeve', region='nar', valg=EGEN)]
def egne(D):
    from .form import kurve, ror, kule, slaa, enhet, plate2
    import trimesh
    U = {}; mm = lambda m: (np.asarray(m[0])*1e-3, m[1]); ut = lambda k, *m: U.__setitem__('egen:'+k, mm(slaa(m))); K = lambda p, n=40: kurve(np.array(p, float)*1e3, n); Ln = D['__lin__']; rng = np.random.default_rng(5)
    def skjell(prof, bane, tykk, n=44):                                    # en krøllet plate som følger en bane bakover i nesen
        b = K(bane, n); P = plate2(prof, tykk, 30); P = P-P[0]; V = []
        for i, c in enumerate(b): s = np.sin(np.pi*(.07+.9*i/(n-1)))**.38; V.append(np.c_[c[0]+P[:, 0]*s, c[1]+P[:, 1]*s, np.full(len(P), c[2])])
        m = len(P); V = np.concatenate(V); j = np.arange(m); k = (j+1) % m; F = np.concatenate([np.r_[np.c_[i*m+j, i*m+k, (i+1)*m+k], np.c_[i*m+j, (i+1)*m+k, (i+1)*m+j]] for i in range(n-1)]); h = m//2; e = []
        for o in (0, (n-1)*m): a = np.arange(h-1); e.append(np.r_[np.c_[a, a+1, m-1-a], np.c_[a+1, m-2-a, m-1-a]]+o)
        return V, np.concatenate([F]+e)[:, ::-1]
    ut('sk1', skjell([(0, 0), (-3, 1.2), (-6.3, -.5), (-7, -4.5), (-5.4, -7.6), (-3.3, -7), (-3.3, -5)], [(12.2, 1566, 41), (12.6, 1568, 55), (11.8, 1569, 70), (10.4, 1570, 80)], [.9, 1.7, 2.6, 2.9, 2.8, 2.3, 1.2]))
    ut('sk2', skjell([(0, 0), (-2.7, .8), (-5, -1), (-5.5, -4.5), (-4.3, -6.8), (-2.8, -6)], [(10, 1577, 41), (10.5, 1580, 53), (9.6, 1584, 68), (8.6, 1585, 73)], [.8, 1.5, 2.2, 2.4, 2.2, 1.1]))
    ut('sk3', skjell([(0, 0), (-1.8, .5), (-3.3, -.8), (-3.6, -3), (-2.6, -4.2)], [(7.6, 1587.5, 39), (7.8, 1590.5, 49), (7, 1593, 58)], [.7, 1.1, 1.5, 1.5, .8]))
    v, f = D['Mucosa of nasal cavity']; c = v[f].mean(1)*1e3; k = c[:, 0] > 2.2; f = f[k]; u, g = np.unique(f, return_inverse=True); U['egen:slim'] = (v[u], g.reshape(-1, 3))
    # Kjevehulen: avrundet pyramide inni overkjevebeinet
    q = trimesh.creation.icosphere(4).vertices.copy(); fs = trimesh.creation.icosphere(4).faces; w = np.sign(q)*np.abs(q)**.8; x = 25.5+10.5*w[:, 0]; br = np.interp(w[:, 0], [-1, 0, 1], [1, .9, .45]); ut('maks', (np.c_[x, 1572.5+14*w[:, 1]*br-1.5*w[:, 0], 62+14.5*w[:, 2]*br-2.5*w[:, 0]], fs))
    ut('bulbus', ror(K([(3.9, 1607.3, 62), (4, 1607.6, 57), (4.3, 1608, 51), (4.8, 1609.2, 43), (6, 1611.5, 30), (8, 1613.8, 18)], 60), np.interp(np.linspace(0, 1, 60), [0, .05, .14, .24, .32, 1], [1.1, 1.9, 2.1, 1.7, .9, .9]), 14))
    X = [ror(K([(3.9+.5*np.sin(i), 1606.6, z), (3.6+.7*np.sin(i*2), 1604.3, z+.3), (2.8+rng.uniform(-.6, 2.6), 1600.5, z+rng.uniform(-1.3, 1.3)), (2.4+rng.uniform(-.6, 3), 1596.5+rng.uniform(-1.5, 1.5), z+rng.uniform(-2.2, 2.2))], 24), np.linspace(.3, .12, 24), 7) for i, z in enumerate(np.linspace(47, 61.5, 15))]; ut('fila', *X)
    ut('omraade', ror(K([(4, 1599.5, 44), (4, 1601, 52), (3.8, 1600.8, 62)], 40), .1, 6), (lambda a: (a[0]*[1, 1, 1], a[1]))(kule((4.1, 1598.6, 53), (1.6, 3.4, 10.5), 36, 20)))
    hent = lambda ns, r, lo: slaa([(a[0]*1e3, a[1]) for n in ns for l in Ln.get(n, []) if len(l) > 2 for a in [ror(l, r, 6)]])
    ut('spheno', hent(['Posterior lateral nasal branches of sphenopalatine artery..l', 'Posterior septal branches of sphenopalatine artery.l'], .00042, 0)); ut('ethmo', hent(['Anterior ethmoidal artery.l', 'Posterior ethmoidal artery.l', 'Anterior septal branches of anterior ethmoidal artery.l', 'Septal branches of posterior ethmoidal artery.l'], .0004, 0))
    X = []
    for i in range(16): a = rng.uniform(0, 6.28); l = rng.uniform(3, 6.5); c = np.array([1.9, 1563, 88]); X.append(ror(K([c+[0, l*np.sin(a), l*np.cos(a)], c+[.1, l*.5*np.sin(a+.3), l*.5*np.cos(a+.3)], c+[0, .3*np.sin(a), .3*np.cos(a)], c-[0, l*.5*np.sin(a-.4), l*.5*np.cos(a-.4)]], 24), np.linspace(.13, .3, 24), 6))
    ut('kiessel', *X)
    # ---------- Lukteslimhinnen på nært hold: nesehulen nederst, hjernen øverst ----------
    M = np.array([0, 1500, 60.]); T = lambda id, X: ut(id, (slaa(X)[0]+M, slaa(X)[1])); el = lambda c, r, n=14, m=10: kule(c, r, n, m); xs = np.arange(-11.2, 11.3, 1.6); hull = [(a, b) for a in (-9, -3, 3, 9) for b in (-2.6, 2.6)]
    def slim(x, z): return -8+.18*np.sin(x*1.3+z)
    lc, st, ba, ci = [], [], [], []
    for j, z in enumerate(np.arange(-4.5, 4.6, 1.5)):
        for i, x in enumerate(xs):
            xx = x+(j % 2)*.8; y = slim(xx, z)
            if (i+2*j) % 3 == 0:
                h_ = min(hull, key=lambda t: abs(t[0]-xx)+abs(t[1]-z)); yc = -4.2+.7*np.sin(i*3+j); lc += [el((xx, yc, z), (.62, .85, .62)), ror(K([(xx, y-.5, z), (xx, y+1, z), (xx, yc-.6, z)], 12), np.r_[.33, .3, np.full(10, .2)], 8), ror(K([(xx, yc+.6, z), (xx*.8+h_[0]*.2, -1.6, z*.8+h_[1]*.2), (h_[0]+.28*np.sin(i), 1, h_[1]+.28*np.cos(i)), (h_[0]+.25*np.sin(i), 3.6, h_[1]+.25*np.cos(i)), (h_[0], 5.6, h_[1])], 34), .1, 6), el((xx, y-.5, z), (.42, .32, .42))]
                for a in np.arange(0, 6.2, .9): ci.append(ror(K([(xx+.2*np.cos(a), y-.6, z+.2*np.sin(a)), (xx+.9*np.cos(a), y-1.25, z+.9*np.sin(a)), (xx+1.9*np.cos(a+.3), y-1.5, z+1.6*np.sin(a+.3))], 12), .05, 5))
            else: st += [ror(K([(xx, y-.25, z), (xx, y+1, z), (xx, -5, z), (xx, -3.6, z), (xx, -2.4, z)], 24), np.interp(np.linspace(0, 1, 24), [0, .1, .45, .65, 1], [.45, .62, .6, .36, .14]), 9)]
            if (i+j) % 2: ba.append(el((xx+.7, -2.7, z+.2), (.52, .42, .5)))
    T('lukteceller', lc); T('luktehaar', ci); T('stotteceller', st); T('basalceller', ba)
    X = []
    for x, z in ((-6.1, 3.9), (6, 3.6), (.2, -3.4)): X += [el((x+.75*np.cos(a), -.9+.55*np.sin(a*1.7), z+.6*np.sin(a)), (.62, .6, .6), 12, 9) for a in np.arange(0, 6.2, .8)]+[ror(K([(x, -1.1, z), (x+.1, -3, z+.3), (x, -5.5, z+.3), (x, -8.35, z+.3)], 24), .26, 9)]
    T('bowmans-kjertel', X)
    from shapely.geometry import Point, box
    plate = box(-13, -5.6, 13, 5.6)
    for a, b in hull: plate = plate.difference(Point(a, b).buffer(.85))
    w, fc = trimesh.creation.triangulate_polygon(plate, engine='earcut'); V_, F_, o = [], [], 0
    for y, s in ((2.9, 1), (1.3, -1)): V_.append(np.c_[w[:, 0], np.full(len(w), y), w[:, 1]]); F_.append(fc[:, ::-s]+o); o += len(w)
    for r_ in [plate.exterior, *plate.interiors]: c = np.array(r_.coords); m = len(c); a = np.arange(m-1); V_.append(np.r_[np.c_[c[:, 0], np.full(m, 2.899), c[:, 1]], np.c_[c[:, 0], np.full(m, 1.301), c[:, 1]]]); F_.append(np.r_[np.c_[a, a+m, a+m+1], np.c_[a, a+m+1, a+1]]+o); o += 2*m
    T('silplaten', [(np.concatenate(V_), np.concatenate(F_))])
    T('glomeruli', [el((a+rng.normal(0, .15), 6+rng.normal(0, .15), b), (1.35, 1.2, 1.3), 18, 13) for a, b in hull]); mi = [(a+1.6, 9.4, b) for a, b in hull]
    T('mitralceller', [s for a, y, b in mi for s in (el((a, y, b), (.85, .95, .8), 14, 10), ror(K([(a, y, b), (a-.7, 8.2, b), (a-1.5, 6.8, b)], 14), np.linspace(.32, .22, 14), 8), ror(K([(a, y+.6, b), (a+.2, 11, b), (a+1.6, 12, b), (13.4, 12.3, b*.8)], 34), .2, 8))])
    T('silbunn', [])if False else U.__setitem__('egen:silbunn', mm((kule((0, 1501.6, 60), (.3, .1, .3), 6, 4))))
    return U
