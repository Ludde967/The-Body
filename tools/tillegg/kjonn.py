"""Kjønnsorganene. Organene i bekkenet er fra Z-Anatomy og fra organsiden (tools/organer_kvinne.py). Den åpne livmoren, eggstokken, testikkelen, sædkanalen og prostata på tvers er tegnet for dette prosjektet."""
import numpy as np
from .form import EGEN
O = []
def d(id, no, la, region, sub, kind, z, f, p, x='', alt=(), mid=True, **kw): O.append(dict(id=id, no=no, la=la, region=region, sub=sub, kind=kind, z=z if isinstance(z, list) else [z], f=f, p=p, x=x, alt=list(alt), mid=mid, **{**({'valg': EGEN} if str(z).startswith('egen') else {}), **kw}))
P_ = lambda id: 'egen:pk-'+id; V_ = dict(valg={}); R = 'kvinne'; S = 'Organene hos kvinnen'
d('livmoren', 'Livmoren', 'Uterus', R, S, 'livmor', P_('livmoren'), 'Her vokser fosteret.', 'Mellom blæren og endetarmen. Heller vanligvis framover.', '', ['uterus'], mikro=[['livmor', 'livmoren']], **V_)
d('livmorhalsen', 'Livmorhalsen', 'Cervix uteri', R, S, 'hals', P_('livmorhalsen'), 'Holder livmoren lukket under svangerskapet og åpner seg ved fødsel.', 'Nederste del av livmoren. Stikker ned i skjeden.', 'Kreft her skyldes nesten alltid HPV. Derfor tas screening og HPV-vaksine.', ['cervix', 'cervix uteri'], **V_)
d('eggstokken', 'Eggstokken', 'Ovarium', R, S, 'egg', P_('eggstokken-v'), 'Modner eggceller og lager østrogen og progesteron.', 'På hver side av livmoren.', 'Kan vri seg rundt stilken (torsjon). Det gir plutselige, sterke smerter.', ['ovarium'], mid=False, mikro=[['eggstokk', 'eggstokken']], **V_)
d('egglederen', 'Egglederen', 'Tuba uterina', R, S, 'leder', P_('egglederen-v'), 'Fører egget til livmoren. Befruktningen skjer her.', 'Fra hjørnet av livmoren og ut til eggstokken.', 'Fester egget seg her, kalles det svangerskap utenfor livmoren. Det kan sprekke og blø livstruende.', ['tuba uterina', 'salpinx'], mid=False, mikro=[['eggleder', 'egglederen']], **V_)
d('eggstokkbandet', 'Eggstokkbåndet', 'Ligamentum ovarii proprium', R, S, 'band', P_('eggstokkbandet-v'), 'Fester eggstokken til livmoren.', 'Mellom eggstokken og livmoren.', '', ['lig. ovarii proprium'], mid=False, **V_)
d('runde-livmorband', 'Det runde livmorbåndet', 'Ligamentum teres uteri', R, S, 'band2', P_('runde-livmorband-v'), 'Holder livmoren bøyd framover.', 'Gjennom lyskekanalen til huden ved siden av skambeinet.', 'Strekkes under svangerskapet og kan gi vondt i lysken.', ['lig. teres uteri'], mid=False, **V_)
d('skjeden', 'Skjeden', 'Vagina', R, S, 'skjede', P_('skjeden'), 'Fødselsveien.', 'Mellom urinrøret og endetarmen.', 'Har surt miljø på grunn av melkesyrebakterier, og det beskytter mot infeksjoner.', ['vagina'], **V_)
R = 'mann'; S = 'Organene hos mannen'
d('testikkelen', 'Testikkelen', 'Testis', R, S, 'test', 'Testis', 'Lager sædceller og testosteron.', 'I pungen, der det er 2 til 4 grader kaldere enn i kroppen.', 'Plutselige sterke smerter hos unge: tenk torsjon. Må opereres innen omtrent 6 timer.', ['testis'], mid=False, mikro=[['testikkel', 'testikkelen']])
d('bitestikkelen', 'Bitestikkelen', 'Epididymis', R, S, 'bit', 'Epididymis', 'Her modnes sædcellene og lagres.', 'Bak på testikkelen.', 'Infeksjon gir smerter som kommer gradvis.', ['epididymis'], mid=False)
d('saedlederen', 'Sædlederen', 'Ductus deferens', R, S, 'sled', 'Ductus deferens', 'Fører sædcellene opp til bekkenet.', 'Gjennom lyskekanalen og over urinlederen.', 'Kuttes ved sterilisering.', ['ductus deferens', 'vas deferens'], mid=False)
d('saedblaeren', 'Sædblæren', 'Glandula vesiculosa', R, S, 'sbl', 'Seminal gland', 'Lager mesteparten av sædvæsken, med fruktose til sædcellene.', 'Bak blæren.', '', ['vesicula seminalis', 'glandula vesiculosa'], mid=False, fra=[.2, .1, -1])
d('utsproytningsgangen', 'Utsprøytningsgangen', 'Ductus ejaculatorius', R, S, 'spr', 'Ejaculatory duct', 'Fører sæden inn i urinrøret.', 'Gjennom prostata.', '', ['ductus ejaculatorius'], mid=False, fra=[.8, .2, -.5])
d('prostata', 'Prostata', 'Prostata', R, S, 'pro', P_('prostata'), 'Lager væske som gjør sæden tynnere.', 'Under blæren, rundt urinrøret. Kjennes gjennom endetarmen.', '', ['blærehalskjertelen'], mikro=[['prostata', 'prostata']], fra=[.6, .2, 1], **V_)
d('urinroret-mann', 'Urinrøret', 'Urethra masculina', R, S, 'ror', 'Urethra', 'Fører både urin og sæd.', 'Gjennom prostata, bekkenbunnen og penis.', '', ['urethra'], fra=[1, .1, .3])
d('svamplegemene', 'Svamplegemene', 'Corpora cavernosa et corpus spongiosum penis', R, S, 'svamp', ['Corpus cavernosum of penis', 'Corpus spongiosum of penis', 'Glans penis'], 'Vev som fylles med blod ved reisning. Det gjør penis stiv.', 'To øverst og ett rundt urinrøret.', 'Reisning styres av parasympatikus (S2 til S4). Reisningsproblemer kan være et tidlig tegn på trange årer.', ['corpus cavernosum', 'corpus spongiosum', 'penis'], fra=[1, .1, .4])
def t(id, no, la, kind, f, p, x='', alt=(), **k): d(id, no, la, R, S, kind, 'egen:'+id, f, p, x, alt, **k)
R = 'livmor'; S = 'Livmoren åpnet'; M = [['livmor', 'livmoren']]
t('endometriet', 'Livmorslimhinnen', 'Endometrium', 'endo', 'Bygges opp hver måned og støtes ut som mensen hvis egget ikke blir befruktet.', 'Innerst.', 'Blødning etter overgangsalderen kan være kreft i livmoren og skal alltid undersøkes.', ['endometrium'], mikro=M)
t('myometriet', 'Muskellaget i livmoren', 'Myometrium', 'myo', 'Trekker seg sammen ved fødsel og mens.', 'I midten, og det tykkeste laget.', 'Muskelknuter (myomer) er vanlige og godartede. Oksytocin får muskelen til å trekke seg sammen.', ['myometrium'])
t('perimetriet', 'Den ytre hinnen', 'Perimetrium', 'peri', 'Glatt hinne som er en del av bukhinnen.', 'Ytterst.', '', ['perimetrium'])
t('livmorhulen', 'Livmorhulen', 'Cavitas uteri', 'hule', 'Her fester egget seg omtrent 6 dager etter befruktningen.', 'Trekantet og flat, mellom for- og bakveggen.', 'Spiral sitter her.', ['cavitas uteri'])
t('livmorhalskanalen', 'Livmorhalskanalen', 'Canalis cervicis uteri', 'kanal', 'Lager slim som er seigt utenom eggløsning.', 'Gjennom livmorhalsen.', 'Celleprøve tas der kjertelepitel går over i plateepitel.', ['canalis cervicis'])
t('skjedehvelvet', 'Skjedehvelvet', 'Fornix vaginae', 'skjede', 'Den øverste delen av skjeden.', 'Rundt livmorhalsen.', '', ['fornix vaginae'])
t('tuba-isthmus', 'Den trange delen av egglederen', 'Isthmus tubae uterinae', 'led1', 'Fører egget inn i livmoren.', 'Nærmest livmoren.', '', ['isthmus tubae uterinae'])
t('tuba-ampulla', 'Den vide delen av egglederen', 'Ampulla tubae uterinae', 'led2', 'Her blir egget vanligvis befruktet.', 'Den lengste delen, ytterst.', 'Vanligste sted for svangerskap utenfor livmoren.', ['ampulla tubae uterinae'])
t('fimbriene', 'Fimbriene', 'Fimbriae tubae uterinae', 'led3', 'Fingre som feier egget inn i egglederen.', 'Ytterst, over eggstokken.', '', ['fimbriae', 'infundibulum'])
t('eggstokk-og-band', 'Eggstokkene med bånd', 'Ovarium et ligamentum ovarii proprium', 'egg', 'Holdes på plass av bånd til livmoren og bekkenveggen.', 'Under egglederne.', 'Åren til eggstokken går i båndet ut til bekkenveggen.')
t('brede-livmorband', 'Det brede livmorbåndet', 'Ligamentum latum uteri', 'latum', 'Fold av bukhinnen som dekker livmoren og egglederne.', 'Fra livmoren og ut til bekkenveggen.', 'Urinlederen går under livmorarterien her: «vann under broen». Kirurgen må passe på den.', ['lig. latum uteri'])
R = 'eggstokk'; S = 'Eggstokken åpnet'
t('eggstokkbark', 'Eggstokkbarken', 'Cortex ovarii', 'strom', 'Her ligger alle eggcellene.', 'Ytterst.', 'Antallet er omtrent 1 til 2 millioner ved fødsel, 400 000 i puberteten og nesten null ved overgangsalderen.', ['cortex ovarii'])
t('primordialfollikler', 'Hvilende follikler', 'Folliculi ovarici primordiales', 'f1', 'Eggceller som venter, noen i over 40 år.', 'Rett under overflaten.', '', ['primordialfollikkel'])
t('primarfollikkel', 'Primærfollikkel', 'Folliculus ovaricus primarius', 'f2', 'Cellene rundt egget begynner å vokse.', 'I barken.', '', ['primærfollikkel'])
t('sekundarfollikkel', 'Sekundærfollikkel', 'Folliculus ovaricus secundarius', 'f3', 'Får flere lag celler og begynner å lage østrogen under påvirkning av FSH.', 'I barken.', '', ['sekundærfollikkel'])
t('moden-follikkel', 'Moden follikkel', 'Folliculus ovaricus tertiarius', 'f4', 'Et væskefylt hulrom med egget på en liten haug. Omtrent 2 cm før eggløsning.', 'Buler ut på overflaten.', 'Høyt østrogen utløser LH-toppen, og egget løsner omtrent 36 timer senere.', ['graafsk follikkel', 'tertiærfollikkel'])
t('eggcellen', 'Eggcellen', 'Ovocytus', 'oo', 'Den største cellen i kroppen, 0,1 mm.', 'Inne i hver follikkel.', 'Fullfører delingen (meiose II) bare hvis den blir befruktet.', ['oocytt', 'ovocytus'])
t('egglosning', 'Eggløsningen', 'Ovulatio', 'f5', 'Follikkelen sprekker, og egget slippes ut med celler rundt seg.', 'På overflaten, omtrent 14 dager før neste mens.', 'Kan gi en kort smerte på den ene siden.', ['ovulasjon'])
t('det-gule-legemet', 'Det gule legemet', 'Corpus luteum', 'gul', 'Lager progesteron, så slimhinnen er klar for et befruktet egg.', 'Det som er igjen av follikkelen.', 'Lever i 14 dager. Ved svangerskap holder hCG det i live. Det er hCG en graviditetstest måler.', ['corpus luteum', 'gult legeme'])
t('det-hvite-legemet', 'Det hvite legemet', 'Corpus albicans', 'hvit', 'Arret etter et gammelt gult legeme.', 'I barken.', '', ['corpus albicans', 'hvitt legeme'])
t('eggstokkmarg', 'Eggstokkmargen', 'Medulla ovarii', 'margen', 'Årer og nerver til eggstokken.', 'I midten.', '', ['medulla ovarii'])
R = 'testikkel'; S = 'Testikkelen åpnet'
t('tunica-albuginea', 'Den hvite kapselen', 'Tunica albuginea', 'kaps', 'Holder testikkelen samlet.', 'Ytterst. Sender skillevegger innover.', '', ['tunica albuginea'])
t('saedkanaler', 'Sædkanalene', 'Tubuli seminiferi contorti', 'tub', 'Her lages sædcellene, omtrent 100 millioner i døgnet.', 'I små rom (lobuli). Til sammen flere hundre meter.', '', ['tubuli seminiferi'], mikro=[['testikkel', 'testikkelen']])
t('skillevegger', 'Skilleveggene', 'Septula testis', 'sept', 'Deler testikkelen i omtrent 250 rom.', 'Fra kapselen og inn til nettet bak.', '', ['septula testis'])
t('rete-testis', 'Testikkelnettet', 'Rete testis', 'rete', 'Samler sædcellene fra alle kanalene.', 'Bak i testikkelen.', '', ['rete testis'])
t('utforende-kanaler', 'De utførende kanalene', 'Ductuli efferentes', 'eff', 'Fører sædcellene til bitestikkelen.', 'Øverst, fra testikkelnettet.', '', ['ductuli efferentes'])
t('bitestikkelgangen', 'Bitestikkelgangen', 'Ductus epididymidis', 'bit', 'Sædcellene bruker omtrent 12 dager her og lærer å svømme.', 'Hode, kropp og hale. Seks meter gang krøllet sammen.', '', ['ductus epididymidis', 'bitestikkelen'])
t('saedleder-start', 'Starten av sædlederen', 'Ductus deferens', 'sled', 'Har tykk muskelvegg.', 'Fra halen av bitestikkelen og oppover.')
t('testikkelarer', 'Årene til testikkelen', 'Arteria testicularis et plexus pampiniformis', 'arter', 'Venene ligger som et nett rundt arterien og kjøler ned blodet.', 'I sædstrengen.', 'Utvidede vener (varicocele) kjennes som en pose med mark, oftest på venstre side.', ['plexus pampiniformis', 'a. testicularis'])
R = 'saedkanal'; S = 'Sædkanalen på tvers'
t('kanalvegg', 'Veggen i kanalen', 'Lamina basalis et cellulae myoideae', 'vegg', 'Trekker seg sammen og skyver sædcellene videre.', 'Ytterst.')
t('sertoliceller', 'Sertolicellene', 'Epitheliocyti sustentantes', 'sert', 'Gir næring til sædcellene, og lager inhibin.', 'Går gjennom hele veggen, fra ytterst til innerst.', 'Danner blod-testikkel-barrieren, som skjuler sædcellene for immunforsvaret. Styres av FSH.', ['sertolicelle'])
t('spermatogonier', 'Spermatogoniene', 'Spermatogonia', 's1', 'Stamcellene. Deler seg hele livet.', 'Ytterst.', '', ['spermatogonium'])
t('spermatocytter', 'Spermatocyttene', 'Spermatocyti', 's2', 'Halverer antallet kromosomer fra 46 til 23 (meiose).', 'Lenger inn.', '', ['spermatocytt'])
t('spermatider', 'Spermatidene', 'Spermatidia', 's3', 'Runde celler som får hale.', 'Nær hulrommet.', '', ['spermatid'])
t('saedceller', 'Sædcellene', 'Spermatozoa', 's4', 'Svømmer til egget med halen.', 'I hulrommet i midten.', 'Hele prosessen tar omtrent 74 dager.', ['spermatozo', 'spermatozoon'])
t('leydigceller', 'Leydigcellene', 'Endocrinocyti interstitiales', 'leyd', 'Lager testosteron.', 'Utenfor kanalene, ved blodårene.', 'Styres av LH. Anabole steroider slår av LH, så testiklene krymper.', ['leydigcelle'])
t('kapillarer-testikkel', 'Kapillærene', 'Vasa capillaria', 'arter', 'Fører testosteronet ut i kroppen.', 'Mellom kanalene.')
R = 'prostatasnitt'; S = 'Prostata på tvers'
t('perifer-sone', 'Ytre sone', 'Zona peripherica', 'pz', 'Den største sonen, omtrent 70 prosent.', 'Bak og på sidene, mot endetarmen.', 'De fleste krefttilfellene starter her. Derfor kan de kjennes med en finger i endetarmen.', ['perifer sone'], mikro=[['prostata', 'prostata']])
t('sentral-sone', 'Sentral sone', 'Zona centralis', 'cz', 'Rundt utsprøytningsgangene.', 'Øverst og bak.', '', ['sentralsone'])
t('overgangssone', 'Overgangssonen', 'Zona transitionalis', 'tz', 'Vokser med alderen.', 'Rundt urinrøret.', 'Her sitter godartet forstørret prostata (BPH), som gir svak stråle og hyppig vannlating.', ['transisjonssone', 'zona transitionalis'])
t('fremre-stroma', 'Fremre muskelplate', 'Stroma fibromusculare anterius', 'afs', 'Muskel og bindevev uten kjertler.', 'Foran.')
t('prostata-urinror', 'Urinrøret gjennom prostata', 'Pars prostatica urethrae', 'ror', 'Har en liten haug der utsprøytningsgangene munner ut.', 'Midt i prostata.', '', ['pars prostatica'])
t('utsproytningsganger-snitt', 'Utsprøytningsgangene', 'Ductus ejaculatorii', 'spr', 'Fører sæden inn i urinrøret.', 'Skrått gjennom den sentrale sonen.')
t('nerve-kar-bunt', 'Nerve- og karbuntene', 'Fasciculus neurovascularis', 'nerv', 'Nervene som gir reisning.', 'Bak på hver side.', 'Kan skades ved operasjon for prostatakreft.', ['nervus cavernosus'])
GRUPPER = {
 'Organene hos kvinnen': dict(la='Organa genitalia feminina interna', om='De indre kjønnsorganene, sett forfra i bekkenet.', felt=[]),
 'Organene hos mannen': dict(la='Organa genitalia masculina', om='Veien for sædcellene er testikkel, bitestikkel, sædleder, utsprøytningsgang og urinrør.', felt=[]),
 'Livmoren åpnet': dict(la='Uterus apertus', om='Forveggen er tatt bort, så du ser lagene og hulrommet.', felt=[['Størrelse', 'Omtrent 7,5 cm lang, som en pære']]),
 'Eggstokken åpnet': dict(la='Ovarium apertum', om='Alle stadiene er vist samtidig, i rekkefølge mot klokken. I virkeligheten modnes oftest bare ett egg hver måned.', felt=[]),
 'Testikkelen åpnet': dict(la='Testis apertus', om='Den ene siden av kapselen er tatt bort.', felt=[]),
 'Sædkanalen på tvers': dict(la='Tubulus seminiferus contortus', om='Cellene modnes på vei fra veggen og inn mot hulrommet.', felt=[]),
 'Prostata på tvers': dict(la='Prostata, sectio transversa', om='Sett nedenfra og opp, med forsiden øverst.', felt=[]),
}
STD = dict(tett=1.5e6, minst=500, mest=7000, steg=3e-5)
PYNT = [dict(z=['egen:pk-urinblaeren-F'], kind='blare', region='kvinne'), dict(z=['egen:pk-endetarmen-F'], kind='tarm', region='kvinne'), dict(z=['egen:pk-urinblaeren'], kind='blare', region='mann'), dict(z=['egen:pk-endetarmen'], kind='tarm', region='mann')]
def egne(D):
    from .form import kurve, ror, kule, slaa, enhet, prisme, ramme, dreid, klipp, bue, plate2
    import json, os, nettpakke
    from shapely.geometry import Polygon, Point
    U = {}; ut = lambda k, m: U.__setitem__('egen:'+k, m); rng = np.random.default_rng(8); K = lambda p, n=40: kurve(np.array(p, float), n, False); R0 = os.path.join(os.path.dirname(__file__), '../..'); f_ = json.load(open(R0+'/organs.json'))['filer']['bekken']
    for k, m in nettpakke.les(f"{R0}/{f_['fil']}", f_['nett']).items(): ut('pk-'+k, m[:2])
    def T(b, id, *X): a, g = slaa(X); ut(id, ((a+b)*1e-3, g))
    def flat(m, k): return m[0]*[1, 1, k], m[1]
    A = (np.array([0, 0, 1.]), np.array([1., 0, 0]), np.array([0, 1., 0]))   # dreies rundt y, vinkel 0 er mot deg
    halv = dict(a0=90, a1=270, n=60, luft=.02)
    # ---------- Livmoren åpnet (bakre halvdel, flat forfra og bak) ----------
    b = np.array([-150., 800, 0]); ytre = K([(.01, 38, 0), (12, 36.5, 0), (20.5, 29, 0), (20, 18, 0), (14.5, 4, 0), (11, -7, 0), (10.5, -13, 0), (11.6, -21, 0), (11.5, -29, 0), (8, -33.5, 0), (3.2, -34, 0)], 120)[:, :2]; hul = K([(.01, 21.5, 0), (5, 22.4, 0), (11.2, 24.2, 0), (9.4, 18, 0), (5.4, 6, 0), (2.4, -5, 0), (1.5, -9, 0)], 70)[:, :2]; kan = K([(1.5, -9, 0), (1.3, -13, 0), (2.8, -21, 0), (2.7, -27, 0), (1.5, -34, 0)], 40)[:, :2]
    def off(c, d_): t_ = np.gradient(c, axis=0); t_ /= np.linalg.norm(t_, axis=1)[:, None]; n_ = np.c_[-t_[:, 1], t_[:, 0]]; q = c+n_*d_; q[:, 0] = np.maximum(q[:, 0], .01); return q
    ring = lambda u_, i_: np.r_[u_, i_[::-1]]
    F = .62; iy = off(ytre, -1.0) if off(ytre, -1.0)[:, 0].max() < ytre[:, 0].max() else off(ytre, 1.0); eh = off(hul, 2.7) if off(hul, 2.7)[20, 1] > hul[20, 1] else off(hul, -2.7); w_ = np.linspace(1, .35, 70)[:, None]; eh = hul+(eh-hul)*w_; iy[0, 0] = eh[0, 0] = .01; kk = np.r_[eh, kan[1:]]
    sp_ = lambda m, x0=0: flat(m, F); q = ytre[:, 1] > -12
    T(b, 'perimetriet', sp_(dreid(ring(ytre[q], iy[q]), (0, 0, 0), A, **halv))); T(b, 'myometriet', sp_(dreid(ring(iy, kk), (0, 0, 0), A, **halv))); T(b, 'endometriet', sp_(dreid(ring(eh, hul), (0, 0, .3), A, **halv)))
    kin = np.maximum(kan-[1.1, 0], .05); T(b, 'livmorhalskanalen', sp_(dreid(ring(kan, kin), (0, 0, .3), A, **halv)), *[ror(K([(s*.3, y, -1.2), (s*1.3, y+1, -.9), (s*2.3, y+2.2, -.2)], 10), .22, 6) for y in np.arange(-30, -14, 2.1) for s in (-1, 1)])
    T(b, 'livmorhulen', prisme(np.r_[hul*[.9, 1]+[0, -.3], (hul*[-.9, 1]+[0, -.3])[::-1]], -2.6, -1.7, 2, .01))
    ve = K([(12.2, -28, 0), (15, -24.5, 0), (17.6, -26, 0), (17.5, -36, 0), (16, -50, 0)], 60)[:, :2]; vi = off(ve, 1.7); vi = vi if vi[-1, 0] < ve[-1, 0] else off(ve, -1.7); T(b, 'skjedehvelvet', sp_(dreid(ring(ve, vi), (0, 0, 0), A, **halv)))
    tu = lambda s: K([(s*17, 31, -1), (s*26, 34, -1), (s*38, 35.5, 0), (s*50, 33, 1.5), (s*59, 24, 2.5), (s*58, 14, 3.5), (s*52, 9.5, 4)], 120)
    r_ = np.interp(np.linspace(0, 1, 120), [0, .3, .42, .8, 1], [1.5, 1.5, 2.8, 3.4, 3.2]); T(b, 'tuba-isthmus', *[ror(tu(s)[:44], r_[:44], 20) for s in (-1, 1)]); T(b, 'tuba-ampulla', *[ror(tu(s)[43:], r_[43:]+.12*np.sin(np.arange(77)*.8), 22, lukk=False) for s in (-1, 1)])
    fi = []
    for s in (-1, 1):
        e = tu(s)[-1]; dr = enhet(tu(s)[-1]-tu(s)[-4]); u, w, _ = ramme(dr)
        for a in np.radians(np.arange(0, 360, 24)): v = np.cos(a)*u+np.sin(a)*w; L = rng.uniform(5, 8); fi.append(ror(K([e+v*2.9-dr*1, e+v*3.9+dr*1.5, e+v*(4.6+rng.uniform(-.4, .6))+dr*L*.6+rng.uniform(-.5, .5, 3), e+v*(3.9+rng.uniform(-.6, 1))+dr*L], 22), np.interp(np.linspace(0, 1, 22), [0, .5, 1], [.75, .62, .3]), 9))
    T(b, 'fimbriene', *fi); T(b, 'eggstokk-og-band', *[m for s in (-1, 1) for m in (kule((s*41, 15, 2), (10.5, 5.8, 5), 34, 22), ror(K([(s*18.5, 24, 0), (s*25, 20, 1), (s*32, 16.5, 2)], 24), 1.1, 12), ror(K([(s*50, 16.5, 1.5), (s*60, 21, -2), (s*72, 31, -5)], 30), np.linspace(1.2, 1.7, 30), 12))])
    bl = []
    for s in (-1, 1):
        q = np.r_[tu(s)[2:90, :2]-[0, 1.6], [(s*66, 10), (s*62, -12), (s*44, -22), (s*26, -21), (s*12, -14), (s*13, -2), (s*18.5, 14), (s*19, 24)]]; bl.append(prisme(q, -3.6, -3.1, 2, .01))
    T(b, 'brede-livmorband', *bl)
    # ---------- Eggstokken åpnet ----------
    b = np.array([-50., 800, 0]); E1 = np.array([17., 11, 8]); ska = kule((0, 0, 0), E1, 72, 46)
    def kutt(m, s): s = np.where(np.abs(s) < 1e-9, 1e-9, s); return None if (s > 0).all() else m if (s < 0).all() else klipp(*m, s)
    el = lambda a, k=1.: np.c_[E1[0]*k*np.cos(a), E1[1]*k*np.sin(a)]; th = np.linspace(0, 2*np.pi, 121)[:-1]; ring_ = Polygon(el(th, .999)); marg = Polygon(el(th, .42)+[2, .3]); fol = {}
    st = dict(primordial=(200, .9), ); pos = lambda g, k: el(np.radians([g]), k)[0]
    prim = [pos(g, rng.uniform(.86, .93)) for g in np.arange(196, 262, 5.5)]; pf = pos(276, .76); sf = pos(310, .68); gf = pos(24, .62)+[1.0, .6]; gr = 4.9; gl = pos(118, .6); cl = 4.1; ca = pos(168, .7); ov = pos(74, .72)
    def skaal(c, r, t_, d_=.82, n=44):                                     # halvkule som ligger i snittflaten og er åpen mot deg
        a = np.radians(np.linspace(90, 180, 24)); u_ = np.c_[r*np.sin(a), r*np.cos(a)]; i_ = np.c_[(r-t_)*np.sin(a), (r-t_)*np.cos(a)]; u_[:, 0] = np.maximum(u_[:, 0], .01); i_[:, 0] = np.maximum(i_[:, 0], .01); return dreid(np.r_[u_, i_[::-1]], (c[0], c[1], .12), (np.array([1., 0, 0]), np.array([0, 1., 0]), np.array([0, 0, 1.])), 0, 360, n)
    hull = [Point(*pf).buffer(1.15), Point(*sf).buffer(2.3), Point(*gf).buffer(gr), Point(*gl).buffer(cl), Point(*ov).buffer(2.6), Point(*ca).buffer(2)]; flate = ring_.difference(marg)
    for h in hull: flate = flate.difference(h)
    flate = flate.buffer(0); import trimesh
    w, f = trimesh.creation.triangulate_polygon(max(getattr(flate, 'geoms', [flate]), key=lambda g: g.area), engine='earcut'); L = np.r_[w[f[:, 1]]-w[f[:, 0]]]; z = (w[f[:, 1], 0]-w[f[:, 0], 0])*(w[f[:, 2], 1]-w[f[:, 0], 1])-(w[f[:, 1], 1]-w[f[:, 0], 1])*(w[f[:, 2], 0]-w[f[:, 0], 0]); f = f.copy(); f[z < 0] = f[z < 0][:, ::-1]
    bak = kutt(ska, ska[0][:, 2]); T(b, 'eggstokkbark', bak, (np.c_[w, np.full(len(w), .01)], f)); mq = np.array(marg.exterior.coords); T(b, 'eggstokkmarg', prisme(mq, -3, .25, 2, .01), *[ror(K([(-2+dx, dy, .4), (3+dx, dy+1, .7), (7, dy*.5-.9, .6), (18.5, dy*.5-4.6, .4)], 30), .42, 10) for dx, dy in ((0, 2), (-.5, -1.8), (1, .2))])
    celler = lambda c, r, r2, n, z=.15: [kule((c[0]+r*np.cos(a), c[1]+r*np.sin(a), z), r2, 9, 6) for a in np.linspace(0, 2*np.pi, n, endpoint=False)]; oo = []
    T(b, 'primordialfollikler', *[m for p in prim for m in (kule((*p, .1), .56, 12, 8), *celler(p, .6, .17, 9))]); oo += [kule((*p, .42), .36, 12, 8) for p in prim]
    T(b, 'primarfollikkel', *celler(pf, 1.0, .3, 16), skaal(pf, 1.2, .25)); oo.append(kule((*pf, .1), .66, 18, 12))
    T(b, 'sekundarfollikkel', *celler(sf, 1.9, .32, 28), *celler(sf, 1.4, .3, 20), *celler(sf, 1.0, .26, 15), skaal(sf, 2.4, .3)); oo.append(kule((*sf, .15), .74, 20, 13))
    cu = gf+np.array([-gr+2.1, -.4]); T(b, 'moden-follikkel', skaal(gf, gr, .55), *celler(gf, gr-.3, .34, 70), *celler(gf, gr-.85, .3, 62), *[kule((cu[0]+1.5*np.sqrt(rng.random())*np.cos(a), cu[1]+1.5*np.sqrt(rng.random())*np.sin(a), rng.uniform(-.6, .1)), .34, 9, 6) for a in rng.uniform(0, 6.28, 60)], *celler(cu, 1.0, .26, 16, .5)); oo.append(kule((*cu, .5), .8, 22, 14))
    uo = el(np.radians([74]), 1.0)[0]; ur = enhet([*uo, 0])[:2]; eg = uo+ur*4.6; T(b, 'egglosning', skaal(ov, 2.7, .5), *celler(ov, 2.45, .3, 34), *[kule((*(uo+ur*t_+rng.uniform(-.5, .5, 2)), rng.uniform(-.3, .6)), .25, 8, 6) for t_ in np.linspace(-.6, 3.2, 14)], *celler(eg, 1.15, .3, 18), *celler(eg, 1.15, .28, 14, .7), *celler(eg, .8, .26, 10, -.7)); oo.append(kule((*eg, .2), .82, 22, 14)); T(b, 'eggcellen', *oo)
    a = np.linspace(0, 2*np.pi, 181)[:-1]; gq = np.c_[gl[0]+(cl-.25+.3*np.sin(a*9))*np.cos(a), gl[1]+(cl-.25+.3*np.sin(a*9))*np.sin(a)]; iq = np.c_[gl[0]+(1.5+.55*np.sin(a*9))*np.cos(a), gl[1]+(1.5+.55*np.sin(a*9))*np.sin(a)]
    T(b, 'det-gule-legemet', skaal(gl, cl, .5), prisme(gq, -1.2, .3, 2, .01), *[kule((gl[0]+r*np.cos(t_), gl[1]+r*np.sin(t_), .36), (.42, .42, .25), 10, 6) for r in (1.9, 2.6, 3.3) for t_ in np.linspace(0, 6.28, int(r*6.5), endpoint=False)]); T(b, 'det-hvite-legemet', prisme(np.c_[ca[0]+(1.75+.25*np.sin(a*5))*np.cos(a), ca[1]+(1.4+.25*np.sin(a*5))*np.sin(a)], -1, .25, 2, .01))
    # ---------- Testikkelen åpnet (sett fra siden; bitestikkelen til høyre) ----------
    b = np.array([50., 800, 0]); E2 = np.array([11.5, 17, 10.5]); m1, m2 = kule((0, 0, 0), E2, 64, 46), kule((0, 0, 0), E2-.7, 64, 46); s = lambda m: kutt(m, m[0][:, 2]+.5); kant = prisme(np.r_[np.c_[E2[0]*np.cos(th), E2[1]*np.sin(th)]], -.9, -.5, 2, .005)
    T(b, 'tunica-albuginea', s(m1), s((m2[0], m2[1][:, ::-1])), *[ror(np.c_[(E2[0]-.35)*np.cos(t_), (E2[1]-.35)*np.sin(t_), np.full(len(t_), -.5)], .42, 8) for t_ in (np.linspace(0, 2*np.pi, 140),)])
    hi = np.array([8.6, 2.0, 0]); gv = np.radians(np.linspace(52, 318, 9)); rk = lambda a: 1/np.sqrt((np.cos(a)/(E2[0]-1.2))**2+(np.sin(a)/(E2[1]-1.2))**2); sep, tb = [], []
    yt = lambda a: np.array([rk(a)*np.cos(a), rk(a)*np.sin(a), 0])
    for a in gv: p, q = hi+[-1.6, 0, 0], yt(a); p = p+(q-p)*.12; n_ = enhet(np.cross(q-p, [0, 0, 1])); sep.append(prisme(np.array([(p-n_*.16)[:2], (q-n_*.22)[:2], (q+n_*.22)[:2], (p+n_*.16)[:2]]), -6, .2, 2, .01))
    for a0, a1 in zip(gv[:-1], gv[1:]):
        for lag in (-.2, -2.4):
            P = []; n = 30
            for i, k in enumerate(np.linspace(.97, .3, n)):
                f0 = .16 if i % 2 else .84; a = a0+(a1-a0)*(f0+rng.uniform(-.05, .05)); o = hi+[-1.6, 0, 0]; e = yt(a)-o; P.append(o+e*(k-.03)+[0, 0, lag+rng.uniform(-.45, .45)])
            P.append(hi+[-1.9, rng.uniform(-3, 3), lag*.4]); tb.append(ror(K(P, 420), .52, 9))
    T(b, 'skillevegger', *sep); T(b, 'saedkanaler', *tb)
    T(b, 'rete-testis', *[ror(K([hi+[-2.4+rng.uniform(-.6, .6), y, rng.uniform(-1, .7)], hi+[-1.2, y+1.2+rng.uniform(-.6, .6), rng.uniform(-.8, .7)], hi+[-.1, y+2.3, rng.uniform(-.5, .6)], hi+[-1.1, y+3.4, rng.uniform(-.5, .6)]], 24), .36, 8) for y in np.arange(-7, 5.5, 1.1)])
    ho = np.array([6.6, 18.6, .4]); T(b, 'utforende-kanaler', *[ror(K([hi+[-.4, 5+i*.5, .5], (8.6-i*.5, 11+i*.5, .9), (8.6-i*.7+.9*np.sin(i), 14.2, 1.1+.3*(i % 2)), ho+[1.4-i*.7, -1, .8]], 40), .42, 9) for i in range(5)])
    vei = K([(1.6, 20.2, .2), (5.4, 20.6, .4), (9.6, 18.6, .3), (12.4, 13, 0), (13.8, 6, -.2), (13.9, -2, -.2), (12.8, -9, 0), (10.2, -15, .2), (6.2, -18.9, .3)], 400); br = np.interp(np.linspace(0, 1, 400), [0, .12, .25, .5, .75, .9, 1], [2.6, 3.1, 2.3, 1.15, 1.25, 1.9, 1.5]); tg = np.gradient(vei, axis=0); tg /= np.linalg.norm(tg, axis=1)[:, None]; nn = np.cross(tg, [0, 0, 1.]); i = np.arange(400)
    sl = vei+nn*(br*np.sin(i*1.05))[:, None]+np.array([0, 0, 1.])*(br*.55*np.cos(i*.53))[:, None]; T(b, 'bitestikkelgangen', ror(kurve(sl, 1800, False), .44, 8), ror(vei, br*.72, 18))
    T(b, 'saedleder-start', ror(K([(6.2, -18.9, .3), (9.5, -20.4, 0), (14, -17, -.6), (16.4, -8, -1), (16.9, 4, -1), (16, 18, -.6), (14.4, 32, 0)], 90), np.linspace(1.0, 1.35, 90), 18)); aa = K([(9.6, 33, -1.4), (10.4, 24, -1.8), (10.8, 16, -2), (9.6, 9, -1.4), (8.2, 3, -1)], 60); T(b, 'testikkelarer', ror(aa, .62, 12), *[ror(aa[:46]+np.c_[1.35*np.cos(np.arange(46)*.22+o), np.zeros(46), 1.35*np.sin(np.arange(46)*.22+o)], .42, 9) for o in np.arange(6)*np.pi/3])
    # ---------- Sædkanalen på tvers ----------
    b = np.array([150., 800, 0]); Z = (-4.5, 4.5); sirk = lambda r, n=120: np.c_[r*np.cos(np.linspace(0, 2*np.pi, n)), r*np.sin(np.linspace(0, 2*np.pi, n))]; pr = np.array([(10.5, Z[0]), (11.1, Z[0]), (11.1, Z[1]), (10.5, Z[1])]); Rz = (np.array([1., 0, 0]), np.array([0, 1., 0]), np.array([0, 0, 1.])); T(b, 'kanalvegg', dreid(pr, (0, 0, 0), Rz, 0, 360, 90), *[kule((11.2*np.cos(a), 11.2*np.sin(a), z), (.5, .5, 1.2), 10, 7) for a in np.radians(np.arange(10, 370, 30)) for z in (-1.5, 3)])
    pk = lambda r, a, z=0.: np.array([r*np.cos(a), r*np.sin(a), z]); se, g1, g2, g3, g4 = [], [], [], [], []; N = 10
    for j in range(N):
        a = j*2*np.pi/N
        for z in (-3.1, 0, 3.1): u = enhet(pk(1, a)); w = np.array([-u[1], u[0], 0]); se += [ror(K([pk(10.4, a, z), pk(9.4, a, z), pk(7.6, a+.03, z), pk(5.6, a-.03, z), pk(4.1, a, z)], 40), np.interp(np.linspace(0, 1, 40), [0, .12, .3, .65, 1], [1.25, 1.15, .62, .5, .7]), 14), kule(pk(9.25, a, z+.35), (.55, .55, .95), 12, 8)]
        for z in np.arange(-3.9, 4.2, 1.55):
            for k in (.27, .5, .73): g1.append(kule(pk(9.55, a+k*2*np.pi/N, z+rng.uniform(-.1, .1)), .72, 13, 9))
            for k in (.32, .68): g2.append(kule(pk(7.85+rng.uniform(-.1, .1), a+k*2*np.pi/N, z), .84, 14, 10))
            for k in (.25, .5, .75): g3.append(kule(pk(6.15+rng.uniform(-.15, .15), a+k*2*np.pi/N, z+.3), .5, 11, 8))
        for z in np.arange(-3.6, 4.6, 1.3):
            for k in (-.16, 0, .16, .42): q = a+k*2*np.pi/N+rng.uniform(-.03, .03); g4 += [kule(pk(4.55, q, z), (.3, .3, .2), 9, 6), ror(K([pk(4.4, q, z), pk(3.6, q+.06, z+.2), pk(2.7, q-.06, z+.5), pk(1.7, q+.12, z+.9)], 18), np.linspace(.13, .035, 18), 6)]
    T(b, 'sertoliceller', *se); T(b, 'spermatogonier', *g1); T(b, 'spermatocytter', *g2); T(b, 'spermatider', *g3); T(b, 'saedceller', *g4)
    kp = [K([(-16, -9.5, 0), (-11.6, -9, .5), (-10.4, -11.4, .6), (-7, -14.6, .3)], 40), K([(9, 14, .2), (11.4, 10.4, .6), (14.6, 7.6, .2)], 40)]; T(b, 'kapillarer-testikkel', *[ror(k, .85, 16) for k in kp]); ley = []
    for c, n in (((-10.6, -8.9), 0), ((11.1, 10.8), 0)):
        for _ in range(900):
            p = np.array([c[0]+rng.uniform(-4.5, 4.5), c[1]+rng.uniform(-4.5, 4.5), rng.uniform(-3.5, 3.5)])
            if np.hypot(p[0], p[1]) > 12.3 and all(np.linalg.norm(p-x) > 1.75 for x in ley) and min(np.linalg.norm(k-p, axis=1).min() for k in kp) > 1.75: ley.append(p)
    T(b, 'leydigceller', *[kule(p, (1, .92, .95), 14, 10) for p in ley])
    # ---------- Prostata på tvers ----------
    b = np.array([250., 800, 0]); H = 7; kn = lambda P, n=120: K(np.r_[P, P[:1]], n)[:-1, :2]; om = Polygon(kn(np.array([(0, 14, 0), (11, 12.5, 0), (20, 4, 0), (20.5, -6, 0), (13, -14, 0), (0, -12.4, 0), (-13, -14, 0), (-20.5, -6, 0), (-20, 4, 0), (-11, 12.5, 0)], float))).buffer(0); uc = np.array([0, 1.6])
    afs = om.intersection(Polygon([(-9, 30), (9, 30), (6.2, 7.6), (3, 6), (-3, 6), (-6.2, 7.6)])); tzv, tzh = [Polygon(kn(np.array([(s*3.4, 5.4, 0), (s*8.5, 7.4, 0), (s*11.8, 3.2, 0), (s*9.4, -2.4, 0), (s*4.2, -2.6, 0), (s*2.9, 1, 0)], float))).buffer(0) for s in (1, -1)]; czp = om.intersection(Polygon(kn(np.array([(0, -2.6, 0), (6, -5, 0), (9.6, -10, 0), (8, -18, 0), (0, -19, 0), (-8, -18, 0), (-9.6, -10, 0), (-6, -5, 0)], float)))).buffer(0); czp = czp.intersection(om.buffer(-1.6)); ur_ = Point(*uc).buffer(3.1)
    pz = om.difference(afs.buffer(.25)).difference(tzv.buffer(.25)).difference(tzh.buffer(.25)).difference(czp.buffer(.25)).difference(ur_)
    def hel(g, z0, z1):
        M_ = []
        for q in getattr(g, 'geoms', [g]):
            if q.area < .5: continue
            w, f = trimesh.creation.triangulate_polygon(q, engine='earcut'); z = (w[f[:, 1], 0]-w[f[:, 0], 0])*(w[f[:, 2], 1]-w[f[:, 0], 1])-(w[f[:, 1], 1]-w[f[:, 0], 1])*(w[f[:, 2], 0]-w[f[:, 0], 0]); f = f.copy(); f[z < 0] = f[z < 0][:, ::-1]; M_ += [(np.c_[w, np.full(len(w), z1+.012)], f), (np.c_[w, np.full(len(w), z0-.012)], f[:, ::-1])]
            for r in [q.exterior, *q.interiors]:
                c = np.array(r.coords); m = len(c); j = np.arange(m-1); ccw = r.is_ccw; f2 = np.r_[np.c_[j, j+1, j+1+m], np.c_[j, j+1+m, j+m]]; god = ccw if r is q.exterior else not ccw; M_.append((np.r_[np.c_[c, np.full(m, z0)], np.c_[c, np.full(m, z1)]], f2 if r.is_ccw == (r == q.exterior) else f2[:, ::-1]))
        return slaa(M_)
    def kj(g, n, r):                                                       # kjertler i snittflaten
        P = []; x0, y0, x1, y1 = g.bounds; gi = g.buffer(-r*1.2)
        for _ in range(9000):
            p = rng.uniform((x0, y0), (x1, y1))
            if gi.contains(Point(p)) and all(np.linalg.norm(p-q) > r*2.5 for q in P): P.append(p)
            if len(P) >= n: break
        return [ror(np.c_[p[0]+r*(1+.13*np.sin(a_*3+p[0])+.05*np.sin(a_*5))*np.cos(a_), p[1]+r*(1+.13*np.sin(a_*3+p[0])+.05*np.sin(a_*5))*np.sin(a_), np.full(41, H+.1)], r*.3, 7) for p in P for a_ in (np.linspace(0, 2*np.pi, 41),)]
    T(b, 'perifer-sone', hel(pz, -H, H), *kj(pz, 70, .85)); T(b, 'sentral-sone', hel(czp, -H, H+.15), *kj(czp, 14, .8)); T(b, 'overgangssone', hel(tzv, -H, H+.15), hel(tzh, -H, H+.15), *kj(tzv, 11, .8), *kj(tzh, 11, .8)); T(b, 'fremre-stroma', hel(afs, -H, H+.1))
    a = np.linspace(0, 2*np.pi, 73)[:-1]; ro = np.c_[uc[0]+2.95*np.cos(a), uc[1]+2.95*np.sin(a)]; ri = np.c_[uc[0]+2.0*np.cos(a)*(1+.1*np.cos(a*6)), uc[1]+1.5*np.sin(a)+1.35*np.exp(-((a-1.5*np.pi)/.42)**2)]; T(b, 'prostata-urinror', hel(Polygon(ro, [ri[::-1]]), -H-3, H+.3))
    T(b, 'utsproytningsganger-snitt', *[ror(K([(s*3.2, -11, -H-2), (s*2.6, -8.6, -1), (s*1.5, -6, H+.5)], 30), .8, 14, lukk=False) for s in (-1, 1)]); nv = []
    for s in (-1, 1):
        for i in range(7): x, y = s*(17.6+1.1*np.cos(i*.9)*(i > 0)), -12.6+1.1*np.sin(i*.9)*(i > 0); nv.append(ror(np.array([[x, y, -H], [x, y, H+.6]]), .42 if i else .6, 10))
    T(b, 'nerve-kar-bunt', *nv)
    return U
