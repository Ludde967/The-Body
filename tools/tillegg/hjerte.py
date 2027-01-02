"""Hjertet. Kamrene, klaffene, papillemusklene, kransårene og de store årene er fra Z-Anatomy. Det åpne hjertet er de samme delene skåret over. Ledningssystemet, hjerteveggen og hjertemuskelcellen er tegnet for dette prosjektet."""
import numpy as np
from .form import EGEN
O = []
def d(id, no, la, region, sub, kind, z, f, p, x='', alt=(), **kw): O.append(dict(id=id, no=no, la=la, region=region, sub=sub, kind=kind, z=z if isinstance(z, list) else [z], f=f, p=p, x=x, alt=list(alt), mid=True, **{**({'valg': EGEN} if str(z).startswith('egen') else {}), **kw}))
AP = lambda id: dict(snitt={'apen': ['egen:'+id+'-apen']}); S = 'Kamrene'; R = 'kamre'; M = [['hjertemuskel', 'hjertemuskelen']]
d('hoyre-forkammer', 'Høyre forkammer', 'Atrium dextrum', R, S, 'hoyre1', 'Right atrium', 'Tar imot oksygenfattig blod fra hulvenene og fra hjertets egne vener.', 'Til høyre og litt foran. Danner høyre hjertegrense på røntgen.', 'Trykk 0 til 8 mmHg. Crista terminalis skiller den glatte delen fra den ru delen med kammuskler.', ['right atrium', 'høyre atrium'], **AP('ra'))
d('hoyre-hjertekammer', 'Høyre hjertekammer', 'Ventriculus dexter', R, S, 'hoyre2', 'Right ventricle', 'Pumper oksygenfattig blod til lungene.', 'Lengst framme, rett bak brystbeinet.', 'Veggen er 3 til 5 mm. Trykk omtrent 25/5 mmHg. Et stikk i brystet treffer oftest dette kammeret.', ['høyre ventrikkel'], **AP('rv'))
d('venstre-forkammer', 'Venstre forkammer', 'Atrium sinistrum', R, S, 'venstre1', 'Left atrium', 'Tar imot oksygenrikt blod fra de fire lungevenene.', 'Lengst bak, rett foran spiserøret.', 'Ved atrieflimmer dannes blodpropper oftest i hjerteøret (auricula). Ses best med ultralyd fra spiserøret.', ['venstre atrium'], **AP('la'))
d('venstre-hjertekammer', 'Venstre hjertekammer', 'Ventriculus sinister', R, S, 'venstre2', 'Left ventricle', 'Pumper oksygenrikt blod ut til hele kroppen.', 'Til venstre og bak. Danner hjertespissen.', 'Veggen er 8 til 12 mm. Trykk omtrent 120/8 mmHg. Spissen kjennes i 5. ribbeinsmellomrom i midtklavikulærlinjen.', ['venstre ventrikkel'], mikro=M, **AP('lv'))
S = 'De store årene'; R = 'kamre'
d('aorta-ascendens', 'Oppadstigende aorta', 'Aorta ascendens', R, S, 'arterie', 'Ascending aorta', 'Fører blodet ut fra venstre hjertekammer.', 'Fra aortaklaffen til aortabuen.', 'Normalt under 4 cm bred. En rift i innerveggen her (aortadisseksjon type A) er en akutt operasjon.', ['aorta ascendens'], **AP('ao'))
d('aortabuen', 'Aortabuen', 'Arcus aortae', R, S, 'arterie2', 'Aortic arch', 'Gir grener til hodet og armene.', 'Bøyer seg bakover og til venstre, over venstre hovedbronkie.', 'Trykkfølere i buen melder om blodtrykket via n. vagus.', ['arcus aortae'])
d('lungearterien', 'Lungearterien', 'Truncus pulmonalis', R, S, 'lungeart', ['Pulmonary trunk', 'Bifurcation of pulmonary trunk', 'Right pulmonary artery', 'egen:lpa'], 'Fører oksygenfattig blod til lungene.', 'Foran aorta, deler seg i høyre og venstre.', 'En blodpropp her er en lungeemboli.', ['truncus pulmonalis', 'lungearteriestammen'], **AP('pt'))
d('lungevenene', 'Lungevenene', 'Venae pulmonales', R, S, 'lungeven', ['Left inferior pulmonary vein', 'Left superior pulmonary vein', 'Right inferior pulmonary vein', 'Right superior pulmonary vein'], 'Fører oksygenrikt blod til venstre forkammer.', 'To fra hver lunge, bak.', 'Atrieflimmer starter ofte i muskelceller i munningen av disse.', ['vv. pulmonales'], fra=[-.1, .1, -1])
d('ovre-hulvene', 'Øvre hulvene', 'Vena cava superior', R, S, 'vene', 'Superior vena cava', 'Fører blod fra hodet og armene til høyre forkammer.', 'Øverst til høyre.', '', ['vena cava superior', 'v. cava superior'])
S = 'Klaffene'; R = 'klaffer'; B = dict(fra=[-.1, .5, 1])
d('trikuspidalklaffen', 'Trikuspidalklaffen', 'Valva atrioventricularis dextra', R, S, 'klaff1', ['Inferior leaflet of right atrioventricular valve', 'Septal leaflet of right atrioventricular valve'], 'Hindrer at blodet går tilbake til høyre forkammer.', 'Mellom høyre forkammer og høyre hjertekammer.', 'Har tre flikker (fremre, bakre og septale). Modellen viser den bakre og den septale. Lyttes best nederst ved venstre kant av brystbeinet.', ['tricuspidalklaffen', 'valva tricuspidalis'], **B)
d('mitralklaffen', 'Mitralklaffen', 'Valva atrioventricularis sinistra', R, S, 'klaff2', 'Posterior leaflet of left atrioventricular valve', 'Hindrer at blodet går tilbake til venstre forkammer.', 'Mellom venstre forkammer og venstre hjertekammer.', 'Har to flikker. Modellen viser den bakre. Lyttes best ved hjertespissen. Lekkasje gir en blåselyd gjennom hele systolen.', ['valva mitralis', 'bikuspidalklaffen'], **B)
d('pulmonalklaffen', 'Pulmonalklaffen', 'Valva trunci pulmonalis', R, S, 'klaff3', ['Anterior semilunar leaflet of pulmonary valve', 'Left semilunar leaflet of pulmonary valve', 'Right semilunar leaflet of pulmonary valve'], 'Hindrer at blodet går tilbake til høyre hjertekammer.', 'Ved starten av lungearterien. Den forreste av de fire klaffene.', 'Tre lommer. Lyttes best i 2. ribbeinsmellomrom på venstre side.', ['valva trunci pulmonalis'], fra=[.1, .7, 1])
d('aortaklaffen', 'Aortaklaffen', 'Valva aortae', R, S, 'klaff4', ['Left coronary leaflet', 'Right coronary leaflet', 'Non-coronary leaflet'], 'Hindrer at blodet går tilbake til venstre hjertekammer.', 'Ved starten av aorta, midt i hjertet.', 'Tre lommer. Kransarteriene går ut rett over to av dem. Trang klaff (aortastenose) gir en blåselyd som stråler ut til halsen. Lyttes i 2. ribbeinsmellomrom på høyre side.', ['valva aortae'], fra=[-.2, 1, .5])
S = 'Papillemusklene'
d('fremre-papillemuskel-h', 'Fremre papillemuskel i høyre kammer', 'Musculus papillaris anterior ventriculi dextri', R, S, 'pap1', 'Anterior papillary muscle of right ventricle', 'Strammer senetrådene til trikuspidalklaffen.', 'På forveggen av høyre hjertekammer.', 'Høyre ledningsgren når den gjennom moderatorbåndet.', fra=[-.1, .3, 1])
d('bakre-papillemuskel-h', 'Bakre papillemuskel i høyre kammer', 'Musculus papillaris posterior ventriculi dextri', R, S, 'pap2', 'Inferior papillary muscle of right ventricle', 'Strammer senetrådene til trikuspidalklaffen.', 'På bunnen av høyre hjertekammer.', fra=[-.1, .3, 1])
d('septale-papillemuskel', 'Septale papillemuskel', 'Musculus papillaris septalis', R, S, 'pap3', 'Septal papillary muscle of right ventricle', 'Strammer senetrådene til den septale flikken.', 'På skilleveggen i høyre hjertekammer.', fra=[-.2, .3, 1])
d('papillemuskel-v', 'Papillemusklene i venstre kammer', 'Musculi papillares ventriculi sinistri', R, S, 'pap4', 'Inferior papillary muscle of left ventricle', 'Strammer senetrådene til mitralklaffen.', 'En fremre og en bakre, på ytterveggen.', 'Den bakre får oftest blod fra bare én arterie og kan ryke etter et hjerteinfarkt. Da svikter klaffen brått.', ['mm. papillares'], fra=[.1, .4, 1])
S = 'Kransarteriene'; R = 'kranser'
d('venstre-hovedstamme', 'Venstre hovedstamme', 'Arteria coronaria sinistra', R, S, 'kr1', 'Left coronary artery', 'Forsyner det meste av venstre hjertekammer.', 'Fra venstre lomme i aortaklaffen. Bare 1 til 2 cm lang før den deler seg i to.', 'En tett hovedstamme er livstruende.', ['a. coronaria sinistra', 'venstre kransarterie', 'LMCA'], fra=[.3, .5, 1])
d('lad', 'Fremre nedadgående gren', 'Ramus interventricularis anterior', R, S, 'kr2', 'Anterior interventricular artery', 'Forsyner forveggen, spissen og fremre to tredeler av skilleveggen.', 'I furen foran mellom kamrene.', 'Kalles LAD. Tettes oftest. Gir ST-heving i V1 til V4.', ['LAD', 'left anterior descending', 'ramus interventricularis anterior'], fra=[.3, .1, 1])
d('septalgrener', 'Septalgrenene', 'Rami interventriculares septales', R, S, 'kr3', 'Septal branches of anterior interventricular artery', 'Forsyner skilleveggen og ledningsgrenene.', 'Går rett inn i skilleveggen fra LAD.', 'Et infarkt her kan gi grenblokk.', fra=[.3, .2, 1])
d('circumflexa', 'Omslyngende gren', 'Ramus circumflexus', R, S, 'kr4', 'Circumflex artery of heart', 'Forsyner venstre forkammer og sideveggen av venstre hjertekammer.', 'Rundt venstre side i furen mellom forkammer og kammer.', 'Kalles CX. Gir ST-heving i I, aVL, V5 og V6.', ['CX', 'LCX', 'arteria circumflexa'], fra=[1, .15, .1])
d('marginalgren', 'Venstre marginalgren', 'Ramus marginalis sinister', R, S, 'kr5', 'Marginal artery', 'Forsyner sideveggen av venstre hjertekammer.', 'Fra den omslyngende grenen, langs venstre kant.', fra=[1, .1, .2])
d('hoyre-kransarterie', 'Høyre kransarterie', 'Arteria coronaria dextra', R, S, 'kr6', 'Right coronary artery', 'Forsyner høyre hjertekammer, og hos de fleste også sinusknuten, AV-knuten og undersiden av hjertet.', 'I furen mellom høyre forkammer og kammer, rundt til undersiden.', 'Kalles RCA. Gir ST-heving i II, III og aVF, ofte med langsom puls.', ['RCA', 'a. coronaria dextra'], fra=[-.5, .05, 1])
d('posterolateral-gren', 'Bakre sidegren', 'Ramus posterolateralis dexter', R, S, 'kr7', 'Right inferolateral branch of right coronary artery', 'Forsyner baksiden av venstre hjertekammer.', 'Enden av høyre kransarterie, på undersiden.', 'Kommer bakre nedadgående gren fra høyre kransarterie, er hjertet «høyredominant». Det gjelder rundt 80 prosent.', fra=[0, -.8, -.6])
S = 'Hjertets vener'
d('store-hjertevene', 'Den store hjertevenen', 'Vena cardiaca magna', R, S, 'vn1', 'Great cardiac vein', 'Tømmer forsiden av hjertet.', 'Følger LAD og videre rundt til baksiden.', '', ['v. cardiaca magna', 'vena cordis magna'], fra=[.6, .1, 1])
d('midtre-hjertevene', 'Den midtre hjertevenen', 'Vena cardiaca media', R, S, 'vn2', 'Middle cardiac vein', 'Tømmer undersiden av hjertet.', 'I furen bak mellom kamrene.', '', ['v. cardiaca media'], fra=[0, -.9, -.4])
d('lille-hjertevene', 'Den lille hjertevenen', 'Vena cardiaca parva', R, S, 'vn3', '????????', 'Tømmer høyre hjertekammer.', 'Langs høyre kant av hjertet.', '', ['v. cardiaca parva'], fra=[-.5, 0, 1])
d('bakre-kammervener', 'Bakre kammervener', 'Venae ventriculi sinistri posteriores', R, S, 'vn4', ['Inferior vein of left ventricle', "Inferior vein of left ventricle (//Posterior '')"], 'Tømmer baksiden av venstre hjertekammer.', 'På baksiden av venstre hjertekammer.', fra=[.5, -.5, -.8])
d('sinus-coronarius', 'Kranssinus', 'Sinus coronarius', R, S, 'vn5', 'Coronary sinus', 'Samler blodet fra de fleste hjertevenene og tømmer det i høyre forkammer.', 'Bak, i furen mellom venstre forkammer og kammer.', 'Ledningen til en pacemaker for venstre kammer legges inn her.', ['sinus coronarius', 'koronarsinus'], fra=[0, -.5, -1])
S = 'Ledningssystemet'; R = 'ledning'; E = lambda k: 'egen:'+k; B = dict(fra=[-.1, .35, 1])
d('sinusknuten', 'Sinusknuten', 'Nodus sinuatrialis', R, S, 'led1', E('sa'), 'Hjertets egen pacemaker. Lager 60 til 100 slag i minuttet.', 'Øverst i høyre forkammer, ved øvre hulvene.', 'Får blod fra høyre kransarterie hos omtrent 60 prosent. N. vagus senker farten, sympatikus øker den.', ['SA-knuten', 'nodus sinuatrialis'], **B)
d('internodale-baner', 'Banene mellom knutene', 'Tractus internodales', R, S, 'led2', E('inter'), 'Leder impulsen gjennom høyre forkammer til AV-knuten.', 'Tre bunter i veggen av høyre forkammer.', 'Gir P-bølgen på EKG sammen med Bachmanns bunt.', **B)
d('bachmanns-bunt', 'Bachmanns bunt', 'Fasciculus interatrialis', R, S, 'led3', E('bach'), 'Leder impulsen til venstre forkammer, så forkamrene slår samtidig.', 'Over taket mellom forkamrene.', '', ['bachmanns bunt'], **B)
d('av-knuten', 'AV-knuten', 'Nodus atrioventricularis', R, S, 'led4', E('av'), 'Holder impulsen igjen omtrent 0,1 sekund, så kamrene rekker å fylles.', 'Nederst i skilleveggen mellom forkamrene, i Kochs trekant.', 'Forsinkelsen ses som PR-tiden på EKG. Lang PR-tid betyr AV-blokk grad 1.', ['nodus atrioventricularis'], **B)
d('his-bunten', 'His-bunten', 'Fasciculus atrioventricularis', R, S, 'led5', E('his'), 'Den eneste normale elektriske forbindelsen mellom forkamrene og kamrene.', 'Går gjennom den bindevevsplaten som skiller forkamre og kamre.', 'En ekstra forbindelse utenom gir WPW-syndrom med deltabølge.', ['bundle of his', 'His bunt'], **B)
d('hoyre-gren', 'Høyre ledningsgren', 'Crus dextrum', R, S, 'led6', E('rbb'), 'Leder impulsen til høyre hjertekammer.', 'På høyre side av skilleveggen, gjennom moderatorbåndet til fremre papillemuskel.', 'Høyre grenblokk gir rSR i V1.', ['crus dextrum', 'høyre grein'], **B)
d('venstre-gren', 'Venstre ledningsgren', 'Crus sinistrum', R, S, 'led7', E('lbb'), 'Leder impulsen til venstre hjertekammer. Deler seg i en fremre og en bakre gren.', 'På venstre side av skilleveggen.', 'Nyoppstått venstre grenblokk med brystsmerter behandles som et mulig infarkt.', ['crus sinistrum', 'venstre grein'], fra=[.35, .5, 1])
d('purkinjefibre', 'Purkinjefibrene', 'Rami subendocardiales', R, S, 'led8', E('purk'), 'Sprer impulsen lynraskt (omtrent 4 meter i sekundet) til hele kammermuskelen.', 'Et nett rett under den innerste hinnen i kamrene.', 'Kan selv lage 20 til 40 slag i minuttet hvis alt over svikter.', ['purkinjefibrene', 'rami subendocardiales'], **B)
S = 'Hjerteveggen'; R = 'vegg'
def t(id, no, la, kind, f, p, x='', alt=(), **k): d(id, no, la, R, S, kind, 'egen:'+id, f, p, x, alt, **k)
t('fibros-pericard', 'Den ytre hjerteposen', 'Pericardium fibrosum', 'fib', 'Holder hjertet på plass og hindrer at det utvides for mye.', 'Ytterst. Vokst fast til mellomgulvet.', 'Smertenervene går i n. phrenicus, derfor kan smerten kjennes i skulderen.', ['pericardium fibrosum', 'hjerteposen'])
t('parietal-pericard', 'Det ytre hinnebladet', 'Lamina parietalis pericardii serosi', 'serosa', 'Lager litt væske så hjertet glir lett.', 'På innsiden av hjerteposen.')
t('perikardhulen', 'Hulrommet i hjerteposen', 'Cavitas pericardiaca', 'vaske', 'Inneholder 15 til 50 ml væske som smører.', 'Mellom de to hinnebladene.', 'Fylles det raskt med blod, klemmes hjertet sammen (hjertetamponade): lavt blodtrykk, utspilte halsvener og svake hjertelyder.', ['cavitas pericardiaca', 'perikardhulen'])
t('epicard', 'Epikard', 'Epicardium', 'epi', 'Det ytterste laget av selve hjertet.', 'Det samme som det indre hinnebladet.', 'Betennelse i hinnene (perikarditt) gir smerter som letter når du lener deg framover.', ['epikardiet', 'lamina visceralis'])
t('epicardfett', 'Fettlaget med kransårene', 'Tela subepicardiaca', 'fett', 'Beskytter kransårene, som ligger her.', 'Under epikard.')
t('kransarterie-i-vegg', 'Kransarterie', 'Arteria coronaria', 'arterie', 'Sender grener innover i muskelen.', 'I fettlaget.', 'Muskelen får blod når hjertet slapper av (diastolen). Innerste del får minst og skades først.')
t('hjertevene-i-vegg', 'Hjertevene', 'Vena cardiaca', 'vene', 'Fører blodet tilbake til høyre forkammer.', 'Ved siden av arterien.')
t('myokard-ytre', 'Ytre muskellag', 'Myocardium, stratum externum', 'my1', 'Går på skrå rundt hjertet og vrir spissen når det trekker seg sammen.', 'Ytterst i hjertemuskelen.', '', ['ytre myokard'])
t('myokard-midtre', 'Midtre muskellag', 'Myocardium, stratum medium', 'my2', 'Går i ring og klemmer kammeret sammen.', 'I midten. Tykkest i venstre kammer.', '', ['midtre myokard'], mikro=M)
t('myokard-indre', 'Indre muskellag', 'Myocardium, stratum internum', 'my3', 'Går på skrå motsatt vei og trekker klaffene ned mot spissen.', 'Innerst i hjertemuskelen.', 'Lagene virker sammen som når du vrir en klut. Derfor tømmes over halvparten av blodet i hvert slag.', ['indre myokard'])
t('purkinje-i-vegg', 'Purkinjeceller', 'Myofibrae conducentes purkinjienses', 'led8', 'Store, lyse celler som leder strømmen raskt.', 'Rett under endokard.')
t('endokard', 'Endokard', 'Endocardium', 'endo', 'En glatt hinne som blodet glir langs.', 'Innerst, mot blodet. Dekker også klaffene.', 'Bakterier her gir endokarditt: feber og ny bilyd.', ['endokardiet', 'endocardium'])
S = 'Hjertemuskelcellen'; R = 'celle'
t('muskelcelle', 'Hjertemuskelcelle', 'Myocytus cardiacus', 'celle', 'Trekker seg sammen hele livet uten hvile.', 'Forgrenet og festet ende mot ende. Omtrent 0,1 mm lang.', 'Kan nesten ikke dele seg. Døde celler etter et infarkt blir til arr. Troponin lekker ut i blodet.', ['kardiomyocytt', 'myocytus cardiacus'])
t('innskuddsskive', 'Innskuddsskive', 'Discus intercalatus', 'skive', 'Holder cellene sammen og slipper strømmen rett over til neste celle gjennom gap junctions.', 'Der to celler møtes, som en trapp.', '', ['discus intercalatus', 'glansstripe'])
t('myofibriller', 'Myofibriller', 'Myofibrillae', 'fibril', 'Trådene som trekker seg sammen. Aktin og myosin glir langs hverandre.', 'Tett i tett på langs inne i cellen.', 'Delt i sarkomerer på omtrent 2 mikrometer. Jo mer de strekkes, desto kraftigere slår hjertet (Frank og Starlings lov).', ['myofibrill', 'sarkomer'])
t('hjertemitokondrier', 'Mitokondriene', 'Mitochondria', 'mito', 'Lager ATP av fettsyrer og oksygen.', 'I rader mellom myofibrillene. Fyller en tredel av cellen.', 'Hjertet trenger oksygen hele tiden, så det tåler tett åre dårlig.', ['mitokondrie', 'mitochondrium'])
t('hjertecellekjerne', 'Cellekjernen', 'Nucleus', 'kjerne', 'Inneholder arvestoffet.', 'Midt i cellen. Skjelettmuskel har kjernene ute ved kanten.', '', ['nucleus'])
t('t-ror', 'T-rørene', 'Tubuli transversi', 'trør', 'Fører det elektriske signalet inn i cellen.', 'Rør på tvers, ved Z-skivene.', 'Kalsium som kommer inn her, får det indre lageret til å slippe ut mer kalsium.', ['t-tubuli', 'tubuli transversi'])
t('sarkoplasmatisk-retikulum', 'Kalsiumlageret', 'Reticulum sarcoplasmicum', 'sr', 'Slipper ut kalsium så muskelen trekker seg sammen, og pumper det inn igjen så den slapper av.', 'Som et nett rundt myofibrillene.', 'Adrenalin gjør pumpen raskere.', ['sarkoplasmatisk retikulum'])
t('hjertekapillar', 'Kapillær', 'Vas capillare', 'arterie', 'Gir cellen oksygen.', 'Nesten én kapillær per muskelcelle.')
GRUPPER = {
 'Kamrene': dict(la='Camerae cordis', om='To pumper side ved side. Høyre side sender blodet til lungene, venstre side til resten av kroppen.', felt=[['Ved hvile', '5 liter i minuttet']]),
 'Klaffene': dict(la='Valvae cordis', om='Første hjertelyd er seilklaffene som lukkes, andre hjertelyd er lommeklaffene.', felt=[]),
 'Kransarteriene': dict(la='Arteriae coronariae', om='Hjertets egne arterier. Fylles mest når hjertet slapper av.', felt=[]),
 'Ledningssystemet': dict(la='Complexus stimulans et conducens cordis', om='Rekkefølgen er sinusknuten, AV-knuten, His-bunten, ledningsgrenene og purkinjefibrene.', felt=[['Egen takt', 'Sinusknuten 60–100, AV-knuten 40–60, kamrene 20–40 slag i minuttet']]),
 'Hjerteveggen': dict(la='Paries cordis', om='Et stykke av venstre hjertekammer, med lagene trukket til side. Utsiden er øverst.', felt=[]),
 'Hjertemuskelcellen': dict(la='Myocytus cardiacus', om='Celler fra hjertemuskelen, omtrent tusen ganger forstørret. Den midterste er åpnet.', felt=[]),
}
STD = dict(tett=1.5e6, minst=500, mest=16000, steg=2e-5)
PYNT = [dict(z=['egen:blod'], kind='blod', region='vegg', valg=EGEN)]
def egne(D):
    from .form import kurve, ror, kule, slaa, enhet, prisme, snitt_plan, treff, ramme, klipp
    from nettverktoy import sveis, glatt, del_opp
    from scipy.spatial import cKDTree
    U = {}; ut = lambda k, m: U.__setitem__('egen:'+k, m); p0 = np.array([.015, 1.285, .0295]); n0 = enhet([-.02, .42, .85]); rng = np.random.default_rng(4); K = lambda p, n=40: kurve(np.array(p, float)*1e3, n)
    for a, b in (('ra', 'Right atrium'), ('rv', 'Right ventricle'), ('la', 'Left atrium'), ('lv', 'Left ventricle'), ('ao', 'Ascending aorta'), ('pt', 'Pulmonary trunk')):
        m = sveis(*D[b], 1e-6); m = m if a in ('ao', 'pt') else (glatt(*del_opp(*m), 3), del_opp(*m)[1]) if len(m[0]) < 4000 else m; s = snitt_plan(m, n0, p0); print(a, None if s is None else len(s[1])); ut(a+'-apen', s)
    # Skilleveggen hører til begge kamrene, så snittflaten lages for dem sammen og deles ved furen foran
    from shapely.geometry import Point
    _, L = snitt_plan(slaa([D['Left ventricle'], D['Right ventricle']]), n0, p0, splitt=[(-35.5, 45.6), (-46, 50.2)]); ho = [g.distance(Point(35, 21.5)) < 1.5 for g, _ in L]; print('snittflater', [(round(g.area), h) for (g, _), h in zip(L, ho)])
    for k, b, r in (('lv', 'Left ventricle', False), ('rv', 'Right ventricle', True)): v, f = sveis(*D[b], 1e-6); s = (v-p0)@n0; ut(k+'-apen', slaa([klipp(v, f, np.where(np.abs(s) < 1e-9, 1e-9, s))]+[m for (_, m), h in zip(L, ho) if h == r]))
    v, f = D['Left pulmonary artery']; k = v[f].mean(1)[:, 1] > 1.318; i = np.unique(f[k]); w = np.full(len(v), -1); w[i] = range(len(i)); ut('lpa', (v[i], w[f[k]])); ut('pt-apen', slaa([D['Bifurcation of pulmonary trunk'], D['Right pulmonary artery'], U['egen:lpa']]))
    # ---------- Ledningssystemet: punktene finnes med stråler fra midten av hvert kammer ut til innsiden av veggen ----------
    lv, rv, ra, la = [sveis(*D[k], 1e-6) for k in ('Left ventricle', 'Right ventricle', 'Right atrium', 'Left atrium')]
    def flate(m, a, b, mot, luft=.0007):
        A = enhet(b-a); u = enhet(mot-A*(mot@A)); w = np.cross(A, u)
        def q(t, g): o = a+(b-a)*t; r = u*np.cos(np.radians(g))+w*np.sin(np.radians(g)); h = treff(m, o, r); return None if h is None else h-r*luft
        return q
    fv = flate(lv, np.array([.030, 1.297, .016]), np.array([.066, 1.252, .050]), np.array([-1., .1, .9])); fh = flate(rv, np.array([.012, 1.288, .044]), np.array([.044, 1.255, .066]), np.array([1., 0, -1]))
    fa = flate(ra, np.array([-.016, 1.332, .022]), np.array([-.014, 1.285, .028]), np.array([0, 0, 1.]))
    # rens: hopp over punkter som ligger langt fra de andre
    def sti(q, L, n=40):
        P = [x for x in (q(*a) for a in L) if x is not None]; B = P[:1]
        for x in P[1:]:
            if np.linalg.norm(x-B[-1]) < .022: B.append(x)
        return K(B, n) if len(B) > 2 else None
    t_ = lambda p, r, n=10: ror(p, np.linspace(r[0], r[1], len(p)), n)
    sa = fa(.06, -65); print('sa', sa); ut('sa', ror(K([sa+[.001, .005, -.001], sa, sa+[-.0005, -.006, .001]], 20), np.interp(np.linspace(0, 1, 20), [0, .5, 1], [.0009, .0023, .0008]), 14))
    av = ra[0][cKDTree(ra[0]).query([.004, 1.290, .022])[1]]+[-.001, .0005, 0]; print('av', av); ut('av', kule(av, (.0021, .0027, .0021), 20, 14)); V0 = fv(.04, 0); V0 = V0 if V0 is not None else fv(.1, 0); print('his slutt', V0)
    ss = [[sa]+[x for x in (fa(.06+.94*k, g0+(g1-g0)*k) for k in np.linspace(.15, .9, 6)) if x is not None]+[av] for g0, g1 in ((-55, 20), (-95, -120), (-140, -200))]; ut('inter', slaa([t_(K(s, 40), (.0006, .0006)) for s in ss]))
    lc = np.array([.022, 1.308, -.012]); b1 = [treff(la, lc, r) for r in ((-.8, .6, .8), (0, .9, .8), (.9, .6, .7), (1, .1, .6))]; ut('bach', t_(K([sa, sa+[.006, .004, -.002]]+[x+[0, .001, .001] for x in b1 if x is not None], 50), (.0009, .0004)))
    h = K([av, av+[.003, .006, .002], (av+V0)/2+[0, .003, .002], V0], 30); ut('his', t_(h, (.0012, .001)))
    gren = [[(.04, 0), (.15, 2), (.28, 4)], [(.28, 4), (.4, 22), (.55, 42), (.72, 55)], [(.28, 4), (.4, -22), (.55, -45), (.7, -62)], [(.28, 4), (.45, 2), (.65, 5)]]
    ut('lbb', slaa([t_(s, r) for s, r in ((sti(fv, g), (.0011, .0008) if i == 0 else (.0008, .0005)) for i, g in enumerate(gren)) if s is not None]))
    H0 = fh(.1, 8); pm = D['Anterior papillary muscle of right ventricle'][0]; pm = pm[pm[:, 1].argsort()[200:400]].mean(0); r = [h[18]]+[x for x in (fh(t, g) for t, g in ((.12, 5), (.28, 0), (.45, -4), (.6, -6))) if x is not None]; ut('rbb', t_(K(r+[(r[-1]+pm)/2+[0, .002, 0], pm], 60), (.0009, .0006)))
    X = []
    def gro(q, t, g, r, ned, dyp=0):
        L = [(t, g)]; dg = rng.uniform(-34, 34)
        for _ in range(6):
            t = t+ned*rng.uniform(.025, .07); g += dg*.35+rng.uniform(-9, 9); L.append((t, g))
            if dyp < 2 and rng.random() < .3: gro(q, t, g, r*.78, ned if rng.random() < .8 else -ned*.6, dyp+1)
            if not .06 < t < .93: break
        s = sti(q, L, 26)
        if s is not None: X.append(t_(s, (r, r*.55), 7))
    for t, g in ((.55, 42), (.72, 55), (.55, -45), (.7, -62), (.65, 5), (.6, 85), (.6, -100), (.45, 25), (.45, -25)): gro(fv, t, g, .00042, 1); gro(fv, t, g, .0004, -1)
    for t, g in ((.6, -6), (.7, 40), (.7, -60), (.6, 110), (.5, 170), (.6, -130), (.75, 150)): gro(fh, t, g, .00042, 1); gro(fh, t, g, .0004, -1)
    print('purkinje', len(X)); ut('purk', slaa(X))
    # ---------- Hjerteveggen: lag på lag, trukket til side som en trapp (1 mm i tegningen er forstørret) ----------
    base = np.array([-60., 1000, 0]); W = 15
    def T(id, *X): a, g = slaa(X); ut(id, ((a+base)*1e-3, g))
    def plate(x0, x1, z0, z1, bol=.0):                                     # z er ut mot hjerteposen
        xs = np.linspace(x0, x1, 50); v_, f_ = prisme(np.r_[np.c_[xs, z1+bol*np.sin(xs*.8)], np.c_[xs[::-1], z0+bol*np.sin(xs[::-1]*.8)]], -10, 10, 2, .01); return np.c_[v_[:, 0], v_[:, 1], -v_[:, 2]], f_[:, ::-1]
    def fiber(x0, x1, y0, y1, vin, r=.62):                                 # muskelbunter i retning vin, klippet til et rektangel
        M_ = []; a = np.radians(vin); e = np.array([np.cos(a), np.sin(a)]); n_ = np.array([-e[1], e[0]]); lag = np.arange(y0+r, y1, r*1.72)
        for j, y in enumerate(lag):
            for c in np.arange(-30, 30, r*2.02)+(j % 2)*r:
                s = np.array([c*n_+e*u for u in np.linspace(-40, 40, 161)]); i = (s[:, 0] > x0+r*.5) & (s[:, 0] < x1-r*.5) & (np.abs(s[:, 1]) < 10-r*.5)
                if i.sum() > 3: q = s[i]; u = np.linspace(0, 1, len(q)); w = .1*np.sin(np.arange(len(q))*.8+c); M_.append(ror(np.c_[q[:, 0], y+w*.5, q[:, 1]], np.where((u < .01) | (u > .99), r*.96, r*(1+.05*np.sin(np.arange(len(q))*1.1+c))), 8))
        return slaa(M_)
    T('endokard', plate(-W, W, 0, .5)); T('purkinje-i-vegg', *[ror(K([(-W+.4, .95, z), (-5, 1.0, z+1.2), (5, .95, z-1), (W-.4, 1, z+.5)], 50), .34+.1*np.sin(np.arange(50)*1.1)**2, 9) for z in (-6, 0, 6)])
    T('myokard-indre', fiber(-W+2.5, W, 1.4, 3.6, 58)); T('myokard-midtre', fiber(-W+6, W, 3.9, 7.6, 0)); T('myokard-ytre', fiber(-W+10, W, 7.9, 10.1, -58))
    fx0, y = -W+14, 10.4; fett = []
    for _ in range(520):
        c = np.array([rng.uniform(fx0+.6, W-.6), rng.uniform(y+.5, y+2.5), rng.uniform(-9.4, 9.4)])
        if abs(c[2]-3.1-1.1*np.sin(c[0]*.25)) < 1.75 or abs(c[2]+3.4-.9*np.sin(c[0]*.3)) < 1.75: continue
        fett.append(kule(c, rng.uniform(.55, .85), 10, 7))
    T('epicardfett', *fett); xs = np.linspace(fx0-2.4, W+.5, 60); aa = np.c_[xs, np.full(60, y+1.35), 3.1+1.1*np.sin(xs*.25)]; vv_ = np.c_[xs, np.full(60, y+1.35), -3.4+.9*np.sin(xs*.3)]
    T('kransarterie-i-vegg', ror(aa, 1.15, 18), *[ror(K([aa[i], aa[i]+[.3, -1.5, -.6], aa[i]+[1.2, -4.5, -1.2], aa[i]+[1.4, -7.4, -2.4]], 26), np.linspace(.45, .16, 26), 9) for i in (12, 30, 46)]); T('hjertevene-i-vegg', ror(vv_, 1.25, 18))
    T('epicard', plate(fx0+4, W, y+3, y+3.35)); T('perikardhulen', plate(fx0+5.5, W, y+3.45, y+4.6)); T('parietal-pericard', plate(fx0+7, W, y+4.7, y+5.05)); T('fibros-pericard', plate(fx0+9, W, y+5.1, y+6.5, .06))
    T('blod', *[kule((rng.uniform(-13, 13), rng.uniform(-3.4, -1), rng.uniform(-9, 9)), (.62, .22, .62), 14, 8) for _ in range(60)])
    # ---------- Hjertemuskelcellen ----------
    base = np.array([60., 1000, 0]); R0 = 2.5
    def celle(y, z, x0, x1, r=R0, aa=0, bb=360):
        from .form import dreid; xs = np.linspace(x0, x1, 90); rr = r*(1+.018*np.sin(xs*7))*np.clip(np.minimum(xs-x0, x1-xs)/.25+.86, 0, 1); pr = np.r_[np.c_[rr, xs], np.c_[np.maximum(rr-.16, .01), xs][::-1]]; return dreid(pr, (0, y, z), (np.array([0, 0, 1.]), np.array([0, 1., 0]), np.array([1., 0, 0])), aa, bb, 48, luft=.004)
    rad = [(5.4, -.6), (0, 0), (-5.4, -.4)]; cel, ski = [], []
    for j, (y, z) in enumerate(rad):
        g = (-4.5, 7.5) if j == 1 else (-8+j*1.2, 3.5+j*.4); k = [-15, *g, 15]
        for a, b in zip(k[:-1], k[1:]): cel.append(celle(y, z, a+.12, b-.12, aa=88 if j == 1 and a == g[0] else 0, bb=305 if j == 1 and a == g[0] else 360))
        for s in g: ski += [kule((s+(.35 if (a_ // 2) % 2 else -.35), y+q_[0], z+q_[1]), (.16, .62, .62), 12, 8) for a_, q_ in enumerate([(0, 0)]+[(1.25*np.cos(t), 1.25*np.sin(t)) for t in np.arange(6)*np.pi/3]+[(1.95*np.cos(t), 1.95*np.sin(t)) for t in np.arange(10)*np.pi/5])]
    for (y0, z0, x0), (y1, z1, x1) in (((5.0, -.6, -4.5), (.6, 0, -11)), ((-.4, 0, 9), (-5, -.4, 4.9))): cel.append(ror(K([(x0, y0, z0), (x0*.65+x1*.35, y0*.8+y1*.2, z0), (x0*.35+x1*.65, y0*.2+y1*.8, z1), (x1, y1, z1)], 40), 1.35+.03*np.sin(np.arange(40)*1.6), 20))
    T('muskelcelle', *cel); T('innskuddsskive', *ski); xs = np.linspace(-4.2, 7.2, 240); fb = [(y, z) for y in np.arange(-2, 2.1, .66) for z in np.arange(-2, 2.1, .66) if .3 < np.hypot(y, z) < 2.0]
    T('myofibriller', *[ror(np.c_[xs, np.full(240, y), np.full(240, z)], .235+.055*np.cos(xs*2*np.pi/.95), 9) for y, z in fb if not (abs(y) < .9 and z > -.9)], *[ror(np.c_[x_, np.full(len(x_), y), np.full(len(x_), z)], .235+.055*np.cos(x_*2*np.pi/.95), 9) for y, z in fb if abs(y) < .9 and z > -.9 for x_ in (xs[xs < -.2], xs[xs > 3.1])])
    T('hjertecellekjerne', kule((1.45, 0, 0), (1.35, .72, .72), 28, 18)); mi = [(y+.33, z+.33) for y, z in fb if np.hypot(y+.33, z+.33) < 2.05]
    T('hjertemitokondrier', *[kule((x+rng.uniform(-.1, .1), y, z), (.36, .17, .17), 10, 7) for y, z in mi for x in np.arange(-3.9, 7.1, .95) if not (abs(y) < .9 and z > -.85 and -.1 < x < 3) and rng.random() < .8])
    Z = np.arange(-4, 7.2, .95)+.3; buer = np.radians(np.linspace(88, 305, 40)); T('t-ror', *[ror(np.c_[np.full(40, x), (R0-.24)*np.sin(buer), (R0-.24)*np.cos(buer)], .07, 7) for x in Z], *[ror(np.array([[x, (R0+.05)*np.sin(a), (R0+.05)*np.cos(a)], [x, .9*np.sin(a), .9*np.cos(a)]]), .07, 7) for x in Z for a in np.radians((95, 140, 185, 230, 275, 298))])
    T('sarkoplasmatisk-retikulum', *[ror(K([(x0, (R0-.33)*np.sin(a), (R0-.33)*np.cos(a)), (x0+.3, (R0-.38)*np.sin(a+.07), (R0-.38)*np.cos(a+.07)), (x0+.6, (R0-.38)*np.sin(a-.06), (R0-.38)*np.cos(a-.06)), (x0+.95, (R0-.33)*np.sin(a), (R0-.33)*np.cos(a))], 10), .045, 6) for x0 in Z[:-1] for a in np.radians(np.arange(94, 302, 12))])
    T('hjertekapillar', *[ror(K([(-15.5, y, 1.5), (-6, y+.2, 1.6), (4, y-.2, 1.5), (15.5, y+.1, 1.5)], 60), .5, 14) for y in (2.75, -2.75)])
    return U
