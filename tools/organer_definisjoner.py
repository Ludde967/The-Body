# Organutvalg, navn og forklaringer. parts = objektnavn i Z-Anatomy (med .l/.r der de finnes).
# Parvise organer: parts er en ordbok {'h': [...], 'v': [...]} (h = høyre, v = venstre). .r i Z-Anatomy er kroppens høyre side.
# region: hjerne, hals, bryst, buk, bekken. lag: 1 = ytterst, 2 = organene, 3 = dypt (innerst eller bak).
# kind = vevstype som bestemmer utseendet i nettleseren. sec = materialnavn i Z-Anatomy som skal tegnes som bindevev (lysere).
# Tekstfelt: f = hva organet gjør, p = hvor det ligger, x = verdt å vite.
# sex = 'm' eller 'f' for organer som bare finnes hos menn eller kvinner (resten vises for begge).
# partsF = egen geometri i kvinnemodellen (naboorganer som er presset litt til side av livmoren og skjeden).
# Navn som begynner med GEN: eller GENF: lages av organer_kvinne.py (finnes ikke i Z-Anatomy).
O = []
def o(id, no, la, region, sub, lag, kind, parts, f, p, x='', alt=(), sec=(), sex=None, partsF=None):
    O.append(dict(id=id, no=no, la=la, region=region, sub=sub, lag=lag, kind=kind, parts=parts, f=f, p=p, x=x, alt=list(alt), sec=list(sec), sex=sex, partsF=partsF))
def both(*names): return {'h': [n + '.r' for n in names], 'v': [n + '.l' for n in names]}
def merged(*names): return [n + s for n in names for s in ('.r', '.l')]

# ---------------- HJERNEN ----------------
FRONTAL = ['Superior frontal gyrus', 'Middle frontal gyrus', 'Opercular part of inferior frontal gyrus', 'Triangular part of inferior frontal gyrus',
  'Orbital part of  inferior frontal gyrus', 'Orbital gyri (Frontomarginal gyrus and sulcus*)', 'Orbital gyri', 'Straight gyrus (Gyrus rectus)',
  'Transverse frontopolar gyrus and sulcus*', 'Paracentral gyrus and sulcus*', 'Inferior frontal sulcus', 'Superior frontal sulcus',
  'Precentral sulcus (Superior part)*', 'Precentral sulcus (inferior part)*', 'Olfactory sulcus', 'Orbital sulci (H-shaped orbital sulci*)',
  'Orbital sulci (Lateral Orbital sulcus*)', 'Paracentral sulcus', 'Lat_Fis-ant-Horizont', 'Lat_Fis-ant-Vertical']
PARIETAL = ['Postcentral gyrus', 'Supramarginal gyrus', 'Angular gyrus', 'Superior parietal lobule', 'Precuneus', 'Postcentral sulcus', 'Intraparietal sulcus']
TEMPORAL = ['Superior temporal gyrus (Lateral part)', 'Middle temporal gyrus', 'Inferior temporal gyrus', 'Temporal pole', 'Temporal plane',
  'Transverse temporal gyri', 'Lateral occipitotemporal gyrus', 'Medial occipitotemporal gyrus (Parahippocampal*)', 'Superior temporal sulcus',
  'Inferior temporal sulcus', 'Occipitotemporal sulcus (Lateral part*)']
OCCIPITAL = ['Lateral occipital gyrus (Middle occipital gyrus*)', 'Inferior occipital gyrus and sulcus*', 'Superior occipital gyri', 'Occipital pole',
  'Cuneus', 'Lingual gyrus', 'Calcarine sulcus', 'Lunate sulcus', 'Transverse occipital sulcus']
CINGULATE = ['Cingulate gyrus (Posteroventral part*)', 'Cingulate gyrus and sulcus (Middle anterior part)', 'Cingulate gyrus and sulcus (Middle posterior part)',
  'Cingulate gyrus and sulcus (Posterior dorsal part)']
# Furene mellom lappene tegnes som mørke furer, uten å være egne strukturer
SULCI = ['Central sulcus', 'Parieto-occipital sulcus', 'Circular sulcus of insula', 'Collateral sulcus', 'Cingulate sulcus (Marginal part*)', 'Lat_Fis-post',
  'Anterior occipital sulcus*', ' Posterior transverse collateral sulcus', 'Subparietal sulcus', 'Sulcus interm_prim-Jensen']

S = 'Storhjernen'
o('pannelappen', 'Pannelappen', 'Lobus frontalis', 'hjerne', S, 1, 'hjerne', both(*FRONTAL, 'Precentral gyrus'),
  'Planlegger, tar beslutninger, styrer oppmerksomhet og personlighet. Den bakerste vindingen (gyrus precentralis) er den primære motoriske barken, som sender ordre til musklene. Brocas område for tale ligger nederst i venstre pannelapp hos de fleste.',
  'Fremst i storhjernen, foran sentralfuren (sulcus centralis) og over sidefuren.',
  'Pannelappen er den siste delen av hjernen som blir ferdig utviklet, først i midten av 20-årene.', alt=['frontallappen', 'frontal lobe', 'lobus frontalis'])
o('isselappen', 'Isselappen', 'Lobus parietalis', 'hjerne', S, 1, 'hjerne', both(*PARIETAL),
  'Tar imot og tolker følesans fra huden, musklene og leddene (gyrus postcentralis er den primære sensoriske barken). Setter sammen sansene til et bilde av hvor kroppen er i rommet.',
  'Øverst og bakerst i storhjernen, mellom sentralfuren og bakhodelappen.',
  'Kroppsdelene er kartlagt i barken som en forvrengt liten mann, homunculus, der hender og lepper tar mest plass.', alt=['parietallappen', 'lobus parietalis'])
o('tinninglappen', 'Tinninglappen', 'Lobus temporalis', 'hjerne', S, 1, 'hjerne', both(*TEMPORAL),
  'Hørsel, språkforståelse (Wernickes område) og hukommelse. På innsiden ligger hippocampus og amygdala, som lagrer minner og følelser.',
  'På siden av hodet, under sidefuren, bak tinningen.',
  'Hørselsbarken ligger på de tverrgående vindingene (Heschls vindinger) inne i sidefuren.', alt=['temporallappen', 'lobus temporalis'])
o('bakhodelappen', 'Bakhodelappen', 'Lobus occipitalis', 'hjerne', S, 1, 'hjerne', both(*OCCIPITAL),
  'Syn. Synsbarken rundt fuggelsporfuren (sulcus calcarinus) tar imot signaler fra øynene og tolker form, farge og bevegelse.',
  'Bakerst i storhjernen, over lillehjernen.',
  'Venstre bakhodelapp ser høyre halvdel av synsfeltet, og omvendt.', alt=['occipitallappen', 'oksipitallappen', 'lobus occipitalis'])
o('insula', 'Insula', 'Insula (lobus insularis)', 'hjerne', S, 2, 'hjerne', both('Insula (Subcentral gyrus and ant. and post. sulci*)'),
  'Kjenner etter hvordan kroppen har det innvendig: smerte, sult, tørste, hjerteslag og avsky. Viktig for smak og følelser.',
  'Gjemt dypt inne i sidefuren, dekket av pannelappen, isselappen og tinninglappen.',
  'Insula er også kalt den femte lappen eller øya, fordi den ligger som en øy inne i hjernen.', alt=['oya', 'lobus insularis', 'insulaen'])
o('gyrus-cinguli', 'Gyrus cinguli', 'Gyrus cinguli', 'hjerne', S, 2, 'hjerne', both(*CINGULATE),
  'Del av det limbiske systemet. Knytter følelser til handling, merker feil og konflikter og er med på smerteopplevelse og motivasjon.',
  'På innsiden av hver hjernehalvdel, som en bue rett over hjernebjelken.',
  'Navnet betyr beltevindingen, fordi den ligger som et belte rundt hjernebjelken.', alt=['beltevindingen', 'cingulum'])

S = 'Lillehjernen og hjernestammen'
o('lillehjernen', 'Lillehjernen', 'Cerebellum', 'hjerne', S, 1, 'lillehjerne',
  merged('Anterior quadrangular lobule', 'Posterior quadrangular lobule', 'Superior semilunar lobule', 'Inferior semilunar lobule', 'Gracile lobule',
         'Biventral lobule', 'Tonsil of cerebellum', 'Flocculus', 'Wing of central lobule', 'Peduncle of flocculus')
  + ['Central lobule', 'Culmen', 'Declive', 'Folium of vermis', 'Tuber of vermis', 'Pyramis of vermis', 'Uvula of vermis', 'Nodule of vermis', 'Lingula of cerebellum'],
  'Finjusterer bevegelser, holder balansen og gjør at bevegelser blir jevne og treffsikre. Lærer seg innøvde bevegelser som å sykle eller skrive.',
  'Bak hjernestammen, under bakhodelappen, i den bakre skallegropen.',
  'Lillehjernen er bare en tiendedel av hjernens vekt, men har over halvparten av hjernens nerveceller.', alt=['cerebellum'])
