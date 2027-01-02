"""Munnen, tungen og tennene. Tungen, tennene, tannkjøttet, ganen, spyttkjertlene og musklene er fra Z-Anatomy. Papillene, smaksløken og den åpne tannen er tegnet for dette prosjektet."""
import numpy as np
from .form import EGEN
O = []
def d(id, no, la, region, sub, kind, z, f, p, x='', alt=(), mid=True, **kw): O.append(dict(id=id, no=no, la=la, region=region, sub=sub, kind=kind, z=z if isinstance(z, list) else [z], f=f, p=p, x=x, alt=list(alt), mid=mid, **{**({'valg': EGEN} if str(z).startswith('egen') else {}), **kw}))
R = 'tunge'; S = 'Tungens overflate'; U = [.1, 1, .55]
d('tungen', 'Tungen', 'Lingua', R, S, 'tunge', 'Tongue', 'Flytter maten, former lyder og smaker.', 'I gulvet av munnhulen. De to fremre tredelene ligger i munnen, den bakre tredelen i svelget.', 'Følelse foran: n. lingualis (V3). Smak foran: chorda tympani (VII). Bakre tredel: n. glossopharyngeus (IX).', ['lingua', 'tunge'], fra=U, mikro=[['tunge', 'papillene på tungen']])
d('papillae-vallatae', 'De store papillene', 'Papillae vallatae', R, S, 'pap1', 'egen:vall', 'Har mange smaksløker i vollgraven rundt.', '8 til 12 i en V bakerst på tungen.', '', ['vollgravpapiller', 'papillae circumvallatae'], fra=U)
d('papillae-fungiformes', 'Sopp-papillene', 'Papillae fungiformes', R, S, 'pap2', 'egen:fung', 'Har smaksløker på toppen.', 'Spredt på spissen og sidene. Ses som røde prikker.', '', ['papillae fungiformes'], fra=U)
d('papillae-foliatae', 'Blad-papillene', 'Papillae foliatae', R, S, 'pap3', 'egen:foli', 'Folder med smaksløker, mest hos barn.', 'På sidekantene, langt bak.', 'Kreft i tungen sitter ofte på sidekanten.', ['papillae foliatae'], fra=[1, .3, .1])
d('papillae-filiformes', 'Tråd-papillene', 'Papillae filiformes', R, S, 'pap4', 'egen:fili', 'Gjør tungen ru så den får tak i maten. Har ingen smaksløker.', 'Over hele den fremre delen av tungen.', 'Det er disse som får et hvitt belegg.', ['papillae filiformes'], fra=U)
S = 'Tungemusklene'
d('genioglossus', 'Haketungemuskelen', 'Musculus genioglossus', R, S, 'muskel', 'Genioglossus muscle', 'Strekker tungen ut og holder den unna svelget når du sover.', 'Fra innsiden av haken, som en vifte opp i tungen.', 'Nerve: n. hypoglossus (XII). Ved lammelse peker tungen mot den syke siden.', ['genioglossus'], False, fra=[1, .1, .5])
d('hyoglossus', 'Tungebeintungemuskelen', 'Musculus hyoglossus', R, S, 'muskel2', 'Hyoglossus muscle', 'Trekker tungen ned og bakover.', 'Fra tungebeinet opp i siden av tungen.', 'Nerve: n. hypoglossus (XII).', ['hyoglossus'], False, fra=[1, .1, .5])
d('geniohyoideus', 'Haketungebeinmuskelen', 'Musculus geniohyoideus', R, S, 'muskel3', 'Geniohyoid muscle', 'Løfter tungebeinet fram når du svelger.', 'Fra haken til tungebeinet.', 'Nerve: C1, via n. hypoglossus.', ['geniohyoideus'], False, fra=[1, -.3, .5])
d('mylohyoideus', 'Munngulvet', 'Musculus mylohyoideus', R, S, 'muskel', 'Mylohyoid muscle', 'Danner gulvet i munnen og løfter tungen når du svelger.', 'Mellom de to sidene av underkjeven.', 'Nerve: n. mylohyoideus (V3).', ['mylohyoideus'], False, fra=[.6, -1, .5])
R = 'munn'; S = 'Gane og svelg'; F = [.25, .05, 1]
d('bloete-gane', 'Den bløte ganen', 'Palatum molle', R, S, 'gane', 'Soft palate', 'Løfter seg og stenger mot nesen når du svelger.', 'Bak den harde ganen.', 'Lammelse gir nasal tale, og drikke kommer ut gjennom nesen.', ['palatum molle'], fra=[1, .3, .5])
d('droevelen', 'Drøvelen', 'Uvula palatina', R, S, 'gane2', 'Uvula of palate', 'Hjelper med å tette mot nesen.', 'Henger ned midt i ganen.', 'Ved lammelse av n. vagus peker den mot den friske siden.', ['uvula'], fra=[1, .1, .5])
d('ganemandelen', 'Ganemandelen', 'Tonsilla palatina', R, S, 'mandel', 'Palatine tonsil', 'Fanger opp mikrober.', 'På hver side av svelget.', '', ['tonsilla palatina', 'mandel'], False, fra=[1, .1, .5], mikro=[['mandel', 'krypter i mandelen']])
d('strupelokket', 'Strupelokket', 'Epiglottis', R, S, 'brusk', 'Epiglottis', 'Legger seg over strupehodet når du svelger, så maten går i spiserøret.', 'Bak tungeroten.', 'Hevelse her (epiglottitt) kan tette luftveien raskt.', ['epiglottis'], fra=[1, .4, .3])
d('tannkjoettet', 'Tannkjøttet', 'Gingiva', R, S, 'gingiva', 'Gingiva', 'Beskytter tannrøttene og kjevebeinet.', 'Rundt tannhalsene.', 'Blødning ved tannpuss er et tegn på betennelse.', ['gingiva'], fra=F)
R = 'spytt'; S = 'Spyttkjertlene'; G = [1, .05, .45]
d('ørespyttkjertelen'.replace('ø', 'o'), 'Ørespyttkjertelen', 'Glandula parotidea', R, S, 'kjertel1', ['Parotid gland', '(Accessory parotid gland)'], 'Lager tynt spytt med amylase, som begynner å bryte ned stivelse.', 'Foran og under øret.', 'N. facialis går gjennom kjertelen, men styrer den ikke. Det gjør n. glossopharyngeus (IX). Hovner ved kusma.', ['parotis', 'glandula parotis'], False, fra=G)
d('oregangen-spytt', 'Ørespyttgangen', 'Ductus parotideus', R, S, 'gang', 'Parotid duct', 'Fører spyttet inn i munnen.', 'Over tyggemuskelen, gjennom kinnet, ut ved 2. jeksel oppe.', '', ['stensens gang', 'ductus parotideus'], False, fra=G)
d('submandibularis', 'Underkjevespyttkjertelen', 'Glandula submandibularis', R, S, 'kjertel2', 'Submandibular gland', 'Lager mest spytt når du ikke spiser.', 'Under kanten av underkjeven.', 'Spyttsteiner sitter oftest her. Det gjør vondt når man spiser. Nerve: n. facialis (chorda tympani).', ['glandula submandibularis'], False, fra=[1, -.3, .5])
d('submandibulargangen', 'Underkjevegangen', 'Ductus submandibularis', R, S, 'gang', 'egen:subgang', 'Fører spyttet til munngulvet.', 'Munner ut ved siden av tungebåndet.', '', ['whartons gang', 'ductus submandibularis'], False, fra=[1, .5, .5])
d('sublingualis', 'Undertungespyttkjertelen', 'Glandula sublingualis', R, S, 'kjertel3', 'Sublingual gland', 'Lager seigt spytt med mye slim.', 'Under tungen, i munngulvet.', 'Nerve: n. facialis (chorda tympani).', ['glandula sublingualis'], False, fra=[.8, .6, .6])
R = 'tenner'
for hv, E, V in (('oppe', 'Upper', 'superior'), ('nede', 'Lower', 'inferior')):
    S = 'Tennene ' + hv; k = lambda *a: d(a[0]+'-'+hv, a[1]+' '+hv, a[2].replace('*', V), R, S, a[3], f'{E} {a[4]}', a[5], a[6], a[7] if len(a) > 7 else '', [a[2].replace(' *', '')], False, fra=F)
    k('fortann-1', 'Midtre fortann', 'Dens incisivus medialis *', 'tann1', 'medial incisor', 'Biter av maten.', 'Tann nummer 1 fra midten.'); k('fortann-2', 'Ytre fortann', 'Dens incisivus lateralis *', 'tann1', 'lateral incisor', 'Biter av maten.', 'Tann nummer 2 fra midten.')
    k('hjornetann', 'Hjørnetann', 'Dens caninus *', 'tann2', 'canine', 'Holder fast og river.', 'Tann nummer 3 fra midten.', 'Har den lengste roten.')
    k('forjeksel-1', 'Første forjeksel', 'Dens premolaris primus *', 'tann3', 'first premolar', 'Knuser maten.', 'Tann nummer 4 fra midten.'); k('forjeksel-2', 'Andre forjeksel', 'Dens premolaris secundus *', 'tann3', 'second premolar', 'Knuser maten.', 'Tann nummer 5 fra midten.')
    k('jeksel-1', 'Første jeksel', 'Dens molaris primus *', 'tann4', 'first molar tooth', 'Maler maten.', 'Tann nummer 6 fra midten.', 'Den første varige tannen. Kommer ved seksårsalderen.'); k('jeksel-2', 'Andre jeksel', 'Dens molaris secundus *', 'tann4', 'second molar tooth', 'Maler maten.', 'Tann nummer 7 fra midten.', 'Visdomstannen (nummer 8) kommer bak denne hos mange, men mangler i modellen.')
