"""Hormonkjertlene. Kjertlene i kroppen er fra Z-Anatomy. Hypofysen med portårene, kolloidfolliklene, lagene i binyren og den langerhanske øya er tegnet for dette prosjektet."""
import numpy as np
from .form import EGEN
O = []
def d(id, no, la, region, sub, kind, z, f, h, p, x='', alt=(), mid=True, **kw): O.append(dict(id=id, no=no, la=la, region=region, sub=sub, kind=kind, z=z if isinstance(z, list) else [z], f=f, h=h, p=p, x=x, alt=list(alt), mid=mid, **{**({'valg': EGEN} if str(z).startswith('egen') else {}), **kw}))
R = 'kropp'; S = 'I hodet'; G = [.5, .1, 1]
d('hypotalamus', 'Hypotalamus', 'Hypothalamus', R, S, 'hyp', 'egen:hypo', 'Kobler nervesystemet til hormonene. Styrer hypofysen, sult, tørst og temperatur.', 'CRH, TRH, GnRH, GHRH, somatostatin, dopamin. Lager også ADH og oksytocin.', 'Under thalamus, rett over hypofysen.', '', ['hypothalamus'], fra=[1, .1, .3], valg={})
d('hypofysen', 'Hypofysen', 'Hypophysis', R, S, 'hypof', ['Adenohypophysis', 'Neurohypophysis'], 'Styrer mange av de andre kjertlene.', 'Forlappen: GH, TSH, ACTH, LH, FSH og prolaktin. Baklappen: ADH og oksytocin.', 'I tyrkersadelen i kilebeinet, rett under synsnervekrysningen.', 'En svulst kan trykke på synsnervekrysningen, så synet blir borte på begge yttersider (bitemporal hemianopsi).', ['hypophysis', 'glandula pituitaria'], fra=[1, .1, .3])
d('epifysen', 'Konglekjertelen', 'Glandula pinealis', R, S, 'epif', 'Pineal gland', 'Stiller døgnrytmen.', 'Melatonin, mest når det er mørkt.', 'Bak i midten av hjernen.', '', ['epifysen', 'corpus pineale', 'glandula pinealis'], fra=[1, .1, .1])
S = 'På halsen og i brystet'
d('skjoldbruskkjertelen', 'Skjoldbruskkjertelen', 'Glandula thyroidea', R, S, 'skjold', 'Thyroid gland', 'Bestemmer hvor raskt cellene forbrenner.', 'T4 og T3, og kalsitonin.', 'Foran luftrøret, under skjoldbrusken.', 'Høyt stoffskifte: lav TSH, høy fritt T4. Lavt stoffskifte: høy TSH, lav fritt T4.', ['glandula thyroidea', 'thyreoidea'], mikro=[['skjoldbrusk', 'skjoldbruskkjertelen']], fra=[.2, 0, 1])
d('biskjoldbruskkjertlene', 'Biskjoldbruskkjertlene', 'Glandulae parathyroideae', R, S, 'biskj', ['Superior parathyroid gland', 'Inferior parathyroid gland'], 'Holder kalsium i blodet jevnt.', 'PTH. Øker kalsium og senker fosfat.', 'Fire små, på baksiden av skjoldbruskkjertelen.', 'Kan skades ved operasjon på skjoldbruskkjertelen. Lavt kalsium gir prikking rundt munnen og muskelkramper.', ['glandulae parathyroideae', 'parathyreoidea'], fra=[.15, .05, -1])
d('brisselen', 'Brisselen', 'Thymus', R, S, 'thymus', ['Left lobe of thymus', 'Right lobe of thymus'], 'Lærer opp T-cellene.', 'Tymosin.', 'Bak brystbeinet. Stor hos barn, mest fett hos voksne.', '', ['thymus'], mikro=[['thymus', 'brisselen']], fra=[.2, 0, 1])
S = 'I magen'
d('bukspyttkjertelen', 'Bukspyttkjertelen', 'Pancreas', R, S, 'pank', 'Pancreas', 'Styrer blodsukkeret.', 'Insulin senker blodsukkeret. Glukagon hever det.', 'Bak magesekken. Hormonene lages i de langerhanske øyene.', 'Type 1-diabetes: insulincellene er ødelagt. Type 2: kroppen svarer dårlig på insulin.', ['pancreas'], mikro=[['pankreas', 'bukspyttkjertelen']], fra=[.1, 0, 1])
d('binyrene', 'Binyrene', 'Glandulae suprarenales', R, S, 'biny', 'Suprarenal gland', 'Gjør deg klar for stress, og holder på salt.', 'Barken: aldosteron, kortisol og androgener. Margen: adrenalin og noradrenalin.', 'På toppen av nyrene.', 'For lite (Addisons sykdom): lavt blodtrykk og brun hud. For mye kortisol (Cushings syndrom): måneansikt og tynn hud.', ['glandula suprarenalis', 'binyre'], mid=False, mikro=[['binyre', 'binyren']], fra=[.3, .05, 1])
S = 'I bekkenet og pungen'
d('eggstokkene', 'Eggstokkene', 'Ovaria', R, S, 'egg', 'egen:ovar', 'Lager hormoner og modner eggceller.', 'Østrogen, progesteron og inhibin.', 'På hver side av livmoren.', 'Kroppen har enten eggstokker eller testikler. Begge er vist her.', ['ovarium', 'ovaria'], mid=False, lenker=[['Eggstokken på nært hold', 'kjonnsorganer.html#eggstokk']], fra=[.3, .1, 1], valg={})
d('testiklene', 'Testiklene', 'Testes', R, S, 'test', 'Testis', 'Lager hormoner og sædceller.', 'Testosteron og inhibin.', 'I pungen.', '', ['testis', 'testes'], mid=False, lenker=[['Testikkelen på nært hold', 'kjonnsorganer.html#testikkel']], fra=[.3, .1, 1])
def t(id, no, la, kind, f, h, p, x='', alt=(), **k): d(id, no, la, R, S, kind, 'egen:'+id, f, h, p, x, alt, **k)
R = 'hypofyse'; S = 'Hypofysen nært'
t('adenohypofysen', 'Hypofyseforlappen', 'Adenohypophysis', 'ade', 'Lager seks hormoner selv.', 'GH, TSH, ACTH, LH, FSH, prolaktin.', 'Foran. Kommer fra taket i munnen hos fosteret.', 'Får beskjed fra hypotalamus gjennom portårene.', ['adenohypophysis', 'forlappen'])
t('nevrohypofysen', 'Hypofysebaklappen', 'Neurohypophysis', 'nev', 'Lagrer og slipper ut hormoner fra hypotalamus.', 'ADH og oksytocin.', 'Bak. Er egentlig en del av hjernen.', 'Uten ADH (diabetes insipidus) kan man tisse over 3 liter tynn urin i døgnet.', ['neurohypophysis', 'baklappen'])
t('hypofysestilken', 'Hypofysestilken', 'Infundibulum', 'stilk', 'Fører nervetråder og årer ned til hypofysen.', '', 'Mellom hypotalamus og hypofysen.', 'Kan rives av ved hodeskade.', ['infundibulum'])
t('supraoptiske-kjerne', 'Kjernene som lager ADH og oksytocin', 'Nucleus supraopticus et paraventricularis', 'kjer', 'Nerveceller som lager hormoner og sender dem ned til baklappen.', 'ADH mest fra nucleus supraopticus, oksytocin mest fra nucleus paraventricularis.', 'I hypotalamus.', '', ['nucleus supraopticus', 'nucleus paraventricularis'])
t('nervetraader', 'Nervetrådene til baklappen', 'Tractus hypothalamohypophysialis', 'nerv', 'Frakter ADH og oksytocin og slipper dem ut i blodet.', '', 'Gjennom stilken.', '', ['tractus hypothalamohypophysialis'])
t('portaarer', 'Portårene', 'Venae portales hypophysiales', 'vene', 'Fører styrehormoner fra hypotalamus rett til forlappen.', 'CRH, TRH, GnRH, GHRH, dopamin.', 'To kapillærnett etter hverandre.', 'Derfor trengs bare bittesmå mengder.', ['hypofysens portåresystem', 'venae portales hypophysiales'])
t('hypofysearterier', 'Hypofysearteriene', 'Arteriae hypophysiales', 'arterie', 'Gir blod til hypofysen.', '', 'Fra a. carotis interna. Den øvre går til stilken, den nedre til baklappen.', 'Etter stort blodtap ved fødsel kan forlappen dø (Sheehans syndrom).', ['a. hypophysialis'])
for id, no, la, k, f, h, x in (('somatotrope', 'Veksthormoncellene', 'Cellulae somatotropicae', 'c1', 'Får barn til å vokse, og styrer stoffskiftet hos voksne.', 'GH (veksthormon)', 'Halvparten av cellene. For mye gir kjempevekst hos barn og akromegali hos voksne.'), ('laktotrope', 'Prolaktincellene', 'Cellulae lactotropicae', 'c2', 'Får brystene til å lage melk.', 'Prolaktin', 'Dopamin bremser dem. Prolaktinom er den vanligste hypofysesvulsten som lager hormon.'), ('kortikotrope', 'ACTH-cellene', 'Cellulae corticotropicae', 'c3', 'Får binyrebarken til å lage kortisol.', 'ACTH', 'For mye ACTH herfra kalles Cushings sykdom.'), ('tyreotrope', 'TSH-cellene', 'Cellulae thyrotropicae', 'c4', 'Får skjoldbruskkjertelen til å lage T4 og T3.', 'TSH', 'TSH er den første prøven når man mistenker feil i stoffskiftet.'), ('gonadotrope', 'LH- og FSH-cellene', 'Cellulae gonadotropicae', 'c5', 'Styrer eggstokkene og testiklene.', 'LH og FSH', 'En topp av LH utløser eggløsningen.')): t(id, no, la, k, f, h, 'I forlappen.', x, [h.split(' (')[0]])
R = 'follikkel'; S = 'Skjoldbruskkjertelen nært'
t('follikkelceller', 'Follikkelcellene', 'Thyrocyti', 'foll', 'Tar opp jod og lager T4 og T3.', 'T4 (mest) og T3 (sterkest)', 'I ett lag rundt kolloidet.', 'Ved Graves sykdom etterligner antistoffer TSH og får dem til å jobbe for hardt.', ['tyreocytter', 'thyrocyti'])
t('kolloid', 'Kolloidet', 'Colloidum', 'koll', 'Et lager av hormon bundet til tyreoglobulin. Nok til flere uker.', 'Tyreoglobulin', 'Inne i hver follikkel.', '', ['colloidum'])
t('c-celler', 'C-cellene', 'Cellulae parafolliculares', 'ccel', 'Lager kalsitonin.', 'Kalsitonin', 'Mellom folliklene.', 'Medullær skjoldbruskkreft kommer fra disse.', ['parafollikulære celler', 'c-celle'])
t('follikkelkapillarer', 'Kapillærene', 'Rete capillare', 'arterie', 'Kommer med jod og TSH, og tar med seg T4 og T3.', '', 'Tett rundt hver follikkel.')
R = 'binyrelag'; S = 'Binyren lag for lag'
t('binyrekapsel', 'Kapselen', 'Capsula', 'kaps', 'Beskytter kjertelen.', '', 'Ytterst.')
t('zona-glomerulosa', 'Ytre barklag', 'Zona glomerulosa', 'zg', 'Får nyrene til å holde på natrium og skille ut kalium.', 'Aldosteron. Styres av angiotensin II og kalium.', 'Ytterst i barken. Celler i små nøster.', 'For mye aldosteron (Conns syndrom) gir høyt blodtrykk og lavt kalium.', ['zona glomerulosa'])
t('zona-fasciculata', 'Midtre barklag', 'Zona fasciculata', 'zf', 'Hever blodsukkeret og demper betennelse.', 'Kortisol. Styres av ACTH.', 'Den tykkeste delen. Celler i lange rader, fulle av fett.', 'Langvarig prednisolon får cellene til å skrumpe. Derfor må medisinen trappes sakte ned.', ['zona fasciculata'])
t('zona-reticularis', 'Indre barklag', 'Zona reticularis', 'zr', 'Lager svake mannlige kjønnshormoner.', 'DHEA og androstendion. Styres av ACTH.', 'Innerst i barken. Celler i et nett.', 'Huskeregel utenfra og inn: salt, sukker, sex.', ['zona reticularis'])
t('binyremarg', 'Binyremargen', 'Medulla glandulae suprarenalis', 'marg', 'Gir rask hjertebank og høyere blodtrykk på sekunder.', 'Adrenalin (80 prosent) og noradrenalin.', 'Innerst. Kromaffine celler styrt av sympatiske nerver.', 'En svulst her (feokromocytom) gir anfall med hodepine, svette og hjertebank.', ['medulla', 'kromaffine celler'])
t('sinusoider', 'Blodårene gjennom lagene', 'Vasa sinusoidea', 'arterie', 'Fører blodet fra kapselen og inn til margen.', '', 'Mellom celleradene.', 'Kortisolet som følger med, får margen til å lage adrenalin av noradrenalin.')
t('sentralvene-binyre', 'Sentralvenen', 'Vena centralis', 'vene', 'Samler hormonene og sender dem ut i kroppen.', '', 'Midt i margen.')
R = 'oy'; S = 'Den langerhanske øya'
t('betaceller', 'Betacellene', 'Endocrinocyti beta', 'beta', 'Får cellene til å ta opp sukker, så blodsukkeret faller.', 'Insulin', 'Mest i midten, rundt 60 prosent av cellene.', 'Ødelegges av immunforsvaret ved type 1-diabetes. C-peptid viser hvor mye insulin kroppen lager selv.', ['betacelle', 'b-celler'])
t('alfaceller', 'Alfacellene', 'Endocrinocyti alpha', 'alfa', 'Får leveren til å slippe ut sukker, så blodsukkeret stiger.', 'Glukagon', 'Mest ytterst, rundt 30 prosent.', 'Glukagon som sprøyte eller nesespray brukes ved alvorlig lavt blodsukker.', ['alfacelle', 'a-celler'])
t('deltaceller', 'Deltacellene', 'Endocrinocyti delta', 'delta', 'Bremser både insulin og glukagon.', 'Somatostatin', 'Spredt, under 10 prosent.', '', ['deltacelle', 'd-celler'])
t('oykapillar', 'Kapillærene i øya', 'Rete capillare insulae', 'arterie', 'Måler blodsukkeret og tar med seg hormonene.', '', 'Slynger seg gjennom hele øya.', 'Øyene er 1 til 2 prosent av kjertelen, men får 10 til 15 prosent av blodet.')
t('acini', 'Kjertlene rundt', 'Acini pancreatici', 'acin', 'Lager fordøyelsesenzymer, ikke hormoner.', '', 'Rundt øya. Utgjør nesten hele bukspyttkjertelen.', '', ['acinus', 'eksokrine celler'], mikro=[['pankreas', 'bukspyttkjertelen']])
t('utforselsgang', 'Utførselsgangen', 'Ductus intercalatus', 'gang', 'Leder bukspyttet mot tarmen.', '', 'Mellom acini.', '', ['ductus intercalatus'])
GRUPPER = {
 'Hypofysen nært': dict(la='Hypophysis', om='Hypofysen er på størrelse med en ert. Her er den forstørret, med forlappen til høyre og åpnet.', felt=[['Hierarkiet', 'Hypotalamus, så hypofysen, så kjertelen. Hormonet til slutt bremser de to første (negativ tilbakekobling).']]),
 'Skjoldbruskkjertelen nært': dict(la='Folliculi glandulae thyroideae', om='Små kuler fylt av kolloid. To av dem er åpnet.', felt=[]),
 'Binyren lag for lag': dict(la='Glandula suprarenalis', om='En kile fra overflaten og inn til margen.', felt=[]),
 'Den langerhanske øya': dict(la='Insula pancreatica', om='Rundt én million øyer ligger spredt i bukspyttkjertelen. Denne er åpnet.', felt=[]),
}
STD = dict(tett=1.2e6, minst=500, mest=9000, steg=3e-5)
def egne(D):
    from .form import kurve, ror, kule, slaa, enhet, prisme, ramme, dreid, klipp
    import json, os, nettpakke
    U = {}; ut = lambda k, m: U.__setitem__('egen:'+k, m); rng = np.random.default_rng(6); K = lambda p, n=40: kurve(np.array(p, float), n, False); R0 = os.path.join(os.path.dirname(__file__), '../..'); f_ = json.load(open(R0+'/organs.json'))['filer']['bekken']; pk = nettpakke.les(f"{R0}/{f_['fil']}", f_['nett'])
    ut('ovar', pk['eggstokken-v'][:2]); v, f = D['Hypothalamus']; k = v[f].mean(1)[:, 1] > 1.5; i = np.unique(f[k]); w = np.full(len(v), -1); w[i] = range(len(i)); ut('hypo', (v[i], w[f[k]]))
    def T(b, id, *X): a, g = slaa(X); ut(id, ((a+b)*1e-3, g))
    def kutt(m, s): s = np.where(np.abs(s) < 1e-9, 1e-9, s); return None if (s > 0).all() else m if (s < 0).all() else klipp(*m, s)
    def punkter(n, c, r, av, ok=lambda p: True, forsok=6000):              # tilfeldige punkter med avstand
        P = []
        for _ in range(forsok):
            p = rng.uniform(-1, 1, 3)
            if p@p > 1: continue
            p = np.array(c)+p*r
            if ok(p) and all(np.linalg.norm(p-q) > av for q in P): P.append(p)
            if len(P) >= n: break
        return P
    # ---------- Hypofysen ----------
    b = np.array([-120., 1000, 0]); ac, ar = np.array([4.6, -7, 0]), np.array([6.4, 5.4, 5.6]); ska = kule(ac, ar, 56, 36); inn = kule(ac, ar-.45, 56, 36); inn = (inn[0], inn[1][:, ::-1]); plan = lambda p: (p-ac)@np.array([.15, .1, 1.])-1.2
    a1, a2 = kutt(ska, plan(ska[0])), kutt(inn, plan(inn[0])); kant = []
    th = np.linspace(0, 2*np.pi, 81); T(b, 'adenohypofysen', a1, a2, kule((1.6, .5, 0), (1.9, 3.2, 2.1), 24, 16))
    T(b, 'nevrohypofysen', kule((-5.4, -6.6, 0), (4, 4.6, 4.4), 44, 30)); T(b, 'hypofysestilken', ror(K([(-4.6, -3, 0), (-2.6, 1, 0), (-1.2, 5, 0), (-.8, 8.6, 0), (-.8, 11, 0)], 50), np.interp(np.linspace(0, 1, 50), [0, .3, .7, 1], [1.5, 1.05, 1.5, 3.4]), 26, lukk=False))
    sn = [np.array([5.2, 16, 1.2]), np.array([-4.8, 19, 1.2])]; kj, tr = [], []
    for j, c in enumerate(sn):
        for p in punkter(12, c, (2.5, 2, 1.8), 1.15):
            kj.append(kule(p, .62, 14, 10)); kj += [ror(K([p, p+e*.9, p+e*1.5], 8), np.linspace(.2, .05, 8), 6) for e in (enhet(rng.normal(size=3)) for _ in range(3))]; q = rng.uniform(-.5, .5, 3); e = np.array([-5.6, -6.8, 0])+rng.uniform(-1, 1, 3)*[2.2, 2.6, 2.6]; tr += [ror(K([p, (p+[-.8, 11, 0])/2+q, np.array([-.9, 9, 0])+q*1.1, np.array([-2.0, 2.4, 1.3])+q*.7, np.array([-4, -2.4, 1.6])+q, e+[0, 1, 3.2]], 60), .1, 6), kule(e+[0, .8, 3.4], .24, 8, 6)]
    T(b, 'supraoptiske-kjerne', *kj); T(b, 'nervetraader', *tr)
    po = []
    for s in (-1, 1):
        for o in range(3): po.append(ror(K([(-.3+o*.8, 6.8, s*(1.9+o*.25)), (.9+o*.5, 3.6, s*(1.7+o*.3)), (2+o*.7, .4, s*(2+o*.35)), (2.8+o*1.2, -2.6, s*(1.6+o*.4)), (3.4+o*1.4, -5.5+o, s*(1+o*.4)-1)], 50), np.linspace(.26, .2, 50), 10))
    ri = [ror(np.c_[-.8+r*np.cos(th), np.full(81, y), r*np.sin(th)], .17, 8) for y, r in ((7.6, 2.5), (6.6, 2.0), (5.7, 1.75))]; T(b, 'portaarer', *po, *ri)
    T(b, 'hypofysearterier', ror(K([(12, 10, 3), (6, 9, 3.4), (2.4, 7.9, 2.4), (.9, 7.6, 1.8)], 40), .42, 14), ror(K([(-13, 3, 3), (-11, -3, 4), (-8.6, -6, 4.4), (-6, -7.4, 4.7)], 40), .42, 14), *[ror(K([(-8.6, -6, 4.4), q, r], 20), .16, 7) for q, r in (((-7, -4, 4.5), (-5, -3, 4.1)), ((-7.6, -9, 3.9), (-5.4, -10.4, 2.8)))])
    P = punkter(170, ac, ar-1.25, 1.28, lambda p: plan(p) < -.15 and plan(p) > -5.5, 30000); ut_ = rng.permutation(len(P)); kutter = np.cumsum([.48, .2, .17, .06, .09]); navn = ('somatotrope', 'laktotrope', 'kortikotrope', 'tyreotrope', 'gonadotrope'); G_ = {n: [] for n in navn}
    for j, i in enumerate(ut_): G_[navn[min(4, np.searchsorted(kutter, j/len(P)))]].append(kule(P[i], rng.uniform(.56, .68), 14, 10))
    for n in navn: T(b, n, *G_[n])
    # ---------- Kolloidfolliklene ----------
    b = np.array([-60., 1000, 0]); F = [((-5.4, 3.6, 0), 4.6, 1), ((4.8, 4.2, -.6), 4.9, 0), ((-.6, -4.6, .4), 4.4, 1), ((-9.4, -4.8, -1.4), 3.6, 0), ((8, -4.4, -.6), 3.9, 0), ((.6, 11, -2), 3.2, 0), ((-10.2, 10.4, -2.4), 3, 0), ((11.6, 11.2, -2), 3.1, 0)]; ce, ko, ka, cc = [], [], [], []
    for c, r, apen in F:
        c = np.array(c); n = int(r*r*9.5); i = np.arange(n)+.5; t1 = np.arccos(1-2*i/n); ph = np.pi*(1+5**.5)*i; N = np.c_[np.sin(t1)*np.cos(ph), np.cos(t1), np.sin(t1)*np.sin(ph)]; snitt = lambda p: p[..., 2]-c[2]-r*.28
        for q in N:
            p = c+q*(r-.5)
            if apen and snitt(p) > 0: continue
            a, e, n_ = ramme(q); m = kule((0, 0, 0), 1, 12, 8); ce.append((p+m[0]@np.array([a*.62, n_*.52, e*.62]), m[1][:, ::-1]))
        m = kule(c, r-.85, 48, 32)
        if apen: s = snitt(m[0]); m[0][s > 0, 2] = c[2]+r*.28
        ko.append(m)
        for _ in range(4):
            e = enhet(rng.normal(size=3)); u = enhet(np.cross(e, [.2, 1, .3])); w = np.cross(e, u); a = np.linspace(0, 2*np.pi, 90); p = c+(r+.16)*(np.cos(a)[:, None]*u+np.sin(a)[:, None]*w)+.1*np.sin(a*7)[:, None]*e; ok = np.array([all(np.linalg.norm(x-np.array(c2)) > r2+.1 for c2, r2, _ in F if c2 != tuple(c)) for x in p]) & (~(snitt(p) > -.1) if apen else True); k = np.flatnonzero(np.diff(np.r_[0, ok.astype(int), 0])); ka += [ror(p[x:y], .2, 8) for x, y in zip(k[::2], k[1::2]) if y-x > 8]
    for p in ((-.4, 1.3, 2.4), (.2, .4, 2.9), (-4.9, -2.6, 2.6), (3.9, -2.4, 2.8), (-10.2, 2.9, .9), (9.9, .2, 1.4), (-1, 8.2, 1)): cc += [kule(np.array(p)+rng.uniform(-.2, .2, 3), (.78, .7, .7), 14, 10)]
    T(b, 'follikkelceller', *ce); T(b, 'kolloid', *ko); T(b, 'follikkelkapillarer', *ka); T(b, 'c-celler', *cc)
    # ---------- Binyren lag for lag ----------
    b = np.array([0., 1000, 0])+[0, -400, 0]; X0, X1, Z = 7, -7, 4
    T(b, 'binyrekapsel', prisme([(-7.4, 15), (7.4, 15), (7.4, 15.8), (-7.4, 15.8)], -4.4, 4.4, 2, .01)); cel = lambda x, y, z, r, j=.08: kule((x+rng.uniform(-j, j), y+rng.uniform(-j, j), z+rng.uniform(-j, j)), (r, r*.92, r), 11, 8)
    gl = []
    for x in np.arange(-6.2, 6.3, 2.5):
        for z in (-3, -.4, 2.4):
            for q in punkter(12, (x, 13.7, z), (1.1, 1.15, 1.1), .66): gl.append(cel(*q, .42))
    T(b, 'zona-glomerulosa', *gl); xs, zs = np.arange(-6.6, 6.7, 1.1), (-3.5, -2.4, -1.3, .1, 1.2, 2.3, 3.4)
    T(b, 'zona-fasciculata', *[cel(x, y, z, .53, .05) for x in xs for z in zs[3:] for y in np.arange(4.4, 12.3, .98) if z > 2 or abs(x) > 5.4 or y > 11.5])
    T(b, 'zona-reticularis', *[cel(*q, .5) for q in punkter(150, (0, 2.1, 1), (8, 1.9, 4), 1.02, lambda p: abs(p[0]) < 6.9 and abs(p[2]) < 3.9, 20000)])
    T(b, 'binyremarg', *[kule(q, (.78, .7, .75), 13, 9) for q in punkter(110, (0, -4.3, .6), (8.6, 4.6, 4.4), 1.38, lambda p: abs(p[0]) < 6.8 and abs(p[2]) < 3.8 and np.hypot(p[1]+5.6, p[2]-1.4) > 2.3, 26000)])
    T(b, 'sentralvene-binyre', ror(K([(-8.6, -5.6, 1.4), (-3, -5.7, 1.4), (3, -5.5, 1.4), (8.6, -5.6, 1.4)], 50), 1.5, 24, lukk=False))
    T(b, 'sinusoider', *[ror(K([(x, 15, 3.1), (x+.1, 12, 3.75), (x-.1, 8, 3.8), (x+.15, 4, 3.8), (x*.95+.3, 1.4, 3.6), (x*.9, -1.5, 3.6), (x*.88, -4.4, 2.6)], 60), .2, 8) for x in np.arange(-6.05, 6.3, 2.2)], *[ror(K([(-7.6, 16.1, z), (-2, 16.3, z+.3), (3, 16.1, z-.3), (7.6, 16.2, z)], 40), .32, 10) for z in (2.2, -1)])
    # ---------- Den langerhanske øya ----------
    b = np.array([60., 1000, 0]); R1 = np.array([7.4, 6.4, 6]); sn_ = lambda p: p[2]-1.6; P = punkter(520, (0, 0, 0), R1, 1.18, lambda p: sn_(p) < 0 and p[2] > -3.6, 60000); bet, alf, dele = [], [], []
    for p in P: q = np.linalg.norm(p/R1); u = rng.random(); (bet if u < (.93 if q < .66 else .34) else alf if u < .93 else dele).append(kule(p, rng.uniform(.58, .68), 13, 9))
    print('øy', len(bet), len(alf), len(dele)); T(b, 'betaceller', *bet); T(b, 'alfaceller', *alf); T(b, 'deltaceller', *dele)
    T(b, 'oykapillar', *[ror(K(q, 90), .42, 12) for q in ([(-13, 6, 1), (-7, 3.4, 2), (-3.4, 4.4, 2.1), (-.4, 2, 2.2), (3, 3.6, 2.1), (6.6, 1, 2), (12.6, 2.4, 1)], [(-.4, 2, 2.2), (-2.8, -.6, 2.2), (-.6, -3.2, 2.1), (3.2, -2.2, 2.1), (6.6, 1, 2)], [(-7, 3.4, 2), (-5.4, -.6, 2.1), (-2.8, -.6, 2.2)], [(-.6, -3.2, 2.1), (-3, -5.4, 1.6), (-7, -9, 1)])])
    ac_, ga = [], []
    for a in np.radians(np.arange(8, 360, 30)):
        for rr, z in ((1.44, 0),):
            c = np.array([np.cos(a)*R1[0]*rr, np.sin(a)*R1[1]*rr*1.04, rng.uniform(-1, .2)])
            for i in range(26):
                t1 = np.arccos(1-2*(i+.5)/26); ph = np.pi*(1+5**.5)*i; q = np.array([np.sin(t1)*np.cos(ph), np.cos(t1), np.sin(t1)*np.sin(ph)]); ac_.append(kule(c+q*1.3, .82, 11, 8))
    for a in (38, 218): a = np.radians(a); ga.append(ror(K([(np.cos(a)*10.8, np.sin(a)*9.6, 1.6), (np.cos(a)*13.5, np.sin(a)*12, 1.8), (np.cos(a)*16, np.sin(a)*15.4, 1)], 30), np.linspace(.5, .85, 30), 14))
    T(b, 'acini', *ac_); T(b, 'utforselsgang', *ga)
    return U
