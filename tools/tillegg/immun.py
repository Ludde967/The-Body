"""Blod og immunforsvar: lymfeknuten, milten, brisselen, mandelen og tarmens lymfevev, beinmargen og blodcellene. Milten, brisselen og mandlene er fra Z-Anatomy. Alt på nært hold er tegnet for dette prosjektet."""
import numpy as np
from .form import EGEN
O = []; PYNT = []
def d(id, no, la, region, sub, kind, z, f, p, x='', alt=(), mid=True, **kw): O.append(dict(id=id, no=no, la=la, region=region, sub=sub, kind=kind, z=z if isinstance(z, list) else [z], f=f, p=p, x=x, alt=list(alt), mid=mid, **{**({'valg': EGEN} if str(z).startswith('egen') else {}), **kw}))
def t(id, no, la, kind, f, p, x='', alt=(), **k): d(id, no, la, R, S, kind, 'egen:'+id, f, p, x, alt, **k)
def py(z, kind): PYNT.append(dict(z=['egen:'+z], kind=kind, region=R, valg=EGEN))
R = 'knute'; S = 'Lymfeknuten åpnet'
t('knutekapsel', 'Kapselen', 'Capsula nodi lymphoidei', 'kaps', 'Holder knuten samlet.', 'Ytterst. Sender bjelker (trabekler) innover.', 'Kreft som vokser gjennom kapselen gir dårligere prognose.', ['capsula'], mikro=[['lymfeknute', 'lymfeknuten']])
t('knute-trabekler', 'Trabeklene', 'Trabeculae nodi lymphoidei', 'trab', 'Støtter vevet og fører årer.', 'Fra kapselen og innover.')
t('randsinus', 'Randsinus', 'Sinus subcapsularis', 'sinus', 'Her kommer lymfen først inn og renner langs kapselen.', 'Rett under kapselen.', 'Kreftceller som sprer seg med lymfen, setter seg ofte her først.', ['subkapsulær sinus', 'marginalsinus'])
t('knutebark', 'Barken', 'Cortex nodi lymphoidei', 'bark', 'B-cellenes område.', 'Ytterst, under randsinus.', '', ['cortex', 'b-celleområdet'])
t('lymfefollikkel', 'Lymfefolliklene', 'Folliculi lymphoidei', 'foll', 'Runde samlinger av hvilende B-celler.', 'I barken.', 'Uten lyst senter heter de primære, med lyst senter sekundære.', ['lymfefollikkel', 'mantelsonen'])
t('kimsenter', 'Kimsentrene', 'Centra germinalia', 'kim', 'Her deler B-cellene seg og lærer å lage bedre antistoffer.', 'Midt i de aktive folliklene.', 'Store kimsentre gjør at lymfeknuten hovner opp ved infeksjon. Mange lymfomer starter her.', ['kimsenter', 'germinalsenter'])
t('parakorteks', 'Parakorteks', 'Paracortex', 'para', 'T-cellenes område. Her viser dendrittcellene fram det de har funnet.', 'Mellom folliklene og margen.', 'Lymfocyttene kommer inn fra blodet gjennom høye endotelceller (HEV).', ['paracortex', 't-celleområdet'])
t('margstrenger', 'Margstrengene', 'Chordae medullares', 'marg', 'Her sitter plasmacellene, som slipper ut antistoffer.', 'I midten.', '', ['medulla', 'plasmaceller'])
t('margsinus', 'Margsinusene', 'Sinus medullares', 'msinus', 'Fører lymfen ut. Makrofager i veggen renser den.', 'Mellom margstrengene.')
t('tilforende-lymfekar', 'De tilførende lymfekarene', 'Vasa lymphatica afferentia', 'aff', 'Fører lymfe inn i knuten.', 'Mange, på den runde siden. Har klaffer.', '', ['afferente lymfekar'])
t('fraforende-lymfekar', 'Det fraførende lymfekaret', 'Vas lymphaticum efferens', 'eff', 'Fører renset lymfe med lymfocytter videre.', 'Ved hilum, den innbuktede siden.', '', ['efferente lymfekar'])
t('knutearterie', 'Arterien til knuten', 'Arteria nodi lymphoidei', 'arterie', 'Gir blod til knuten.', 'Gjennom hilum.')
t('knutevene', 'Venen fra knuten', 'Vena nodi lymphoidei', 'vene', 'Fører blodet ut igjen.', 'Gjennom hilum.')
R = 'milt'; S = 'Milten på plass'
d('milten', 'Milten', 'Splen', R, S, 'milt', 'Spleen', 'Renser blodet for gamle røde blodceller og mikrober.', 'Under venstre mellomgulvskuppel, langs 9. til 11. ribbein.', 'Kan ikke kjennes når den er normal. Kan sprekke ved slag mot venstre side, og blør da kraftig.', ['splen', 'lien'], mikro=[['milt', 'milten']], valg=dict(mest=9000))
d('miltarterien', 'Miltarterien', 'Arteria splenica', R, S, 'arterie', 'Splenic artery', 'Gir blod til milten.', 'Slynger seg langs øvre kant av bukspyttkjertelen. Kommer fra truncus coeliacus.', '', ['a. splenica', 'a. lienalis'])
d('miltvenen', 'Miltvenen', 'Vena splenica', R, S, 'vene', 'Splenic vein', 'Fører blodet til portåren.', 'Bak bukspyttkjertelen.', 'Ved høyt trykk i portåren blir milten stor og fanger blodplatene.', ['v. splenica', 'v. lienalis'])
R = 'miltvev'; S = 'Miltvevet nært'
t('miltkapsel', 'Kapselen', 'Capsula splenis', 'kaps', 'Tynn hinne av bindevev.', 'Ytterst. Sender bjelker innover.', 'Er tynn og vanskelig å sy i.')
t('milttrabekel', 'Trabeklene', 'Trabeculae splenicae', 'trab', 'Fører de større årene inn i milten.', 'Fra kapselen og innover.')
t('sentralarteriole', 'Sentralarteriolen', 'Arteriola centralis', 'arterie', 'Fører blodet gjennom den hvite pulpaen.', 'Midt i skjeden av T-celler.', '', ['arteriola centralis'])
t('pals', 'T-celleskjeden', 'Vagina periarteriolaris lymphoidea', 'para', 'T-cellene i milten.', 'Rundt sentralarteriolen.', 'Forkortes PALS. Hører til den hvite pulpaen.', ['PALS', 'hvit pulpa'])
t('miltfollikkel', 'Miltfollikkelen', 'Folliculus lymphoideus splenicus', 'foll', 'B-cellene i milten. Lager antistoffer mot bakterier med kapsel.', 'I den hvite pulpaen, ved siden av arteriolen.', 'Uten milt øker faren for alvorlig infeksjon med pneumokokker. Derfor gis vaksine.', ['hvit pulpa'])
t('milt-kimsenter', 'Kimsenteret', 'Centrum germinale', 'kim', 'Her deler aktive B-celler seg.', 'Midt i follikkelen.')
t('marginalsonen', 'Marginalsonen', 'Zona marginalis', 'bark', 'Her møter blodet immunforsvaret først.', 'Mellom hvit og rød pulpa.', '', ['zona marginalis'])
t('miltsinusoider', 'Miltsinusoidene', 'Sinusoideae splenicae', 'sinus', 'Vide blodkar med spalter i veggen. Bare myke røde blodceller kommer gjennom.', 'I den røde pulpaen.', 'Stive celler, som ved sfærocytose, setter seg fast og brytes ned. Det gir blodmangel.', ['sinusoid'])
t('miltstrenger', 'Miltstrengene', 'Chordae splenicae', 'rod', 'Makrofager her spiser gamle røde blodceller og tar vare på jernet.', 'Mellom sinusoidene i den røde pulpaen.', 'Kalles også Billroths strenger.', ['rød pulpa', 'billroths strenger'])
t('trabekelvene', 'Trabekelvenen', 'Vena trabecularis', 'vene', 'Samler blodet fra sinusoidene.', 'I trabeklene.')
R = 'brissel'; S = 'Brisselen på plass'
d('brisselen-h', 'Høyre lapp', 'Lobus dexter thymi', R, S, 'tym1', 'Right lobe of thymus', 'Her modnes T-cellene.', 'Bak brystbeinet, foran de store årene.', 'Størst i barndommen. Blir gradvis byttet ut med fett etter puberteten.', ['thymus', 'tymus'], mikro=[['thymus', 'brisselen']])
d('brisselen-v', 'Venstre lapp', 'Lobus sinister thymi', R, S, 'tym2', 'Left lobe of thymus', 'Her modnes T-cellene.', 'Bak brystbeinet, foran hjerteposen.', 'Svulst her (thymom) henger ofte sammen med myasthenia gravis.', ['thymus', 'tymus'])
R = 'brisselvev'; S = 'Brisselen nært'
t('tymuskapsel', 'Kapselen', 'Capsula thymi', 'kaps', 'Tynn hinne rundt lappene.', 'Ytterst.')
t('tymussepta', 'Skilleveggene', 'Septa thymi', 'trab', 'Deler hver lapp i små lober og fører årer.', 'Fra kapselen og inn til margen.')
t('tymusbark', 'Barken', 'Cortex thymi', 'foll', 'Tettpakket med unge T-celler (tymocytter). Her velges de som kan kjenne igjen kroppens vevstypemolekyler.', 'Ytterst i hver lobe. Mørk i mikroskopet.', 'Kalles positiv seleksjon.', ['cortex thymi', 'tymocytter', 'positiv seleksjon'])
t('tymusmarg', 'Margen', 'Medulla thymi', 'para', 'Her fjernes T-celler som angriper kroppens eget vev.', 'I midten. Henger sammen mellom lobene.', 'Kalles negativ seleksjon. Svikter den, kan det gi autoimmun sykdom.', ['medulla thymi', 'negativ seleksjon'])
t('hassalls-legemer', 'Hassalls legemer', 'Corpuscula thymica', 'kim', 'Lagdelte kuler av epitelceller.', 'Bare i margen.', 'Et sikkert kjennetegn på brisselen i mikroskopet.', ['hassallske legemer'])
t('tymusepitel', 'Epitelcellene', 'Epitheliocyti thymi', 'epi', 'Lager et nett som støtter og lærer opp T-cellene.', 'I hele brisselen.')
t('tymusarer', 'Årene', 'Vasa sanguinea thymi', 'arterie', 'Fører unge T-celler inn fra beinmargen og modne T-celler ut.', 'Ved grensen mellom barken og margen.', 'I barken er veggen tett og holder fremmedstoffer ute (blod-tymus-barrieren).', ['blod-tymus-barrieren'])
R = 'mandel'; S = 'Mandelen åpnet'
t('mandelepitel', 'Overflaten', 'Epithelium stratificatum squamosum', 'epi', 'Flerlaget plateepitel som tåler maten.', 'Ytterst, mot svelget.', '', ['plateepitel'], mikro=[['mandel', 'mandelen']])
t('mandelkrypt', 'Kryptene', 'Cryptae tonsillares', 'sinus', 'Dype groper som fanger mikrober.', 'Fra overflaten og innover.', 'Her kan det samle seg hvite, illeluktende propper. Puss i kryptene gir hvitt belegg ved halsbetennelse.', ['mandelpropper', 'krypt'])
t('mandelfollikler', 'Lymfefolliklene', 'Folliculi lymphoidei tonsillae', 'foll', 'B-celler som reagerer på mikrobene.', 'På rekke langs kryptene.')
t('mandel-kimsenter', 'Kimsentrene', 'Centra germinalia tonsillae', 'kim', 'Her deler B-cellene seg.', 'Midt i folliklene.')
t('mandel-tceller', 'T-celleområdet', 'Regio interfollicularis', 'para', 'T-celler som samarbeider med B-cellene.', 'Mellom folliklene.')
t('mandelkapsel', 'Kapselen', 'Capsula tonsillae', 'kaps', 'Skiller mandelen fra muskelen i svelget.', 'Innerst.', 'Puss mellom kapselen og muskelen kalles peritonsillær abscess. Gir sterke smerter og sikling på den ene siden.')
t('spyttkjertler-mandel', 'Spyttkjertlene', 'Glandulae salivariae minores', 'kjert', 'Skyller overflaten.', 'Utenfor kapselen.')
R = 'peyer'; S = 'Peyers plakk'
t('peyer-follikler', 'Folliklene', 'Folliculi lymphoidei aggregati', 'foll', 'B-celler som vokter tarmen.', 'I ileum, på motsatt side av krøset.', 'Kan hovne opp hos barn og dra tarmen inn i seg selv (invaginasjon).', ['peyers plakk'])
t('peyer-kimsenter', 'Kimsentrene', 'Centra germinalia', 'kim', 'Lager B-celler som gir IgA.', 'Midt i folliklene.', 'IgA slippes ut i slimet og binder mikrober.', ['IgA'])
t('peyer-dome', 'Kuppelen', 'Corona subepithelialis', 'para', 'Dendrittceller og T-celler tar imot prøvene fra M-cellene.', 'Rett under overflaten.')
t('m-celler', 'M-cellene', 'Epitheliocyti microplicati', 'trab', 'Slipper små prøver av tarminnholdet inn til immuncellene.', 'I overflaten over folliklene.', 'Salmonella og shigella bruker disse cellene til å komme inn.', ['m-celle'])
t('peyer-epitel', 'Tarmepitelet', 'Epithelium intestinale', 'epi', 'Vanlig tarmoverflate med totter.', 'Rundt kuplene.')
t('peyer-muskel', 'Tarmmuskelen', 'Tunica muscularis', 'rod', 'Skyver maten videre.', 'Under folliklene.')
R = 'marg'; S = 'Beinmargen nært'
t('beinbjelker', 'Beinbjelkene', 'Trabeculae osseae', 'bein', 'Svampete bein som margen ligger i.', 'I bekkenet, brystbeinet, ryggvirvlene og endene av rørbeina.', 'Beinmargsprøve tas fra bakre hoftekam.', ['spongiosa'])
t('margsinusoid', 'Sinusoidene', 'Vasa sinusoidea', 'vene', 'Modne celler klemmer seg gjennom veggen og ut i blodet.', 'Mellom celleøyene.')
t('stamcelle', 'Blodstamcellen', 'Cellula haematopoietica praecursoria', 'kim', 'Kan bli til alle blodceller og lage nye stamceller.', 'Nær beinet og sinusoidene. Under én av 10 000 celler.', 'Det er disse som gjør at en beinmargstransplantasjon virker. Kjennes på markøren CD34.', ['hematopoietisk stamcelle', 'CD34'])
t('erytroblastoy', 'Erytroblastøya', 'Insula erythroblastica', 'rod', 'Umodne røde blodceller som deler seg og lager hemoglobin.', 'Rundt en makrofag som gir dem jern.', 'Styres av erytropoietin (EPO) fra nyrene.', ['erytroblast', 'EPO'])
t('margmakrofag', 'Makrofagen', 'Macrophagocytus', 'para', 'Spiser kjernene som de røde blodcellene kaster ut.', 'Midt i erytroblastøya.')
t('granulocyttforstadier', 'Forstadier til granulocytter', 'Myelocyti', 'foll', 'Blir til nøytrofile, eosinofile og basofile.', 'Nær beinbjelkene.', 'Mange umodne i blodet kalles venstreforskyvning. Det tyder på bakteriell infeksjon.', ['myelocytt', 'promyelocytt'])
t('megakaryocytt', 'Megakaryocytten', 'Megakaryocytus', 'para2', 'Kjempecelle som lager blodplater.', 'Tett ved en sinusoid. Opptil 0,1 mm.', 'Én celle lager noen tusen blodplater. Styres av trombopoietin fra leveren.', ['megakaryocytt'])
t('nye-blodplater', 'Nye blodplater', 'Thrombocyti novi', 'kim2', 'Klippes av fra lange armer som stikker inn i blodet.', 'I sinusoiden.')
t('fettceller-marg', 'Fettcellene', 'Adipocyti', 'fett', 'Fyller plassen der det ikke lages blod.', 'Mellom celleøyene.', 'Gul marg er mest fett. Rød marg lager blod.', ['gul marg'])
t('osteoblaster', 'Osteoblastene', 'Osteoblasti', 'epi', 'Bygger nytt bein.', 'På rekke på beinoverflaten.', '', ['osteoblast'])
t('osteoklast', 'Osteoklasten', 'Osteoclastus', 'sinus', 'Stor celle med mange kjerner som bryter ned bein.', 'I en liten grop i beinet.', 'Bisfosfonater mot beinskjørhet stopper denne cellen.', ['osteoklast'])
R = 'blod'; S = 'Hvite blodceller'
t('noytrofil', 'Nøytrofil granulocytt', 'Granulocytus neutrophilus', 'cyt1', 'Kommer først til en infeksjon og spiser bakterier.', '40 til 75 prosent av de hvite. Kjernen har to til fem lapper.', 'Høye tall tyder på bakteriell infeksjon. Svært lave tall (nøytropeni) med feber er øyeblikkelig hjelp.', ['nøytrofil'], mikro=[['blod', 'blodet']])
t('lymfocytt', 'Lymfocytt', 'Lymphocytus', 'cyt2', 'B-celler lager antistoffer. T-celler dreper syke celler og styrer de andre.', '20 til 45 prosent. Liten celle med stor, rund kjerne.', 'Høye tall tyder ofte på virus. HIV ødelegger T-hjelpecellene (CD4).', ['b-celle', 't-celle', 'nk-celle'])
t('monocytt', 'Monocytt', 'Monocytus', 'cyt3', 'Går ut i vevet og blir til makrofag.', '2 til 10 prosent. Den største, med kjerne som en bønne.', '', ['makrofag'])
t('eosinofil', 'Eosinofil granulocytt', 'Granulocytus eosinophilus', 'cyt4', 'Angriper parasitter og er med i allergi.', '1 til 6 prosent. To lapper og store, røde korn.', 'Høye tall ses ved allergi, astma og innvollsorm.', ['eosinofil'])
t('basofil', 'Basofil granulocytt', 'Granulocytus basophilus', 'cyt5', 'Slipper ut histamin.', 'Under 1 prosent. Mørkeblå korn som skjuler kjernen.', 'Ligner mastcellen i vevet.', ['basofil'])
S = 'Røde blodceller og blodplater'
t('rod-blodcelle', 'Rød blodcelle', 'Erythrocytus', 'rod', 'Frakter oksygen med hemoglobin.', '4 til 6 millioner i én mikroliter. 7 µm bred, uten kjerne.', 'Lever i 120 dager. Små celler (lav MCV) tyder på jernmangel, store på mangel på B12 eller folat.', ['erytrocytt'])
t('blodplate', 'Blodplate', 'Thrombocytus', 'kim2', 'Tetter hull i åreveggen.', '150 til 400 tusen i én mikroliter. 2 til 3 µm.', 'Lever i omtrent 10 dager. Acetylsalisylsyre hemmer dem så lenge de lever.', ['trombocytt'])
R = 'ror'; S = 'Blodet i et sentrifugert rør'
t('plasma', 'Plasma', 'Plasma sanguinis', 'plasma', 'Vann med proteiner, salter, næring og hormoner.', 'Øverst. Omtrent 55 prosent.', 'Serum er plasma uten koagulasjonsfaktorene.', ['serum', 'albumin'])
t('buffy-coat', 'Hvite blodceller og blodplater', 'Stratum leucocyticum', 'kaps', 'Det tynne, lyse laget.', 'Mellom plasma og de røde. Under 1 prosent.', '', ['buffy coat'])
t('hematokrit', 'De røde blodcellene', 'Haematocritus', 'rod', 'Andelen kalles hematokrit.', 'Nederst. Omtrent 45 prosent hos menn og 40 hos kvinner.', 'Lav ved blodmangel, høy ved uttørking.', ['hematokrit', 'EVF'])
R = 'knute'; py('knutekjerner', 'mork'); R = 'blod'; py('cellekjerner', 'mork'); py('korn-rosa', 'kornr'); py('korn-rod', 'kornrod'); py('korn-blaa', 'kornb'); R = 'marg'; py('margkjerner', 'mork'); R = 'ror'; py('glass', 'glass')
GRUPPER = {
 'Lymfeknuten åpnet': dict(la='Nodus lymphoideus', om='Et filter for lymfen. Her møtes lymfocyttene og det som er fanget opp i vevet.', felt=[['Antall', '500 til 600 i kroppen'], ['Veien for lymfen', 'Randsinus, barksinus, margsinus og ut ved hilum']]),
 'Milten på plass': dict(la='Splen', om='Det største lymfatiske organet.', felt=[['Huskeregel', '1 × 3 × 5 tommer, 7 unser, ribbein 9 til 11']]),
 'Miltvevet nært': dict(la='Pulpa splenica', om='Hvit pulpa er immunforsvar. Rød pulpa er filteret som tar gamle blodceller.', felt=[]),
 'Brisselen nært': dict(la='Lobuli thymi', om='Omtrent 95 prosent av T-cellene blir forkastet her.', felt=[]),
 'Mandelen åpnet': dict(la='Tonsilla palatina', om='En del av Waldeyers ring, sammen med svelgmandelen og tungemandelen.', felt=[]),
 'Peyers plakk': dict(la='Noduli lymphoidei aggregati', om='Lymfevevet i tynntarmen. Hører til slimhinnenes eget immunforsvar (MALT).', felt=[]),
 'Beinmargen nært': dict(la='Medulla ossium rubra', om='Lager omtrent 200 milliarder røde blodceller hvert døgn.', felt=[]),
 'Hvite blodceller': dict(la='Leucocyti', om='Cellene er åpnet, så du ser kjernen og kornene. Huskeregel for rekkefølgen: nøytrofile, lymfocytter, monocytter, eosinofile, basofile.', felt=[['Antall', '4 til 11 milliarder per liter']]),
 'Blodet i et sentrifugert rør': dict(la='Sanguis', om='Når blodet sentrifugeres, legger det seg i tre lag.', felt=[['Mengde', 'Omtrent 5 liter i en voksen']]),
}
STD = dict(tett=9e5, minst=600, mest=6000, steg=3e-5)
def utvalg(*omr):
    """Gir O, PYNT, GRUPPER, STD og egne for noen av områdene, så hver side bare henter sine egne deler."""
    o = [x for x in O if x['region'] in omr]; u = {x['sub'] for x in o}; return o, [x for x in PYNT if x['region'] in omr], {k: v for k, v in GRUPPER.items() if k in u}, STD, egne