R = 'tann'; S = 'Tannen åpnet'
def t(id, no, la, kind, f, p, x='', alt=(), **k): d(id, no, la, R, S, kind, 'egen:'+id, f, p, x, alt, **k)
t('emalje', 'Emaljen', 'Enamelum', 'emalje', 'Kroppens hardeste stoff. Tåler tyggingen.', 'Ytterst på kronen.', 'Har ingen levende celler og kan ikke vokse ut igjen. Syre fra bakterier løser den opp (karies), fluor styrker den.', ['emalje', 'enamel'])
t('tannbein', 'Tannbeinet', 'Dentinum', 'dentin', 'Gjør det meste av tannen. Har små kanaler som leder kulde og smerte.', 'Innenfor emaljen og sementen.', '', ['dentin'])
t('tannpulpa', 'Tannpulpaen', 'Pulpa dentis', 'pulpa', 'Løst bindevev med blodårer og nerver som holder tannen i live.', 'I midten av tannen.', 'Betennelse her gir kraftig tannverk. Da trengs ofte rotfylling.', ['pulpa'])
t('rotsement', 'Rotsementen', 'Cementum', 'sement', 'Fester trådene som holder tannen til kjeven.', 'Ytterst på roten.', '', ['cementum', 'sement'])
t('rothinnen', 'Rothinnen', 'Periodontium (desmodontium)', 'rothinne', 'Korte tråder som holder tannen fast og demper tygging.', 'Mellom roten og kjevebeinet.', 'Brytes ned ved periodontitt, og da løsner tannen.', ['periodontium', 'periodontalligamentet'])
t('kjevebein', 'Tannhulen i kjeven', 'Alveolus dentalis', 'kjeve', 'Beinet som tannen står i.', 'Rundt roten.', 'Brytes ned når tannen er borte.', ['alveolarbein'])
t('tannkjoett-snitt', 'Tannkjøttkanten', 'Margo gingivalis', 'gingiva', 'Tetter mellom tannen og munnhulen.', 'Rundt tannhalsen.', 'En lomme dypere enn 3 mm er tegn på periodontitt.')
t('tannens-aarer', 'Tannens årer og nerve', 'Vasa et nervus dentis', 'nervear', 'Går inn gjennom et lite hull i rotspissen.', 'Gjennom roten til pulpa.', 'Overkjeven: n. maxillaris (V2). Underkjeven: n. mandibularis (V3), som tannlegen bedøver bak i kjeven.')
R = 'smak'; S = 'Smaksløken på nært hold'
t('smaksceller', 'Smaksceller', 'Epitheliocyti sensorii gustatorii', 'smak', 'Merker søtt, salt, surt, bittert og umami.', 'I smaksløken, 50 til 100 i hver.', 'Lever bare i omtrent 10 dager.', ['smakscelle'])
t('stotteceller', 'Støtteceller', 'Epitheliocyti sustentantes', 'stotte', 'Støtter smakscellene.', 'Mellom smakscellene.')
t('basalceller', 'Basalceller', 'Epitheliocyti basales', 'basal', 'Stamceller som lager nye smaksceller.', 'Nederst i smaksløken.')
t('smaksporen', 'Smaksporen', 'Porus gustatorius', 'pore', 'Åpningen der det som er løst i spytt, når smakshårene.', 'Øverst i smaksløken.', 'Uten spytt smaker maten lite.')
t('plateepitel', 'Plateepitelet', 'Epithelium stratificatum squamosum', 'epitel', 'Dekker tungen og tåler slitasje.', 'Rundt smaksløken.')
t('smaksnerven', 'Smaksnerven', 'Nervus gustatorius', 'nerve', 'Fører smaken til solitariuskjernen i hjernestammen.', 'Går ut nederst.', 'N. facialis foran, n. glossopharyngeus bak og n. vagus ved strupelokket.')
for o in O[-14:]: o['fra'] = [.15, .22, 1]
GRUPPER = {
 'Tungens overflate': dict(la='Dorsum linguae', om='Fire typer papiller. Alle unntatt trådpapillene har smaksløker. Hele tungen kjenner alle smakene; det gamle smakskartet er feil.', felt=[]),
 'Spyttkjertlene': dict(la='Glandulae salivariae majores', om='Tre par store og mange små kjertler lager 1 til 1,5 liter spytt i døgnet.', felt=[['Spyttet', 'Smører, dreper bakterier, nøytraliserer syre og begynner å bryte ned stivelse med amylase']]),
 'Tennene oppe': dict(la='Dentes superiores', om='Voksne har 32 tenner når alle visdomstennene er med: i hver fjerdedel 2 fortenner, 1 hjørnetann, 2 forjeksler og 3 jeksler.', felt=[['Melketenner', '20']]),
 'Tennene nede': dict(la='Dentes inferiores', om='Voksne har 32 tenner når alle visdomstennene er med: i hver fjerdedel 2 fortenner, 1 hjørnetann, 2 forjeksler og 3 jeksler.', felt=[['Melketenner', '20']]),
 'Tannen åpnet': dict(la='Structura dentis', om='En tann med én rot, åpnet så du ser lagene.', felt=[]),
 'Smaksløken på nært hold': dict(la='Caliculus gustatorius', om='Vi har flere tusen smaksløker, de fleste på tungen.', felt=[]),
}
STD = dict(tett=4e6, minst=1200, mest=12000, steg=5e-6)
PYNT = [dict(z=['Hyoid bone'], kind='kjeve', region='tunge')]
def egne(D):
    from .form import kurve, ror, kule, slaa, dreid, prisme
    import trimesh; from nettverktoy import sveis, del_opp, glatt
    U = {}; rng = np.random.default_rng(7); mm = lambda m: (np.asarray(m[0])*1e-3, m[1]); ut = lambda k, *m: U.__setitem__('egen:'+k, mm(slaa(m))); K = lambda p, n=40: kurve(np.array(p, float)*1e3, n); el = lambda c, r, n=14, m=10: kule(c, r, n, m)
    v, f = D['Tongue']; v, f = sveis(np.asarray(v, float), np.asarray(f), 2e-6)
    for _ in range(2): v, f = del_opp(v, f); v = glatt(v, f, 6)
    U['egen:tunge'] = (v, f); next(o for o in O if o['id'] == 'tungen').update(z=['egen:tunge'], valg=dict(mest=14000, tett=9e9, glatt=0)); T = trimesh.Trimesh(v*1e3, f); z0, z1 = T.vertices[:, 2].min(), T.vertices[:, 2].max()
    def paa(P):                                                            # punkter på oversiden av tungen, med retning ut
        P = np.array(P, float); loc, ri, ti = T.ray.intersects_location(np.c_[P[:, 0], np.full(len(P), 1600), P[:, 1]], np.tile([0, -1., 0], (len(P), 1)), multiple_hits=False); return loc, T.face_normals[ti]
    vv = [(s*i*2.35, 30.5+i*2.5-(1.8 if i == 0 else 0)) for i in range(5) for s in ((1, -1) if i else (1,))]; X = []
    for p, n in zip(*paa(vv)): X += [ror(np.array([p-n*.5, p+n*.35, p+n*.5]), [.85, .85, .7], 18)]+[ror(np.array([p+1.35*(np.cos(a)*np.cross(n, [0, 0, 1])+np.sin(a)*np.cross(n, np.cross(n, [0, 0, 1])))+n*.12 for a in np.linspace(0, 2*np.pi, 25)]), .26, 7)]
    ut('vall', *X)
    P = [(x, z) for x, z in zip(rng.uniform(-15, 15, 900), rng.uniform(40, 77, 900)) if z > 42+abs(x)*.25 and rng.uniform() < .08+.5*(abs(x)/15)**2+.35*(z > 69)][:150]; ut('fung', *[ror(np.array([p-n*.1, p+n*.3, p+n*.55, p+n*.7]), [.2, .28, .42, .28], 9) for p, n in zip(*paa(P))])
    g = [(x+rng.uniform(-.25, .25), z+rng.uniform(-.25, .25)) for x in np.arange(-14.5, 14.6, .85) for z in np.arange(40, 77, .85) if z > 42+abs(x)*.3]; ut('fili', *[ror(np.array([p-n*.1, p+n*.35+[0, 0, -.1], p+n*.65+[0, 0, -.35]]), [.2, .13, .03], 5) for p, n in zip(*paa(g))])
    X = []
    for z in np.linspace(33.5, 41, 7):
        for s in (1, -1):
            loc, ri, ti = T.ray.intersects_location(np.array([[s*40, y, z] for y in (1519, 1521.5, 1524, 1526.5)], float), np.tile([-s*1., 0, 0], (4, 1)), multiple_hits=False)
            if len(loc) > 2: X.append(ror(K(loc[np.argsort(loc[:, 1])]+[s*.1, 0, 0], 14), .42, 8))
    ut('foli', *X); L = D['__lin__']['Submandibular duct.l'][0]; U['egen:subgang'] = ror(kurve(L, 50, False), .0011, 10)
    # ---------- Tannen åpnet ----------
    M = np.array([0, 1395, 60.]); R_ = (np.array([0, 0, 1.]), np.array([1., 0, 0]), np.array([0, 1., 0])); A0, A1 = 62, 298  # åpen mot deg
    def tv(id, prof, b=None, *mer): m = dreid(np.array(prof, float), M, R_, A0, A1, 90, bolge=b, luft=.012); ut(id, m, *mer)
    knast = lambda a, p: np.where(p[:, 1] > 6.5, .55*np.cos(2*a)*np.clip((p[:, 1]-6.5)/3, 0, 1)*(p[:, 0] > .5), 0)+.0
    kr = np.array([(.02, 9.3), (1.2, 9.6), (2.5, 10.7), (3.6, 10.6), (4.9, 9.2), (5.7, 7), (5.8, 4.5), (5.2, 2), (4.35, .1)]); de = np.array([(4.3, .1), (4.7, 2.2), (4.7, 4.6), (4.3, 6.8), (3.5, 8.3), (2.6, 8.7), (1.2, 7.9), (.02, 7.6)])
    tv('emalje', np.r_[kr, de], knast); rot = np.array([(4.3, .05), (4, -3), (3.3, -7), (2.3, -11), (1.2, -13.9), (.45, -14.8)]); pu = np.array([(.33, -14.8), (.45, -11), (.8, -6), (1.25, -2), (1.9, 1), (2.3, 3.8), (2.2, 5.5), (1.5, 6), (.02, 5.3)])
    tv('tannbein', np.r_[[(.02, 7.55)], de[::-1][1:]-[.03, .03], rot, pu], knast); tv('tannpulpa', np.r_[pu[::-1]-[0, .05], [(.02, -14.8)]])
    utv = lambda p, a: p+np.c_[np.full(len(p), a), np.zeros(len(p))]; tv('rotsement', np.r_[utv(rot, .42), rot[::-1]+[.02, 0]])
    r2 = rot[rot[:, 1] < -1.5]; r2 = np.r_[[(4.15, -1.6)], r2]; X = [ror(np.array([M+[np.sin(a)*(x+.45), y, np.cos(a)*(x+.45)], M+[np.sin(a+.05)*(x+1.15), y+.35, np.cos(a+.05)*(x+1.15)]]), .09, 5) for a in np.radians(np.linspace(A0+2, A1-2, 46)) for x, y in [(np.interp(-h, -rot[:, 1], rot[:, 0]), h) for h in np.arange(-2, -14, -.9)]]
    ut('rothinnen', *X, dreid(np.r_[utv(r2, .46), utv(r2, .6)[::-1]], M, R_, A0, A1, 90, luft=.012)); inn = utv(r2, 1.2); tv('kjevebein', np.r_[inn, [(.5, -16.4), (.5, -19.5), (11, -19.5), (11.5, -10), (10.5, -3), (8, -1.7), (6.2, -1.5)]])
    tv('tannkjoett-snitt', [(5.35, -1.5), (6.2, -1.35), (8, -1.55), (10.5, -2.9), (11.5, -10), (12.6, -10), (11.9, -2.6), (9.6, .3), (7, 1.4), (5.5, 1.9), (5.15, 1.5), (4.75, .1), (4.85, -1.4)])
    X = []
    for i, c in enumerate((-.14, 0, .14)): X += [ror(np.array([M+[1.7*c+c*(h > -14)*3*np.clip((h+14)/18, 0, 1), h, 1.55+.5*np.sin(h*.5)*.2] if h > -14.7 else M+[c*1.6+c*(-14.7-h)*1.1, h, .2+1.2*np.clip((h+19.4)/4.7, 0, 1)+.1] for h in np.linspace(-19.4, 4.4, 60)]), .15, 7)]
    ut('tannens-aarer', *X)
    # ---------- Smaksløken på nært hold ----------
    M2 = np.array([40, 1395, 60.]); W = lambda id, *X: ut(id, (slaa(X)[0]+M2, slaa(X)[1])); r_ = lambda s: 4.5*np.sin(np.pi*np.clip(s, 0, 1)**.85)**.75+.25
    def celle(a, rr, tk, h=(-6, 5.3)): s = np.linspace(.03, 1, 30); y = h[0]+(h[1]-h[0])*s; q = r_(s)*rr; return ror(np.c_[q*np.sin(a), y, q*np.cos(a)], tk*np.interp(s, [0, .1, .32, .5, .8, 1], [.3, .55, 1, .8, .5, .25]), 11)
    Xs, Xt = [], []
    for ring, n in ((.82, 15), (.45, 9), (.05, 1)):
        for i in range(n):
            a = 2*np.pi*i/n+ring; c = celle(a, ring, .95)
            if (i % 2 == 0): Xs += [c]+[ror(np.array([[.25*np.sin(a)*ring+dx, 5.2, .25*np.cos(a)*ring+dz], [.3*np.sin(a)*ring+dx*1.5, 6.3, .3*np.cos(a)*ring+dz*1.5]]), .05, 5) for dx, dz in ((0, 0), (.12, .05), (-.08, .1))]
            else: Xt.append(c)
    W('smaksceller', *Xs); W('stotteceller', *Xt); W('basalceller', *[el((2.1*np.sin(a), -5.9+.2*np.cos(3*a), 2.1*np.cos(a)), (.85, .6, .8), 14, 9) for a in np.arange(.3, 6.4, .9)])
    W('smaksporen', dreid(np.array([(.75, 5.7), (1.25, 5.9), (1.5, 6.5), (1.15, 6.65), (.8, 6.2)]), np.zeros(3), R_, 0, 360, 40)); X = []
    for j, (y, h, b) in enumerate([(6, .32, 1.7), (5.2, .36, 1.55), (4.3, .42, 1.35), (3.3, .5, 1.2), (2.2, .55, 1.1), (1, .58, 1), (-.3, .6, .95), (-1.6, .6, .92), (-3, .65, .88), (-4.4, .7, .84), (-5.8, .8, .8)]):
        ri = 5.3*np.sin(np.pi*np.clip((y+6.6)/12.9, .06, .97)**.85)**.7+.5
        for z in np.arange(-6.5, 3.3, b*1.55):
            for x in np.arange(-11.5, 11.6, b*1.9):
                x_ = x+(j % 2)*b*.95
                if np.hypot(x_, z) > ri+b*.72 and abs(x_) < 12.2 and not (z > -1 and abs(x_) < ri): X.append(el((x_, y+rng.normal(0, .04), z), (b*.97, h*1.15, b*.8), 10, 6))
    W('plateepitel', *X); W('smaksnerven', *[ror(K([(0, -11.5, 0), (.1*i-.3, -9, 0), (1.9*np.sin(i*1.05), -6.9, 1.9*np.cos(i*1.05)), (2.6*np.sin(i*1.05+.3), -4, 2.6*np.cos(i*1.05+.3)), (2.3*np.sin(i*1.05+.5), -1, 2.3*np.cos(i*1.05+.5))], 36), np.linspace(.3, .09, 36), 8) for i in range(6)], ror(K([(-1.5, -14, 0), (-.3, -12.5, 0), (0, -11.3, 0)], 16), .62, 12))
    return U
