"""Nyrene og urinveiene. Nyrene, nyrebekkenet, årene, urinlederne og blæren er fra Z-Anatomy. Snittet av nyren, nefronet, filteret og den åpne blæren er tegnet for dette prosjektet."""
import numpy as np
from .form import EGEN
O = []
def d(id, no, la, region, sub, kind, z, f, p, x='', alt=(), mid=True, **kw): O.append(dict(id=id, no=no, la=la, region=region, sub=sub, kind=kind, z=z if isinstance(z, list) else [z], f=f, p=p, x=x, alt=list(alt), mid=mid, **{**({'valg': EGEN} if str(z).startswith('egen') else {}), **kw}))
R = 'urin'; S = 'Urinveiene'; G = dict(fra=[.1, .05, 1])
d('nyren', 'Nyren', 'Ren', R, S, 'nyre', 'Kidney', 'Renser blodet, lager urin og styrer vann, salter, syre og blodtrykk.', 'Bak bukhinnen, fra Th12 til L3. Høyre ligger litt lavere på grunn av leveren.', 'Bankeømhet over nyrene tyder på nyrebekkenbetennelse.', ['ren', 'nyre'], mid=False, mikro=[['nyrebark', 'nyrebarken']], fra=[.3, .1, 1])
d('binyren', 'Binyren', 'Glandula suprarenalis', R, S, 'binyre', 'Suprarenal gland', 'Lager kortisol, aldosteron og adrenalin.', 'Som en hette på toppen av nyren.', '', ['glandula suprarenalis'], mid=False, lenker=[['Binyren lag for lag', 'hormoner.html#binyrelag']], fra=[.3, .1, 1])
d('urinlederen', 'Urinlederen', 'Ureter', R, S, 'ureter', 'Ureter', 'Skyver urinen ned til blæren med muskelbølger.', 'Langs psoasmuskelen og over bekkenkanten. Omtrent 25 cm.', 'Steiner setter seg fast tre steder: ved nyrebekkenet, over bekkenkanten og ved blæren. Smerten kommer i tak.', ['ureter'], mid=False, mikro=[['urinleder', 'urinlederen']], **G)
d('urinblaeren', 'Urinblæren', 'Vesica urinaria', R, S, 'blare', 'Urinary bladder', 'Lagrer urinen, 400 til 600 ml.', 'Bak skambeinet.', 'Trang kommer ved 200 til 300 ml.', ['vesica urinaria', 'blæren'], **G)
d('urinroret', 'Urinrøret', 'Urethra', R, S, 'ror', 'Urethra', 'Fører urinen ut.', 'Hos menn omtrent 20 cm, hos kvinner 4 cm. Modellen viser en mann.', 'Kort urinrør gjør at kvinner oftere får urinveisinfeksjon.', ['urethra'], fra=[1, .05, .3])
S = 'Blodårene'
d('aorta-abdominalis', 'Bukaorta', 'Aorta abdominalis', R, S, 'arterie', 'Abdominal aorta', 'Gir blod til organene i buken.', 'Foran ryggraden, litt til venstre.', 'Over 3 cm bred regnes som utposning (aneurisme).', ['aorta abdominalis'], **G)
d('vena-cava-inferior', 'Nedre hulvene', 'Vena cava inferior', R, S, 'vene', 'Inferior vena cava (abdominal part)', 'Fører blodet fra underkroppen til hjertet.', 'Til høyre for aorta.', '', ['vena cava inferior', 'v. cava inferior'], **G)
d('nyrearterien', 'Nyrearterien', 'Arteria renalis', R, S, 'arterie2', ['egen:nyreart'], 'Fører en femdel av blodet fra hjertet til nyrene.', 'Fra aorta ved L1 til L2. Den høyre går bak nedre hulvene.', 'Trang nyrearterie gir høyt blodtrykk, fordi nyren tror trykket er lavt.', ['a. renalis', 'arteria renalis'], valg={}, **G)
d('nyrevenen', 'Nyrevenen', 'Vena renalis', R, S, 'vene2', ['Left renal vein', 'Right renal vein'], 'Fører det rensede blodet til nedre hulvene.', 'Foran nyrearterien. Den venstre er lengst og krysser foran aorta.', 'Venstre testikkelvene munner ut i venstre nyrevene. Derfor kommer åreknuter i pungen oftest på venstre side.', ['v. renalis', 'vena renalis'], **G)
def t(id, no, la, kind, f, p, x='', alt=(), **k): d(id, no, la, R, S, kind, 'egen:'+id, f, p, x, alt, **k)
R = 'snitt'; S = 'Nyren åpnet'
t('nyrekapselen', 'Nyrekapselen', 'Capsula fibrosa', 'nyre', 'Tynn og seig hinne som beskytter nyren.', 'Ytterst. Utenpå ligger et tykt fettlag.', 'Smerten ved hevelse i nyren kommer når kapselen strekkes.', ['capsula fibrosa'])
t('nyrebarken', 'Nyrebarken', 'Cortex renalis', 'bark', 'Her ligger alle filtrene (glomeruli) og det meste av kanalene.', 'Ytterst, omtrent 1 cm tykk.', 'Får 90 prosent av blodet.', ['cortex renalis'], mikro=[['nyrebark', 'nyrebarken']])
t('nyrepyramide', 'Nyrepyramidene', 'Pyramides renales', 'pyr', 'Her lages det salte vevet som trekker vann ut av urinen.', 'I nyremargen, 8 til 18 i hver nyre.', 'Lite oksygen gjør margen sårbar ved sjokk.', ['nyremargen', 'medulla renalis', 'pyramis renalis'], mikro=[['nyremarg', 'nyremargen']])
t('nyrepapille', 'Nyrepapillene', 'Papillae renales', 'papille', 'Her drypper urinen ut i nyrebegeret.', 'Spissen på hver pyramide.', '', ['papilla renalis'])
t('nyresoylene', 'Nyresøylene', 'Columnae renales', 'soyle', 'Bark som går ned mellom pyramidene, med årer.', 'Mellom pyramidene.', '', ['columnae renales'])
t('nyresinus', 'Nyresinus', 'Sinus renalis', 'fett', 'Fett som beskytter årene og nyrebekkenet.', 'Hulrommet innenfor nyreporten.', '', ['sinus renalis'])
d('nyrebekkenet', 'Nyrebekkenet og begrene', 'Pelvis renalis et calices', R, S, 'bekken', 'egen:bekken', 'Samler urinen og sender den til urinlederen.', 'Små begre går sammen til store begre, og videre til bekkenet.', 'Stopper urinen opp, utvides bekkenet (hydronefrose). Det ses med ultralyd.', ['pelvis renalis', 'calices renales', 'nyrebeger'], valg={})
d('arterier-i-nyren', 'Arteriene i nyren', 'Arteriae intrarenales', R, S, 'arterie2', 'egen:art', 'Fordeler blodet til filtrene.', 'Går opp mellom pyramidene og i bue over dem.', 'Hver gren er en endearterie. En propp gir et kileformet infarkt.', ['aa. interlobares', 'aa. arcuatae'], valg={})
d('vener-i-nyren', 'Venene i nyren', 'Venae intrarenales', R, S, 'vene2', 'egen:ven', 'Samler blodet og følger arteriene ut.', 'Ved siden av arteriene.', '', ['vv. interlobares'], valg={})
R = 'nefron'; S = 'Nefronet'
t('glomerulus', 'Glomerulus', 'Glomerulus', 'glom', 'Et nøste av kapillærer der blodet filtreres, omtrent 125 ml i minuttet.', 'I nyrebarken.', 'Filtrasjonen (GFR) anslås fra kreatinin i blodet.', ['karnøste'])
t('bowmans-kapsel', 'Bowmans kapsel', 'Capsula glomerularis', 'kapsel', 'Fanger opp det som filtreres ut (forurinen).', 'Rundt glomerulus.', '', ['capsula glomerularis', 'bowmans kapsel'])
t('proksimale-tubulus', 'Første slyngede kanal', 'Tubulus contortus proximalis', 'prox', 'Tar tilbake to tredeler av vannet og saltet, og all glukose og alle aminosyrer.', 'I nyrebarken, rett etter kapselen.', 'SGLT2-hemmere stopper opptaket av glukose her, så sukkeret går ut i urinen.', ['proksimale tubulus', 'tubulus contortus proximalis'])
t('nedstigende-slynge', 'Nedadgående del av Henles sløyfe', 'Pars descendens ansae nephricae', 'ned', 'Slipper ut vann, men ikke salt.', 'Går ned i nyremargen.', '', ['nedadstigende slynge', 'henles sløyfe', 'ansa nephrica'])
t('oppstigende-slynge', 'Oppadgående del av Henles sløyfe', 'Pars ascendens ansae nephricae', 'opp', 'Pumper ut salt, men slipper ikke ut vann. Det gjør margen salt.', 'Fra margen opp til barken. Den øverste delen er tykk.', 'Furosemid stopper pumpen (NKCC2) her og er derfor sterkt vanndrivende.', ['oppadstigende slynge', 'tykke oppstigende del'])
t('macula-densa', 'Macula densa', 'Macula densa', 'macula', 'Måler hvor mye salt som kommer, og styrer filtreringen.', 'Der kanalen ligger inntil sitt eget glomerulus.', 'Lite salt gir mer renin, og blodtrykket stiger.', ['macula densa'])
t('distale-tubulus', 'Andre slyngede kanal', 'Tubulus contortus distalis', 'dist', 'Finjusterer salt og kalsium.', 'I nyrebarken.', 'Tiazider virker her (NCC). PTH øker opptaket av kalsium.', ['distale tubulus', 'tubulus contortus distalis'])
t('samleroret', 'Samlerøret', 'Tubulus colligens', 'saml', 'Bestemmer hvor mye vann som blir igjen. Mange nefroner deler ett rør.', 'Fra barken ned til papillen.', 'ADH åpner vannkanaler her. Aldosteron øker opptaket av natrium og utskillelsen av kalium.', ['samlerør', 'tubulus colligens', 'ductus colligens'])
t('afferente-arteriole', 'Tilførende arteriole', 'Arteriola glomerularis afferens', 'aff', 'Fører blodet inn. Kan gjøres videre eller trangere.', 'Fra de små arteriene i barken.', 'NSAID-er gjør den trangere, så filtreringen faller. I veggen ligger cellene som lager renin.', ['afferente arteriole', 'arteriola afferens'])
t('efferente-arteriole', 'Fraførende arteriole', 'Arteriola glomerularis efferens', 'eff', 'Fører blodet ut. Er trangere, så trykket holdes oppe.', 'Ut fra glomerulus.', 'Angiotensin II strammer den. ACE-hemmere slapper den av og senker trykket i filteret.', ['efferente arteriole', 'arteriola efferens'])
t('vasa-recta', 'Kapillærene rundt kanalene', 'Vasa recta et rete peritubulare', 'vasa', 'Tar med seg vann og salt tilbake til blodet.', 'Rundt kanalene, og som lange løkker ned i margen.', 'Her lages EPO når det er lite oksygen.', ['vasa recta', 'peritubulære kapillærer'])
R = 'filter'; S = 'Filteret'
t('hullete-endotel', 'Kapillærveggen med hull', 'Endothelium fenestratum', 'endotel', 'Slipper gjennom alt utenom blodcellene.', 'Innerst mot blodet. Hullene er 70 til 100 nanometer.', '', ['fenestrert endotel'])
t('glomerulaer-basalmembran', 'Basalmembranen', 'Membrana basalis glomerularis', 'basal', 'Holder igjen store og negativt ladede proteiner.', 'Mellom endotelet og podocyttene.', 'Angripes ved Goodpastures syndrom. Ved diabetes blir den tykk.', ['GBM', 'membrana basalis'])
t('podocytt', 'Podocytten', 'Podocytus', 'podo', 'En celle med mange føtter som griper i hverandre.', 'Ytterst på filteret, mot kapselrommet.', 'Blir føttene flate, lekker det protein ut (nefrotisk syndrom).', ['podocyte', 'podocytus'])
t('spaltemembran', 'Spaltemembranen', 'Membrana fissurae', 'spalte', 'En tynn hinne mellom føttene, og det siste filteret.', 'Mellom podocyttføttene.', 'Bygd av blant annet nefrin.', ['nefrin', 'slit diaphragm'])
t('albumin', 'Albumin', 'Albuminum', 'alb', 'Et protein som skal bli igjen i blodet.', 'I blodet.', 'Albumin i urinen er et tidlig tegn på nyreskade, blant annet ved diabetes.')
t('vann-og-smaa-stoffer', 'Vann, salt, glukose og urea', 'Filtratum', 'vann', 'Små stoffer går rett gjennom.', 'Fra blodet og ut i kapselrommet.', '180 liter i døgnet. Over 99 prosent av vannet tas tilbake.', ['forurin', 'filtrat'])
t('blodceller-i-filteret', 'Røde blodceller', 'Erythrocyti', 'blod', 'For store til å slippe gjennom.', 'I kapillæren.', 'Blod i urinen med avstøpninger (sylindre) tyder på betennelse i filteret.')
R = 'blaere'; S = 'Blæren åpnet'; B = dict(fra=[.1, .25, 1])
t('detrusor', 'Blæremuskelen', 'Musculus detrusor vesicae', 'blare', 'Trekker seg sammen når du tisser.', 'Hele veggen i blæren.', 'Styres av parasympatikus (S2 til S4).', ['m. detrusor', 'detrusor'], **B)
t('blaereslimhinne', 'Slimhinnen', 'Tunica mucosa vesicae', 'slim', 'Strekkes ut når blæren fylles.', 'Innerst. Har folder når blæren er tom.', 'De fleste kreftsvulstene i blæren starter her. Tegnet er blod i urinen uten smerter.', ['urotel', 'urothelium'], **B)
t('trigonum', 'Blæretrekanten', 'Trigonum vesicae', 'trig', 'Et glatt område som kjenner når blæren er full.', 'Mellom de to urinlederne og utløpet.', '', ['trigonum vesicae'], **B)
t('ostium-ureteris', 'Urinledernes åpninger', 'Ostia ureterum', 'ureter', 'Her kommer urinen inn.', 'Bak og nederst. Går på skrå gjennom veggen.', 'Den skrå gangen klemmes sammen når blæren fylles, så urinen ikke går tilbake. Svikter det, får man refluks.', ['ostium ureteris'], **B)
t('indre-lukkemuskel', 'Den indre lukkemuskelen', 'Musculus sphincter urethrae internus', 'lukk', 'Holder utløpet lukket uten at du tenker på det.', 'Ved blærehalsen.', 'Styres av sympatikus. Alfablokkere får den til å slappe av og hjelper ved stor prostata.', ['m. sphincter urethrae internus'], **B)
t('ytre-lukkemuskel-urin', 'Den ytre lukkemuskelen', 'Musculus sphincter urethrae externus', 'lukk2', 'Den du styrer selv.', 'I bekkenbunnen, under blæren.', 'Nerve: n. pudendus.', ['m. sphincter urethrae externus'], **B)
GRUPPER = {
 'Nyren åpnet': dict(la='Sectio frontalis renis', om='Venstre nyre, skåret over på langs og sett forfra.', felt=[['Størrelse', 'Omtrent 11 cm lang, som en knyttneve']]),
 'Nefronet': dict(la='Nephronum', om='Nyrens arbeidsenhet. Hver nyre har omtrent én million. Barken er øverst, margen nederst.', felt=[['Urin', '1 til 2 liter i døgnet']]),
 'Filteret': dict(la='Claustrum glomerulare', om='Veggen mellom blodet og kapselrommet, skåret over og svært forstørret. Blodet er nederst.', felt=[]),
 'Blæren åpnet': dict(la='Vesica urinaria aperta', om='Forveggen er tatt bort.', felt=[]),
}
STD = dict(tett=8e5, minst=500, mest=14000, steg=3e-5)
PYNT = [dict(z=['egen:plate-bark'], kind='pbark', region='nefron', valg=EGEN), dict(z=['egen:plate-marg'], kind='pmarg', region='nefron', valg=EGEN)]
def egne(D):
    from .form import kurve, ror, kule, slaa, enhet, prisme, snitt_plan, ramme, dreid, klipp, kryss, treff
    from nettverktoy import sveis, glatt, del_opp
    from shapely.geometry import Polygon, LineString, Point
    from shapely.ops import unary_union, polygonize
    U = {}; ut = lambda k, m: U.__setitem__('egen:'+k, m); rng = np.random.default_rng(5); K = lambda p, n=40: kurve(np.array(p, float), n, False)
    ut('nyreart', slaa([D[k] for k in ('Left renal artery', 'Right renal artery', 'Anterior branch of renal artery.l', 'Anterior branch of renal artery.r', 'Posterior branch of renal artery.l', 'Posterior branch of renal artery.r')]))
    ut('bekken', D['Renal pelvis.l']); ut('art', slaa([D['Intrarenal arteries of left kidney'], D['Anterior branch of renal artery.l'], D['Posterior branch of renal artery.l']])); ut('ven', D['Intrarenal veins of left kidney'])
    # ---------- Nyren skåret over ----------
    kv, kf = sveis(*D['Kidney.l'], 1e-5); kv, kf = del_opp(kv, kf); kv = glatt(kv, kf, 3); pv = D['Renal pelvis.l'][0]; c0 = kv.mean(0); A = np.cov((kv-c0).T); w_, e_ = np.linalg.eigh(A); lang = e_[:, 2]*np.sign(e_[1, 2]); inn = enhet((pv.mean(0)-c0)-lang*((pv.mean(0)-c0)@lang)); pa = pv[pv[:, 0] < np.quantile(pv[:, 0], .2)].mean(0)
    hil = enhet((pa-c0)-lang*((pa-c0)@lang)); n = enhet(np.cross(lang, hil)); n = n if n[2] > 0 else -n; side = np.cross(n, lang); side = side if side[0] > 0 else -side; p0 = c0-n*.0045; print('nyre', c0, lang, hil, n)
    hel = snitt_plan((kv, kf), n, p0); ut('nyrekapselen', klipp(kv, kf, np.where(np.abs((kv-p0)@n) < 1e-9, 1e-9, (kv-p0)@n)))
    import trimesh
    kl = trimesh.Trimesh(kv, kf, process=False).section(plane_origin=p0, plane_normal=n); P2 = max((Polygon(np.c_[(x-p0)@side, (x-p0)@lang]*1e3).buffer(0) for x in kl.discrete), key=lambda g: g.area); print('snitt', P2.area, P2.bounds)
    P2 = P2.buffer(13).buffer(-13.25); lat = 1 if (c0-pa)@side > 0 else -1; cen = np.array([-lat*3., 0]); print('midt', cen, P2.contains(Point(cen)), lat)
    def Ro(a): g = P2.exterior.intersection(LineString([cen, cen+200*np.array([np.cos(a), np.sin(a)])])); q = np.array([np.array(x.coords[0]) for x in getattr(g, 'geoms', [g])]); return np.linalg.norm(q-cen, axis=1).max()
    pq = np.c_[(pv-p0)@side, (pv-p0)@lang]*1e3-cen; an = np.degrees(np.arctan2(pq[:, 1], pq[:, 0]*lat)); pr = np.linalg.norm(pq, axis=1); topp = []
    for a in sorted(range(-135, 136, 3), key=lambda a: -pr[np.abs(an-a) < 4].max(initial=0)):                                    # nyrebegrene: der nyrebekkenet når lengst ut
        m_ = np.abs(an-a) < 4
        if m_.any() and pr[m_].max() > 12 and all(abs(a-b) > 27 for b, _ in topp): topp.append((a, pr[m_].max()))
    vink = sorted(a for a, _ in topp)
    for _ in range(6):
        k = [-150]+vink+[150]; g = [(y-x, (x+y)/2) for x, y in zip(k[:-1], k[1:])]; h, m_ = max(g)
        if h > 52: vink = sorted(vink+[m_])
    print('begre', topp, vink); tipp = dict(topp); gv = np.r_[-148, vink, 148]; pol = lambda r, a: cen+np.array([lat*r*np.cos(a), r*np.sin(a)]); RO = lambda a: Ro(a if lat > 0 else np.pi-a)
    def legg(id, polys, z0, z1):
        M_ = [];
        for g in polys:
            for q in getattr(g, 'geoms', [g]):
                if q.area < .4: continue
                v_, f_ = (prisme(np.array(q.exterior.coords), z0, z1, 2, .004) if not q.interiors else hul(q, z0, z1)); M_.append((p0+(v_[:, :1]*side+v_[:, 1:2]*lang+v_[:, 2:]*n)*1e-3, f_ if np.dot(np.cross(side, lang), n) > 0 else f_[:, ::-1]))
        ut(id, slaa(M_))
    def hul(q, z0, z1):
        v_, f_ = trimesh.creation.triangulate_polygon(q, engine='earcut'); k = kryss(v_[f_[:, 1]]-v_[f_[:, 0]], v_[f_[:, 2]]-v_[f_[:, 0]]) < 0; f_ = f_.copy(); f_[k] = f_[k][:, ::-1]; M_ = [(np.c_[v_, np.full(len(v_), z1)], f_)]
        for r in [q.exterior, *q.interiors]:
            c = np.array(r.coords); m = len(c); j = np.arange(m-1); M_.append((np.r_[np.c_[c, np.full(m, z0)], np.c_[c, np.full(m, z1)]], np.r_[np.c_[j, j+1, j+1+m], np.c_[j, j+1+m, j+m]]))
        return slaa(M_)
    pyr, pap = [], []
    for j, v0 in enumerate(vink):
        a = np.radians(v0); l_, h_ = np.radians((gv[j]-v0)/2)*.86, np.radians((gv[j+2]-v0)/2)*.86; l_, h_ = max(l_, -.42), min(h_, .42); g = np.linspace(l_, h_, 24); ba = [pol(RO(a+x)-7.2, a+x) for x in g]; rb = RO(a)-7.2; ra = min(rb-8, max(tipp.get(v0, 0)-.5, rb-17, 9)); w = 2.1; ax = np.array([lat*np.cos(a), np.sin(a)]); tv = np.array([-ax[1], ax[0]]); sp = cen+ax*ra
        q = Polygon([*ba, *(sp+tv*lat*w*np.cos(t)-ax*1.6*np.sin(t) for t in np.linspace(0, np.pi, 12))]).buffer(-.25).buffer(.25).intersection(P2.buffer(-1)); pyr.append(q); pap.append(q.intersection(Point(sp).buffer(4.2)))
    alle = unary_union(pyr); rr = np.radians(np.linspace(-150, 150, 90)); sinus = Polygon([*(pol(min(max(RO(np.clip(a, -2.23, 2.23))-22, 9), 24), a) for a in rr), pol(60, np.radians(168)), pol(60, np.radians(-168))]).buffer(1).intersection(P2).difference(alle.buffer(.6)); sinus = max(getattr(sinus, 'geoms', [sinus]), key=lambda g: g.area)
    soyle = P2.buffer(-7.2).difference(alle.buffer(.25)).difference(sinus.buffer(.3)); bark = P2.difference(P2.buffer(-7.2)).difference(alle.buffer(.25)).difference(sinus.buffer(.3))
    legg('nyrebarken', [bark], -2, .35); legg('nyresoylene', [soyle], -2, .25); legg('nyrepyramide', [p.difference(q.buffer(.05)) for p, q in zip(pyr, pap)], -2, .9); legg('nyrepapille', pap, -2, 1.3); legg('nyresinus', [sinus], -2, -.3)
    # ---------- Nefronet ----------
    b1 = np.array([-60., 700, 0])
    def T(id, *X, b=b1): a, g = slaa(X); ut(id, ((a+b)*1e-3, g))
    gc = np.array([-7., 15, 0]); r0 = 2.9; kn = []
    for i in range(11):                                                     # kapillærnøstet
        a = i*2*np.pi/11; e = np.array([np.cos(a)*.75, -.35+.5*np.sin(i*2.4), np.sin(a)*.95]); e = enhet(e); o = gc+[0, 1.9, 0]; w = np.cross(e, [0, 1, 0]); w = enhet(w); kn.append(ror(K([o, gc+e*1.5+w*.7, gc+e*2.45+w*.4+[0, .2, 0], gc+e*2.5-w*.5+[0, -.35, 0], gc+e*1.2-w*.9, o+[.25, 0, .2]], 46), .36+.03*np.sin(np.arange(46)*.9+i), 9))
    T('glomerulus', *kn, kule(gc, 1.2, 16, 10)); pr = np.r_[bue_(4.1, 14, 168), bue_(3.9, 168, 14)]; T('bowmans-kapsel', dreid(pr, gc, (np.array([0, 0, 1.]), np.array([1., 0, 0]), np.array([0, 1., 0])), 50, 310, 60, luft=.01), ror(K([gc+[0, -3.9, 0], gc+[.1, -5, 0], gc+[.7, -6, 0]], 16), np.linspace(1.5, .95, 16), 22, lukk=False))
    pt = K([gc+[.7, -5.9, 0], (-5.2, 7.4, .6), (-2.6, 7.2, 1.8), (-1.6, 9.6, 2.2), (-3, 11.8, 2.6), (-1.2, 13.6, 2.2), (1, 12, 1.4), (.2, 9.6, .4), (1.4, 7.4, -.4), (3.4, 8.8, .2), (2.6, 11, -.2), (4, 12.6, -.4), (5.4, 10.4, 0), (4.6, 7.4, 0), (4.2, 3.4, 0), (4.2, .2, 0)], 260); T('proksimale-tubulus', ror(pt, .92+.05*np.sin(np.arange(260)*.5), 20))
    dn = K([(4.2, .2, 0), (4.2, -1.2, 0), (4.2, -6, 0), (4.2, -14, 0), (4.6, -18.5, 0), (5.7, -19.9, 0)], 120); T('nedstigende-slynge', ror(dn, np.interp(np.linspace(0, 1, 120), [0, .07, 1], [.9, .42, .42]), 14))
    gl = gc+[1.1, 4.9, 0]; op = K([(5.7, -19.9, 0), (6.8, -18.5, 0), (7.2, -14, 0), (7.2, -8, 0), (7.2, -2, 0), (7.1, 4, -.6), (6.4, 12, -2.2), (3, 18.6, -1.8), (-2.5, 21.2, -.6), (gl[0], gl[1]+.6, 0)], 220); T('oppstigende-slynge', ror(op, np.interp(np.linspace(0, 1, 220), [0, .17, .21, 1], [.42, .42, .78, .78]), 16))
    T('macula-densa', ror(K([gl+[.25, .6, 0], gl+[-.8, .45, 0], gl+[-2, .7, 0]], 20), .86, 18)); ds = K([gl+[-2, .7, 0], (-10.5, 20.8, .6), (-11.6, 18, 2), (-13.4, 16.4, 2.2), (-13.2, 13.4, 1.4), (-11.8, 11.4, .6), (-13, 9.2, .2), (-11, 7.8, 0), (-9, 9.6, -1.8), (-8, 6.2, -2.6), (-2, 4.6, -3), (6, 5.2, -2.2), (10.2, 6.6, -.2), (11.9, 5.6, 0)], 260); T('distale-tubulus', ror(ds, .7+.035*np.sin(np.arange(260)*.6), 18))
    T('samleroret', ror(K([(12.4, 21, 0), (12.4, 10, 0), (12.4, 0, 0), (12.4, -12, 0), (12.2, -23, 0)], 90), np.linspace(1.0, 1.45, 90), 22, lukk=False), *[ror(K([(14.9, y+1.6, -.3), (13.7, y+.9, 0), (12.5, y, 0)], 16), .62, 14) for y in (14.5, -2)])
    ar = (-15.6, 0); ia = K([(-16.2, -2, -1), (-16.2, 10, -1), (-16.2, 22, -1)], 50); hl = gc+[0, 1.95, 0]
    T('afferente-arteriole', ror(ia, .85, 18), ror(K([(-16.2, 17.2, -1), (-13.2, 18.6, -.9), (-9.9, 18.9, -.4), (-8.3, 18.35, 0), hl], 40), np.linspace(.66, .58, 40), 16)); ef = K([hl, (-5.9, 18.5, .2), (-4.2, 18.9, .9), (-2.6, 17.4, 1.6), (-.5, 16, 2.4)], 40); T('efferente-arteriole', ror(ef, np.linspace(.42, .4, 40), 14))
    v1 = [K([(-.5, 16, 2.4), (.4, 13.5, 3.2), (-2.4, 10.6, 3.5), (-3.8, 8.4, 2.6), (-.4, 6.4, 1.8), (1.4, 9, 2.2), (2.8, 13.6, 1), (5.8, 13.4, 1.2), (6.3, 8.6, 1.2), (5.7, 2, 1.2)], 140), K([(-.5, 16, 2.4), (2.6, 15.4, 1.6), (4.2, 10.2, 1.3), (2.4, 6, 1.1), (5.7, 2, 1.2)], 90), K([(5.7, 2, 1.2), (5.7, -4, 1.2), (5.6, -12, 1.2), (5.3, -17.5, 1.1), (6.3, -18.4, .9), (8.7, -16, 1), (8.9, -6, 1), (9.2, 3, .9), (9.6, 12, 0), (4, 23, -2.4), (-10, 23.4, -2.6), (-17.9, 18, -1.6)], 260)]
    T('vasa-recta', ror(v1[0], .24, 9), ror(v1[1], .22, 9), ror(v1[2], np.linspace(.26, .36, 260), 10), *[ror(K([(5.66, y, 1.2), (7.1, y+.5, 1.9), (8.85, y+.2, 1)], 16), .16, 8) for y in (-3, -7, -11, -15)], ror(K([(-18.1, -2, -1.6), (-18.1, 10, -1.6), (-18.1, 22, -1.6)], 30), 1.0, 18))
    T('plate-bark', prisme([(-20, 2), (17, 2), (17, 25), (-20, 25)], -5.6, -5.2, 2, .01)); T('plate-marg', prisme([(-20, -24), (17, -24), (17, 1.9), (-20, 1.9)], -5.6, -5.2, 2, .01))
    # ---------- Filteret ----------
    b2 = np.array([60., 700, 0]); Z0, Z1 = -6, 6; xs = np.linspace(-15, 15, 30); E_ = []
    for x in np.arange(-15, 15, 1.9): E_.append(prisme([(x, -.55), (x+.25, -.62), (x+1.1, -.62), (x+1.35, -.55), (x+1.35, .1), (x+1.1, .17), (x+.25, .17), (x, .1)], Z0, Z1, 2, .01))
    for z in np.arange(-6, 6.1, 2.0): E_.append(prisme([(-15, -.5), (14.6, -.5), (14.6, .08), (-15, .08)], max(Z0+.02, z-.42), min(Z1-.02, z+.42), 2, .01))
    T('hullete-endotel', *E_, kule((-8, -1.0, 0), (2.6, .95, 2.1), 24, 14), b=b2); T('glomerulaer-basalmembran', prisme([(-15, .35), (14.8, .35), (14.8, 1.55), (-15, 1.55)], Z0, Z1, 2, .01), b=b2)
    F_, sl = [], []; fot = np.arange(-14.4, 14.6, 1.55)
    for i, x in enumerate(fot): w = .52; F_.append(prisme([(x-w, 1.72), (x+w, 1.72), (x+w*1.02, 2.2), (x+w*.72, 2.85), (x-w*.72, 2.85), (x-w*1.02, 2.2)], Z0+(0 if i % 2 else 1.1), Z1-(1.1 if i % 2 else 0), 2, .01))
    for x0, x1 in zip(fot[:-1], fot[1:]): sl.append(prisme([(x0+.53, 2.05), (x1-.53, 2.05), (x1-.53, 2.15), (x0+.53, 2.15)], Z0+1.1, Z1-1.1, 2, .005))
    def celle(cx, jj): return [kule((cx, 7.4, 0), (3.3, 1.9, 2.8), 34, 22), kule((cx+.4, 7.7, 2.3), (1.35, 1, .9), 20, 12)]+[ror(K([(cx+np.sign(fot[j]-cx)*min(1.8, abs(fot[j]-cx)*.6), 6.5, 0), (fot[j]*.8+cx*.2, 4.4, (1 if j % 2 else -1)*1.6), (fot[j], 2.7, (1 if j % 2 else -1)*(3.2))], 24), np.linspace(.75, .42, 24), 12) for j in jj]
    T('podocytt', *F_, *celle(-7.5, range(1, 9)), *celle(6.8, range(10, 18)), b=b2); T('spaltemembran', *sl, b=b2)
    T('blodceller-i-filteret', *[dreid(np.r_[q, (q*[1, -1])[::-1]], c, ramme(a), n=44) for c, a in (((-9, -5.2, 1), (.3, 1, .4)), ((-1, -5.6, -1), (-.5, 1, .3)), ((7.5, -5, 1.4), (.2, 1, .6))) for q in [np.array([(max(.001, t_*2.9), (.5+.65*t_**2)*np.sqrt(max(0, 1-t_**2))*1.4) for t_ in np.linspace(0, 1, 18)])]], b=b2)
    al = [slaa([kule(np.array(c)+o, r, 10, 7) for o, r in (((-.38, 0, 0), .42), ((.15, .22, .1), .46), ((.55, -.1, 0), .36))]) for c in ((-12, -2.6, 3), (-4.5, -2.3, 2.5), (2, -2.8, 3.6), (4, -2.2, -1), (11.5, -2.5, 3.4), (12.6, -6.5, 1), (-5, -8, 2), (3, -8.4, 2.6), (-13, -7.6, 2))]; T('albumin', *al, b=b2)
    T('vann-og-smaa-stoffer', *[kule((fx+rng.uniform(-.2, .2), y, rng.uniform(4.6, 6.6)), rng.uniform(.17, .27), 10, 7) for fx in (fot[:-1]+fot[1:])[::3]/2 for y in np.linspace(-3.4, 5.6, 11)], b=b2)
    # ---------- Blæren åpnet ----------
    bv, bf = sveis(*D['Urinary bladder'], 1e-5); tm = trimesh.Trimesh(bv, bf, process=False); nn = tm.vertex_normals*(1 if tm.volume > 0 else -1); bf = bf if tm.volume > 0 else bf[:, ::-1]; pl = np.array([0, .855, .008]); nb = enhet([0, .38, 1.]); flytt = np.array([0, 0, 0.])
    ut('detrusor', snitt_plan((bv, bf), nb, pl)); uo = np.array([0, .8325, -.014]); mid_ = (bv.min(0)+bv.max(0))/2; fn = trimesh.Trimesh(bv, bf, process=False); ii = ((fn.triangles_center-mid_)*fn.face_normals).sum(1) < 0; u__, h__ = np.unique(bf[ii], return_inverse=True); sl1, bf = (bv+nn*.0003)[u__], h__.reshape(-1, 3); ind = sl1; print('innside', ii.sum())
    s = (sl1-pl)@nb+.0006; s = np.where(np.abs(s) < 1e-9, 1e-9, s); slim = klipp(sl1, bf, s); cen_ = ind.mean(0); tr_ = lambda r: treff(slim, cen_, r)
    def from_(r):                                                          # treffer strålen et hull (urinrøret), brukes midten av treffene rundt
        h = tr_(r)
        if h is not None: return h
        for w in (.05, .1, .15, .2, .3, .4):
            L = [x for x in (tr_(enhet(r)+w*np.array([np.cos(t), 0, np.sin(t)])) for t in np.arange(0, 6.28, .5)) if x is not None]
            if len(L) > 5: return np.mean(L, 0)
        raise SystemExit(f'ingen treff {r} {cen_}')
    a1, a2, a3 = from_([.55, -.55, -.75]), from_([-.55, -.55, -.75]), from_([0, -1, -.12]); print('trigonum', a1, a2, a3)
    sv, sf = slim; sv, sf = del_opp(sv, sf); u_ = np.array([1., 0, 0]); q2 = lambda p: np.c_[np.atleast_2d(p)[:, 0], np.atleast_2d(p)[:, 1]-.35*np.atleast_2d(p)[:, 2]]; T3 = q2(np.array([a1, a2, a3])); cc = T3.mean(0)
    def sd(p):                                                            # avstand fra kanten av trekanten
        r = []
        for i in range(3): e = T3[(i+1) % 3]-T3[i]; m_ = np.array([e[1], -e[0]])/np.linalg.norm(e); m_ = m_ if (cc-T3[i])@m_ < 0 else -m_; r.append((p-T3[i])@m_)
        return np.max(r, 0)
    h = sd(q2(sv)); h = np.where(sv[:, 2] > a3[2]+.004, .05, h); h = np.where(np.abs(h) < 1e-9, 1e-9, h); tr = klipp(sv, sf, h); ut('trigonum', (tr[0]+enhet(cen_-tr[0].mean(0))*.0005, tr[1])); ut('blaereslimhinne', klipp(sv, sf, -h))
    def ring(p, r_, t_): e = enhet(cen_-p); u, w, _ = ramme(e); a = np.linspace(0, 2*np.pi, 41); return ror(p+e*.0012+r_*(np.cos(a)[:, None]*u*1.35+np.sin(a)[:, None]*w), t_, 10)
    ure = []
    for p, sgn in ((a1, 1), (a2, -1)): x = D['Ureter.l' if sgn > 0 else 'Ureter.r'][0]; lav = x[x[:, 1].argsort()[:60]].mean(0); ure += [ring(p, .0021, .0008), ror(K([p, p+enhet(p-cen_)*.006+[sgn*.004, .004, 0], (lav+p)/2+[sgn*.004, .003, -.003], lav, lav+[sgn*.002, .012, -.002]], 40), .0021, 14)]
    ut('ostium-ureteris', slaa(ure)); ned = enhet([0, -1, .05]); ut('indre-lukkemuskel', dreid([(.0032, -.004), (.0078, -.0035), (.0084, 0), (.0078, .0035), (.0032, .004)], a3+[0, -.0055, 0], ramme(-ned), 0, 360, 48)); ut('ytre-lukkemuskel-urin', slaa([dreid([(.0034, -.005), (.0072, -.0046), (.0078, 0), (.0072, .0046), (.0034, .005)], a3+[0, -.0285, .001], ramme(-ned), 0, 360, 48), ror(K([a3+[0, -.001, 0], a3+[0, -.014, .0005], a3+[0, -.036, .002]], 30), .0031, 18, lukk=False)]))
    return U
def bue_(r, t0, t1, n=40): t = np.radians(np.linspace(t0, t1, n)); return np.c_[r*np.sin(t), r*np.cos(t)]