def egne(D):
    from .vevsform import np, Polygon, Point, K, oval, hel, kappe, stro, celler, skaal, klump, kule, ror, slaa, dreid, enhet, RZ
    from shapely.geometry import LineString, box; from shapely.ops import unary_union
    U = {}; rng = np.random.default_rng(5)
    def T(b, id, *X): X = [x for y in X for x in (y if isinstance(y, list) else [y])]; v, f = slaa(X); U['egen:'+id] = ((v+b)*1e-3, f)
    def lapp(c, r, n=60, uro=.06): a = np.linspace(0, 2*np.pi, n, endpoint=False); p = rng.uniform(0, 6.3, 3); q = 1+uro*(np.sin(2*a+p[0])+.6*np.sin(3*a+p[1])+.4*np.sin(5*a+p[2])); r = np.broadcast_to(r, 2); return Polygon(np.c_[c[0]+r[0]*q*np.cos(a), c[1]+r[1]*q*np.sin(a)])
    def follikkel(G, F_, KI, c, r, z=.5, kim=True, kr=.34):
        g = lapp(c, r).buffer(0); k = lapp((c[0], c[1]), np.broadcast_to(r, 2)*.56).buffer(0); F_ += [hel(g.difference(k) if kim else g, -1.5, .15)]; F_ += celler(stro(g.difference(k) if kim else g, kr*.8, rng, luft=1.9), kr*.8, z*.5, rng=rng, n=8, m=5)
        if kim: KI += [hel(k, -1.5, .1)]+celler(stro(k, kr*1.25, rng, luft=1.95), kr*1.25, z*.5, rng=rng)
        G.append(g)
    # ---------- Lymfeknuten ----------
    b = np.array([-200., 800, 0]); ytre = oval([(-18, 1), (-14, 9), (-5, 13), (5, 12), (12, 7.5), (12.5, 3.5), (9.5, .5), (12.5, -3.5), (12, -8), (5, -12.5), (-5, -13), (-14, -8.5)], 160); P0 = Polygon(ytre).buffer(0); ps = [P0.buffer(-x) for x in (0, .75, 1.75, 6.6, 9.3)]
    trab = []
    for a in np.radians([62, 100, 138, 176, 214, 252, 292]): u = np.array([np.cos(a), np.sin(a)]); L = P0.exterior.intersection(LineString([(-1, 0), (-1+u[0]*40, u[1]*40)])); q = np.array(getattr(L, 'geoms', [L])[0].coords[0]); trab.append(LineString([q, q-u*rng.uniform(5, 6.6)]).buffer(.34, cap_style=1))
    TR = unary_union(trab).intersection(ps[1]); hil = Polygon([(8, 2.4), (14, 2.4), (14, -1.6), (8, -1.6)])
    T(b, 'knutekapsel', hel(ps[0].difference(ps[1]), -.6, .35), kappe(ytre, 9)); T(b, 'knute-trabekler', hel(TR, -3, .3)); T(b, 'randsinus', hel(ps[1].difference(ps[2]).difference(TR), -1, -.25), *[ror(K([(*(q+u*.2), -.1), (*(q+u*.9), 0.), (*(q+u*1.5), -.1)], 6), .07, 5) for t_ in np.linspace(0, P0.exterior.length, 130) for q in [np.array(ps[2].exterior.interpolate(t_/P0.exterior.length, normalized=True).coords[0])] for u in [enhet([*(q-[-1, 0]), 0])[:2]] if not hil.contains(Point(q))])
    G, FO, KI = [], [], []
    for a, r, k in ((48, 1.75, 1), (81, 2.0, 1), (119, 2.05, 1), (157, 1.95, 1), (195, 2.05, 1), (233, 2.0, 1), (272, 1.9, 1), (308, 1.7, 0)):
        u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]); x = ps[2].exterior.intersection(LineString([(-1, 0), (-1+u[0]*40, u[1]*40)])); c = np.array(getattr(x, 'geoms', [x])[0].coords[0])-u*(r+.3); follikkel(G, FO, KI, c, r, kim=bool(k))
    FG = unary_union(G); bark = ps[2].difference(ps[3]).difference(FG.buffer(.06)).difference(TR.buffer(.06)).difference(hil); para = ps[3].difference(ps[4]).difference(FG.buffer(.06)).difference(TR.buffer(.06)).difference(hil)
    T(b, 'lymfefollikkel', *FO); T(b, 'kimsenter', *KI); T(b, 'knutebark', hel(bark, -2, -.15), celler(stro(bark, .3, rng, luft=2.1), .3, 0, rng=rng, n=7, m=5)); T(b, 'parakorteks', hel(para, -2, -.1), celler(stro(para, .36, rng, luft=2.05), .36, .1, rng=rng, n=8, m=5))
    mg = ps[4].union(Polygon([(2, 2), (10.4, 1.9), (10.4, -1.2), (2, -2)])); st = []
    for i, (x, y) in enumerate([(-9.2, 1.5), (-7.5, -2.8), (-4.8, 3.2), (-3, -3.5), (-.6, .4), (1, 3.3), (1.8, -3.2), (-6, .3)]): st.append(LineString(K([(x, y, 0), (x*.62+2+rng.uniform(-1, 1), y*.75+rng.uniform(-.8, .8), 0), (x*.3+4.4, y*.5+rng.uniform(-.5, .5), 0)], 20)[:, :2]).buffer(.62))
    ST = unary_union(st).intersection(mg.buffer(-.25)); T(b, 'margsinus', hel(mg.difference(ST.buffer(.03)), -2, -.35)); T(b, 'margstrenger', hel(ST, -2, .05), celler(stro(ST, .34, rng, luft=1.9), .34, .3, rng=rng, n=8, m=5))
    aff = [];
    for a in (80, 120, 160, 200, 240, 278): u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]); x = P0.exterior.intersection(LineString([(-1, 0), (-1+u[0]*40, u[1]*40)])); c = np.array(getattr(x, 'geoms', [x])[0].coords[0]); w = np.array([-u[1], u[0]]); k = K([(*(c-u*1.1), -.5), (*(c+u*2.2), -.5), (*(c+u*5.2+w*1.1), -.5), (*(c+u*8+w*.5), -.4)], 60); aff.append(ror(k, .62+.16*np.abs(np.sin(np.linspace(0, np.pi*3.2, 60))), 14))
    T(b, 'tilforende-lymfekar', *aff); T(b, 'fraforende-lymfekar', ror(K([(5.5, .3, .3), (10, .3, .6), (14, .9, .4), (20, 2.6, 0)], 60), .95+.22*np.abs(np.sin(np.linspace(0, np.pi*3.2, 60))), 18)); T(b, 'knutearterie', ror(K([(20, -1.4, .9), (13, -.9, 1), (8, -.5, .9), (2, -1.4, .7), (-3.5, -1.3, .6)], 50), np.linspace(.5, .28, 50), 12), *[ror(K([p, q], 16), .2, 8) for p, q in (((2, -1.4, .7), (0, -6.8, .5)), ((-1, -1.5, .7), (-8.5, 3.9, .5)), ((-3.5, -1.3, .6), (-9.5, -4.4, .5)))]); T(b, 'knutevene', ror(K([(20, -3.6, .5), (13, -2.4, .8), (8, -1.6, .7), (3, .6, .6), (-2, 1.6, .6)], 50), np.linspace(.62, .34, 50), 12), ror(K([(3, .6, .6), (1.5, 6.8, .5)], 16), .24, 8))
    U['egen:knutekjerner'] = ((lambda m: ((m[0]+b)*1e-3, m[1]))(slaa([x for g in [para] for x in celler(stro(g, .5, rng, n=40, luft=5), .3, .42, rng=rng)])))
    # ---------- Miltvevet ----------
    b = np.array([-100., 800, 0]); R0 = box(-16, -11, 16, 11); topp = 8.8; rygg = oval([(-16, topp), (-8, topp+1.3), (0, topp+1.6), (8, topp+1.2), (16, topp), (16, 4), (16, -11), (0, -11), (-16, -11), (-16, 0)], 200)
    R0 = Polygon([(-16, -11), (16, -11), (16, 9), (8, 10.3), (0, 10.8), (-8, 10.3), (-16, 9)]); kp = R0.intersection(LineString([(-16.2, 9), (-8, 10.3), (0, 10.8), (8, 10.3), (16.2, 9)]).buffer(1.0)); tb = unary_union([LineString(K([(-9.5, 10, 0), (-9.9, 5, 0), (-9, .5, 0), (-10.5, -3, 0)], 30)[:, :2]).buffer(.95), LineString(K([(11.5, 9.6, 0), (11, 6, 0), (12.2, 2, 0)], 20)[:, :2]).buffer(.8)]).difference(kp)
    T(b, 'miltkapsel', hel(kp, -6, .5)); T(b, 'milttrabekel', hel(tb, -6, .35)); ca = np.array([1.5, 1.2]); G, FO, KI = [], [], []; follikkel(G, FO, KI, ca+[3.9, -2.3], 3.3, kim=True, kr=.42); FG = G[0]; PA = lapp(ca-[1.3, -.5], (3.1, 2.9)).difference(FG.buffer(.06)); hv = unary_union([FG, PA]); MZ = hv.buffer(1.25).difference(hv.buffer(.06))
    T(b, 'miltfollikkel', *FO); T(b, 'milt-kimsenter', *KI); T(b, 'pals', hel(PA, -4, .2), celler(stro(PA, .36, rng, luft=1.95), .36, .35, rng=rng, n=8, m=5)); T(b, 'marginalsonen', hel(MZ, -3, -.05), celler(stro(MZ, .36, rng, luft=2.1), .36, .1, rng=rng, n=8, m=5))
    c0 = ca-[1.3, -.5]; T(b, 'sentralarteriole', ror(K([(-9.6, 9.6, 1.2), (-9.6, 4, 1.5), (-6, 1.6, 1.8), (c0[0]-2.4, c0[1]+.3, 1.3), (*c0, .9), (c0[0]+.6, c0[1]-.5, .2)], 70), np.linspace(.62, .42, 70), 14), *[ror(K([(*c0, .8), (c0[0]+x*.5, c0[1]+y*.5, 1.1), (c0[0]+x, c0[1]+y, .5)], 24), np.linspace(.26, .15, 24), 8) for x, y in ((-1, 5.3), (-3.6, -4.8), (.6, -6))])
    fri = R0.difference(kp.buffer(.1)).difference(tb.buffer(.1)).difference(hv.buffer(1.35)); sin = []
    for p in [[(-15.5, 6.5), (-13, 3.5), (-14, -1), (-12.4, -5), (-14, -10)], [(-7.2, 7.8), (-5.6, 5.6), (-2, 7.4), (2, 6.4), (6, 7.8), (9.4, 6.6)], [(-7, 3.9), (-6.9, -.8), (-4.8, -4.9), (-7.5, -9.6)], [(-3.6, -5.4), (-1, -7.6), (2.5, -7), (4.3, -9.8)], [(10.9, 1.4), (11.5, -2.6), (10, -5.9), (6.7, -7.8), (7.6, -10.4)], [(15, 6.7), (14.3, 2.3), (15, -2), (13.4, -5.5), (14.8, -9.7)], [(-12.2, -8.5), (-10, -6.4), (-9.8, -9.9)], [(10, -10), (11, -8.4), (12.6, -10.2)]]: sin.append(LineString(K([(*q, 0) for q in p], 40)[:, :2]).buffer(.95))
    SI = unary_union(sin).intersection(fri); ST = fri.difference(SI.buffer(.05)); rbc = lambda P, r, z: [dreid(r*np.array([(.001, .1), (.45, .14), (.8, .3), (1, .12), (1, -.12), (.8, -.3), (.45, -.14), (.001, -.1)]), (p[0], p[1], z), (lambda a: (enhet(np.cross(a, [0, 1, .1])), enhet(np.cross(a, np.cross(a, [0, 1, .1]))), a))(enhet([rng.normal(0, .7), rng.normal(0, .7), 1])), 0, 360, 14) for p in P]
    T(b, 'miltsinusoider', hel(SI.difference(SI.buffer(-.24)), -4, .35), hel(SI.buffer(-.24), -4, -1.6)); T(b, 'miltstrenger', hel(ST, -4, -.2), celler(stro(ST, .42, rng, luft=2.3), .42, 0, rng=rng, n=8, m=5), rbc(stro(SI.buffer(-.2), .5, rng, luft=2.0, kant=.8), .5, -1.0)); T(b, 'trabekelvene', ror(K([(11.3, 9.8, 1), (11, 6, 1.3), (12, 2.6, 1.1), (11.6, 0, .1)], 40), .6, 14))
    # ---------- Brisselvevet ----------
    b = np.array([0., 800, 0]); lob = [lapp(c, r, uro=.035) for c, r in (((-9.5, 3.2), (6.6, 6.6)), ((3.2, 5), (6.9, 6.2)), ((13.4, -1.8), (5.6, 6.6)), ((1.2, -7.6), (7.4, 5.4)), ((-10.8, -8.6), (5.2, 4.9)))]; hele = unary_union([l.buffer(.5) for l in lob]).buffer(1.6).buffer(-1.6); hele = Polygon(hele.exterior)
    stam = unary_union([LineString([(-9.5, 1.6), (-2, -1), (3.2, 3.4)]).buffer(1.9), LineString([(-2, -1), (13, -2)]).buffer(1.8), LineString([(-2, -1), (1.2, -6.5)]).buffer(1.9), LineString([(-2, -1), (-10.4, -7.6)]).buffer(1.7)]); bark = []; mg = [stam]
    rest = hele.buffer(-.9); ut = []
    for i, l in enumerate(lob): g = l.intersection(rest); [g := g.difference(o.buffer(.35)) for o in ut]; ut.append(g)
    L0 = unary_union(ut); MG = unary_union([g.buffer(-2.6) for g in ut]+[stam]).intersection(unary_union([L0, stam])); MG = MG.buffer(.5).buffer(-.5); BA = L0.difference(MG.buffer(.05)); SE = rest.difference(unary_union([L0, MG]).buffer(.05)); HA = [(-9.2, 3.4), (3.6, 5), (12.6, -2.4), (1.4, -7.4), (-3, -1)]
    HG = unary_union([Point(p).buffer(.98) for p in HA]); T(b, 'tymuskapsel', hel(hele.difference(rest), -5, .4)); T(b, 'tymussepta', hel(SE, -5, .1)); T(b, 'tymusbark', hel(BA, -4, 0), celler(stro(BA, .34, rng, luft=1.8), .34, .2, rng=rng, n=7, m=5)); MH = MG.difference(HG.buffer(.1)); T(b, 'tymusmarg', hel(MG, -4, -.15), celler(stro(MH, .42, rng, luft=2.35), .42, .05, rng=rng, n=8, m=5))
    T(b, 'hassalls-legemer', *[ror(np.c_[p[0]+r*np.cos(a), p[1]+r*np.sin(a), np.full(50, .25+(.95-r)*.35)], .17, 7) for p in HA for r in (.9, .62, .34) for a in (np.linspace(0, 2*np.pi, 50),)], *[kule((*p, .3), .24, 10, 8) for p in HA])
    ep = []
    for p in np.r_[stro(MH, .9, rng, n=34, luft=3.0), stro(BA, .8, rng, n=34, luft=3.6)]: ep.append(kule((*p, .55), (.42, .42, .3), 10, 7)); ep += [ror(K([(*p, .55), (p[0]+.9*np.cos(a), p[1]+.9*np.sin(a), .62), (p[0]+1.6*np.cos(a+.3), p[1]+1.6*np.sin(a+.3), .4)], 10), np.linspace(.17, .05, 10), 6) for a in rng.uniform(0, 1)+np.arange(5)*1.257]
    T(b, 'tymusepitel', *ep); T(b, 'tymusarer', *[ror(K([(*q, z) for q, z in zip(p, zz)], 50), .34, 10) for p, zz in (([(-4.2, 14), (-3.3, 8), (-4.3, 3.4), (-6.4, .2), (-11.5, -.6), (-13.6, 2.2)], (.6, .6, .7, .8, .8, .6)), ([(-3.3, 8), (-1.4, 2.6), (2, 1.7), (6.7, 3.4), (7.3, 6.6)], (.6, .8, .8, .8, .6)), ([(6.2, -14), (7.2, -7.6), (9.6, -4.6), (14, -5.2), (16, -2)], (.6, .6, .8, .8, .6)))])
    # ---------- Mandelen ----------
    b = np.array([100., 800, 0]); kr = [np.array(p, float) for p in ([(-10.5, 9), (-10, 4), (-11.5, -1), (-9.6, -5.5)], [(-2.3, 10.2), (-2.6, 5), (-1, 0), (-2.4, -5.8)], [(6, 10), (5.4, 5), (7, .5), (5.6, -4.6)], [(13, 7.6), (12.4, 3.6), (13.4, -.4)])]; bred = [1.1, 1.3, 1.15, .95]
    kp = [Polygon(np.r_[(lambda c, w: (c+np.c_[w, 0*w], (c-np.c_[w, 0*w])[::-1]))(K([(*q, 0) for q in p], 40)[:, :2], np.linspace(w, w*.35, 40)*(1+.3*np.sin(np.linspace(0, 9, 40))))]) if 0 else unary_union([LineString(K([(*q, 0) for q in p], 40)[i:i+2, :2]).buffer(w*(1-.55*i/39)) for i in range(39)]) for p, w in zip(kr, bred)]; KR = unary_union(kp)
    om = Polygon(oval([(-18, 3), (-15, 8.2), (-6, 9.6), (2, 9.8), (10, 9), (16, 6), (18, 0), (15.5, -7), (8, -10.6), (-2, -11.6), (-11, -10.4), (-17, -5)], 200)).buffer(0); kl = Polygon([(-30, -3.2), (-17, -5.4), (-11, -9.1), (-2, -10.3), (8, -9.3), (15, -6), (17, -3), (30, -2), (30, -30), (-30, -30)]); KA = om.intersection(kl); ro = om.difference(kl); aapen = KR.buffer(.01); EP = ro.difference(aapen).difference(ro.difference(aapen).buffer(-.85)).difference(kl.buffer(1.0)); IN = ro.difference(aapen).difference(EP.buffer(.03)); G, FO, KI = [], [], []
    for p, r in zip([(-14.2, 3), (-14.4, -1.8), (-6.6, 5.6), (-6.6, 1.2), (-6.1, -3.4), (-12.6, -6.4) , (-5.2, -7.4), (1.6, 6), (2.2, 1.6), (1.6, -3.1), (1, -7.3), (9.4, 5.2), (10, 1), (9.3, -3.3), (6, -7.3), (14.6, -3.2)], [1.4, 1.3, 1.9, 1.9, 1.7, 1.2, 1.5, 1.8, 1.9, 1.8, 1.5, 1.6, 1.6, 1.8, 1.3, 1.1]):
        q = Point(p).buffer(r)
        if IN.contains(q.buffer(-.2)): follikkel(G, FO, KI, p, r*.95)
    FG = unary_union(G); TC = IN.difference(FG.buffer(.06)); T(b, 'mandelepitel', hel(EP, -5, .3), celler(stro(EP, .28, rng, luft=2.0, kant=.6), .28, .4, rng=rng, n=7, m=5)); T(b, 'mandelkrypt', hel(KR.intersection(om), -5, -2.6), celler(stro(KR.intersection(om).buffer(-.2), .2, rng, n=90, luft=4), .2, -2.3, fl=1, rng=rng, n=7, m=5)); T(b, 'mandelfollikler', *FO); T(b, 'mandel-kimsenter', *KI); T(b, 'mandel-tceller', hel(TC, -4, -.1), celler(stro(TC, .34, rng, luft=2.05), .34, .1, rng=rng, n=7, m=5)); T(b, 'mandelkapsel', hel(KA, -5, .3))
    sp = [];
    for c in ((-9, -13.4), (-1, -14.6), (8, -13.6)):
        for a in np.arange(7)*.9: q = (c[0]+1.5*np.cos(a)*(a > 0), c[1]+1.1*np.sin(a)*(a > 0)); sp += celler([(q[0]+.55*np.cos(x), q[1]+.55*np.sin(x)) for x in np.arange(6)*1.047], .36, 0, fl=1, rng=rng)
    T(b, 'spyttkjertler-mandel', *sp)
    # ---------- Peyers plakk ----------
    b = np.array([200., 800, 0]); xs = np.linspace(-17, 17, 400); dome = lambda x: 6*np.exp(-((x+5.5)/2.9)**2)+6*np.exp(-((x-5.5)/2.9)**2); tot = sum(np.where(np.abs(xs-c) < .95, 7.6*np.sqrt(np.clip(1-((xs-c)/.95)**2, 0, 1))**.5, 0) for c in (-15.6, -13, -10.4, -.9, 1.2, 10.4, 13, 15.6)); y = np.maximum(dome(xs), tot); ov = np.c_[xs, y]; inn = Polygon(np.r_[ov, [(17, -2), (-17, -2)]]).buffer(0); EP = inn.difference(inn.buffer(-.55)).difference(box(-18, -3, 18, -1.2)); m_ = lambda x: (abs(x+5.5) < 2.2) | (abs(x-5.5) < 2.2); ME = EP.intersection(unary_union([box(c-.38, 3.2, c+.38, 8) for c in (-7, -5.5, -4, 4, 5.5, 7)])); EP2 = EP.difference(ME.buffer(.02)); G, FO, KI = [], [], []
    for x in (-5.5, 5.5): follikkel(G, FO, KI, (x, -1.6), (4.3, 3.9), kr=.42)
    FG = unary_union(G); DO = inn.buffer(-.6).union(box(-17, -5.5, 17, -1)).difference(FG.buffer(.06)).difference(EP.buffer(.03)); T(b, 'peyer-epitel', hel(EP2, -5, .3), celler(stro(EP2, .22, rng, luft=2, kant=.5), .2, .35, rng=rng, n=7, m=5)); T(b, 'm-celler', hel(ME, -5, .55)); T(b, 'peyer-follikler', *FO); T(b, 'peyer-kimsenter', *KI); T(b, 'peyer-dome', hel(DO, -5, -.1), celler(stro(DO, .34, rng, luft=2.5), .34, .05, rng=rng, n=7, m=5)); T(b, 'peyer-muskel', hel(box(-17, -7.9, 17, -6.3), -5, 0), hel(box(-17, -9.3, 17, -8.05), -5, .2), *[ror(np.array([[-17, y_, .05], [17, y_, .05]]), .24, 8) for y_ in np.arange(-7.7, -6.3, .46)], *[kule((x_, -8.68, .25), (.26, .5, .3), 9, 7) for x_ in np.arange(-16.6, 17, .62)])
    # ---------- Beinmargen ----------
    b = np.array([300., 800, 0]); ba = [(K([(-9, 19, -2), (-15, 12, -1.5), (-15.5, 5, -1), (-19, -1, -2), (-20, -6, -2.5)], 70), np.linspace(3.4, 2.8, 70)+1.3*np.sin(np.linspace(0, 3.14, 70))), (K([(5, 17, -3), (10, 11.5, -2), (16, 9, -2), (24, 11, -3)], 70), np.linspace(2.4, 4, 70)+.8*np.sin(np.linspace(0, 3.14, 70))), (K([(1, -17, -3), (7, -13.5, -2), (14, -12.5, -2), (23, -16, -3)], 70), np.linspace(2.4, 3.2, 70)+.9*np.sin(np.linspace(0, 3.14, 70))), (K([(-13, 12, -2.5), (-7, 14, -3), (-1, 15, -3), (6, 15.5, -3.5)], 60), np.linspace(3, 1.9, 60))]
    def stang(k, r): v, f = ror(k, r, 40); q = rng.normal(0, .55, (9, 3)); h = rng.uniform(0, 6.3, 9); i = np.linalg.norm(v[:, None]-k[None], axis=2).argmin(1); w = v-k[i]; return k[i]+w*(1+.16*np.sin(v@q.T+h).mean(1)*1.8)[:, None], f
    be = [stang(k, r) for k, r in ba]; T(b, 'beinbjelker', *be)
    sv = K([(-15, -10.5, -1.5), (-8, -7.5, -.6), (-1, -2, -.8), (6, 1.4, -1), (17, 1.8, -2)], 120); tv = np.gradient(sv, axis=0); tv /= np.linalg.norm(tv, axis=1)[:, None]; a = np.radians(np.linspace(120, 420, 30)); V = []; r0 = 2.5
    for p, t_ in zip(sv, tv): u = enhet(np.cross(t_, [0, 0, 1])); w = np.cross(u, t_); V.append(p+r0*(np.cos(a-np.pi/2)[:, None]*u+np.sin(a-np.pi/2)[:, None]*(-w)))
    V = np.concatenate(V); m = len(a); j = np.arange(m-1); F = np.concatenate([np.r_[np.c_[i*m+j, i*m+j+1, (i+1)*m+j+1], np.c_[i*m+j, (i+1)*m+j+1, (i+1)*m+j]] for i in range(len(sv)-1)]); T(b, 'margsinusoid', (V, F), (np.repeat(sv, m, 0)+(V-np.repeat(sv, m, 0))*.93, F[:, ::-1]))
    kj = []; opp = []; fri_ = lambda p, r: np.linalg.norm(sv-p, axis=1).min() > r0+r*1.02 and all(np.linalg.norm(p-q) > r+s for q, s in opp) and all((np.linalg.norm(k_-p, axis=1)-r_*1.05).min() > r*.8 for k_, r_ in ba)
    def legg(c, r): opp.append((np.array(c, float), r)); return np.array(c, float)
    mk = legg((3.2, 7.6, .4), 3.6); T(b, 'megakaryocytt', klump(mk, (3.5, 3.1, 2.8), rng, 60, 40, .1, 2.4), *[ror(K([mk+[0, -2.2, 0], mk+[dx*.5, -4, .6], (sv[i_][0], sv[i_][1]+1, .2), (sv[i_][0]+1.2+dx*.4, sv[i_][1]+.1, .2)], 40), np.linspace(.75, .28, 40)*(1+.15*np.sin(np.arange(40)*.9)), 10) for dx, i_ in ((-2, 62), (1.5, 78))]); kj += [klump(mk+np.array([1.1*np.cos(x), .9*np.sin(x), 2.35]), (1.0, .9, .75), rng, 20, 14, .1) for x in np.arange(5)*1.257]
    T(b, 'nye-blodplater', *[kule(sv[i_]+np.array([rng.uniform(-1, 1), rng.uniform(-1.2, 1.2), rng.uniform(.2, 1.4)]), (.42, .32, .2), 10, 7) for i_ in rng.integers(66, 118, 34)])
    ma = legg((-5.6, 3, .3), 1.9); T(b, 'margmakrofag', klump(ma, 1.55, rng, 36, 24, .22, 3.4), *[ror(K([ma, ma+np.array([np.cos(x), np.sin(x), .2])*2, ma+np.array([np.cos(x+.3), np.sin(x+.3), .3])*3], 14), np.linspace(.55, .12, 14), 8) for x in np.arange(7)*.9]); kj.append(kule(ma+[0, 0, 1.25], (.7, .55, .5), 14, 10)); er = []
    for r_, n_, s_ in ((2.9, 9, 1.0), (4.6, 15, .8)):
        for x in np.arange(n_)*2*np.pi/n_+r_:
            p = ma+np.array([r_*np.cos(x), r_*np.sin(x), rng.uniform(-.3, .6)])
            if fri_(p, s_*.8): legg(p, s_*.85); er.append(kule(p, s_, 18, 12)); kj.append(kule(p+[0, 0, s_*.62], s_*.52, 12, 8))
    T(b, 'erytroblastoy', *er); ft = []
    for c, r in (((-2, 11.3, -1), 2.6), ((9, 6.2, -1.2), 2.3), ((-9, -2, -1), 2.5), ((4, -7.5, -1), 3.0), ((-3.2, -9.6, -1), 2.7)):
        if all(np.linalg.norm(np.array(c)-q) > r+s-1 for q, s in opp): ft.append(kule(legg(c, r), r, 34, 24))
    T(b, 'fettceller-marg', *ft); sc = legg((-10.6, 4.6, 1.4), 1.0); T(b, 'stamcelle', kule(sc, .98, 24, 16)); kj.append(kule(sc+[0, 0, .5], .62, 14, 10)); gr = []
    for _ in range(6000):
        r = rng.uniform(.78, 1.12); p = np.array([rng.uniform(-14, 15), rng.uniform(-10.5, 11), rng.uniform(-1.2, 1.2)])
        if fri_(p, r): legg(p, r); gr.append(kule(p, r, 16, 11)); x = rng.uniform(0, 6.3); kj.append(ror(K([p+[r*.5*np.cos(x), r*.5*np.sin(x), r*.66], p+[0, 0, r*.72], p+[r*.45*np.cos(x+2.2), r*.45*np.sin(x+2.2), r*.64]], 8), r*.3, 8))
        if len(gr) > 75: break
    T(b, 'granulocyttforstadier', *gr); v = be[2][0]; topp_ = v[(v[:, 2] > -1.4) & (v[:, 1] > -11) & (v[:, 0] > 4.5) & (v[:, 0] < 19)]; ob = [];
    for p in topp_[rng.permutation(len(topp_))]:
        if p[2] < 1.8 and all(np.linalg.norm(p-q) > 1.25 for q in ob): ob.append(p)
    T(b, 'osteoblaster', *[kule(p+[0, .35, .2], (.6, .6, .55), 12, 9) for p in ob]); kj += [kule(p+[0, .45, .65], .26, 9, 7) for p in ob]; i_ = (be[0][0]@[1, -.25, .55]).argmax(); oc = be[0][0][i_]; T(b, 'osteoklast', klump(oc, (1.7, 2.4, 1.5), rng, 40, 26, .12, 3)); kj += [kule(oc+[.5+.5*np.cos(x), 1.2*np.sin(x), 1.2], .36, 10, 7) for x in np.arange(5)*1.257]; T(b, 'margkjerner', *kj)
    # ---------- Blodcellene ----------
    b = np.array([400., 800, 0]); kj, k1, k2, k3 = [], [], [], []; C = dict(noytrofil=((-12, 6.4), 3.9), lymfocytt=((-3, 7.4), 2.7), monocytt=((6.2, 6.2), 4.8), eosinofil=((-11.8, -3.6), 4.1), basofil=((-2.2, -2.4), 3.8))
    for id, (c, r) in C.items(): T(b, id, skaal((*c, 0), r, .42), ror(np.c_[c[0]+(r-.21)*np.cos(a_), c[1]+(r-.21)*np.sin(a_), 0*a_], .24, 10) if 0 else skaal((*c, .02), r*.999, .42)) if (a_ := np.linspace(0, 2*np.pi, 80)) is not None else 0
    def lapper(c, P, r, br=.28): P = [np.array([c[0]+x, c[1]+y, z]) for x, y, z in P]; return [klump(p, r, rng, 26, 18, .08, 2.6) for p in P]+[ror(K([p, q], 8), br, 8) for p, q in zip(P, P[1:])]
    def korn(c, r, rk, n, L, hull):
        for _ in range(9000):
            p = rng.normal(size=3); p = p/np.linalg.norm(p)*r*rng.uniform(.25, .84); p[2] = -abs(p[2])+.25*r*(rng.random() < .25); q = p+[c[0], c[1], 0]
            if all(np.linalg.norm(q-h) > hr+rk for h, hr in hull) and all(np.linalg.norm(q-x) > rk*1.9 for x in L[-n:] if len(L)): L.append(q)
            if len(L) >= korn.start+n: break
    def legg_korn(c, r, rk, n, ut_, hull): L = []; korn.start = 0; korn(c, r, rk, n, L, hull); ut_ += [kule(q, rk, 9, 7) for q in L]
    c = C['noytrofil'][0]; P = [(-1.5, .9, -.6), (-.5, -1.1, -.5), (1.2, -1.0, -.4), (1.4, 1.1, -.6)]; kj += lapper(c, P, (.98, .9, .85)); legg_korn(c, 3.9, .17, 190, k1, [(np.array([c[0]+x, c[1]+y, z]), .95) for x, y, z in P]); c = C['lymfocytt'][0]; kj.append(klump((c[0]+.15, c[1], -.25), 2.05, rng, 44, 30, .05)); c = C['monocytt'][0]; n_ = K([(c[0]-2, c[1]+1.9, -.6), (c[0]-2.2, c[1]-.9, -.5), (c[0], c[1]-2, -.4), (c[0]+2, c[1]-.6, -.5), (c[0]+1.6, c[1]+1.6, -.7)], 40); kj.append(ror(n_, 1.15+.15*np.sin(np.linspace(0, 9, 40)), 22)); legg_korn(c, 4.8, .1, 60, k1, [(x, 1.3) for x in n_[::6]])
    c = C['eosinofil'][0]; P = [(-1.35, 1.1, -.5), (1.35, 1.1, -.5)]; kj += lapper(c, P, (1.2, 1.1, 1.0), .34); legg_korn(c, 4.1, .36, 120, k2, [(np.array([c[0]+x, c[1]+y, z]), 1.1) for x, y, z in P]); c = C['basofil'][0]; P = [(-.9, .5, -1.1), (1, -.5, -1.1)]; kj += lapper(c, P, (1.2, 1.1, .9), .4); legg_korn(c, 3.8, .44, 75, k3, [(np.array([c[0]+x, c[1]+y, z]), 1.0) for x, y, z in P])
    T(b, 'cellekjerner', *kj); T(b, 'korn-rosa', *k1); T(b, 'korn-rod', *k2); T(b, 'korn-blaa', *k3); pr = np.array([(.01, .34), (1, .42), (1.9, .78), (2.7, 1.05), (3.3, .9), (3.55, .35), (3.55, -.35), (3.3, -.9), (2.7, -1.05), (1.9, -.78), (1, -.42), (.01, -.34)]); pr = np.r_[pr[:1], K(np.c_[pr, 0*pr[:, 0]], 50)[1:-1, :2], pr[-1:]]; pr[:, 0] = np.maximum(pr[:, 0], .01); from .form import ramme
    T(b, 'rod-blodcelle', *[dreid(pr, c, ramme(ak), 0, 360, 48) for c, ak in (((6.4, -3.4, 0), (.15, .35, 1)), ((12.8, -1.2, -.5), (.75, .3, .7)), ((11.4, -7.2, 0), (-.25, .8, .6)))]); T(b, 'blodplate', *[klump(c, (1.15, 1.0, .5), rng, 30, 20, .14, 3) for c in ((1, -8, 0), (3.4, -9.3, .2), (-1.4, -9.4, 0), (5, -7.8, -.2), (-4, -8.3, 0))])
    # ---------- Røret ----------
    b = np.array([500., 800, 0]); r = 3.6; hr = np.r_[[(.01, -11.6)], [(r*np.sin(x), -8-r*np.cos(x)) for x in np.linspace(.1, np.pi/2, 14)], [(r, -1.4), (.01, -1.4)]]; R3 = (np.array([1., 0, 0]), np.array([0, 0, -1.]), np.array([0, 1., 0])); T(b, 'hematokrit', dreid(hr, (0, 0, 0), R3, 0, 360, 72)); T(b, 'buffy-coat', dreid([(.01, -1.36), (r, -1.36), (r, -1.0), (.01, -1.0)], (0, 0, 0), R3, 0, 360, 72)); T(b, 'plasma', dreid([(.01, -.96), (r, -.96), (r, 9), (r-.35, 8.8), (.01, 8.75)], (0, 0, 0), R3, 0, 360, 72)); g1 = np.r_[[(.01, -12.1)], [((r+.45)*np.sin(x), -8-(r+.45)*np.cos(x)+.35*0) for x in np.linspace(.1, np.pi/2, 14)], [(r+.45, 14), (r+.9, 14.1), (r+.9, 14.6), (r+.1, 14.6), (r+.1, -8)]]; g2 = np.array([((r+.1)*np.sin(x), -8-(r+.1)*np.cos(x)) for x in np.linspace(np.pi/2, .1, 14)][1:]+[(.01, -11.72)]); T(b, 'glass', dreid(np.r_[g1, g2], (0, 0, 0), R3, 0, 360, 72))
    return U