o('midthjernen', 'Midthjernen', 'Mesencephalon', 'hjerne', S, 2, 'hjernestamme',
  merged('Midbrain', 'Base of peduncle', 'Superior colliculus', 'Inferior colliculus'),
  'Øverste del av hjernestammen. Styrer øyebevegelser og pupillrefleksen, og de små haugene på baksiden (colliculi) er reflekssentre for syn og hørsel. Substantia nigra her er viktig for bevegelse.',
  'Mellom pons og mellomhjernen (thalamus), øverst i hjernestammen.',
  'Ved Parkinsons sykdom dør de dopaminlagende cellene i substantia nigra i midthjernen.', alt=['mesencephalon', 'midbrain'])
o('pons', 'Pons (hjernebroen)', 'Pons', 'hjerne', S, 2, 'hjernestamme', merged('Pons'),
  'Midtre del av hjernestammen. Sender signaler mellom storhjernen og lillehjernen, og har sentre for pust, søvn og ansiktsnervene.',
  'Den runde utbulingen foran på hjernestammen, mellom midthjernen og den forlengede marg.',
  'Pons betyr bro på latin, fordi den ligner en bro mellom de to halvdelene av lillehjernen.', alt=['hjernebroen', 'broen', 'pons varolii'])
o('forlengede-marg', 'Den forlengede marg', 'Medulla oblongata', 'hjerne', S, 2, 'hjernestamme', merged('Medulla oblongata', 'Pyramid of medulla oblongata', 'Olive'),
  'Nederste del av hjernestammen. Styrer livsviktige funksjoner du ikke tenker på: pust, hjerterytme, blodtrykk, svelging, hosting og brekning.',
  'Mellom pons og ryggmargen, like over hullet i bakhodet (foramen magnum).',
  'Banene for viljestyrte bevegelser krysser over til motsatt side her, i pyramidekrysningen. Derfor styrer venstre hjernehalvdel høyre side av kroppen.', alt=['medulla oblongata', 'forlenget marg', 'medulla'])

S = 'Dype strukturer'
o('hjernebjelken', 'Hjernebjelken', 'Corpus callosum', 'hjerne', S, 3, 'hvit', ['Corpus callosum'],
  'En tykk bro av rundt 200 millioner nervetråder som binder sammen høyre og venstre hjernehalvdel, så de kan dele informasjon.',
  'Midt i hjernen, i bunnen av den lange furen mellom hjernehalvdelene.',
  'Hjernebjelken er den største samlingen av hvit substans i hjernen.', alt=['corpus callosum'])
o('thalamus', 'Thalamus', 'Thalamus', 'hjerne', S, 3, 'kjerne', both('Thalamus'),
  'Hjernens sentralbord. Nesten all sanseinformasjon (unntatt lukt) går gjennom thalamus før den sendes videre til hjernebarken. Er også med på våkenhet og oppmerksomhet.',
  'Midt i hjernen, på hver side av den tredje ventrikkelen.',
  'Thalamus er en del av mellomhjernen (diencephalon), sammen med hypothalamus.', alt=['talamus'])
o('nucleus-caudatus', 'Nucleus caudatus', 'Nucleus caudatus', 'hjerne', S, 3, 'kjerne', both('Caudate nucleus'),
  'En av basalgangliene. Hjelper med å starte og velge bevegelser, og med læring av vaner og belønning.',
  'Som en hale som bøyer seg rundt sideventrikkelen, dypt i storhjernen.',
  'Navnet betyr halekjernen, fordi den har et tykt hode og en tynn hale.', alt=['halekjernen', 'caudatus'])
o('putamen', 'Putamen', 'Putamen', 'hjerne', S, 3, 'kjerne', both('Putamen'),
  'En av basalgangliene. Regulerer bevegelser og er med på motorisk læring.',
  'Dypt i storhjernen, utenfor globus pallidus og innenfor insula.',
  'Putamen og nucleus caudatus kalles sammen striatum, fordi de ser stripete ut i snitt.')
o('globus-pallidus', 'Globus pallidus', 'Globus pallidus', 'hjerne', S, 3, 'kjerne', both('Globus pallidus'),
  'En av basalgangliene. Bremser uønskede bevegelser, så bevegelsene du vil gjøre blir rene.',
  'Innenfor putamen, nær den indre kapselen.',
  'Navnet betyr den bleke kulen, fordi den er lysere enn vevet rundt.', alt=['pallidum'])
o('hippocampus', 'Hippocampus', 'Hippocampus', 'hjerne', S, 3, 'kjerne', both('Hippocampus'),
  'Lager nye minner og hjelper deg med å finne veien. Flytter minner fra korttids- til langtidshukommelsen.',
  'På innsiden av tinninglappen, i gulvet av sideventrikkelens nedre horn.',
  'Navnet betyr sjøhest, etter formen. Det er en av få steder i hjernen der det dannes nye nerveceller hos voksne.', alt=['sjohesten'])
o('amygdala', 'Amygdala', 'Corpus amygdaloideum', 'hjerne', S, 3, 'kjerne', both('Amygdaloid body'),
  'Vurderer om noe er farlig og setter i gang frykt og stressreaksjoner. Gir følelsesmessig farge til minner.',
  'Fremst i tinninglappen, foran hippocampus.',
  'Amygdala betyr mandel, fordi den har form og størrelse som en mandel.', alt=['mandelkjernen', 'corpus amygdaloideum'])
o('fornix', 'Fornix', 'Fornix', 'hjerne', S, 3, 'hvit', both('Fornix'),
  'En bue av nervetråder som sender signaler fra hippocampus til corpus mamillare og hypothalamus. Viktig for hukommelsen.',
  'Under hjernebjelken, som en bue over thalamus.',
  'Fornix betyr hvelving på latin.')
o('ventriklene', 'Hjernens ventrikler', 'Ventriculi cerebri', 'hjerne', S, 3, 'csf',
  merged('Lateral ventricle') + ['Third ventricle', 'Fourth ventricle', 'Aqueduct of midbrain'],
  'Hulrom inne i hjernen fylt med hjernevæske (cerebrospinalvæske). Væsken lages i plexus choroideus, beskytter hjernen som en støtpute og fjerner avfallsstoffer.',
  'Inne i hjernen: to sideventrikler i hjernehalvdelene, den tredje i midten og den fjerde mellom hjernestammen og lillehjernen.',
  'Det lages omtrent en halv liter hjernevæske hvert døgn, og hele mengden byttes ut 3 til 4 ganger.', alt=['ventrikler', 'ventriklene', 'ventriculi'])
o('hypofysen', 'Hypofysen', 'Hypophysis', 'hjerne', S, 3, 'kjertel-rod', ['Adenohypophysis', 'Neurohypophysis'],
  'Kroppens hovedkjertel for hormoner. Forlappen lager blant annet veksthormon, prolaktin og hormoner som styrer skjoldbruskkjertelen, binyrene og kjønnskjertlene. Baklappen slipper ut ADH og oksytocin.',
  'Under hjernen, i en liten grop i kilebeinet (sella turcica), hengende i en stilk fra hypothalamus.',
  'Hypofysen er bare på størrelse med en ert.', alt=['hypophysis', 'glandula pituitaria', 'hypofyse'])
o('epifysen', 'Epifysen (koglekjertelen)', 'Glandula pinealis', 'hjerne', S, 3, 'kjertel-rod', ['Pineal gland'],
  'Lager hormonet melatonin når det blir mørkt, og hjelper kroppen med døgnrytmen.',
  'Midt i hjernen, bak den tredje ventrikkelen, over midthjernen.',
  'Den har form som en liten grankongle, derav navnet koglekjertelen.', alt=['koglekjertelen', 'corpus pineale', 'pinealkjertelen'])
o('synsnervekrysningen', 'Synsnervekrysningen', 'Chiasma opticum', 'hjerne', S, 2, 'hvit', merged('Optic chiasm'),
  'Her møtes synsnervene fra de to øynene, og trådene fra den indre halvdelen av hver netthinne krysser til motsatt side.',
  'Under hjernen, like foran hypofysestilken.',
  'En svulst i hypofysen kan trykke på krysningen og gi tap av den ytre delen av synsfeltet på begge øyne.', alt=['chiasma opticum', 'chiasma', 'synsnervekrysning'])

