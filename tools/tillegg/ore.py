"""Øret. Det ytre øret, trommehinnen, ørebeina, sneglehuset og øretrompeten er fra Z-Anatomy. Øregangen, buegangene, musklene og snittet av sneglehuset er tegnet for dette prosjektet."""
import numpy as np
from .form import EGEN
O = []
def d(id, no, la, region, sub, kind, z, f, p, x='', alt=(), **kw): O.append(dict(id=id, no=no, la=la, region=region, sub=sub, kind=kind, z=z if isinstance(z, list) else [z], f=f, p=p, x=x, alt=list(alt), mid=False, **{**({'valg': EGEN} if str(z).startswith('egen') else {}), **kw}))
S = 'Øremuslingen'; R = 'ytre'; h = lambda *n: ['HUD:'+a for a in n]
d('helix', 'Øremuslingens ytterkant', 'Helix', R, S, 'hud', h('Helix', 'Apex of auricle', 'Auricular tubercle'), 'Ytterkanten av øremuslingen. Øremuslingen samler lyden og hjelper deg å høre hvor den kommer fra.', 'Ytterst, fra øregangen og rundt til øreflippen.', '', ['helix'])
d('antihelix', 'Den indre buen', 'Antihelix', R, S, 'hud2', h('Antihelix', 'Crura of antihelix'), 'En bue som stiver av øremuslingen.', 'Innenfor og parallelt med helix.', 'Mangler buen, blir ørene utstående.', ['antihelix'])
d('concha', 'Ørets grop', 'Concha auriculae', R, S, 'hud3', h('Cavity of concha', 'Concha of auricle', 'Cymba conchae'), 'Leder lyden inn i øregangen.', 'Den dype gropen rundt åpningen av øregangen.', '', ['concha'])
d('tragus', 'Øreknappen', 'Tragus', R, S, 'hud2', h('Tragus'), 'Dekker litt av åpningen til øregangen.', 'Foran øregangen.', 'Gjør det vondt å trykke her, er det ofte betennelse i øregangen.', ['tragus'])
d('antitragus', 'Antitragus', 'Antitragus', R, S, 'hud', h('Antitragus'), 'En liten knott over øreflippen.', 'Rett overfor tragus.')
d('oreflipp', 'Øreflippen', 'Lobulus auriculae', R, S, 'hud3', h('Lobule of auricle'), 'Består av fett og bindevev, uten brusk.', 'Nederst på øremuslingen.', 'Resten av øremuslingen har brusk uten egne blodårer. En blodansamling her må tømmes, ellers blir det «blomkåløre».', ['lobulus auriculae', 'øreflipp'])
S = 'Øregangen'
d('oregangen', 'Øregangen', 'Meatus acusticus externus', R, S, 'gang', 'egen:gang', 'Leder lyden inn til trommehinnen. Lager ørevoks som holder huden ren.', 'Omtrent 2,5 cm lang. Ytre tredel er brusk, resten er bein.', 'Trekk øret opp og bakover for å rette ut gangen når du skal se inn hos voksne.', ['øregang', 'meatus acusticus externus'])
d('trommehinnen', 'Trommehinnen', 'Membrana tympani', R, S, 'tromme', 'Tympanic membrane', 'Svinger når lyden treffer, og setter ørebeina i bevegelse.', 'Innerst i øregangen, skråstilt.', 'Frisk trommehinne er perlegrå med en lysrefleks. Ved mellomørebetennelse blir den rød og buler utover.', ['trommehinne', 'membrana tympani'], fra=[1, .1, .4])
R = 'mellom'; S = 'Ørebeina'; G = [.55, .25, 1]
d('hammeren', 'Hammeren', 'Malleus', R, S, 'bein', 'Malleus', 'Sitter fast i trommehinnen og fører svingningene videre til ambolten.', 'Ytterst av de tre ørebeina.', '', ['malleus', 'hammer'], fra=G)
d('ambolten', 'Ambolten', 'Incus', R, S, 'bein2', 'Incus', 'Kobler hammeren til stigbøylen.', 'I midten.', '', ['incus', 'ambolt'], fra=G)
d('stigboylen', 'Stigbøylen', 'Stapes', R, S, 'bein3', 'Stapes', 'Trykker på det ovale vinduet og lager bølger i væsken i det indre øret.', 'Innerst. Kroppens minste bein.', 'Ved otosklerose vokser den fast, og hørselen blir dårligere.', ['stapes', 'stigbøyle'], fra=G)
S = 'Mellomøret'
d('trommehulen', 'Trommehulen', 'Cavitas tympani', R, S, 'luft', 'egen:hule', 'Et luftfylt rom. Ørebeina forsterker trykket omtrent 20 ganger, slik at lyden kommer over fra luft til væske.', 'Mellom trommehinnen og det indre øret.', 'Står i kontakt med luftcellene i mastoidbeinet, så en betennelse kan spre seg dit.', ['mellomøret', 'cavitas tympani'])
d('oretrompeten', 'Øretrompeten', 'Tuba auditiva', R, S, 'tube', 'Auditory tube', 'Slipper luft inn så trykket blir likt på begge sider av trommehinnen.', 'Fra trommehulen til nesesvelget.', 'Kortere og flatere hos barn, derfor får de oftere mellomørebetennelse. Åpner seg når du svelger eller gjesper.', ['eustachiske rør', 'tuba auditiva', 'det eustakiske rør'])
d('tensor-tympani', 'Trommehinnestrammeren', 'Musculus tensor tympani', R, S, 'muskel', 'egen:tensor', 'Strammer trommehinnen og demper sterke lyder, blant annet når du tygger.', 'I en kanal over øretrompeten, fester på hammeren.', 'Nerve: n. mandibularis (V3).', ['tensor tympani'], fra=G)
d('stapedius', 'Stigbøylemuskelen', 'Musculus stapedius', R, S, 'muskel', 'egen:stapedius', 'Holder igjen stigbøylen ved sterke lyder.', 'Fra bakveggen av trommehulen til stigbøylen. Kroppens minste skjelettmuskel.', 'Nerve: n. facialis (VII). Ved facialislammelse kan lyder oppleves ubehagelig høye.', ['stapedius'], fra=[.8, .2, -.6])
R = 'indre'; S = 'Likevektsorganet'; G = [.9, .35, .5]
d('vestibulum', 'Forgården', 'Vestibulum', R, S, 'labyrint', 'egen:vestibulum', 'Det midterste rommet i det indre øret. Inneholder utriculus og sacculus.', 'Mellom sneglehuset og buegangene.', '', ['vestibylen'], fra=G)
d('utriculus', 'Utriculus', 'Utriculus', R, S, 'hinnesekk', 'egen:utriculus', 'Merker når hodet beveger seg vannrett, og når det heller.', 'I forgården, nærmest buegangene.', 'Små krystaller (otolitter) ligger oppå hårcellene. Løsner de og havner i en buegang, får man krystallsyke.', fra=G)
d('sacculus', 'Sacculus', 'Sacculus', R, S, 'hinnesekk2', 'egen:sacculus', 'Merker bevegelse opp og ned, som i en heis.', 'I forgården, nærmest sneglehuset.', fra=G)
d('buegang-fremre', 'Fremre buegang', 'Canalis semicircularis anterior', R, S, 'bue1', 'egen:bue-a', 'Merker når du nikker.', 'Står på høykant, skrått forover.', '', ['fremre bueganger', 'canalis semicircularis anterior'], fra=G)
d('buegang-bakre', 'Bakre buegang', 'Canalis semicircularis posterior', R, S, 'bue2', 'egen:bue-p', 'Merker når du legger hodet mot skulderen.', 'Står på høykant, skrått bakover.', 'Krystallsyke (BPPV) sitter oftest her. Dix-Hallpikes test påviser den, og Epleys manøver behandler den.', fra=G)
d('buegang-ytre', 'Ytre buegang', 'Canalis semicircularis lateralis', R, S, 'bue3', 'egen:bue-l', 'Merker når du rister på hodet.', 'Ligger nesten vannrett.', '', ['laterale buegang', 'horisontale buegang'], fra=G)
d('ampullene', 'Ampullene', 'Ampullae membranaceae', R, S, 'ampulle', 'egen:ampuller', 'Utvidelser med hårceller som bøyes når væsken i buegangene beveger seg.', 'I enden av hver buegang.', '', ['ampulle'], fra=G)
S = 'Sneglehuset og nervene'
d('sneglehuset', 'Sneglehuset', 'Cochlea', R, S, 'cochlea', 'Cochlea', 'Gjør lydbølger om til nervesignaler. Lyse toner fanges opp nederst, mørke toner i toppen.', 'Foran forgården. Går to og en halv runde.', 'Hårcellene vokser ikke ut igjen. Derfor er hørselstap etter sterk støy varig.', ['cochlea', 'sneglehus'], fra=[.8, .2, .8])
d('nervus-cochlearis', 'Hørselsnerven', 'Nervus cochlearis', R, S, 'nerve', 'Cochlear nerve', 'Fører signaler fra sneglehuset til hjernestammen.', 'Gjennom den indre øregangen.', 'Del av n. vestibulocochlearis (VIII).', ['nervus cochlearis', 'n. cochlearis'], fra=[.3, .5, 1])
d('nervus-vestibularis', 'Balansenerven', 'Nervus vestibularis', R, S, 'nerve2', 'egen:vestnerve', 'Fører signaler fra buegangene og forgården til hjernestammen.', 'Gjennom den indre øregangen.', 'Betennelse (vestibularisnevritt) gir kraftig svimmelhet i dager. Vestibularisschwannom er en godartet svulst her.', ['n. vestibularis'], fra=[.3, .5, 1])
R = 'snegl'; S = 'Sneglehuset på tvers'
def t(id, no, la, kind, f, p, x='', alt=(), **k): d(id, no, la, R, S, kind, 'egen:'+id, f, p, x, alt, **k)
t('scala-vestibuli', 'Øvre gang', 'Scala vestibuli', 'peri', 'Fylt med perilymfe. Her går trykkbølgen inn fra det ovale vinduet.', 'Øverst.', '', ['scala vestibuli'])
t('scala-tympani', 'Nedre gang', 'Scala tympani', 'peri', 'Fylt med perilymfe. Her går trykkbølgen ut mot det runde vinduet.', 'Nederst.', '', ['scala tympani'])
t('ductus-cochlearis', 'Sneglegangen', 'Ductus cochlearis (scala media)', 'endo', 'Fylt med endolymfe, som har mye kalium. Det gir strømmen som hårcellene bruker.', 'I midten, mellom de to andre gangene.', 'For mye endolymfe forbindes med Ménières sykdom: anfall med svimmelhet, øresus og hørselstap.', ['scala media', 'ductus cochlearis'])
t('reissners-membran', 'Reissners membran', 'Membrana vestibularis', 'hinne', 'Tynn hinne som skiller den øvre gangen fra sneglegangen.', 'Over sneglegangen.', '', ['membrana vestibularis'])
t('stria-vascularis', 'Stria vascularis', 'Stria vascularis', 'stria', 'Lager endolymfen.', 'På ytterveggen av sneglegangen.', 'Noen vanndrivende medisiner og antibiotika (aminoglykosider) kan skade det indre øret.')
t('basilarmembranen', 'Basilarmembranen', 'Lamina basilaris', 'basil', 'Svinger på ulike steder for ulike toner.', 'Gulvet i sneglegangen.', 'Stiv og smal nederst (lyse toner), bred og myk i toppen (mørke toner).', ['basilarmembran', 'membrana basilaris'])
t('indre-haarceller', 'De indre hårcellene', 'Cellulae pilosae internae', 'ihc', 'De egentlige sansecellene. Sender nesten alle signalene til hjernen.', 'Én rad innerst.', '', ['indre hårceller'])
t('ytre-haarceller', 'De ytre hårcellene', 'Cellulae pilosae externae', 'ohc', 'Forlenger og forkorter seg i takt med lyden og forsterker den.', 'Tre rader utenfor.', 'Otoakustiske emisjoner, som brukes til hørselstest av nyfødte, kommer fra disse.', ['ytre hårceller'])
t('pilarceller', 'Støttecellene', 'Cellulae sustentaculares', 'stotte', 'Holder hårcellene på plass.', 'Under og mellom hårcellene.', 'Støttecellene og hårcellene utgjør det cortiske organ.', ['det cortiske organ', 'organum spirale'])
t('tektorialmembranen', 'Dekkmembranen', 'Membrana tectoria', 'tekt', 'Hårene på hårcellene bøyes mot denne når basilarmembranen svinger.', 'Over hårcellene.', '', ['membrana tectoria', 'tektorialmembran'])
t('ganglion-spirale', 'Spiralganglion', 'Ganglion spirale cochleae', 'nerve', 'Cellekroppene til hørselsnerven.', 'Inne i beinet i midten av sneglehuset.', 'Et cochleaimplantat stimulerer disse nervecellene direkte.', ['ganglion spirale'])
GRUPPER = {
 'Øremuslingen': dict(la='Auricula', om='Elastisk brusk dekket av hud.', felt=[]),
 'Ørebeina': dict(la='Ossicula auditus', om='Kroppens tre minste bein. Rekkefølgen utenfra og inn er hammer, ambolt og stigbøyle.', felt=[['Rinne og Weber', 'Stemmegaffelprøver som skiller mellom ledningstap og nervetap']]),
 'Likevektsorganet': dict(la='Labyrinthus vestibularis', om='Buegangene merker når hodet dreier, sekkene merker tyngdekraft og fart. Sammen med synet og leddsansen gir de balanse.', felt=[]),
 'Sneglehuset på tvers': dict(la='Cochlea, sectio transversa', om='Et stykke av én omgang, sterkt forstørret. Lydbølgen går opp den øvre gangen og ned den nedre, og får basilarmembranen til å svinge.', felt=[['Hørsel', '20 til 20 000 Hz hos unge']]),
}
STD = dict(tett=3e7, minst=1500, mest=9000, steg=5e-6)
PYNT = [dict(z=['HUD:Fossa antihelica', 'HUD:Triangular fossa', 'HUD:Scapha', 'HUD:Anterior notch of auricle', 'HUD:Intertragic incisure', 'HUD:Posterior auricular groove', 'HUD:Eminentia conchae', 'HUD:Eminentia fossae triangularis', 'HUD:Eminentia scaphae'], mid=False, kind='hud', region='ytre'), dict(z=['Temporal bone'], mid=False, kind='tinning', region='indre'), dict(z=['egen:vegg'], kind='vegg', region='snegl', valg=EGEN)]
def egne(D):
    from .form import kurve, ror, kule, slaa, enhet, ramme, prisme, plate2
    U = {}; mm = lambda m: (np.asarray(m[0])*1e-3, m[1]); ut = lambda k, *m: U.__setitem__('egen:'+k, mm(slaa(m))); K = lambda p, n=40: kurve(np.array(p, float)*1e3, n); v = lambda n: D[n+'.l'][0]*1e3
    tm = v('Tympanic membrane'); tc = tm.mean(0); st = v('Stapes'); ma = v('Malleus'); inn = st[np.argsort(st[:, 0])[:200]].mean(0); ho = st[np.argsort(-st[:, 0])[:200]].mean(0); hals = ma[np.abs(ma[:, 1]-(ma[:, 1].min()+.62*np.ptp(ma[:, 1]))) < .4].mean(0); co = v('Cochlea')
    print('stapes', inn, ho, 'tromme', tc)
    c = K([(71, 1573.5, -5.5), (64, 1574.5, -4.6), (57, 1578, -4.8), tc+[3.4, .4, .2], tc+[1.2, .1, .1]], 50); rr = np.interp(np.linspace(0, 1, 50), [0, .2, .55, .8, 1], [5.2, 4.1, 3.5, 3.9, 4.5]); ut('gang', ror(c, rr, 32, lukk=False), )
    ut('hule', kule((tc+inn)/2+[0, 1.2, -.3], (4.1, 7.2, 5.6), 40, 28))
    a = K([(26, 1583, 9), (33, 1583.3, 5), (41, 1583.2, .8), (43.6, 1582.8, -1.2), hals], 40); ut('tensor', ror(a, np.interp(np.linspace(0, 1, 40), [0, .15, .5, .74, .8, 1], [.5, 1, .95, .6, .28, .25]), 12))
    a = K([(41.8, 1577.5, -13), (42.4, 1578.6, -10.5), ho+[-.9, -.1, -2.6], ho+[-.5, 0, -.3]], 30); ut('stapedius', ror(a, np.interp(np.linspace(0, 1, 30), [0, .2, .55, .7, 1], [.35, .75, .6, .18, .14]), 10))
    V = inn+[-2.4, .2, -1.2]; ut('vestibulum', kule(V, (2.5, 3, 2.9), 32, 22)); U_ = V+[.2, .7, -.8]; ut('utriculus', kule(U_, (1.1, .9, 1.7), 22, 14)); ut('sacculus', kule(V+[-.2, -1.1, 1.1], (.9, .95, 1), 22, 14))
    # Buegangene: hver er tre firedeler av en ring, i hvert sitt plan
    def bue(id, ut_, opp, R_, start, slutt, c0): u, w = enhet(ut_), enhet(np.asarray(opp, float)-enhet(ut_)*(np.asarray(opp, float)@enhet(ut_))); t_ = np.radians(np.linspace(start, slutt, 60)); p = c0+R_*(np.cos(t_)[:, None]*u+np.sin(t_)[:, None]*w); p = K(np.r_[[U_*.75+p[0]*.25], p, [U_*.75+p[-1]*.25]], 90); ut(id, ror(p, .52, 14)); return p
    A = bue('bue-a', (.71, 0, .71), (0, 1, 0), 3.5, -25, 205, U_+[.3, 4, .5]); P = bue('bue-p', (.55, .35, -.76), (0, 1, 0), 3.4, -130, 100, U_+[.7, 1.0, -4.0]); L_ = bue('bue-l', (1, 0, -.35), (.25, .35, .9), 3.1, -125, 125, U_+[3.3, .3, -1.3])
    ut('ampuller', *[kule(q, r, 18, 12) for q, r in ((A[6], (.95, 1, .95)), (P[6], (.95, 1, .95)), (L_[83], (1, .9, 1)))])
    n = D['Cochlear nerve.l'][0]*1e3; o = np.argsort(-n[:, 0]); ends = n[o[-60:]].mean(0); ut('vestnerve', ror(K([V+[-1.6, .8, -.6], (33, 1583, -5), (28, 1582.5, -5.2), ends+[.5, 1.5, -1.5]], 40), 1.0, 12), ror(K([U_+[0, 1, .6], V+[-1.8, 2, -.4], (32, 1583.2, -5)], 20), .5, 9))
    # ---------- Sneglehuset på tvers ----------
    M = np.array([tc[0]-5, tc[1]-95, tc[2]]); T = lambda id, *X: U.__setitem__('egen:'+id, (M+slaa(X)[0]*1e-0*1, slaa(X)[1])) or U.__setitem__('egen:'+id, (U['egen:'+id][0]*1e-3, U['egen:'+id][1]))
    Z0, Z1 = -7, 7; cir = lambda r, a0, a1, n=50, c=(0, 0): np.c_[c[0]+r*np.cos(np.radians(np.linspace(a0, a1, n))), c[1]+r*np.sin(np.radians(np.linspace(a0, a1, n)))]
    br = np.array([(-4.2, .9), (8.2, 8.0)])                              # Reissners membran
    T('vegg', prisme(np.r_[cir(14.5, 0, 180), cir(11.8, 180, 0)], Z0, Z1), prisme(np.r_[cir(14.5, 180, 360), cir(11.8, 360, 180)], Z0, Z1), prisme([(-13, .9), (-4.4, .75), (-3.4, .2), (-4.4, -.55), (-13, -1.3)], Z0, Z1), prisme([(-26, 14.5), (-11, 9.2), (-14.4, 1), (-14.4, -1), (-11, -9.2), (-26, -14.5)], Z0, Z1))
    T('scala-vestibuli', prisme(np.r_[cir(11.5, 42, 174), [(-5, 1.1)], [(-4.2, 1.3)]], Z0+.1, Z1-.25)); T('scala-tympani', prisme(np.r_[cir(11.5, 187, 356), [(-4, -.8)]], Z0+.1, Z1-.25)); T('ductus-cochlearis', prisme(np.r_[[(-3.6, .7), (9.6, .25)], cir(10.2, 5, 44, 10), [(7.9, 7.5), (-3.9, 1.0)]], Z0+.1, Z1-.35))
    T('reissners-membran', prisme(plate2([br[0], (2, 4.6), br[1]], .17), Z0, Z1)); T('stria-vascularis', prisme(np.r_[cir(11.7, 8, 43, 20), cir(10.5, 43, 8, 20)], Z0, Z1), *[ror(np.array([[10.7*np.cos(a), 10.7*np.sin(a), Z1+.15], [10.7*np.cos(a), 10.7*np.sin(a), Z1+.05]]), .28, 10) for a in np.radians((14, 22, 30, 38))])
    T('basilarmembranen', prisme([(-3.5, .2), (11.3, .25), (11.6, 1.1), (11.6, -1.1), (10, -.25), (-3.5, -.2)], Z0, Z1))
    zz = np.arange(-6.3, 6.4, 1.15); X = []
    for z in zz: X += [ror(np.array([[.9, .35, z], [1.9, 3.1, z]]), [.32, .24], 8), ror(np.array([[3.6, .35, z], [2.2, 3.15, z]]), [.32, .24], 8)]
    X += [prisme([(-3.2, .25), (.6, .25), (.1, 1.5), (-.6, 1.9), (-1.9, 1.5)], Z0, Z1)]
    for k in range(3): X += [ror(K([(4.5+1.25*k, .3, z), (4.5+1.25*k, 1.1, z), (4.45+1.2*k, 1.5, z)], 8), [.5, .5, .48, .46, .45, .42, .42, .42], 9) for z in zz]
    X += [prisme([(7.8, .25), (10, .25), (9.3, 1.3), (8.3, 2.1), (7.9, 1.5)], Z0, Z1)]; T('pilarceller', *X)
    hc = lambda x, z, y0, y1, r, v: [ror(K([(x+v, y0, z), (x+v*.5, (y0+y1)/2, z), (x, y1, z)], 10), np.r_[r*.7, np.full(8, r), r*.85], 11)]+[ror(np.array([[x+dx, y1, z+dz], [x+dx*1.05, y1+.55, z+dz]]), .05, 5) for dx, dz in ((-.2, -.2), (-.07, 0), (-.2, .2), (.12, -.15), (.12, .15))]
    T('indre-haarceller', *[m for z in zz for m in hc(.35, z, 1.35, 3.05, .42, -.35)]); T('ytre-haarceller', *[m for k in range(3) for z in zz for m in hc(4.25+1.15*k, z, 1.6, 3.25, .36, .2)])
    T('tektorialmembranen', prisme(plate2([(-4.1, 1.9), (-1.5, 3.4), (2, 4.15), (5, 4.2), (7.2, 3.9)], [.5, 1, 1.05, .9, .35]), Z0, Z1))
    rng = np.random.default_rng(3); X = [kule((-17.5+2.2*rng.uniform(-1, 1), 1.9*rng.uniform(-1, 1), Z1+.1), (.75, .62, .5), 14, 9) for _ in range(13)]+[kule((-17.5+2.2*rng.uniform(-1, 1), 1.9*rng.uniform(-1, 1), z), (.75, .62, .7), 10, 7) for z in zz for _ in range(3)]
    X += [ror(K([(-26, -2.5+y, Z1+.12), (-20, y*.6, Z1+.2), (-15, y*.35, Z1+.15), (-8, y*.15-.1, Z1+.1), (-3.2, .05+y*.1, Z1+.1), (-.9, .7, Z1+.1), (0, 1.3, Z1+.1)], 50), .16, 7) for y in (-1.6, -.6, .5, 1.5)]; T('ganglion-spirale', *X)
    return U
