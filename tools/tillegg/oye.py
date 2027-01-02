"""Øyet. Musklene, tåreveiene og synsnerven er fra Z-Anatomy. Øyeeplet og utsnittet av netthinnen er tegnet for dette prosjektet."""
import numpy as np
O = []
def d(id, no, la, region, sub, kind, z, f, p, x='', alt=(), **kw): O.append(dict(id=id, no=no, la=la, region=region, sub=sub, kind=kind, z=z if isinstance(z, list) else [z], f=f, p=p, x=x, alt=list(alt), mid=False, **{**({'valg': dict(tett=9e9, mest=200000, glatt=0)} if str(z).startswith('egen') else {}), **kw}))
def e(id, no, la, sub, kind, f, p, x='', alt=(), aapen=True, **kw): d(id, no, la, 'eple', sub, kind, 'egen:'+id, f, p, x, alt, **({'snitt': {'apen': ['egen:'+id+'-apen']}} if aapen else {}), **kw)
F = [1, .35, .75]; S = 'Den ytre hinnen'
e('hornhinnen', 'Hornhinnen', 'Cornea', S, 'klar', 'Det klare vinduet foran. Står for omtrent to tredjedeler av lysbrytningen.', 'Foran på øyeeplet.', 'Har ingen blodårer, men svært mange smertefibre. En liten ripe gjør derfor veldig vondt.', ['cornea'])
e('senehinnen', 'Senehinnen', 'Sclera', S, 'sclera', 'Den hvite, sterke veggen som holder formen på øyet. Øyemusklene fester her.', 'Hele øyeeplet unntatt foran.', 'Blir gul ved gulsott.', ['sclera'])
e('bindehinnen', 'Bindehinnen', 'Conjunctiva', S, 'hinne', 'Tynn slimhinne som dekker det hvite i øyet og innsiden av øyelokkene.', 'Foran på øyeeplet, fram til hornhinnen.', 'Betennelse (konjunktivitt) gir rødt, rennende øye.', ['conjunctiva'])
e('schlemms-kanal', 'Schlemms kanal', 'Sinus venosus sclerae', S, 'kanal', 'Tømmer kammervæsken ut i venene.', 'I vinkelen mellom hornhinnen og regnbuehinnen.', 'Går væsken for tregt ut, stiger trykket i øyet. Det kan gi grønn stær (glaukom).', ['sinus venosus sclerae'])
S = 'Årehinnelaget (uvea)'
e('aarehinnen', 'Årehinnen', 'Choroidea', S, 'aarehinne', 'Full av blodårer. Gir næring til den ytre delen av netthinnen.', 'Mellom senehinnen og netthinnen.', '', ['choroidea', 'chorioidea', 'choroid'])
e('straalelegemet', 'Strålelegemet', 'Corpus ciliare', S, 'cilie', 'Muskelen gjør linsen rundere når du ser på nært hold. Utløperne lager kammervæsken.', 'Som en ring bak regnbuehinnen.', 'Styres av parasympatiske fibre fra n. oculomotorius.', ['corpus ciliare', 'ciliarlegemet'])
e('regnbuehinnen', 'Regnbuehinnen', 'Iris', S, 'iris', 'Styrer hvor mye lys som slipper inn. Gir øyet farge.', 'Foran linsen, med pupillen i midten.', 'M. sphincter pupillae (parasympatisk) gjør pupillen liten. M. dilatator pupillae (sympatisk) gjør den stor.', ['iris'], fra=[.5, .2, 1])
S = 'Den indre hinnen'
e('netthinnen', 'Netthinnen', 'Retina', S, 'retina', 'Gjør lys om til nervesignaler.', 'Innerst i øyet, bak strålelegemet.', 'Ved netthinneløsning ser man ofte lysglimt, prikker og et gardin som senker seg. Det haster.', ['retina'])
e('gule-flekk', 'Den gule flekken', 'Macula lutea', S, 'macula', 'Stedet der du ser skarpest. Midten (fovea) har bare tapper.', 'Midt bak i øyet, rett utenfor synsnervepapillen.', 'Aldersforkalkning av macula tar synet midt i synsfeltet.', ['macula', 'fovea', 'fovea centralis'], aapen=False, fra=[.25, .1, 1])
e('synsnervepapillen', 'Synsnervepapillen', 'Discus nervi optici', S, 'papill', 'Her samles nervefibrene og går ut av øyet. Stedet har ingen sanseceller og er den blinde flekken.', 'Bak i øyet, litt nærmere nesen enn den gule flekken.', 'Hoven papill (stase) er et tegn på høyt trykk i hodet. Ved glaukom blir gropen i midten større.', ['den blinde flekken', 'discus opticus', 'papillen'], aapen=False, fra=[.35, .1, 1])
S = 'Inne i øyet'
e('linsen', 'Linsen', 'Lens', S, 'linse', 'Stiller skarpt. Blir rundere når du ser på nært hold.', 'Bak regnbuehinnen.', 'Blir stivere med alderen (gammelsynthet) og kan bli uklar (grå stær, katarakt).', ['lens'], fra=[1, .3, .4])
e('zonulatraadene', 'Linsens opphengstråder', 'Zonula ciliaris', S, 'traad', 'Holder linsen på plass. Når strålelegemet trekker seg sammen, slakker trådene, og linsen blir rund.', 'Mellom strålelegemet og kanten av linsen.', '', ['zonula ciliaris', 'zonulatrådene'], fra=[1, .3, .4])
e('fremre-kammer', 'Det fremre øyekammeret', 'Camera anterior bulbi', S, 'vann', 'Fylt med kammervæske, som gir næring til hornhinnen og linsen.', 'Mellom hornhinnen og regnbuehinnen.', 'Væsken lages i strålelegemet, går gjennom pupillen og ut i Schlemms kanal. Normalt trykk er 10 til 21 mmHg.', ['camera anterior', 'forkammeret'])
e('glasslegemet', 'Glasslegemet', 'Corpus vitreum', S, 'glass', 'En klar gelé som fyller øyet og holder netthinnen på plass.', 'Bak linsen.', 'Små klumper i geléen ses som flekker som flyter i synsfeltet.', ['corpus vitreum'])
S = 'Årer og nerve i øyet'
e('netthinnens-arterier', 'Netthinnens arterier', 'Arteria centralis retinae', S, 'arterie', 'Gir blod til den indre delen av netthinnen.', 'Kommer inn gjennom synsnerven og deler seg i fire hovedgrener.', 'Tetter den seg, blir øyet plutselig blindt uten smerter.', ['arteria centralis retinae', 'a. centralis retinae'], fra=[.35, .1, 1])
e('netthinnens-vener', 'Netthinnens vener', 'Vena centralis retinae', S, 'vene', 'Fører blodet ut gjennom synsnerven.', 'Langs arteriene. Venene er litt tykkere og mørkere.', 'Med et oftalmoskop ser du årene direkte. Diabetes og høyt blodtrykk setter spor her.', ['vena centralis retinae', 'v. centralis retinae'], fra=[.35, .1, 1])
d('synsnerven', 'Synsnerven', 'Nervus opticus', 'eple', S, 'nerve', ['egen:synsnerve'], 'Fører synsinntrykkene til hjernen. Omtrent én million fibre.', 'Ut bak på øyet og gjennom canalis opticus.', 'Regnes som en del av hjernen og er dekket av hjernehinner.', ['nervus opticus', 'n. opticus'])
S = 'De rette øyemusklene'; B = dict(bort=['apen'])
d('rectus-superior', 'Øvre rette øyemuskel', 'Musculus rectus superior', 'muskler', S, 'muskel', 'Superior rectus muscle', 'Ser opp, og litt innover.', 'Fra senerringen bakerst i øyehulen til oversiden av øyet.', 'Nerve: n. oculomotorius (III).', **B)
d('rectus-inferior', 'Nedre rette øyemuskel', 'Musculus rectus inferior', 'muskler', S, 'muskel', 'Inferior rectus muscle', 'Ser ned, og litt innover.', 'Fra seneringen til undersiden av øyet.', 'Nerve: n. oculomotorius (III). Kan klemmes fast ved brudd i gulvet av øyehulen.')
d('rectus-medialis', 'Indre rette øyemuskel', 'Musculus rectus medialis', 'muskler', S, 'muskel', 'Medial rectus muscle', 'Ser innover mot nesen.', 'På nesesiden av øyet.', 'Nerve: n. oculomotorius (III).', fra=[-.6, .3, .8])
d('rectus-lateralis', 'Ytre rette øyemuskel', 'Musculus rectus lateralis', 'muskler', S, 'muskel', 'Lateral rectus muscle', 'Ser utover.', 'På tinningsiden av øyet.', 'Nerve: n. abducens (VI). Lammelse gir innoverskjeling og dobbeltsyn når man ser til siden.', **B)
S = 'De skrå øyemusklene'
d('obliquus-superior', 'Øvre skrå øyemuskel', 'Musculus obliquus superior', 'muskler', S, 'muskel2', 'Superior oblique muscle', 'Ser ned når øyet er vendt innover, og ruller øyet innover.', 'Langs innsiden av øyehulen, gjennom trinsen og tilbake til øyet.', 'Nerve: n. trochlearis (IV). Ved lammelse blir det vanskelig å gå ned trapper.', fra=[-.5, .6, .7], **B)
d('obliquus-inferior', 'Nedre skrå øyemuskel', 'Musculus obliquus inferior', 'muskler', S, 'muskel2', 'Inferior oblique muscle', 'Ser opp når øyet er vendt innover, og ruller øyet utover.', 'Fra gulvet i øyehulen, under øyet.', 'Nerve: n. oculomotorius (III).', fra=[.4, -.6, .8])
d('trochlea', 'Trinsen', 'Trochlea', 'muskler', S, 'brusk', 'Trochlea of superior oblique muscle', 'En liten bruskring som senen til m. obliquus superior løper gjennom.', 'Øverst og innerst foran i øyehulen.', '', fra=[-.3, .5, 1])
S = 'Løfter og feste'
d('levator-palpebrae', 'Øyelokksløfteren', 'Musculus levator palpebrae superioris', 'muskler', S, 'muskel', 'Levator palpebrae superioris', 'Løfter det øvre øyelokket.', 'Over m. rectus superior.', 'Nerve: n. oculomotorius (III). Lammelse gir hengende øyelokk (ptose).', ['levator palpebrae superioris'], **B)
d('senering', 'Seneringen', 'Anulus tendineus communis', 'muskler', S, 'sene', 'Common tendinous ring', 'Feste for de fire rette øyemusklene.', 'Bakerst i øyehulen, rundt synsnerven.', '', ['anulus tendineus communis', 'zinns ring'])
S = 'Øyelokkene'
d('tarsus-superior', 'Øvre øyelokksplate', 'Tarsus superior', 'taarer', S, 'tarsus', 'Superior tarsus', 'Gjør øyelokket stivt. Inneholder Meiboms kjertler, som smører tårefilmen.', 'I det øvre øyelokket.', 'Tett kjertel gir en kul i øyelokket (chalazion).', fra=[.35, .1, 1], **B)
d('tarsus-inferior', 'Nedre øyelokksplate', 'Tarsus inferior', 'taarer', S, 'tarsus', 'Inferior tarsus', 'Gjør det nedre øyelokket stivt.', 'I det nedre øyelokket.', '', fra=[.35, .1, 1])
S = 'Tåreapparatet'
d('taarekjertelen', 'Tårekjertelen', 'Glandula lacrimalis', 'taarer', S, 'kjertel', 'Lacrimal gland', 'Lager tårer som fukter øyet og skyller bort smuss.', 'Øverst og ytterst i øyehulen.', 'Styres av parasympatiske fibre fra n. facialis.', ['glandula lacrimalis'], **B)
d('taarekanalene', 'Tårekanalene', 'Canaliculi lacrimales', 'taarer', S, 'taare', ['Lacrimal canaliculus', 'Ampulla of lacrimal canaliculus'], 'Suger opp tårene fra den indre øyekroken.', 'I øyelokkene, innerst mot nesen.', '', ['canaliculus lacrimalis'], fra=[-.2, .1, 1])
d('taaresekken', 'Tåresekken', 'Saccus lacrimalis', 'taarer', S, 'taare', 'Lacrimal sac', 'Samler tårene før de går ned i nesen.', 'I gropen på innsiden av øyehulen.', '', ['saccus lacrimalis'], fra=[.1, .1, 1])
d('taaregangen', 'Tåregangen', 'Ductus nasolacrimalis', 'taarer', S, 'taare', 'Nasolacrimal duct', 'Fører tårene ned i nesen.', 'Munner ut under den nedre nesemuslingen.', 'Det er derfor nesen renner når du gråter. Hos spedbarn kan gangen være tett.', ['ductus nasolacrimalis'], fra=[.3, .1, 1])
S = 'Netthinnens lag'; R = 'netthinne'
def n(id, no, la, kind, f, p, x='', alt=(), **k): d(id, no, la, R, S, kind, 'egen:'+id, f, p, x, alt, **k)
n('nervefibre', 'Nervefiberlaget', 'Stratum neurofibrarum', 'nerve', 'Fibrene fra gangliecellene løper her mot synsnerven.', 'Innerst, nærmest glasslegemet.', 'Lyset må gjennom alle lagene før det treffer stavene og tappene.')
n('ganglieceller', 'Ganglieceller', 'Neura ganglionaria', 'gangl', 'Samler signalene og sender dem til hjernen gjennom synsnerven.', 'I den indre delen av netthinnen.', 'Det er disse cellene som dør ved glaukom.', ['ganglieceller'])
n('amakrine-celler', 'Amakrine celler', 'Neura amacrina', 'amak', 'Kobler mange ganglieceller sammen og hjelper med å oppdage bevegelse.', 'Mellom bipolarcellene og gangliecellene.')
n('bipolarceller', 'Bipolare celler', 'Neura bipolaria', 'bipo', 'Fører signalet fra stavene og tappene videre til gangliecellene.', 'I det midtre cellelaget.', '', ['bipolarceller'])
n('horisontalceller', 'Horisontalceller', 'Neura horizontalia', 'hori', 'Kobler sansecellene sammen på tvers og gjør kontraster tydeligere.', 'Rett under sansecellene.')
n('mullerceller', 'Müllerceller', 'Gliocyti radiales', 'mull', 'Støtteceller som holder netthinnen sammen og leder lyset innover.', 'Gjennom nesten hele netthinnen.', '', ['müllerceller'])
n('staver', 'Staver', 'Bacilla', 'stav', 'Ser i svakt lys, men ikke farger. Inneholder rhodopsin.', 'Ytterst i netthinnen, flest ute til sidene. Omtrent 120 millioner.', 'Mangel på vitamin A gir nattblindhet.', ['stavceller', 'stav'])
n('tapper', 'Tapper', 'Coni', 'tapp', 'Ser farger og detaljer i godt lys. Tre typer: blå, grønn og rød.', 'Tettest i den gule flekken. Omtrent 6 millioner.', 'Mangler én type, blir man fargeblind. Det er vanligst hos menn, fordi genet ligger på X-kromosomet.', ['tappceller', 'tapp'])
n('pigmentepitelet', 'Pigmentepitelet', 'Stratum pigmentosum retinae', 'pigm', 'Fanger opp strølys, bryter ned gamle biter av sansecellene og fornyer synspigmentet.', 'Ytterst i netthinnen, mot årehinnen.', 'Ved netthinneløsning slipper resten av netthinnen fra dette laget.')
n('choriocapillaris', 'Årehinnens kapillærer', 'Lamina choroidocapillaris', 'aarehinne', 'Gir oksygen og næring til stavene og tappene.', 'Under pigmentepitelet.')
GRUPPER = {
 'Den ytre hinnen': dict(la='Tunica fibrosa bulbi', om='Øyet har tre hinner utenpå hverandre. Den ytterste gir styrke og form.', felt=[]),
 'Årehinnelaget (uvea)': dict(la='Tunica vasculosa bulbi', om='Den midterste hinnen, full av blodårer og pigment.', felt=[['Akkommodasjon', 'Muskelen i strålelegemet strammer seg, trådene slakker og linsen blir rund']]),
 'De rette øyemusklene': dict(la='Musculi recti bulbi', om='Huskeregel for nervene: LR6 SO4, resten 3. Ytre rette muskel har nerve VI, øvre skrå har nerve IV, og resten har nerve III.', felt=[]),
 'De skrå øyemusklene': dict(la='Musculi obliqui bulbi', om='De skrå musklene ruller øyet og ser opp og ned når øyet er vendt innover.', felt=[]),
 'Tåreapparatet': dict(la='Apparatus lacrimalis', om='Tårene går fra kjertelen øverst ute, over øyet, inn i kanalene ved øyekroken og ned i nesen.', felt=[]),
 'Netthinnens lag': dict(la='Retina', om='Et lite utsnitt, sterkt forstørret. Lyset kommer ovenfra i modellen. Signalet går motsatt vei: fra staver og tapper, til bipolare celler, til ganglieceller.', felt=[]),
}
STD = dict(tett=3e6, minst=300, mest=14000, steg=5e-6)
PYNT = [dict(z=['egen:lokk'], mid=False, kind='hud', region='taarer', valg=dict(mest=12000)), dict(z=['egen:buk-aarer'], valg=dict(tett=9e9, mest=90000, glatt=0), kind='arterie', region='eple', bort=['apen']), dict(z=['egen:bunn'], valg=dict(glatt=0), kind='bunn', region='netthinne')]
def egne(D):
    from .form import kurve, ror, kule, slaa, dreid, bue, ramme, enhet
    U = {}; rng = np.random.default_rng(2); s = D['Sclera.l'][0]; C = (s.min(0)+s.max(0))/2; A = D['Cornea.l'][0]; ax = (A.min(0)+A.max(0))/2-C; C = C; R = ramme(ax); mm = 1e-3*12.4/12
    W0, W1 = 112, 342                                                      # den åpne delen vender ut og opp
    def dobbel(id, prof, hel=72, **k):
        p = np.array(prof, float)*mm; U['egen:'+id] = dreid(p, C, R, 0, 360, hel, **k); U['egen:'+id+'-apen'] = dreid(p, C, R, W0, W1, int(hel*.7), **k)
    zc = 5.3; lim = np.degrees(np.arcsin(5.8/7.8))
    dobbel('hornhinnen', np.r_[bue(7.8, .2, lim+3, 24, zc), bue(7.15, lim+3, .2, 24, zc)])
    dobbel('senehinnen', np.r_[bue(12, 28.5, 179.8, 60), bue(11.25, 179.8, 31, 60)])
    dobbel('bindehinnen', np.r_[bue(12.12, 29.5, 62, 20), bue(12.02, 62, 29.5, 20)])
    t = np.linspace(0, 2*np.pi, 15)[:-1]; dobbel('schlemms-kanal', np.c_[6.05+.24*np.cos(t), 9.95+.16*np.sin(t)])
    dobbel('aarehinnen', np.r_[bue(11.2, 56, 179.8, 50), bue(10.85, 179.8, 56, 50)])
    dobbel('netthinnen', np.r_[bue(10.8, 60, 179.8, 50), bue(10.45, 179.8, 60, 50)])
    dobbel('straalelegemet', np.r_[bue(11.2, 33, 57, 16), bue(10.7, 57, 50, 5), [[7.2, 7.6], [6.35, 8.15], [5.9, 8.7]]], 288, bolge=lambda a, p: .28*np.sin(a*36)*np.exp(-((p[:, 1]-7.9)/.7)**2)*(p[:, 0] < 8))
    ir = np.r_[[[5.95, 9.05]], np.c_[np.linspace(5.6, 2.1, 14), 9.35+.12*np.sin(np.linspace(0, 9, 14))], [[1.85, 9.3], [1.9, 9.1]], np.c_[np.linspace(2.3, 5.6, 8), np.full(8, 8.95)]]
    dobbel('regnbuehinnen', ir, 160, bolge=lambda a, p: 0*p[:, 0]); dobbel('linsen', np.r_[np.c_[4.5*np.sin(np.linspace(.01, np.pi/2, 16)), 6.9+1.75*np.cos(np.linspace(.01, np.pi/2, 16))], np.c_[4.5*np.sin(np.linspace(np.pi/2, np.pi-.01, 16)), 6.9+2.35*np.cos(np.linspace(np.pi/2, np.pi-.01, 16))]])
    dobbel('fremre-kammer', np.r_[bue(7.05, .2, lim+1, 20, zc), [[5.6, 9.6]], np.c_[np.linspace(5.4, 1.85, 8), np.full(8, 9.55)], [[1.8, 9.2], [1.7, 8.55], [.02, 8.72]]])
    dobbel('glasslegemet', np.r_[[[.02, 4.45]], np.c_[4.6*np.sin(np.linspace(.2, 1.45, 10)), 6.85-2.5*np.cos(np.linspace(.2, 1.45, 10))], [[6.3, 7.2]], bue(10.4, 52, 179.8, 50)])
    P = lambda r, z, a: C+mm*(r*np.cos(a)*R[0]+r*np.sin(a)*R[1]+z*R[2])
    def zon(a0, a1, n): X = [ror(np.array([P(6.9, 7.65+.25*(j % 3-1), a), P(4.42, 6.9+.5*(j % 3-1), a)]), .035*mm, 5) for j, a in enumerate(np.radians(np.linspace(a0, a1, n)))]; return slaa(X)
    U['egen:zonulatraadene'] = zon(0, 360, 145); U['egen:zonulatraadene-apen'] = zon(W0+1, W1-1, 92)
    # Papillen ligger litt mot nesen, den gule flekken i midten. kp: vinkler på kulen i grader (ut til siden, opp)
    v, f = D['Optic nerve (II).l']; q = np.linalg.norm(v-C, axis=1)/mm; u_ = enhet((v[(q > 11) & (q < 13.5)]-C).mean(0)); PX, PY = np.degrees(np.arctan2(u_@R[0], -u_@R[2])), np.degrees(np.arcsin(u_@R[1])); print('papille', PX, PY); k = q[f].mean(1) > 11.5; f = f[k]; u_, g = np.unique(f, return_inverse=True); U['egen:synsnerve'] = (v[u_], g.reshape(-1, 3))
    def kp(x, y, r=10.38): a, b = np.radians([x, y]); return C+mm*r*enhet(np.sin(a)*np.cos(b)*R[0]+np.sin(b)*R[1]-np.cos(a)*np.cos(b)*R[2])
    def skive(x, y, rad, r, grop): c = kp(x, y, r); Q = ramme(C-c); q = np.linspace(0, 1, 9); return dreid(np.r_[np.c_[np.maximum(rad*q, .01), grop(q)], np.c_[np.maximum(rad*q[::-1], .01), np.full(9, -.12)]]*mm, c, Q, 0, 360, 40)
    U['egen:gule-flekk'] = skive(4, -2, 1.5, 10.4, lambda q: .1*(1-q**4)-.13*np.exp(-(q/.3)**2)); U['egen:synsnervepapillen'] = skive(PX, PY, .95, 10.4, lambda q: .2*(1-q**4)-.3*np.exp(-(q/.45)**2))
    def gren(x, y, v, L, r, n, ut, f):                                     # årer som deler seg og holder seg unna den gule flekken
        p = [(x, y)]; b = f*.3
        for i in range(int(L)): v += b*.035+rng.normal(0, .05); x += 3.1*np.cos(v); y += 3.1*np.sin(v); p.append((x, y))
        p = np.array(p); ut.append(ror(kurve([kp(a, c, 10.36) for a, c in p], len(p)*3, False), np.linspace(r, r*.45, len(p)*3)*mm, 7))
        if n:
            for k in range(3 if L > 10 else 2): i = int(len(p)*(.25+.25*k)); w = np.arctan2(*(p[min(i+1, len(p)-1)]-p[i])[::-1]); gren(*p[i], w+(-1)**k*.75*1, L*.55, r*.62, n-1, ut, 0)
    for id, r, o in (('netthinnens-arterier', .13, 0), ('netthinnens-vener', .17, .17)):
        X = []; [gren(PX+o*3, PY, a+o, l, r, 2, X, f) for a, l, f in ((1.0, 24, -1), (-1.0, 24, 1), (2.3, 15, 1), (-2.3, 15, -1))]; U['egen:'+id] = slaa(X); v, f = U['egen:'+id]; m = v[f].mean(1)-C; a = np.degrees(np.arctan2(m@R[1], m@R[0])) % 360; U['egen:'+id+'-apen'] = (v, f[(a > W0+1) & (a < W1-1)])
    U['egen:buk-aarer'] = slaa([ror(kurve([C+mm*12.1*enhet(np.cos(a+.1*np.sin(b*6))*np.sin(b)*R[0]+np.sin(a+.1*np.sin(b*6))*np.sin(b)*R[1]+np.cos(b)*R[2]) for b in np.radians(np.linspace(62, 33, 8))], 24, False), np.linspace(.11, .035, 24)*mm, 6) for a in np.linspace(0, 6.1, 17)])
    U['egen:lokk'] = slaa([D[k] for k in ('HUD:Orbital region.l', 'HUD:Hairs of eyebrow.l') if k in D][:1])
    # ---------- Netthinnen på nært hold: blokk på 26 x 12 mm, plassert under øyet ----------
    M = np.array([C[0], C[1]-.075, C[2]]); q = lambda m: (M+np.asarray(m[0])*1e-3, m[1]); T = lambda id, X: U.__setitem__('egen:'+id, q(slaa(X))); K = lambda p, n=20: kurve(np.array(p, float)*1e3, n); el = lambda c, r, n=14, m=10: kule(c, r, n, m)
    def soyle(c, h, r0, r1, n=14): return ror(np.array([c, [c[0], c[1]+h, c[2]]]), [r0, r1], n)
    bx, bz = np.meshgrid(np.arange(-12, 12.1, 1.5), np.arange(-4.5, 4.6, 1.5)); cel = [(a+(.75 if j % 2 else 0), b) for j, rad_ in enumerate(zip(bx, bz)) for a, b in zip(*rad_)]; cel = [c for c in cel if c[0] < 12.6]
    T('bunn', [el((0, -13.4, 0), (14, .5, 6.3), 40, 8)]) ; U['egen:bunn'] = q(slaa([(np.array([[x, y, z] for x in (-13, 13.3) for y in (-14, -11.9) for z in (-5.6, 5.6)]), np.array([[0, 1, 3], [0, 3, 2], [4, 6, 7], [4, 7, 5], [0, 4, 5], [0, 5, 1], [2, 3, 7], [2, 7, 6], [0, 2, 6], [0, 6, 4], [1, 5, 7], [1, 7, 3]]))]))
    X = [ror(K([(-13.2, -12.4+.1*np.sin(z), z), (-6, -12.1, z+.5), (0, -12.4, z-.4), (7, -12.1, z+.4), (13.4, -12.4, z)], 50), .55, 9) for z in (-4.2, -1.4, 1.4, 4.2)]+[ror(K([(x, -12.3, -4.6), (x+.6, -12, -1), (x-.5, -12, 2), (x+.2, -12.3, 4.6)], 30), .42, 8) for x in np.arange(-11, 12, 3.6)]; T('choriocapillaris', X)
    T('pigmentepitelet', [ror(np.array([[a, -11.1, b], [a, -10.95, b], [a, -9.9, b], [a, -9.75, b]]), [.6, .8, .8, .6], 6) for a, b in cel]+[ror(K([(a+u, -9.9, b+w), (a+u*1.1, -9, b+w*1.1)], 4), [.1, .1, .06, .03], 5) for a, b in cel for u, w in ((.45, .2), (-.4, .35), (0, -.45))])
    st, ta, bi = [], [], []
    for i, (a, b) in enumerate(cel):
        if i % 5 == 2: ta.append((a, b))
        else: st.append((a, b))
    T('staver', [s_ for a, b in st for s_ in (soyle((a, -8.9, b), 3.5, .3, .3, 10), soyle((a, -5.3, b), 1.9, .33, .24, 10), el((a, -2.3+.5*((a*7+b) % 1-.5), b), (.48, .6, .48), 12, 8), ror(K([(a, -3.4, b), (a, -1.6, b), (a, -.6, b)], 8), .1, 6), el((a, -.5, b), (.2, .2, .2), 8, 6))])
    T('tapper', [s_ for a, b in ta for s_ in (ror(np.array([[a, -8.3, b], [a, -6.2, b], [a, -5.5, b]]), [.16, .42, .5], 12), ror(np.array([[a, -5.3, b], [a, -4.4, b], [a, -3.4, b]]), [.52, .6, .3], 12), el((a, -2.5, b), (.56, .72, .56), 12, 8), ror(K([(a, -3, b), (a, -1.6, b), (a, -.5, b)], 8), .15, 7), el((a, -.4, b), (.38, .2, .38), 10, 6))])
    hc = [(-8, -1.5), (-1.5, 2), (5, -2.5), (10, 2.5)]; T('horisontalceller', [el((a, .55, b), (.7, .42, .6), 14, 9) for a, b in hc]+[ror(K([(a, .5, b), (a+2*np.cos(v), .4, b+1.3*np.sin(v)), (a+3.3*np.cos(v), -.15, b+2.1*np.sin(v))], 12), np.linspace(.17, .05, 12), 6) for a, b in hc for v in np.arange(0, 6.2, .9)])
    bc = [(a+.3, b+.2) for i, (a, b) in enumerate(cel) if i % 4 == 1]; X = []
    for i, (a, b) in enumerate(bc):
        y = 1.7+.7*(i % 2); X += [el((a, y, b), (.46, .66, .46), 12, 8), ror(K([(a, y, b), (a, .7, b), (a, .1, b)], 8), .11, 6), ror(K([(a, y, b), (a+.1, 3.4, b), (a, 4.6+.5*(i % 3), b)], 10), .1, 6)]
        for v in (0, 2.1, 4.2): X += [ror(K([(a, .25, b), (a+.5*np.cos(v), -.2, b+.5*np.sin(v))], 4), .06, 5), ror(K([(a, 4.5+.5*(i % 3), b), (a+.5*np.cos(v), 5+.5*(i % 3), b+.5*np.sin(v))], 4), .07, 5)]
    T('bipolarceller', X)
    ac = [(-10, 2.5), (-4.5, -2), (1.5, .5), (7.3, 3), (9, -3.2)]; T('amakrine-celler', [el((a, 3.6, b), (.6, .55, .6), 14, 9) for a, b in ac]+[ror(K([(a, 3.8, b), (a+.6*np.cos(v), 4.7, b+.6*np.sin(v)), (a+2.2*np.cos(v), 5.1, b+1.6*np.sin(v))], 12), np.linspace(.15, .05, 12), 6) for a, b in ac for v in np.arange(.3, 6.2, 1.05)])
    gc = [(-10.5, -1.5), (-6, 2.2), (-2, -2.8), (2.6, 2.4), (6.3, -1), (10.6, 1.2)]; T('ganglieceller', [el((a, 7.4, b), (1.05, .85, 1), 18, 12) for a, b in gc]+[ror(K([(a, 7.2, b), (a+.9*np.cos(v), 6.3, b+.9*np.sin(v)), (a+1.9*np.cos(v), 5.6, b+1.7*np.sin(v))], 12), np.linspace(.22, .06, 12), 6) for a, b in gc for v in np.arange(0, 6.2, 1.05)])
    T('nervefibre', [ror(K([(a, 7.9, b), (a-.8, 8.8, b), (a-2.5, 9.1+.15*(i % 2), b*.95), (-9, 9.15+.15*(i % 2), b*.9), (-13.4, 9.1, b*.9)] if a > -9 else [(a, 7.9, b), (a-.6, 8.8, b), (-13.4, 9.1, b)], 40), .19, 8) for i, (a, b) in enumerate(gc)]+[ror(K([(13.2, 9.2, b), (4, 9.35, b+.3), (-5, 9.2, b-.2), (-13.4, 9.3, b)], 40), .17, 7) for b in np.arange(-4.8, 5, 1.05)])
    T('mullerceller', [s_ for a, b in [(-7.3, -4), (-.3, 4.1), (3.7, -4.3), (11.9, -.6), (-12, 4)] for s_ in (ror(K([(a, -4, b), (a+.1, 0, b), (a, 2.6, b), (a+.1, 6, b), (a, 8.4, b)], 40), .17+.16*np.exp(-np.linspace(-3.5, 3.5, 40)**2), 8), ror(np.array([[a, 8.2, b], [a, 8.75, b]]), [.2, .8], 12))])
    return U