# ---------------- MUNN OG HALS ----------------
S = 'Munnen og svelget'
o('tungen', 'Tungen', 'Lingua', 'hals', S, 2, 'tunge', ['Tongue'],
  'En muskel dekket av slimhinne med smaksløker. Flytter maten rundt når du tygger, former matbiten og skyver den bakover når du svelger. Viktig for tale.',
  'I munnhulen, festet til underkjeven og tungebeinet.',
  'Tungen har rundt 2000 til 4000 smaksløker, mest på de små knoppene (papillene) på overflaten.', alt=['tunga', 'lingua'])
o('blote-gane', 'Den bløte gane', 'Palatum molle', 'hals', S, 2, 'slimhinne', ['Soft palate', 'Uvula of palate'],
  'Løfter seg og stenger mellom munnen og nesesvelget når du svelger, så maten ikke går opp i nesen. Drøvelen henger midt bak.',
  'Bakerst i ganen, bak den harde ganen.',
  'Drøvelen (uvula) vibrerer når du snorker.', alt=['palatum molle', 'blote ganen', 'drovelen', 'velum'])
o('svelget', 'Svelget', 'Pharynx', 'hals', S, 2, 'slimhinne', ['Nasopharynx', 'Oropharynx', 'Laryngopharynx'],
  'Et muskelrør der luftveien og matveien krysser hverandre. Sender luft videre til strupehodet og mat til spiserøret.',
  'Bak nesehulen, munnhulen og strupehodet, fra skallebasis ned til spiserøret.',
  'Svelget har tre deler: nesesvelget (nasopharynx), munnsvelget (oropharynx) og strupesvelget (laryngopharynx).', alt=['farynks', 'pharynx', 'svelg'])

S = 'Spyttkjertlene'
o('orespyttkjertelen', 'Ørespyttkjertelen', 'Glandula parotidea', 'hals', S, 2, 'kjertel',
  {'h': ['Parotid gland.r', '(Accessory parotid gland).r'], 'v': ['Parotid gland.l', '(Accessory parotid gland).l']},
  'Den største spyttkjertelen. Lager tyntflytende spytt med enzymet amylase, som begynner å bryte ned stivelse. Spyttet går gjennom en gang som munner ut i kinnet ved den andre jekselen i overkjeven.',
  'Foran og under øret, over tyggemuskelen.',
  'Ved kusma (parotitt) hovner ørespyttkjertlene opp.', alt=['parotis', 'glandula parotis', 'parotiskjertelen'])
o('underkjevespyttkjertelen', 'Underkjevespyttkjertelen', 'Glandula submandibularis', 'hals', S, 2, 'kjertel', both('Submandibular gland'),
  'Lager omtrent to tredjedeler av spyttet når du ikke spiser. Spyttet går ut under tungen.',
  'Under underkjeven, på innsiden av kjevevinkelen.',
  'Spyttsteiner oppstår oftest i denne kjertelen.', alt=['submandibularis', 'glandula submandibularis'])
o('undertungespyttkjertelen', 'Undertungespyttkjertelen', 'Glandula sublingualis', 'hals', S, 2, 'kjertel', both('Sublingual gland'),
  'Den minste av de tre store spyttkjertlene. Lager seigt spytt med mye slim.',
  'Under slimhinnen i munngulvet, under tungen.',
  'Den har mange små utførselsganger i stedet for én stor.', alt=['sublingualis', 'glandula sublingualis'])

S = 'Strupehodet'
o('strupelokket', 'Strupelokket', 'Epiglottis', 'hals', S, 2, 'brusk-elastisk', ['Epiglottis'],
  'En bladformet brusk som vipper ned over inngangen til strupehodet når du svelger, så maten går ned i spiserøret og ikke i luftrøret.',
  'Bak tungeroten, øverst i strupehodet.',
  'Når noe går i vrangstrupen, har strupelokket ikke rukket å lukke.', alt=['epiglottis'])
o('skjoldbrusken', 'Skjoldbrusken', 'Cartilago thyroidea', 'hals', S, 2, 'brusk', ['Thyroid cartilage'],
  'Den største brusken i strupehodet. Beskytter stemmebåndene, som er festet på innsiden av den.',
  'Foran på halsen, over ringbrusken. Den spisse kanten foran er adamseplet.',
  'Hos menn vokser skjoldbrusken i puberteten, så stemmen blir dypere og adamseplet tydeligere.', alt=['cartilago thyroidea', 'adamseplet', 'skjoldbrusk'])
o('ringbrusken', 'Ringbrusken', 'Cartilago cricoidea', 'hals', S, 2, 'brusk', ['Cricoid cartilage'],
  'Den eneste hele ringen av brusk i luftveiene. Bærer pyramidebruskene og holder luftveien åpen.',
  'Under skjoldbrusken, øverst på luftrøret.',
  'Den har form som en signetring, smal foran og bred bak.', alt=['cartilago cricoidea', 'krikoid'])
o('pyramidebrusken', 'Pyramidebrusken', 'Cartilago arytenoidea', 'hals', S, 3, 'brusk',
  {'h': ['Arytenoid cartilage.r', 'Corniculate cartilage.r'], 'v': ['Arytenoid cartilage.l', 'Corniculate cartilage.l'],},
  'Små brusker som stemmebåndene er festet til bak. Når de vrir og glir, åpnes og lukkes stemmespalten og stemmebåndene strammes.',
  'Bak i strupehodet, oppå den bakre platen av ringbrusken.',
  'Små muskler mellom bruskene styrer stemmen. Den eneste muskelen som åpner stemmespalten er m. cricoarytenoideus posterior.', alt=['cartilago arytenoidea', 'aryten', 'arytenoid'])

S = 'Hormonkjertler på halsen'
o('skjoldbruskkjertelen', 'Skjoldbruskkjertelen', 'Glandula thyroidea', 'hals', S, 2, 'skjoldkjertel', ['Thyroid gland'],
  'Lager stoffskiftehormonene T3 og T4, som bestemmer hvor fort cellene forbrenner energi, og kalsitonin. Trenger jod for å lage hormonene.',
  'Foran på halsen, under strupehodet, med en lapp på hver side av luftrøret.',
  'Kjertelen har form som en sommerfugl. For lite hormon (hypotyreose) gir tretthet og vektøkning, for mye (hypertyreose) gir uro og hjertebank.', alt=['thyroidea', 'glandula thyroidea', 'tyreoidea', 'skjoldkjertelen'])
o('biskjoldbruskkjertlene', 'Biskjoldbruskkjertlene', 'Glandulae parathyroideae', 'hals', S, 3, 'kjertel-rod',
  merged('Superior parathyroid gland', 'Inferior parathyroid gland'),
  'Fire små kjertler som lager parathormon (PTH). Hormonet øker kalsium i blodet ved å frigjøre kalsium fra skjelettet og spare kalsium i nyrene.',
  'På baksiden av skjoldbruskkjertelen, vanligvis to på hver side.',
  'De er bare på størrelse med et riskorn.', alt=['parathyroidea', 'glandulae parathyroideae', 'biskjoldbruskkjertel', 'paratyreoidea'])

# ---------------- BRYSTHULEN ----------------
S = 'Hjertet'
o('hoyre-forkammer', 'Høyre forkammer', 'Atrium dextrum', 'bryst', S, 2, 'hjerte', ['Right atrium'],
  'Tar imot oksygenfattig blod fra kroppen gjennom øvre og nedre hulvene, og fra hjertets egne vener. Sender blodet videre til høyre hjertekammer.',
  'Øverst til høyre i hjertet.',
  'Hjertets egen pacemaker, sinusknuten, sitter i veggen av høyre forkammer.', alt=['atrium dextrum', 'hoyre atrium', 'hoyre forkammer'])
o('hoyre-hjertekammer', 'Høyre hjertekammer', 'Ventriculus dexter', 'bryst', S, 2, 'hjerte', ['Right ventricle'],
  'Pumper oksygenfattig blod gjennom lungearterien til lungene, der blodet får oksygen.',
  'Den største delen av hjertets forside.',
  'Veggen er tynnere enn i venstre kammer, fordi lungekretsløpet har lavt trykk.', alt=['ventriculus dexter', 'hoyre ventrikkel'])
o('venstre-forkammer', 'Venstre forkammer', 'Atrium sinistrum', 'bryst', S, 2, 'hjerte', ['Left atrium'],
  'Tar imot oksygenrikt blod fra lungene gjennom de fire lungevenene og sender det videre til venstre hjertekammer.',
  'Bakerst og øverst i hjertet, foran spiserøret.',
  'Ved atrieflimmer trekker ikke forkamrene seg ordentlig sammen, og det kan dannes blodpropper her.', alt=['atrium sinistrum', 'venstre atrium'])
