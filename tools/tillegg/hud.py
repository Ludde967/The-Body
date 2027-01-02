"""Huden: en blokk med alle lagene, hårsekk, kjertler, nerver og blodårer. Alt er tegnet for dette prosjektet. Én enhet i tegningen er 1 cm i modellen.
Lagene er ikke i riktig målestokk: overhuden er gjort tykkere for at cellelagene skal synes."""
import numpy as np
O = []
def d(id, no, la, region, sub, kind, f, p, x='', alt=(), **kw): O.append(dict(id=id, no=no, la=la, region=region, sub=sub, kind=kind, z=['egen:' + id], f=f, p=p, x=x, alt=list(alt), mid=True, **kw))
S = 'Overhuden (epidermis)'; R = 'overhud'
d('hornlaget', 'Hornlaget', 'Stratum corneum', R, S, 'horn', 'Døde, flate celler fulle av keratin. Holder vann inne og mikrober ute.', 'Ytterst. 15 til 20 cellelag de fleste steder, over hundre under foten.', 'Cellene flasser av og erstattes. Turen fra basallaget og ut tar omtrent fire uker.', ['hornlag'], mikro=[['tykkhud', 'tykk hud fra fingertuppen']])
d('glanslaget', 'Glanslaget', 'Stratum lucidum', R, S, 'glans', 'Et tynt, klart lag av døde celler.', 'Rett under hornlaget, bare i tykk hud i håndflaten og under foten.', 'Hvis du vil se alle fem lagene i mikroskop, må du se på tykk hud.')
d('kornlaget', 'Kornlaget', 'Stratum granulosum', R, S, 'korn', 'Cellene fylles med korn og slipper ut fett som gjør huden vanntett. Her dør de.', 'Mellom pigglaget og hornlaget. Tre til fem cellelag.', '', ['stratum granulosum'])
d('pigglaget', 'Pigglaget', 'Stratum spinosum', R, S, 'pigg', 'Cellene henger sammen med mange små broer (desmosomer) og begynner å lage mer keratin.', 'Det tykkeste av de levende lagene.', 'Ved pemfigus angriper immunforsvaret desmosomene, og huden får blemmer.')
d('basallaget', 'Basallaget', 'Stratum basale', R, S, 'basal', 'Stamceller som deler seg hele livet og lager nye hudceller.', 'Innerst i overhuden, ett cellelag på basalmembranen.', 'Basalcellekreft er den vanligste kreftformen hos mennesker. Den sprer seg svært sjelden.', ['stratum basale'])
d('melanocytter', 'Pigmentceller', 'Melanocyti', R, 'Celler i overhuden', 'melano', 'Lager melanin og gir det videre til hudcellene rundt. Pigmentet beskytter DNA mot sollys.', 'I basallaget, omtrent én for hver tiende celle.', 'Alle har omtrent like mange. Hudfargen avhenger av hvor mye pigment de lager. Føflekkreft (malignt melanom) starter her.', ['melanocytter', 'melanocytt'])
d('langerhansceller', 'Langerhansceller', 'Cellulae Langerhans', R, 'Celler i overhuden', 'immun', 'Immunceller som fanger fremmede stoffer og viser dem til T-celler i lymfeknutene.', 'I pigglaget.', 'Har en viktig rolle ved kontakteksem.')
S = 'Lærhuden (dermis)'; R = 'laerhud'
d('papillelaget', 'Papillelaget', 'Stratum papillare', R, S, 'papill', 'Løst bindevev med små blodårer som gir næring til overhuden. Tappene gjør at lagene sitter godt sammen.', 'Øverst i lærhuden.', 'Papillene gir mønsteret i fingeravtrykket.', ['stratum papillare', 'lærhudspapillene'])
d('nettlaget', 'Nettlaget', 'Stratum reticulare', R, S, 'retik', 'Tett bindevev som gjør huden sterk og elastisk.', 'Den dype og tykkeste delen av lærhuden.', 'Strekkmerker kommer når fibrene her ryker.', ['stratum reticulare'])
d('kollagenfibre', 'Kollagenfibre', 'Fibrae collagenosae', R, S, 'kollagen', 'Gir huden styrke. Mest kollagen type I.', 'I bunter på kryss og tvers i nettlaget.', 'Retningen på fibrene danner Langers linjer. Kirurger snitter langs dem for å få penere arr.', ['kollagen'])
d('elastiske-fibre', 'Elastiske fibre', 'Fibrae elasticae', R, S, 'elastin', 'Trekker huden tilbake når den har vært strukket.', 'Mellom kollagenbuntene.', 'Brytes ned med alderen og av sollys, og da får huden rynker.', ['elastin'])
S = 'Underhuden (hypodermis)'; R = 'underhud'
d('fettlapper', 'Fettlapper', 'Lobuli adiposi', R, S, 'fett', 'Lagrer energi, isolerer mot kulde og demper støt.', 'I underhuden.', 'Insulin settes i dette laget, fordi det tas jevnt opp derfra.', ['fettvev', 'panniculus adiposus'], mikro=[['fettvev', 'fettceller']])
d('bindevevsdrag', 'Bindevevsdrag', 'Retinacula cutis', R, S, 'septa', 'Fester huden til hinnen over musklene og deler fettet i lapper.', 'Mellom fettlappene.', '', ['retinacula cutis'])
S = 'Hårsekken'; R = 'haar'
d('haarstraa', 'Hårstrået', 'Pilus (scapus et radix)', R, S, 'haar', 'Døde celler fulle av hard keratin. Skjermer mot sol og kulde, og er med på følesansen.', 'Skaftet stikker ut av huden, roten ligger i hårsekken.', 'Hodehår vokser omtrent 1 cm i måneden. Vekstfasen (anagen) varer i flere år.', ['hår', 'hårskaftet'], mikro=[['hodebunn', 'hårsekker i hodebunnen']])
d('indre-rotskjede', 'Indre rotskjede', 'Vagina epithelialis interna', R, S, 'irs', 'Former håret mens det vokser oppover.', 'Nærmest hårroten, opp til talgkjertelen.')
d('ytre-rotskjede', 'Ytre rotskjede', 'Vagina epithelialis externa', R, S, 'ors', 'Fortsettelsen av overhuden ned i hårsekken. Her ligger stamceller som kan lage ny hud etter et skrubbsår.', 'Ytterst i hårsekken.', 'Betennelse i hårsekken heter follikulitt.', ['hårsekken', 'folliculus pili'])
d('haarlok', 'Hårløken', 'Bulbus pili', R, S, 'matrix', 'Cellene her deler seg raskt og lager håret. Pigmentcellene gir det farge.', 'Nederst i hårsekken.', 'Cellegift rammer celler som deler seg raskt. Derfor mister mange håret.', ['hårmatrix', 'bulbus pili'])
d('haarpapille', 'Hårpapillen', 'Papilla pili', R, S, 'papille', 'Bindevev med blodårer som gir næring til hårløken og styrer veksten.', 'En tapp opp i bunnen av hårløken.', '', ['papilla pili'])
d('haarreiser', 'Hårreisermuskelen', 'Musculus arrector pili', R, S, 'muskel', 'Glatt muskel som reiser håret og gir gåsehud. Klemmer også talg ut av kjertelen.', 'Fra hårsekken skrått opp til papillelaget.', 'Styres av det sympatiske nervesystemet.', ['arrector pili', 'm. arrector pili'])
S = 'Hudkjertlene'; R = 'kjertler'
d('talgkjertel', 'Talgkjertelen', 'Glandula sebacea', R, S, 'talg', 'Lager talg, som smører håret og huden.', 'Ved hårsekken. Finnes ikke i håndflaten eller under foten.', 'Cellene sprekker og blir selv til talgen (holokrin sekresjon). Tett gang gir kviser.', ['glandula sebacea'], mikro=[['hodebunn', 'talgkjertler ved hårsekkene']])
d('ekkrin-svettekjertel', 'Vanlig svettekjertel', 'Glandula sudorifera eccrina', R, S, 'svette', 'Lager tynn svette som kjøler kroppen når den fordamper.', 'Et nøste dypt i lærhuden med en gang opp til en pore. Finnes nesten overalt, flest i håndflaten og under foten.', 'Styres av sympatiske nerver, men med acetylkolin som signalstoff. Det er et unntak man ofte blir spurt om.', ['ekkrin svettekjertel', 'svettekjertel'], mikro=[['tykkhud', 'svettekjertler i tykk hud']])
d('apokrin-svettekjertel', 'Duftkjertel', 'Glandula sudorifera apocrina', R, S, 'apokrin', 'Lager tykkere svette fra puberteten av. Bakterier bryter den ned, og da oppstår svettelukt.', 'I armhulen, lysken og rundt brystvorten. Gangen munner ut i hårsekken.', '', ['apokrin svettekjertel', 'apokrin kjertel'])
S = 'Følelegemer og nerver'; R = 'nerver'
d('hudnerve', 'Hudnerven', 'Nervus cutaneus', R, S, 'nerve', 'Samler signalene fra huden og fører dem til ryggmargen.', 'I underhuden, med grener opp i lærhuden.', 'Området som én ryggmargsnerve tar seg av, heter et dermatom.', ['n. cutaneus'])
d('frie-nerveender', 'Frie nerveender', 'Terminationes nervorum liberae', R, S, 'nerve', 'Føler smerte, kløe og temperatur.', 'Helt opp mellom cellene i overhuden.', 'Skarp smerte går i Aδ-fibre, dump og brennende smerte i langsomme C-fibre.', ['frie nerveendinger'])
d('merkelceller', 'Merkelceller', 'Epitheliocyti tactus', R, S, 'merkel', 'Føler lett, varig trykk, kanter og former.', 'I basallaget, mest i fingertuppene og leppene.', '', ['merkelskiver'])
d('meissner', 'Meissners legeme', 'Corpusculum tactus', R, S, 'meissner', 'Føler lett berøring og langsom vibrasjon. Tilpasser seg raskt.', 'I lærhudspapillene, mest i hud uten hår.', '', ['meissner', 'meissners legemer'], mikro=[['tykkhud', 'papillene i tykk hud']])
d('pacini', 'Pacinis legeme', 'Corpusculum lamellosum', R, S, 'pacini', 'Føler trykk og rask vibrasjon.', 'Dypt i lærhuden og i underhuden.', 'Bygget som en løk, med mange lag rundt én nervefiber. Kan bli opptil et par millimeter langt.', ['pacini', 'vater-pacinis legeme'])
d('ruffini', 'Ruffinis legeme', 'Corpusculum sensorium fusiforme', R, S, 'ruffini', 'Føler at huden strekkes.', 'I nettlaget.', '', ['ruffini'])
d('haarsekkplexus', 'Nervenettet rundt hårsekken', 'Plexus nervosus folliculi', R, S, 'nerve', 'Merker når et hår bøyes.', 'Rundt hårsekken, under talgkjertelen.')
S = 'Blodårene i huden'; R = 'aarer'
d('kapillarslynger', 'Kapillærslynger', 'Ansae capillares', R, S, 'kapillar', 'Gir næring til overhuden, som ikke har egne blodårer.', 'Én slynge i hver lærhudspapille.', 'Klem på en negl til den blir hvit. Fargen skal være tilbake innen to sekunder (kapillærfylning).', ['kapillærer'])
d('overfladisk-plexus', 'Det overfladiske årenettet', 'Plexus subpapillaris', R, S, 'arterie', 'Styrer hvor mye varme huden gir fra seg.', 'Mellom papillelaget og nettlaget.', 'Når du blir varm, åpner årene seg og huden blir rød.', ['subpapillært plexus'])
d('dypt-plexus-arterie', 'Det dype årenettet, arterien', 'Plexus dermalis profundus, arteria', R, S, 'arterie', 'Forsyner hårsekkene og svettekjertlene, og sender grener oppover.', 'På grensen mellom lærhuden og underhuden.')
d('dypt-plexus-vene', 'Det dype årenettet, venen', 'Plexus dermalis profundus, vena', R, S, 'vene', 'Fører blodet tilbake til de større hudvenene.', 'På grensen mellom lærhuden og underhuden.')
d('lymfekar', 'Lymfekaret', 'Vas lymphaticum', R, S, 'lymfe', 'Starter blindt i lærhuden og fører vevsvæske til lymfeknutene.', 'I lærhuden.', 'Føflekkreft sprer seg ofte denne veien.', ['lymfeåre'])
GRUPPER = {
 'Overhuden (epidermis)': dict(la='Epidermis', om='Flerlaget plateepitel uten blodårer. Nye celler lages innerst og skyves utover til de dør og flasser av.', felt=[['Huskeregel', 'Innenfra og ut: basale, spinosum, granulosum, lucidum, corneum'], ['Tykkelse', '0,05 til 1,5 mm']]),
 'Lærhuden (dermis)': dict(la='Dermis (corium)', om='Bindevev med blodårer, nerver, hårsekker og kjertler.', felt=[['Tykkelse', '1 til 4 mm']]),
 'Underhuden (hypodermis)': dict(la='Hypodermis (tela subcutanea)', om='Fett og løst bindevev. Regnes ikke alltid som en del av huden.', felt=[['Sprøytestikk', 'Intradermalt i lærhuden, subkutant i underhuden, intramuskulært i muskelen under']]),
 'Hårsekken': dict(la='Folliculus pili', om='En dyp innbuktning av overhuden. Hårsekken, talgkjertelen og hårreisermuskelen kalles til sammen en pilosebaseøs enhet.', felt=[['Faser', 'Vekst (anagen), tilbakedannelse (katagen) og hvile (telogen)']]),
 'Hudkjertlene': dict(la='Glandulae cutis', om='Tre typer kjertler med hver sin måte å tømme seg på.', felt=[['Merokrin', 'Vanlige svettekjertler tømmer seg uten å miste noe av cellen'], ['Holokrin', 'I talgkjertelen går hele cellen til grunne']]),
 'Følelegemer og nerver': dict(la='Receptores cutis', om='Ulike følelegemer merker ulike ting. De raske sier fra når noe endrer seg, de langsomme så lenge det varer.', felt=[['Raske', 'Meissner og Pacini'], ['Langsomme', 'Merkel og Ruffini']]),
 'Blodårene i huden': dict(la='Vasa cutis', om='To flate årenett med grener imellom. Huden kan ta imot fra nesten null til flere liter blod i minuttet.', felt=[]),
}
STD = dict(tett=9e9, minst=300, mest=60000, steg=1e-5, glatt=0)
W, Z, EP, PA, RE, SU = 12., 7., 3.3, 2.4, 8.2, 6.                          # halve bredden og dybden, og tykkelsen på lagene
Y1, Y2, Y3, Y4 = -EP, -EP-PA, -EP-PA-RE, -EP-PA-RE-SU
PYNT = [dict(z=['egen:haarflere'], kind='haar', region='haar')]
def egne(D):
    from .form import kurve, jevn, ror, kule, slaa
    U = {}; rng = np.random.default_rng(11); cm = lambda m: (np.asarray(m[0])/100, m[1]); ut = lambda k, *m: U.__setitem__('egen:' + k, cm(slaa(m)))
    K = lambda p, n=60: kurve(np.array(p, float)*1000, n); ell = lambda c, r, n=14, m=9: kule(c, r, n, m)
    bol = lambda x, z: .62*np.cos(x*1.9+.4*np.sin(z))*np.cos(z*1.9)        # lærhudspapillene
    furu = lambda x, z: -.14*np.exp(-((np.abs(((x*.8+z*.5) % 2.6)-1.3))/.16)**2) - .14*np.exp(-((np.abs(((x*.45-z*.9) % 2.8)-1.4))/.16)**2) + .05*np.sin(x*3)*np.sin(z*2.7)
    gr = [(0., 0), (.95, .12), (1.25, .2), (1.75, .42), (2.75, .9), (EP, 1.)] # dybde og hvor mye laget følger papillene
    flate = lambda i: (lambda x, z: -gr[i][0] + (1-gr[i][1])*furu(x, z)*(i < 3) + gr[i][1]*bol(x, z))
    bunn = lambda x, z: Y2 + .12*np.sin(x*.9+z); dyp = lambda x, z: Y3 + .35*np.sin(x*.55+1)*np.cos(z*.5); null = lambda x, z: np.full_like(x, Y4)
    def plate(t, b, nx=150, nz=88, lu=.012):
        x, z = np.meshgrid(np.linspace(-W, W, nx), np.linspace(-Z, Z, nz)); T, B = t(x, z)-lu, b(x, z)+lu; n = nx*nz; i = np.arange(n).reshape(nz, nx); V = [np.c_[x.ravel(), T.ravel(), z.ravel()], np.c_[x.ravel(), B.ravel(), z.ravel()]]
        q = lambda a, b_, c, d_: np.r_[np.c_[a.ravel(), b_.ravel(), c.ravel()], np.c_[a.ravel(), c.ravel(), d_.ravel()]]; F = [q(i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]), n+q(i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1])]; o = 2*n
        for k in (i[0], i[-1], i[:, 0], i[:, -1]):                         # sidene får egne punkter, så kantene blir skarpe
            m = len(k); p = np.r_[V[0][k], V[1][k]]; V.append(p); a = np.arange(m-1); F.append(o+np.r_[np.c_[a, a+m, a+m+1], np.c_[a, a+m+1, a+1]]); o += 2*m
        # litt luft, så sveisingen ikke slår kantene sammen igjen
        for j in range(2, 6): V[j] = V[j]*[1.0004, 1, 1.0006]
        return np.concatenate(V), np.concatenate(F)
    lag = ['hornlaget', 'glanslaget', 'kornlaget', 'pigglaget', 'basallaget']; celler = {k: [] for k in lag}
    # Celler på de to snittflatene foran og til høyre
    def rad(k, t0, t1, bredde, hoyde, rader):
        for r in range(rader):
            s = (r+.5)/rader; y = lambda x, z: flate(t0)(x, z)*(1-s) + flate(t1)(x, z)*s
            for a in np.arange(-W+bredde/2+(r % 2)*bredde/2, W-.05, bredde): celler[k].append((a+rng.normal(0, bredde*.05), y(np.float64(a), np.float64(Z)), Z, bredde*.47, hoyde*.5*rng.uniform(.88, 1.06), .07))
            for a in np.arange(-Z+bredde/2+(r % 2)*bredde/2, Z-.05, bredde): celler[k].append((W, y(np.float64(W), np.float64(a)), a, .07, hoyde*.5*rng.uniform(.88, 1.06), bredde*.47))
    rad('hornlaget', 0, 1, 1.1, .19, 5); rad('kornlaget', 2, 3, .5, .26, 2); rad('pigglaget', 3, 4, .36, .34, 3); rad('basallaget', 4, 5, .25, .55, 1)
    for i, k in enumerate(lag):
        C = [ell(c[:3], c[3:], 8, 5) for c in celler[k]]; ut(k, plate(flate(i), flate(i+1)), *C)
    ut('papillelaget', plate(flate(5), bunn)); ut('nettlaget', plate(bunn, dyp, 60, 36))
    ut('bindevevsdrag', plate(dyp, null, 60, 36))
    F = []                                                                 # fettlapper på snittflatene, litt ulike store
    for y0 in np.arange(Y4+.95, Y3-.2, 1.72):
        s = (round((y0-Y4)/1.72) % 2)*1.05
        for a in np.arange(-W+1.05-s*.0, W, 2.1): F.append(ell((np.clip(a+s, -W+.9, W-.9)+rng.normal(0, .08), y0+rng.normal(0, .07), Z-.1), (1.0*rng.uniform(.9, 1.03), .84, .55), 18, 12))
        for a in np.arange(-Z+1.05, Z-.3, 2.1): F.append(ell((W-.1, y0+rng.normal(0, .07), np.clip(a+s, -Z+.9, Z-1)), (.55, .84, 1.0*rng.uniform(.9, 1.03)), 18, 12))
    ut('fettlapper', *F)
    # Kollagen og elastin som bølgete bunter på snittflatene
    G, E = [], []
    for j in range(46):
        y = rng.uniform(Y3+.7, Y2-.5); h = rng.uniform(-.35, .35); side = j % 3 == 2; L = rng.uniform(2.2, 4.2); a = rng.uniform(-(Z if side else W)+.3, (Z if side else W)-L-.3); t = np.linspace(0, 1, 26); u = a+L*t; yy = y+h*L*(t-.5)+.13*np.sin(t*rng.uniform(9, 15)+j); yy = np.clip(yy, Y3+.45, Y2-.3)
        p = np.c_[np.full(26, W+.01), yy, u] if side else np.c_[u, yy, np.full(26, Z+.01)]
        if j % 4: G.append(ror(p, .11*np.sin(np.pi*np.clip(t, .06, .94))**.4, 7))
        else: E.append(ror(p+[0, .1*1, 0], .045, 6))
    for j in range(16):
        x = rng.uniform(-W+1, W-4); y = rng.uniform(Y3+.8, Y2-.6); t = np.linspace(0, 1, 30); E.append(ror(np.c_[x+3*t, y+.9*(t-.5)*rng.choice([-1, 1])+.06*np.sin(t*22), np.full(30, Z+.03)], .04, 6))
    ut('kollagenfibre', *G); ut('elastiske-fibre', *E)
    # ---------- Hårsekken: skrå akse, med den fremre halvdelen åpnet ----------
    A, B = np.array([-5.3, -12.6, Z+.05]), np.array([-2.6, .0, Z+.05]); ak = (B-A)/np.linalg.norm(B-A); sd = np.cross(ak, [0, 0, 1.]); fr = np.cross(sd, ak); L = np.linalg.norm(B-A); P = lambda s: A+ak*s*L   # s: 0 i bunnen, 1 ved overflaten
    def skall(s0, s1, ri, ro, aapen=True, n=44, m=26):                     # halvt rør (åpent mot deg) med tykkelse
        s = np.linspace(s0, s1, n); v0, v1 = (np.pi*1.0, np.pi*2.0) if aapen else (0, 2*np.pi); w = np.linspace(v0, v1, m); R0, R1 = np.array([ri(x) for x in s]), np.array([ro(x) for x in s])
        pt = lambda r: np.array([[P(s[i])+r[i]*(np.cos(a)*sd+np.sin(a)*fr) for a in w] for i in range(n)]); i = np.arange(n*m).reshape(n, m); q = lambda a, b, c, e: np.r_[np.c_[a.ravel(), b.ravel(), c.ravel()], np.c_[a.ravel(), c.ravel(), e.ravel()]]; Vv, Ff, o = [], [], 0
        for X in (pt(R0), pt(R1)): Vv.append(X.reshape(-1, 3)); Ff.append(o+q(i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:])); o += n*m
        for e in (0, -1):
            k = np.r_[pt(R0)[:, e], pt(R1)[:, e]]+fr*.01; a = np.arange(n-1); Vv.append(k); Ff.append(o+np.r_[np.c_[a, a+n, a+n+1], np.c_[a, a+n+1, a+1]]); o += 2*n
        return np.concatenate(Vv), np.concatenate(Ff)
    bulb = lambda s, r, b: r+b*np.exp(-((s-.085)/.075)**2)
    ut('ytre-rotskjede', skall(0, 1.0, lambda s: bulb(s, .62, .5)+.45*max(0, s-.9)/.1, lambda s: bulb(s, .95, .62)*(min(1, .25+s/.05))+.55*max(0, s-.9)/.1))
    ut('indre-rotskjede', skall(.14, .7, lambda s: .4, lambda s: bulb(s, .6, .35)))
    hs = np.linspace(.14, 1.62, 90); ut('haarstraa', ror(np.array([P(s)+sd*(-.9*max(0, s-1)**2*3) for s in hs]), np.where(hs < .2, .3, .36)*np.where(hs > 1.3, 1-.75*(hs-1.3)/.32, 1), 18))
    ut('haarlok', skall(.005, .175, lambda s: .34*np.sqrt(max(0, 1-(s/.15)**2)) if s < .15 else .0, lambda s: 1.1*np.sqrt(max(0, 1-((s-.08)/.1)**2))))
    b0, r0 = kule((0, 0, 0), (.3, .8, .3), 16, 14); ut('haarpapille', (P(.055)+b0[:, :1]*sd+b0[:, 1:2]*ak+b0[:, 2:]*fr, r0), ror(np.array([P(-.06), P(0), P(.06)]), .16, 10))
    # Muskelen: flatt bånd fra hårsekken til papillelaget
    M0, M1 = P(.46)+sd*.9*1, np.array([3.1, Y2+.35, Z+.1]); t = np.linspace(0, 1, 30); mu = M0[None]*(1-t)[:, None]+M1[None]*t[:, None]-np.c_[0*t, .5*np.sin(np.pi*t), 0*t]; X = []
    for o in np.linspace(-.3, .3, 5): X.append(ror(mu+np.c_[o*.45*np.ones(30), o*np.ones(30)*(1+.6*np.sin(np.pi*t)), .09*np.cos(o*6)*np.ones(30)], .2, 8))
    ut('haarreiser', *X)
    T = P(.76)+sd*1.9; X = [ell(T+[a, b, c], r, 18, 12) for a, b, c, r in [(0, 0, 0, .85), (.75, .35, .1, .68), (.55, -.65, .05, .74), (-.3, -.75, .1, .6), (1.05, -.25, .2, .56), (.2, .7, .05, .5), (.35, -.1, .45, .6)]]
    ut('talgkjertel', *X, ror(np.array([T, P(.82)+sd*1.1, P(.87)+sd*.5]), [.5, .36, .3], 12))
    def noste(c, r, n, tyk, fro):                                          # et nøste: bane som vandrer i en ball uten å krysse seg for tett
        g = np.random.default_rng(fro); t = np.linspace(0, 1, n); a = [g.uniform(0, 6.28, 3) for _ in range(3)]
        q = np.c_[np.sin(t*31+a[0][0])*.75+np.sin(t*13+a[0][1])*.4, np.cos(t*27+a[1][0])*.7+np.sin(t*9+a[1][1])*.45, np.sin(t*23+a[2][0])*.6+np.cos(t*17+a[2][1])*.3]; return np.array(c)+q*r
    c = np.array([6.3, -13.2, Z+.25]); q = noste(c, (1.15, .95, .55), 240, .2, 3); s = np.linspace(0, 1, 110); g = np.c_[6.6+.35*np.sin(s*9), -12.4+12.4*s, np.full(110, Z+.12)]; top = s > .74; g[top, 0] += .17*np.sin((s[top]-.74)*120); g[top, 2] += .17*(np.cos((s[top]-.74)*120)-1)
    ut('ekkrin-svettekjertel', ror(q, .23, 9), ror(K(np.r_[q[-1:], g[6::3]], 200), .17, 9), ror(np.array([[6.6+.3, -.2, Z], [6.6+.3, .07, Z]]), [.2, .36], 14))
    c = np.array([-9.0, -12.4, Z+.3]); q = noste(c, (1.35, 1.2, .6), 190, .34, 8); ut('apokrin-svettekjertel', ror(q, .36, 10), ror(K([q[-1], (-8.2, -10, Z+.3), (-7.0, -7, Z+.2), (-5.3, -4, Z+.1), P(.9)-sd*.55], 60), .22, 10))
    # ---------- Nerver ----------
    tre = lambda *r: [ror(K(p, 50), w, 8) for p, w in r]; N0 = Z+.5
    ut('hudnerve', *tre(([(-12.1, -18.2, N0), (-6, -17.6, N0), (0, -17.9, N0), (5, -17.3, N0), (12.1, -17.9, N0)], .34), ([(0, -17.9, N0), (.8, -15.5, N0), (.2, -12.5, N0), (.9, -9, N0), (.3, -6.6, N0)], .2), ([(5, -17.3, N0), (8.6, -15, N0), (9.6, -11, N0), (9.2, -7.2, N0), (9.7, -5.4, N0)], .2)))
    x = lambda p: [ror(K(q_, 40), np.linspace(a, b, 40), 7) for q_, a, b in p]
    ut('frie-nerveender', *x([([(.3, -6.6, N0), (-.2, -5, Z+.3), (-.6, -3.4, Z+.2), (-.4, -1.6, Z+.14)], .11, .03), ([(.3, -6.6, N0), (.7, -5, Z+.3), (.5, -3.2, Z+.2), (.9, -1.7, Z+.14)], .11, .03), ([(.6, -5, Z+.3), (1.5, -4, Z+.24), (1.8, -2.9, Z+.18), (1.7, -1.9, Z+.14)], .08, .03), ([(-.2, -5, Z+.3), (-1, -4.2, Z+.24), (-1.2, -2.9, Z+.18)], .08, .03)]))
    mk = [(8.35+i*.55, flate(4)(np.float64(8.35+i*.55), np.float64(Z))-.25, Z+.12) for i in range(4)]
    ut('merkelceller', *[ell(m, (.2, .22, .14), 12, 8) for m in mk], *[ror(K([(9.7, -5.4, N0), (m[0]*.6+9.7*.4, -4.6, Z+.3), (m[0], m[1]-.3, Z+.14)], 24), np.linspace(.1, .05, 24), 7) for m in mk])
    xs = np.linspace(-W, W, 2000); topp = [xs[i] for i in range(1, 1999) if bol(xs, np.float64(Z))[i] > bol(xs, np.float64(Z))[i-1] and bol(xs, np.float64(Z))[i] >= bol(xs, np.float64(Z))[i+1]]
    nar = lambda a: min(topp, key=lambda v: abs(v-a)); mx = nar(4.6); mt = flate(5)(np.float64(mx), np.float64(Z))
    M = [ell((mx, mt-1.05+.17*i, Z+.12), (.36*np.sin(np.pi*(i+1)/9)**.5, .12, .3), 16, 7) for i in range(8)]; ut('meissner', *M, ror(K([(5.6, -16.9, N0), (4.6, -13, N0), (4.9, -9, N0), (mx, -6.2, Z+.3), (mx, mt-1.1, Z+.14), (mx+.18, mt-.8, Z+.42), (mx-.18, mt-.5, Z+.42), (mx, mt-.2, Z+.3)], 90), np.linspace(.14, .07, 90), 7))
    # Pacinis legeme: løklag som er åpnet forfra
    pc = np.array([1.9, -16.1, Z+.75]); X = []
    for i, r in enumerate((1, .82, .64, .46, .3)):
        v, f = kule((0, 0, 0), (1.75*(.35+.65*r), .95*r, .95*r), 30, 20); k = ~((v[f].mean(1)[:, 2] > .22) & (v[f].mean(1)[:, 1] > -.3*r)); X.append((v@np.array([[np.cos(.3), np.sin(.3), 0], [-np.sin(.3), np.cos(.3), 0], [0, 0, 1]])+pc, f[k]))
    ut('pacini', *X, ror(K([(-.6, -17.8, N0), (.3, -16.9, Z+.7), pc-[.9, .28, 0], pc+[.9, .28, 0]], 40), .13, 10))
    rc = np.array([1.6, -9.6, Z+.12]); X = [ror(rc+np.c_[np.linspace(-1.5, 1.5, 40), .1*np.sin(np.linspace(0, 6, 40)+j)+.42*np.sin(np.linspace(0, np.pi, 40))*np.cos(j*1.05), .3*np.sin(np.linspace(0, np.pi, 40))*np.sin(j*1.05)], .08, 7) for j in range(6)]
    ut('ruffini', *X, ell(rc, (1.1, .34, .24), 18, 10), ror(K([(.5, -11.5, N0), (1.1, -10.4, Z+.45), rc+[0, .1, .2], rc+[.8, .1, .1]], 40), .1, 8))
    X = []
    for s in (.5, .55, .6): a = np.linspace(np.pi*.95, np.pi*2.05, 40); r = 1.08; X.append(ror(np.array([P(s)+r*(np.cos(v)*sd+np.sin(v)*fr) for v in a]), .09, 7))
    for a in np.linspace(np.pi*1.08, np.pi*1.92, 7): X.append(ror(np.array([P(s)+1.08*(np.cos(a)*sd+np.sin(a)*fr) for s in np.linspace(.47, .68, 12)]), .06, 6))
    ut('haarsekkplexus', *X, ror(K([(-3, -17.7, N0), (-7.2, -15.6, N0), (-6.9, -10.5, Z+.5), P(.5)-sd*1.08], 50), np.linspace(.17, .1, 50), 8))
    # ---------- Årer ----------
    bo = lambda y, f_, a, z: [(x_, y+a*np.sin(x_*f_), z) for x_ in np.linspace(-12.1, 12.1, 14)]
    ut('dypt-plexus-arterie', ror(K(bo(-14.3, .5, .25, Z+.55), 110), .32, 12), *tre(([(-11, -14.2, Z+.5), (-11.2, -11, Z+.4), (-10.9, -7.5, Z+.3), (-11.1, -5.9, Z+.2)], .17), ([(2.9, -14.1, Z+.5), (3.5, -11, Z+.4), (3.2, -8, Z+.3), (3.5, -6.1, Z+.2)], .17), ([(-6.5, -14.3, Z+.5), (-5.9, -13.9, Z+.35), tuple(P(-.05))], .13)))
    ut('dypt-plexus-vene', ror(K(bo(-15.1, .45, .3, Z+.45), 110), .4, 12), *tre(([(-10.3, -15, Z+.4), (-10.4, -11, Z+.35), (-10.2, -7.5, Z+.25), (-10.4, -6, Z+.2)], .2), ([(11, -15, Z+.4), (11.2, -11, Z+.3), (10.9, -8, Z+.3), (11.1, -6.1, Z+.2)], .2)))
    ut('overfladisk-plexus', *tre((bo(-6.0, .8, .12, Z+.2), .15)), *[ror(K([(W+.18, -5.95, Z+.1), (W+.18, -6.1, 3), (W+.18, -5.9, -2), (W+.18, -6.1, -Z)], 50), .15, 8)])
    X = []
    for a in topp:
        t_ = flate(5)(np.float64(a), np.float64(Z))
        if min(abs(a-mx), 9) < .3 or np.hypot(*(P((a*0+t_-A[1])/(L*ak[1]))[:1]-a), 0) < 1.3: continue
        X.append(ror(K([(a-.24, -5.95, Z+.16), (a-.26, t_-.9, Z+.1), (a-.1, t_-.28, Z+.1), (a+.1, t_-.28, Z+.1), (a+.26, t_-.9, Z+.1), (a+.24, -5.95, Z+.16)], 44), .075, 7))
    for a in np.arange(-Z+.9, Z-.5, 1.65):
        t_ = flate(5)(np.float64(W), np.float64(a)); X.append(ror(K([(W+.14, -5.95, a-.24), (W+.1, t_-.9, a-.24), (W+.1, t_-.3, a), (W+.1, t_-.9, a+.24), (W+.14, -5.95, a+.24)], 40), .075, 7))
    ut('kapillarslynger', *X)
    ut('lymfekar', ror(K([(7.9, -6.6, Z+.2), (8.1, -9, Z+.3), (7.8, -11, Z+.3), (8.4, -13.6, Z+.55), (8.8, -16, Z+.6), (12.1, -16.4, Z+.5)], 80), np.r_[np.linspace(.12, .26, 12), .24+.05*np.sin(np.linspace(0, 40, 68))], 10))
    # Celler med lange armer
    def stjerne(c, r, arm, n, fro):
        g = np.random.default_rng(fro); X = [ell(c, (r, r*.9, r*.7), 12, 8)]
        for j in range(n): a = np.pi*(.08+.84*j/(n-1))+g.normal(0, .1); l = arm*g.uniform(.75, 1.15); X.append(ror(K([c, c+np.array([np.cos(a)*l*.5+.05, np.sin(a)*l*.5, .05]), c+np.array([np.cos(a)*l, np.sin(a)*l*1.05, .04])], 12), np.linspace(r*.35, .025, 12), 6))
        return slaa(X)
    ys = lambda i, a: float(flate(i)(np.float64(a), np.float64(Z))); ut('melanocytter', *[stjerne(np.array([a, ys(4, a)-.28, Z+.1]), .17, .62, 5, int(a*10)+200) for a in (-10.6, -7.6, -.2, 3.1, 7.3, 11.1)])
    ut('langerhansceller', *[stjerne(np.array([a, ys(3, a)-.5, Z+.12]), .15, .5, 6, int(a*10)+400) for a in (-9.1, 2.2, 5.9, 10.1)])
    X = []
    for x_, z_ in [(-8.5, 2.5), (-1, 3.2), (-9.5, -3.5), (-3.5, -2), (3.4, -3.8), (4.2, 1.5), (9.6, 2.8), (9, -2.6), (-6, -5.6), (.5, -6)]: b = rng.normal(0, .25, 2); t = np.linspace(0, 1, 24); X.append(ror(np.c_[x_+1.5*t+b[0]*t**2, -.4+6.6*t, z_+.6*t+b[1]*t**2], .3*(1-.8*t), 10))
    ut('haarflere', *X)
    return U