o('venstre-hjertekammer', 'Venstre hjertekammer', 'Ventriculus sinister', 'bryst', S, 2, 'hjerte', ['Left ventricle'],
  'Hjertets kraftigste del. Pumper oksygenrikt blod ut i aorta og videre til hele kroppen.',
  'Til venstre og bak i hjertet. Danner hjertespissen.',
  'Veggen er rundt 1 cm tykk, tre ganger tykkere enn i høyre kammer, fordi den må pumpe mot høyt trykk.', alt=['ventriculus sinister', 'venstre ventrikkel'])
o('trikuspidalklaffen', 'Trikuspidalklaffen', 'Valva tricuspidalis', 'bryst', S, 3, 'klaff',
  ['Inferior leaflet of right atrioventricular valve', 'Septal leaflet of right atrioventricular valve'],
  'Seilklaffen mellom høyre forkammer og høyre hjertekammer. Lukker seg når kammeret trekker seg sammen, så blodet ikke går tilbake.',
  'Mellom høyre forkammer og høyre hjertekammer.',
  'Klaffen har tre flikker. Senetråder (chordae tendineae) fra papillemusklene hindrer at flikene slår tilbake.', alt=['valva tricuspidalis', 'hoyre seilklaff', 'tricuspidalklaffen'])
o('mitralklaffen', 'Mitralklaffen', 'Valva mitralis', 'bryst', S, 3, 'klaff', ['Posterior leaflet of left atrioventricular valve'],
  'Seilklaffen mellom venstre forkammer og venstre hjertekammer. Lukker seg når kammeret pumper, så blodet går ut i aorta og ikke tilbake til lungene.',
  'Mellom venstre forkammer og venstre hjertekammer.',
  'Den har to flikker og ligner en bispelue (mitra), derav navnet. Modellen viser den bakre fliken.', alt=['valva mitralis', 'bikuspidalklaffen', 'venstre seilklaff', 'valva bicuspidalis'])
o('pulmonalklaffen', 'Pulmonalklaffen', 'Valva trunci pulmonalis', 'bryst', S, 3, 'klaff',
  ['Anterior semilunar leaflet of pulmonary valve', 'Left semilunar leaflet of pulmonary valve', 'Right semilunar leaflet of pulmonary valve'],
  'Lommeklaffen mellom høyre hjertekammer og lungearterien. Hindrer at blodet renner tilbake til hjertet når kammeret slapper av.',
  'I utløpet fra høyre hjertekammer, ved starten av lungearterien.',
  'Den har tre halvmåneformede lommer.', alt=['valva trunci pulmonalis', 'pulmonalklaff', 'lungeklaffen'])
o('aortaklaffen', 'Aortaklaffen', 'Valva aortae', 'bryst', S, 3, 'klaff', ['Left coronary leaflet', 'Right coronary leaflet', 'Non-coronary leaflet'],
  'Lommeklaffen mellom venstre hjertekammer og aorta. Hindrer at blodet renner tilbake i hjertet.',
  'I utløpet fra venstre hjertekammer, ved starten av aorta.',
  'Kransarteriene går ut fra lommene i aortaklaffen. Lyden av at aorta- og pulmonalklaffen lukker seg er den andre hjertelyden.', alt=['valva aortae', 'aortaklaff'])
o('papillemusklene', 'Papillemusklene', 'Musculi papillares', 'bryst', S, 3, 'hjerte',
  ['Anterior papillary muscle of right ventricle', 'Inferior papillary muscle of right ventricle', 'Septal papillary muscle of right ventricle', 'Inferior papillary muscle of left ventricle'],
  'Små muskler i hjertekamrene som strammer senetrådene til seilklaffene når hjertet slår, så klaffene ikke slår tilbake inn i forkamrene.',
  'Inne i høyre og venstre hjertekammer.',
  'Hvis en papillemuskel ryker etter et hjerteinfarkt, kan klaffen svikte brått.', alt=['musculi papillares', 'papillemuskler'])
o('kransarteriene', 'Kransarteriene', 'Arteriae coronariae', 'bryst', S, 2, 'arterie',
  ['Right coronary artery', 'Left coronary artery', 'Anterior interventricular artery', 'Circumflex artery of heart', 'Right inferolateral branch of right coronary artery'],
  'Hjertets egne blodårer. Forsyner hjertemuskelen med oksygenrikt blod. Høyre og venstre kransarterie går ut fra aorta rett over aortaklaffen.',
  'På overflaten av hjertet, i furene mellom forkamrene og kamrene og mellom de to kamrene.',
  'Hvis en kransarterie tettes, får en del av hjertemuskelen ikke oksygen. Det er et hjerteinfarkt.', alt=['arteriae coronariae', 'koronararteriene', 'kransarterier'])
o('hjertets-vener', 'Hjertets vener', 'Venae cordis', 'bryst', S, 2, 'vene',
  ['Great cardiac vein', 'Middle cardiac vein', 'Coronary sinus', 'Inferior vein of left ventricle'],
  'Samler oksygenfattig blod fra hjertemuskelen. De fleste munner ut i sinus coronarius, som tømmer seg i høyre forkammer.',
  'På overflaten av hjertet, langs kransarteriene. Sinus coronarius ligger i furen på baksiden.',
  '', alt=['venae cordis', 'sinus coronarius', 'hjertevenene'])

S = 'De store blodårene'
o('aorta', 'Aorta (hovedpulsåren)', 'Aorta', 'bryst', S, 2, 'arterie', ['Ascending aorta', 'Aortic arch', 'Thoracic aorta', 'Abdominal aorta'],
  'Kroppens største arterie. Fører oksygenrikt blod fra venstre hjertekammer ut til hele kroppen. Går opp fra hjertet, bøyer seg i en bue og går ned foran ryggraden til buken.',
  'Fra venstre hjertekammer, opp i aortabuen og ned langs ryggraden til den deler seg ved fjerde lendevirvel.',
  'Aorta er omtrent 2,5 cm i diameter. Fra aortabuen går blodårene til hodet og armene.', alt=['hovedpulsaren', 'aorta'])
o('lungearterien', 'Lungearterien', 'Truncus pulmonalis', 'bryst', S, 2, 'lungearterie',
  ['Pulmonary trunk', 'Bifurcation of pulmonary trunk', 'Left pulmonary artery', 'Right pulmonary artery'],
  'Fører oksygenfattig blod fra høyre hjertekammer til lungene. Deler seg i en høyre og en venstre lungearterie.',
  'Fra høyre hjertekammer, foran aorta, opp til den deler seg under aortabuen.',
  'Lungearterien er den eneste arterien som fører oksygenfattig blod. Derfor er den blå i atlas.', alt=['truncus pulmonalis', 'lungepulsaren', 'arteria pulmonalis', 'lungearteriestammen'])
o('lungevenene', 'Lungevenene', 'Venae pulmonales', 'bryst', S, 2, 'lungevene',
  ['Right superior pulmonary vein', 'Right inferior pulmonary vein', 'Left superior pulmonary vein', 'Left inferior pulmonary vein'],
  'Fire vener som fører oksygenrikt blod fra lungene tilbake til venstre forkammer.',
  'Fra lungeroten på hver side inn i baksiden av venstre forkammer.',
  'Lungevenene er de eneste venene som fører oksygenrikt blod. Derfor er de røde i atlas.', alt=['venae pulmonales', 'lungevener'])
o('ovre-hulvene', 'Øvre hulvene', 'Vena cava superior', 'bryst', S, 2, 'vene', ['Superior vena cava', 'Right brachiocephalic vein', 'Left brachiocephalic vein'],
  'Fører oksygenfattig blod fra hodet, halsen og armene til høyre forkammer. Dannes av de to armhodevenene (venae brachiocephalicae).',
  'Til høyre for aorta, øverst i brysthulen.',
  '', alt=['vena cava superior', 'ovre hulvene'])
o('nedre-hulvene', 'Nedre hulvene', 'Vena cava inferior', 'bryst', S, 2, 'vene', ['Inferior vena cava (thoracic part)', 'Inferior vena cava (abdominal part)'],
  'Kroppens største vene. Fører oksygenfattig blod fra beina, bekkenet og buken til høyre forkammer.',
  'Til høyre for aorta langs ryggraden, opp gjennom mellomgulvet til hjertet.',
  'Den går gjennom et eget hull i mellomgulvet og bak leveren.', alt=['vena cava inferior', 'nedre hulvene'])

S = 'Lungene og luftveiene'
o('luftroret', 'Luftrøret', 'Trachea', 'bryst', S, 2, 'luftror', ['Trachea'],
  'Fører luft fra strupehodet ned til bronkiene. Holdes åpent av 16 til 20 hesteskoformede bruskringer.',
  'Foran spiserøret, fra strupehodet ned til delingen bak brystbeinet.',
  'Slimhinnen har flimmerhår som feier slim og støv oppover mot svelget.', alt=['trachea', 'luftror'])
o('bronkiene', 'Bronkiene', 'Bronchi', 'bryst', S, 2, 'luftror',
  ['Right main bronchus', 'Left main bronchus', 'Right superior lobar bronchus', 'Intermediate bronchus.r', 'Middle lobar bronchus.r', 'Right inferior lobar bronchus',
   'Left superior lobar bronchus', 'Left inferior lobar bronchus'],
  'Luftrøret deler seg i en høyre og en venstre hovedbronkie, som deler seg videre til hver lungelapp og lungesegment, og videre til stadig mindre greiner.',
  'Fra delingen av luftrøret og inn i lungene gjennom lungeroten.',
  'Høyre hovedbronkie er kortere, bredere og mer loddrett. Derfor havner ting som settes i halsen oftest i høyre lunge.', alt=['bronchi', 'bronkier', 'hovedbronkiene', 'bronkietreet'])
LOBE_F = 'Her skjer gassutvekslingen: oksygen fra lufta går over i blodet, og karbondioksid går ut. Lungevevet består av rundt 300 millioner små luftblærer (alveoler).'
o('hoyre-overlapp', 'Høyre lunges overlapp', 'Lobus superior pulmonis dextri', 'bryst', S, 1, 'lunge', ['Superior lobe of right lung'],
  LOBE_F, 'Øverst i høyre lunge, over den horisontale spalten.', 'Høyre lunge har tre lapper, venstre bare to, fordi hjertet tar plass på venstre side.',
  alt=['hoyre overlapp', 'lobus superior', 'overlappen'])
o('midtlappen', 'Høyre lunges midtlapp', 'Lobus medius pulmonis dextri', 'bryst', S, 1, 'lunge', ['Middle lobe of right lung'],
  LOBE_F, 'Foran i høyre lunge, mellom den horisontale og den skrå spalten.', 'Bare høyre lunge har en midtlapp. På venstre side tilsvarer lingula den.',
  alt=['midtlappen', 'lobus medius'])
o('hoyre-underlapp', 'Høyre lunges underlapp', 'Lobus inferior pulmonis dextri', 'bryst', S, 1, 'lunge', ['Inferior lobe of right lung'],
  LOBE_F, 'Nederst og bakerst i høyre lunge, under den skrå spalten, mot mellomgulvet.', 'Lungebetennelse etter innånding av mageinnhold havner ofte i høyre underlapp.',
  alt=['hoyre underlapp', 'lobus inferior'])
o('venstre-overlapp', 'Venstre lunges overlapp', 'Lobus superior pulmonis sinistri', 'bryst', S, 1, 'lunge', ['Superior lobe of left lung'],
  LOBE_F, 'Øverst og foran i venstre lunge, over den skrå spalten. Har et innhakk for hjertet.', 'Den nederste tungen av overlappen heter lingula.',
  alt=['venstre overlapp', 'lobus superior'])
o('venstre-underlapp', 'Venstre lunges underlapp', 'Lobus inferior pulmonis sinistri', 'bryst', S, 1, 'lunge', ['Inferior lobe of left lung'],
  LOBE_F, 'Nederst og bakerst i venstre lunge, under den skrå spalten, mot mellomgulvet.', '',
  alt=['venstre underlapp', 'lobus inferior'])
o('mellomgulvet', 'Mellomgulvet', 'Diaphragma', 'bryst', S, 1, 'diafragma', ['Diaphragm'],
  'Den viktigste pustemuskelen. Når den trekker seg sammen, flater kuppelen ut, brysthulen blir større og luft strømmer inn i lungene.',
  'En kuppelformet muskel mellom brysthulen og bukhulen. Det hvite midtpartiet er en sene (centrum tendineum).',
  'Spiserøret, aorta og nedre hulvene går gjennom egne åpninger i mellomgulvet. Hikke er krampe i mellomgulvet.', alt=['diaphragma', 'diafragma', 'mellomgolvet'], sec=['Tendon'])

S = 'Andre organer i brysthulen'
o('spiseroret', 'Spiserøret', 'Oesophagus', 'bryst', S, 2, 'spiseror', ['Oesophagus'],
  'Et muskelrør som frakter maten fra svelget til magesekken med bølgende sammentrekninger (peristaltikk). En lukkemuskel nederst hindrer at magesyre kommer opp.',
  'Bak luftrøret og hjertet, foran ryggraden, gjennom mellomgulvet til magesekken.',
  'Spiserøret er omtrent 25 cm langt. Halsbrann er magesyre som kommer opp i spiserøret.', alt=['oesophagus', 'esophagus', 'osofagus', 'spiseror'])
o('brisselen', 'Brisselen', 'Thymus', 'bryst', S, 1, 'tymus', ['Right lobe of thymus', 'Left lobe of thymus'],
  'Her modnes T-cellene i immunforsvaret og lærer å skille mellom kroppens egne celler og fremmede.',
  'Bak brystbeinet, foran hjertet og de store blodårene.',
  'Brisselen er størst i puberteten og blir etter hvert erstattet av fett hos voksne.', alt=['thymus', 'tymus'])

# ---------------- BUKHULEN ----------------
S = 'Fordøyelsen'
o('magesekken', 'Magesekken', 'Gaster', 'buk', S, 2, 'mage', ['Stomach'],
  'Lagrer maten, blander den med magesaft (saltsyre og pepsin) og begynner å bryte ned proteiner. Slipper maten litt etter litt videre til tolvfingertarmen.',
  'Øverst til venstre i buken, under mellomgulvet, delvis dekket av leveren.',
  'Magesekken kan romme rundt 1,5 liter. Slimhinnen har folder (rugae) som glattes ut når den fylles.', alt=['gaster', 'ventriculus', 'magen', 'magesekk'])
o('tolvfingertarmen', 'Tolvfingertarmen', 'Duodenum', 'buk', S, 3, 'tarm', ['Duodenum'],
  'Første del av tynntarmen. Her blandes maten med galle fra leveren og fordøyelsessaft fra bukspyttkjertelen.',
  'Som en C rundt hodet av bukspyttkjertelen, bak i bukhulen.',
  'Den er omtrent 25 cm lang, rundt tolv fingerbredder, derav navnet.', alt=['duodenum'])
o('tynntarmen', 'Tynntarmen', 'Jejunum et ileum', 'buk', S, 2, 'tarm', ['Jejunum'],
  'Her blir det meste av næringen fordøyd og tatt opp i blodet. Innsiden har folder, tarmtotter (villi) og mikrovilli som gir en enorm overflate.',
  'Midt i buken, i slynger rammet inn av tykktarmen. Består av jejunum (første to femtedeler) og ileum.',
  'Tynntarmen er rundt 5 til 6 meter lang hos en levende voksen, og overflaten innvendig er på størrelse med en badmintonbane.', alt=['jejunum', 'ileum', 'tynntarm'])
o('blindtarmen', 'Blindtarmsvedhenget', 'Appendix vermiformis', 'buk', S, 2, 'tarm', ['Vermiform appendix', 'Meso-appendix'],
  'Et smalt vedheng fra blindtarmen med mye lymfevev. Kan fungere som et lager for gode tarmbakterier.',
  'Nederst til høyre i buken, der tynntarmen går over i tykktarmen.',
  'Blindtarmbetennelse er egentlig betennelse i dette vedhenget (appendisitt).', alt=['appendix', 'appendix vermiformis', 'blindtarmen', 'blindtarm'])
COLON_F = 'Tykktarmen suger opp vann og salter fra tarminnholdet, så avføringen blir fast. Tarmbakteriene her bryter ned fiber og lager vitaminer.'
o('oppadstigende-kolon', 'Oppadstigende tykktarm', 'Colon ascendens', 'buk', S, 2, 'kolon', ['Ascending colon'],
  COLON_F, 'Langs høyre side av buken, fra blindtarmen opp til leveren.', 'Tykktarmen har tre langsgående muskelbånd (taeniae) og utposninger (haustra).',
  alt=['colon ascendens', 'oppadstigende kolon', 'blindtarmen'])
o('tverrgaende-kolon', 'Tverrgående tykktarm', 'Colon transversum', 'buk', S, 2, 'kolon', ['Transverse colon'],
  COLON_F, 'På tvers av buken, fra leveren til milten, under magesekken.', 'Det store nettet henger ned fra den tverrgående tykktarmen.',
  alt=['colon transversum', 'tverrgaende kolon'])
o('nedadstigende-kolon', 'Nedadstigende tykktarm', 'Colon descendens', 'buk', S, 2, 'kolon', ['GEN:Descending colon'],
  COLON_F, 'Langs venstre side av buken, fra milten ned til venstre hoftekam og bekkeninngangen.', '', alt=['colon descendens', 'nedadstigende kolon'])
o('sigmoideum', 'Sigmoideum', 'Colon sigmoideum', 'buk', S, 2, 'kolon', ['GEN:Sigmoid colon'],
  'S-formet siste del av tykktarmen, som lagrer avføringen før den går videre til endetarmen.', 'Fra bekkeninngangen til venstre, i en slynge inn mot midten og ned i bekkenet, der den går over i endetarmen foran 3. korsvirvel.',
  'Sigmoideum henger i en egen tarmkrøs (mesocolon sigmoideum) og kan derfor vri seg (volvulus).', alt=['colon sigmoideum', 'sigmoid', 'sigmoideum'],
  partsF=['GENF:Sigmoid colon'])
o('store-nettet', 'Det store nettet', 'Omentum majus', 'buk', S, 1, 'nett', ['Greater omentum'],
  'Et forkle av bukhinne og fett som henger over tarmene. Lagrer fett, inneholder immunceller og kan kapsle inn betennelser.',
  'Henger ned fra magesekken og den tverrgående tykktarmen, foran tynntarmen.',
  'Det kalles bukens politimann, fordi det flytter seg mot steder med betennelse og legger seg rundt dem.', alt=['omentum majus', 'store nettet', 'omentet'])
o('lille-nettet', 'Det lille nettet', 'Omentum minus', 'buk', S, 2, 'hinne', ['Lesser omentum'],
  'En dobbel fold av bukhinne mellom leveren og magesekken. Inneholder blodårer og gallegangen.',
  'Mellom leveren og den lille kurvaturen på magesekken.', '', alt=['omentum minus', 'lille nettet'])

S = 'Lever, galle og bukspytt'
o('leveren', 'Leveren', 'Hepar', 'buk', S, 2, 'lever', ['Liver'],
  'Kroppens kjemiske fabrikk. Lager galle, proteiner og koagulasjonsfaktorer, lagrer sukker som glykogen, bryter ned giftstoffer, legemidler og alkohol.',
  'Øverst til høyre i buken, under mellomgulvet, beskyttet av ribbeina.',
  'Leveren er det største indre organet og veier rundt 1,5 kg. Den kan vokse ut igjen etter at en stor del er fjernet.', alt=['hepar', 'lever'], sec=['Ligament'])
o('galleblaeren', 'Galleblæren', 'Vesica biliaris', 'buk', S, 2, 'galle', ['Gallbladder'],
  'Lagrer og konsentrerer gallen fra leveren. Trekker seg sammen etter et fettrikt måltid og sender gallen til tolvfingertarmen.',
  'På undersiden av leveren, til høyre.',
  'Gallestein dannes når stoffene i gallen felles ut som krystaller.', alt=['vesica biliaris', 'vesica fellea', 'galleblaere'])
o('gallegangen', 'Gallegangen', 'Ductus choledochus', 'buk', S, 3, 'galle', ['Bile duct'],
  'Fører galle fra leveren og galleblæren til tolvfingertarmen.',
  'Fra leverporten ned bak tolvfingertarmen og gjennom hodet av bukspyttkjertelen.',
  'Den munner ut sammen med bukspyttkjertelgangen på en liten papille i tolvfingertarmen.', alt=['ductus choledochus', 'ductus biliaris', 'gallegang'])
o('bukspyttkjertelen', 'Bukspyttkjertelen', 'Pancreas', 'buk', S, 3, 'kjertel', ['Pancreas'],
  'Lager bukspytt med enzymer som bryter ned fett, proteiner og karbohydrater. De Langerhanske øyene lager hormonene insulin og glukagon, som styrer blodsukkeret.',
  'Bak magesekken, på tvers av bakre bukvegg, med hodet i C-en av tolvfingertarmen og halen mot milten.',
  'Ved diabetes type 1 har immunforsvaret ødelagt cellene som lager insulin.', alt=['pancreas', 'pankreas'])
o('milten', 'Milten', 'Splen (lien)', 'buk', S, 2, 'milt', ['Spleen'],
  'Filtrerer blodet og fjerner gamle røde blodceller. Inneholder mange hvite blodceller og er en del av immunforsvaret.',
  'Øverst til venstre i buken, bak magesekken, under 9. til 11. ribbein.',
  'Man kan leve uten milt, men blir da mer utsatt for visse infeksjoner.', alt=['splen', 'lien', 'milt'])
o('portaren', 'Portåren', 'Vena portae hepatis', 'buk', S, 3, 'vene', ['Hepatic portal vein', 'Splenic vein'],
  'Samler næringsrikt blod fra tarmen, magesekken, bukspyttkjertelen og milten og fører det til leveren før det går videre til hjertet.',
  'Bak bukspyttkjertelen, opp til leverporten. Miltvenen er med i modellen.',
  'Takket være portåren får leveren behandle alt du har tatt opp fra tarmen først.', alt=['vena portae', 'portvenen', 'vena portae hepatis'])

S = 'Nyrene og binyrene'
o('nyren', 'Nyren', 'Ren', 'buk', S, 3, 'nyre', {'h': ['Kidney.r'], 'v': ['Kidney.l']},
  'Filtrerer blodet og lager urin. Regulerer vann, salter, syre og blodtrykk, og lager hormonet erytropoietin (EPO) som øker produksjonen av røde blodceller.',
  'Bak i bukhulen, på hver side av ryggraden, omtrent fra 12. brystvirvel til 3. lendevirvel. Høyre nyre ligger litt lavere på grunn av leveren.',
  'Nyrene filtrerer rundt 180 liter blod hvert døgn, men bare 1 til 2 liter blir urin. Hver nyre har rundt én million nefroner.', alt=['ren', 'nyrene', 'nyre'])
o('nyrebekkenet', 'Nyrebekkenet', 'Pelvis renalis', 'buk', S, 3, 'urinvei', {'h': ['Renal pelvis.r'], 'v': ['Renal pelvis.l']},
  'Samler urinen fra nyrebegrene og sender den videre ned i urinlederen.',
  'Inne i nyren og i nyreporten, der urinlederen begynner.',
  'Nyrestein dannes ofte her.', alt=['pelvis renalis', 'nyrebekken'])
o('binyren', 'Binyren', 'Glandula suprarenalis', 'buk', S, 3, 'binyre', {'h': ['Suprarenal gland.r'], 'v': ['Suprarenal gland.l']},
  'Barken lager kortisol, aldosteron og litt kjønnshormon. Margen lager adrenalin og noradrenalin, som setter kroppen i beredskap ved stress.',
  'Som en lue øverst på hver nyre.',
  'Høyre binyre er trekantet og venstre er halvmåneformet.', alt=['glandula suprarenalis', 'binyrene', 'glandula adrenalis', 'binyre'])
o('urinlederen', 'Urinlederen', 'Ureter', 'buk', S, 3, 'urinvei', {'h': ['Ureter.r'], 'v': ['Ureter.l']},
  'Et tynt muskelrør som frakter urinen fra nyrebekkenet til urinblæren med bølgende sammentrekninger.',
  'Langs bakre bukvegg, fra nyren ned i bekkenet til baksiden av urinblæren.',
  'Hver urinleder er 25 til 30 cm lang. En nyrestein som setter seg fast her gir sterke smerter (nyresteinsanfall).', alt=['ureter', 'urinledere'])

# ---------------- BEKKENET ----------------
S = 'Urinveiene'
o('urinblaeren', 'Urinblæren', 'Vesica urinaria', 'bekken', S, 2, 'blaere', ['Urinary bladder'],
  'Lagrer urinen til den tømmes. Veggen er en kraftig muskel (m. detrusor) som trekker seg sammen når du tisser.',
  'Bak skambeinet, nederst i bekkenet.',
  'Blæren rommer rundt 400 til 600 ml. Du kjenner trang til å tisse når den har rundt 200 til 300 ml.', alt=['vesica urinaria', 'blaeren', 'urinblaere'],
  partsF=['GENF:Urinary bladder'])
o('urinroret', 'Urinrøret', 'Urethra masculina', 'bekken', S, 2, 'urinvei', ['Urethra'],
  'Fører urinen ut av kroppen fra blæren. Hos menn går også sæden gjennom urinrøret.',
  'Fra blærehalsen gjennom prostata, bekkenbunnen og penis.',
  'Hos menn er urinrøret rundt 20 cm, hos kvinner bare rundt 4 cm.', alt=['urethra', 'urethra masculina', 'urinror'], sex='m')
o('urinroret-k', 'Urinrøret', 'Urethra feminina', 'bekken', S, 2, 'urinvei', ['GEN:Urethra feminina'],
  'Fører urinen fra blæren og ut. Hos kvinner er det bare rundt 4 cm langt og går nesten rett ned og fram, tett inntil forveggen av skjeden.',
  'Fra blærehalsen bak skambeinsfugen til urinrørsåpningen i forgården, mellom klitoris og skjedeåpningen.',
  'Fordi urinrøret er så kort, får kvinner oftere urinveisinfeksjon enn menn.', alt=['urethra', 'urethra feminina', 'urinror'], sex='f')

S = 'Endetarmen og analkanalen'
o('endetarmen', 'Endetarmen', 'Rectum', 'bekken', S, 2, 'kolon', ['GEN:Rectum'],
  'Den siste delen av tykktarmen. Den vide nedre delen (ampulla recti) lagrer avføringen til det passer å tømme tarmen. Når den fylles, sender strekkreseptorer i veggen signal om at du må på do.',
  'Foran korsbeinet og halebeinet i det lille bekkenet, fra sigmoideum ned til bekkenbunnen. Foran ligger urinblæren og prostata hos menn, og livmoren og skjeden hos kvinner.',
  'Endetarmen er 12 til 15 cm lang. Til forskjell fra resten av tykktarmen har den ingen taeniae, haustra eller fettvedheng.', alt=['rectum', 'endetarm', 'rektum'],
  partsF=['GENF:Rectum'])
o('analkanalen', 'Analkanalen', 'Canalis analis', 'bekken', S, 2, 'kolon', ['GEN:Anal canal'],
  'Den aller siste delen av tarmen. Den holdes lukket av en indre og en ytre lukkemuskel til du bestemmer deg for å tømme tarmen.',
  'Fra bekkenbunnen, der m. puborectalis slynger seg rundt tarmen, ned til endetarmsåpningen (anus).',
  'Analkanalen er 3 til 4 cm lang. Linea pectinata deler den i en øvre del med autonome nerver og en nedre del med vanlige hudnerver. Derfor gjør indre hemoroider over linjen ikke vondt, mens ytre gjør det.',
  alt=['canalis analis', 'analkanal'])
o('ytre-lukkemuskel', 'Den ytre lukkemuskelen', 'Musculus sphincter ani externus', 'bekken', S, 1, 'diafragma', merged('External anal sphincter'),
  'En viljestyrt ringmuskel rundt analkanalen. Sammen med den ufrivillige indre lukkemuskelen holder den tarmen tett.',
  'Rundt den nedre delen av analkanalen, rett under huden rundt endetarmsåpningen.',
  'Den styres av n. pudendus. Den indre lukkemuskelen (m. sphincter ani internus) er en fortykkelse av tarmens egen glatte muskulatur og vises ikke i modellen.',
  alt=['sphincter ani externus', 'musculus sphincter ani externus', 'ytre lukkemuskel', 'ytre analsfinkter', 'ytre sfinkter'])

S = 'Kjønnsorganene (mann)'
o('prostata', 'Prostata (blærehalskjertelen)', 'Prostata', 'bekken', S, 3, 'prostata', ['Prostate'],
  'Lager en tynn, melkeaktig væske som utgjør en del av sædvæsken og hjelper sædcellene med å bevege seg.',
  'Under urinblæren, rundt den første delen av urinrøret.',
  'Prostata vokser ofte med alderen og kan da klemme på urinrøret.', alt=['blaerehalskjertelen', 'prostata', 'prostatakjertelen'], sex='m')
o('saedblaeren', 'Sædblæren', 'Glandula vesiculosa', 'bekken', S, 3, 'kjertel', {'h': ['Seminal gland.r'], 'v': ['Seminal gland.l']},
  'Lager det meste av sædvæsken, med fruktose som gir energi til sædcellene.',
  'Bak urinblæren, over prostata.',
  'Navnet er misvisende: sædblærene lagrer ikke sæd, de er kjertler.', alt=['glandula vesiculosa', 'vesicula seminalis', 'saedblaerene'], sex='m')
o('saedlederen', 'Sædlederen', 'Ductus deferens', 'bekken', S, 2, 'urinvei', {'h': ['Ductus deferens.r', 'Ejaculatory duct.r'], 'v': ['Ductus deferens.l', 'Ejaculatory duct.l']},
  'Fører sædcellene fra bitestikkelen opp gjennom lyskekanalen og inn i urinrøret.',
  'Fra bitestikkelen gjennom lyskekanalen, over urinlederen og bak blæren til prostata.',
  'Ved sterilisering av menn (vasektomi) kuttes sædlederne.', alt=['ductus deferens', 'vas deferens', 'saedledere'], sex='m')
o('testikkelen', 'Testikkelen', 'Testis', 'bekken', S, 2, 'testis', {'h': ['Testis.r'], 'v': ['Testis.l']},
  'Lager sædceller og hormonet testosteron.',
  'I pungen, utenfor bukhulen.',
  'Testiklene ligger utenfor kroppen fordi sædcellene trives best rundt 2 til 3 grader under kroppstemperatur.', alt=['testis', 'testiklene', 'testikkel'], sex='m')
o('bitestikkelen', 'Bitestikkelen', 'Epididymis', 'bekken', S, 2, 'kjertel-rod', {'h': ['Epididymis.r'], 'v': ['Epididymis.l']},
  'Sædcellene modnes og lagres her, i en tett sammenkveilet gang som er rundt 6 meter lang.',
  'Som en kam langs baksiden av testikkelen.',
  'Det tar sædcellene rundt to uker å vandre gjennom bitestikkelen.', alt=['epididymis', 'bitestikler'], sex='m')
o('penis', 'Penis', 'Penis', 'bekken', S, 1, 'penis', ['Corpus cavernosum of penis', 'Corpus spongiosum of penis', 'Glans penis'],
  'Inneholder svamplegemer som fylles med blod ved ereksjon. Urinrøret går gjennom det nederste svamplegemet.',
  'Foran bekkenet, under skambeinet.',
  'Penis har tre svamplegemer: to corpora cavernosa oppe og corpus spongiosum nede, som ender i glans.', alt=['penis'], sex='m')

S = 'Indre kjønnsorganer (kvinne)'
F = dict(sex='f')
o('livmoren', 'Livmoren', 'Uterus', 'bekken', S, 3, 'livmor', ['GEN:Corpus uteri'],
  'Her fester et befruktet egg seg og vokser til et foster. Veggen er en tykk, glatt muskel (myometrium) som trekker seg sammen under fødselen. Slimhinnen innerst (endometrium) bygges opp og støtes av i hver menstruasjonssyklus.',
  'Midt i det lille bekkenet, mellom urinblæren foran og endetarmen bak. Hos de fleste er den bøyd fram over blæren (antevertert og antefleksjonert).',
  'Livmoren er 7 til 8 cm lang og veier 50 til 70 gram, men vokser til over 1 kg i et svangerskap. Den avrundede toppen kalles fundus, og den smale overgangen til livmorhalsen kalles isthmus.',
  alt=['uterus', 'corpus uteri', 'livmor', 'livmorlegemet', 'metra'], **F)
o('livmorhalsen', 'Livmorhalsen', 'Cervix uteri', 'bekken', S, 3, 'livmorhals', ['GEN:Cervix uteri'],
  'Den nedre, smale delen av livmoren. Kanalen gjennom den (canalis cervicis) holdes lukket av seig slim, særlig i svangerskapet, og åpner seg under fødselen.',
  'Nederst på livmoren. Den nedre delen stikker ned i toppen av skjeden og ender i den ytre mormunnen (ostium uteri).',
  'Livmorhalskreft skyldes nesten alltid HPV. Celleprøven tas fra overgangssonen ved den ytre mormunnen.', alt=['cervix uteri', 'cervix', 'collum uteri', 'livmorhals'], **F)
o('eggstokken', 'Eggstokken', 'Ovarium', 'bekken', S, 3, 'eggstokk', {'h': ['GEN:Ovary.r'], 'v': ['GEN:Ovary.l']},
  'Modner eggceller og slipper ut omtrent ett egg i måneden (eggløsning). Lager kjønnshormonene østrogen og progesteron.',
  'På sideveggen av det lille bekkenet, i en grop (fossa ovarica) mellom de ytre og indre hoftekarene, under egglederen.',
  'En jente har én til to millioner umodne eggceller ved fødselen, men bare rundt 400 modnes til eggløsning i løpet av livet.', alt=['ovarium', 'ovariet', 'ovarie', 'eggstokk', 'oophoron'], **F)
o('egglederen', 'Egglederen', 'Tuba uterina', 'bekken', S, 3, 'eggleder', {'h': ['GEN:Uterine tube.r'], 'v': ['GEN:Uterine tube.l']},
  'Fanger egget med frynsene (fimbriae) og fører det mot livmoren med flimmerhår og muskelbevegelser. Befruktningen skjer vanligvis i den vide delen, ampulla.',
  'Fra livmorhornet ut til siden og i en bue over eggstokken, i øvre kant av det brede livmorbåndet (lig. latum uteri, vises ikke).',
  'Egglederen har fire deler: pars uterina, isthmus, ampulla og infundibulum. Fester et befruktet egg seg her, blir det et svangerskap utenfor livmoren (ekstrauterint svangerskap).',
  alt=['tuba uterina', 'salpinx', 'eggleder', 'tuba fallopii', 'tuba'], **F)
o('eggstokkbandet', 'Eggstokkens eget bånd', 'Ligamentum ovarii proprium', 'bekken', S, 3, 'baand', {'h': ['GEN:Ovarian ligament.r'], 'v': ['GEN:Ovarian ligament.l']},
  'Et bindevevsbånd som holder eggstokken fast til livmoren.',
  'Fra den nedre polen av eggstokken til siden av livmoren, like under egglederen.',
  'Eggstokken henger også fast i bekkenveggen med lig. suspensorium ovarii, der blodårene til eggstokken går (vises ikke).',
  alt=['ligamentum ovarii proprium', 'lig ovarii proprium', 'eggstokkbandet'], **F)
o('runde-livmorband', 'Det runde livmorbåndet', 'Ligamentum teres uteri', 'bekken', S, 3, 'baand', {'h': ['GEN:Round ligament.r'], 'v': ['GEN:Round ligament.l']},
  'Holder livmoren bøyd fram. Det er en rest av det samme fosterbåndet (gubernaculum) som hos menn drar testiklene ned i pungen.',
  'Fra livmorhornet fram og ut mot siden, gjennom lyskekanalen og ned i fettvevet i de store kjønnsleppene.',
  'Når livmoren vokser i svangerskapet strekkes båndene, og det kan gi stikkende smerter i lysken.',
  alt=['ligamentum teres uteri', 'lig teres uteri', 'runde livmorband'], **F)
o('skjeden', 'Skjeden', 'Vagina', 'bekken', S, 3, 'skjede', ['GEN:Vagina'],
  'Et elastisk muskelrør fra livmorhalsen til forgården. Tar imot penis ved samleie, slipper ut menstruasjonsblodet og er fødselskanalen.',
  'Mellom urinblæren og urinrøret foran og endetarmen bak, på skrå opp og bakover fra skjedeåpningen.',
  'Rundt livmorhalsen danner skjeden en hvelving (fornix). Den bakre fornix ligger rett under Douglas\u2019 rom (excavatio rectouterina), det laveste punktet i bukhulen hos kvinner.',
  alt=['vagina', 'skjede', 'kolpos'], **F)

S = 'Ytre kjønnsorganer (kvinne)'
o('klitoris', 'Klitoris', 'Clitoris', 'bekken', S, 1, 'penis', ['GEN:Clitoris'],
  'Et erektilt organ med svært mange følenerver, med seksuell nytelse som eneste kjente funksjon. Svamplegemene fylles med blod ved opphisselse, som i penis.',
  'Den synlige delen (glans clitoridis) ligger fremst i forgården under forhuden. Kroppen (corpus) og de to bena (crura) ligger inne i kroppen, under skambeinsfugen og langs de nedre skambeinsgrenene.',
  'Med de indre delene er klitoris 9 til 11 cm lang. Den utvikles fra det samme fosteranlegget som penis.', alt=['clitoris', 'klitoris', 'glans clitoridis'], **F)
o('vestibulaerloken', 'Vestibulærløken', 'Bulbus vestibuli', 'bekken', S, 2, 'penis', {'h': ['GEN:Bulb of vestibule.r'], 'v': ['GEN:Bulb of vestibule.l']},
  'Svamplegemer som fylles med blod ved opphisselse og gjør skjedeåpningen trangere og fastere.',
  'På hver side av skjedeåpningen, under de små kjønnsleppene, dekket av m. bulbospongiosus.',
  'Tilsvarer bulbus penis, den bakre delen av corpus spongiosum, hos menn.', alt=['bulbus vestibuli', 'vestibulaerlok', 'vestibularlok'], **F)
o('bartholins-kjertel', 'Bartholins kjertel', 'Glandula vestibularis major', 'bekken', S, 2, 'kjertel',
  {'h': ['GEN:Greater vestibular gland.r'], 'v': ['GEN:Greater vestibular gland.l']},
  'Lager slim som fukter forgården ved seksuell opphisselse.',
  'Bak vestibulærløken på hver side. Utførselsgangen munner ut ved skjedeåpningen, omtrent klokken 4 og 8.',
  'Hvis utførselsgangen tettes, kan kjertelen fylles og bli en Bartholin-cyste eller en byll.', alt=['glandula vestibularis major', 'bartholin', 'bartholins kjertler'], **F)
o('sma-kjonnslepper', 'De små kjønnsleppene', 'Labia minora pudendi', 'bekken', S, 1, 'labia', ['GEN:Labium minus.r', 'GEN:Labium minus.l'],
  'Tynne hudfolder uten fett og hår som omgir forgården. Foran deler de seg rundt klitoris og danner forhuden (preputium clitoridis) og frenulum.',
  'Innenfor de store kjønnsleppene, på hver side av forgården (vestibulum vaginae) med urinrørsåpningen og skjedeåpningen.',
  'Formen og størrelsen varierer svært mye fra person til person, og det er vanlig at de er ulike på hver side.',
  alt=['labia minora pudendi', 'labia minora', 'labium minus', 'indre kjonnslepper', 'sma kjonnslepper'], **F)
o('store-kjonnslepper', 'De store kjønnsleppene', 'Labia majora pudendi', 'bekken', S, 1, 'hud', ['GEN:Labium majus.r', 'GEN:Labium majus.l'],
  'Hudfolder med fett, svettekjertler og (etter puberteten) hår, som beskytter de indre delene av kjønnsorganet.',
  'Fra venusberget og bakover på hver side av kjønnsspalten (rima pudendi), mot mellomkjøttet (perineum).',
  'Tilsvarer pungen hos menn. Foran går de over i venusberget (mons pubis), en fettpute foran skambeinsfugen. Det runde livmorbåndet ender i fettvevet her.',
  alt=['labia majora pudendi', 'labia majora', 'labium majus', 'ytre kjonnslepper', 'store kjonnslepper'], **F)

# Pynt som ikke er klikkbar: tegnes med vevstypen, følger lag og region
DECOR = [
  # (navn, kind, region, lag)
  *[(n, 'sulcus', 'hjerne', 1) for n in [s + side for s in SULCI for side in ('.r', '.l')]],
  ('Free taenia', 'taenia', 'buk', 2), ('Mesocolic taenia', 'taenia', 'buk', 2), ('Omental taenia', 'taenia', 'buk', 2), ('Mesocolon', 'hinne', 'buk', 2),
  ('Brachiocephalic trunk', 'arterie', 'bryst', 2), ('Left common carotid artery', 'arterie', 'hals', 2), ('Right common carotid artery', 'arterie', 'hals', 2),
  ('Left subclavian artery', 'arterie', 'bryst', 2), ('Right subclavian artery', 'arterie', 'bryst', 2),
  ('Left subclavian vein', 'vene', 'bryst', 2), ('Right subclavian vein', 'vene', 'bryst', 2),
  ('Internal jugular vein.l', 'vene', 'hals', 2), ('Internal jugular vein.r', 'vene', 'hals', 2),
  ('Coeliac trunk', 'arterie', 'buk', 3), ('Common hepatic artery', 'arterie', 'buk', 3), ('Splenic artery', 'arterie', 'buk', 3), ('Left gastric artery', 'arterie', 'buk', 3),
  ('Superior mesenteric artery', 'arterie', 'buk', 3), ('Inferior mesenteric artery', 'arterie', 'buk', 3), ('Superior mesenteric vein', 'vene', 'buk', 3),
  ('Left renal artery', 'arterie', 'buk', 3), ('Right renal artery', 'arterie', 'buk', 3), ('Left renal vein', 'vene', 'buk', 3), ('Right renal vein', 'vene', 'buk', 3),
  ('Common iliac artery.l', 'arterie', 'bekken', 3), ('Common iliac artery.r', 'arterie', 'bekken', 3), ('Common iliac vein.l', 'vene', 'bekken', 3), ('Common iliac vein.r', 'vene', 'bekken', 3),
  ('Azygos vein', 'vene', 'bryst', 3),
]
