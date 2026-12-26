# Hvilke blodårer som får navn på blodåresiden, med norske tekster.
# Utvalget er de årene en medisinstudent bør kunne navngi. Grunnlaget er de åpne læringsmålene ved UiO (MED1100 og MED2200:
# karforsyningen av brystvegg, brysthule, bukvegg, bukhule, bekken, bevegelsesapparat, hode/hals og sentralnervesystemet, og portakretsløpet),
# UiB (MED3: circulus arteriosus cerebri og sinus durae matris) og pulsstedene i UiOs propedeutikkhefte.
# Læringsmålene lister sjelden enkeltårer, så selve listen er en faglig vurdering. Alle andre årer i modellen tegnes uten navn.
#
# Felter: id, norsk, latin, region, gruppe, slag, deler, f = hva åren forsyner eller drenerer, u = hvor den kommer fra (arterier)
# eller munner ut (vener), p = hvor den ligger, x = verdt å vite i klinikken, alt = andre navn, puls = pulsen kan kjennes.
O = []
def P(*n): return {'h': [x + '.r' for x in n], 'v': [x + '.l' for x in n]}
def o(id, no, la, region, sub, kind, parts, f, u, p, x='', alt=(), puls=False):
    O.append(dict(id=id, no=no, la=la, region=region, sub=sub, kind=kind, parts=parts, f=f, u=u, p=p, x=x, alt=list(alt), puls=puls))
A, V, LA, LV = 'arterie', 'vene', 'lungearterie', 'lungevene'

# ---------------- Hode og hals ----------------
R = 'hode'; S = 'Arterier'
o('carotis-communis', 'Felles halspulsåre', 'A. carotis communis', R, S, A, {'h': ['Right common carotid artery'], 'v': ['Left common carotid artery']},
  'Fører blod til hodet og halsen. Den gir ingen store grener før den deler seg i a. carotis interna og a. carotis externa.',
  'Høyre side fra truncus brachiocephalicus, venstre side direkte fra aortabuen.',
  'På siden av luftrøret og strupehodet, i samme bindevevsskjede som v. jugularis interna og n. vagus. Deler seg omtrent ved øvre kant av skjoldbrusken (C4).',
  'Pulsen kjennes mellom strupehodet og m. sternocleidomastoideus. Ved delingen ligger sinus caroticus, som måler blodtrykket. Press aldri på begge sider samtidig.', ['halspulsaren', 'arteria carotis communis', 'carotis communis'], True)
o('carotis-interna', 'Indre halspulsåre', 'A. carotis interna', R, S, A, P('Internal carotid artery'),
  'Forsyner det meste av storhjernen foran, og øyet gjennom a. ophthalmica. Ender som a. cerebri anterior og a. cerebri media.',
  'A. carotis communis.', 'Går opp langs svelget uten grener på halsen, gjennom canalis caroticus i tinningbeinet og videre gjennom sinus cavernosus.',
  'Åreforkalkning ved starten av åren er en vanlig årsak til hjerneinfarkt og TIA.', ['arteria carotis interna', 'carotis interna'])
o('carotis-externa', 'Ytre halspulsåre', 'A. carotis externa', R, S, A, P('External carotid artery'),
  'Forsyner ansiktet, hodebunnen, kjevene, tungen, svelget og den øvre delen av skjoldbruskkjertelen.',
  'A. carotis communis.', 'Går opp foran øret, gjennom ørespyttkjertelen, der den deler seg i a. maxillaris og a. temporalis superficialis.',
  'Til forskjell fra a. carotis interna har den grener allerede på halsen. Slik skiller kirurgen de to.', ['arteria carotis externa', 'carotis externa'])
o('facialis', 'Ansiktsarterien', 'A. facialis', R, S, A, P('Facial artery', 'Angular artery'),
  'Forsyner ansiktet: lepper, kinn, nese og området under haken.', 'A. carotis externa.',
  'Slynger seg over kanten av underkjeven rett foran m. masseter og videre på skrå mot den indre øyekroken.',
  'Pulsen kan kjennes der åren krysser underkjeven. Endegrenen a. angularis har forbindelse med a. ophthalmica.', ['arteria facialis', 'facialis'], True)
o('maxillaris', 'Overkjevearterien', 'A. maxillaris', R, S, A, P('Maxillary artery'),
  'Forsyner tyggemusklene, tennene, ganen og nesehulen, og den harde hjernehinnen gjennom a. meningea media.', 'A. carotis externa (den ene av de to endegrenene).',
  'Dypt for underkjevegrenen, i fossa infratemporalis og videre inn i fossa pterygopalatina.',
  'Endegrenen a. sphenopalatina er vanligste kilde til kraftig neseblødning bakerst i nesen.', ['arteria maxillaris', 'maxillaris'])
o('meningea-media', 'Midtre hjernehinnearterie', 'A. meningea media', R, S, A, P('Middle meningeal artery'),
  'Forsyner den harde hjernehinnen (dura mater) og knokkelen i skalletaket.', 'A. maxillaris.',
  'Går inn i skallen gjennom foramen spinosum og videre på innsiden av tinningbeinet, bak det tynne området pterion. Modellen viser bare den første delen.',
  'Et brudd ved pterion kan rive åren og gi epiduralt hematom, en livstruende blødning mellom skallen og dura.', ['arteria meningea media', 'meningea media'])
o('temporalis-superficialis', 'Overfladisk tinningarterie', 'A. temporalis superficialis', R, S, A, P('Superficial temporal artery', 'Frontal branch of superficial temporal artery'),
  'Forsyner hodebunnen i tinningen og pannen.', 'A. carotis externa (den ene av de to endegrenene).',
  'Rett foran øret og opp over kinnbuen, like under huden.',
  'Pulsen kjennes foran øret. Ved temporalisarteritt (kjempecellearteritt) kan åren være øm og fortykket, og ubehandlet kan sykdommen gi blindhet.', ['arteria temporalis superficialis', 'tinningarterien', 'temporalis superficialis'], True)
o('occipitalis', 'Bakhodearterien', 'A. occipitalis', R, S, A, P('Occipital artery'),
  'Forsyner den bakre delen av hodebunnen og noen av nakkemusklene.', 'A. carotis externa.',
  'Går bakover under m. sternocleidomastoideus og opp i hodebunnen sammen med n. occipitalis major.', '', ['arteria occipitalis', 'occipitalis'])
o('ophthalmica', 'Øyearterien', 'A. ophthalmica', R, S, A, P('Ophthalmic artery'),
  'Forsyner øyet og resten av øyehulen. Den viktigste grenen er a. centralis retinae til netthinnen.', 'A. carotis interna, rett etter at den har forlatt sinus cavernosus.',
  'Går inn i øyehulen gjennom canalis opticus sammen med synsnerven.',
  'En blodpropp i a. centralis retinae gir plutselig, smertefritt synstap på ett øye.', ['arteria ophthalmica', 'ophthalmica'])
o('vertebralis', 'Virvelarterien', 'A. vertebralis', R, S, A, P('Vertebral artery'),
  'Forsyner hjernestammen, lillehjernen, den bakre delen av storhjernen og ryggmargen i halsen.', 'A. subclavia.',
  'Går opp gjennom hullene i tverrtaggene på halsvirvlene fra C6 og inn i skallen gjennom foramen magnum. De to sidene går sammen til a. basilaris.',
  'En rift i karveggen (disseksjon) kan gi hjerneslag hos yngre, for eksempel etter en nakkeskade.', ['arteria vertebralis', 'vertebralis'])
o('thyroidea-inferior', 'Nedre skjoldbruskkjertelarterie', 'A. thyroidea inferior', R, S, A, P('Inferior thyroid artery'),
  'Forsyner den nedre delen av skjoldbruskkjertelen og biskjoldbruskkjertlene.', 'Truncus thyrocervicalis fra a. subclavia.',
  'Går inn mot baksiden av skjoldbruskkjertelen.',
  'Ligger tett ved n. laryngeus recurrens. Ved operasjon på kjertelen kan nerven skades, og da blir stemmen hes.', ['arteria thyroidea inferior', 'thyroidea inferior'])
S = 'Vener'
o('jugularis-interna', 'Indre halsvene', 'V. jugularis interna', R, S, V, P('Internal jugular vein'),
  'Tømmer hjernen, ansiktet og halsen for blod.', 'Går sammen med v. subclavia til v. brachiocephalica.',
  'Fortsetter fra sinus sigmoideus gjennom foramen jugulare og ned langs utsiden av a. carotis, dekket av m. sternocleidomastoideus.',
  'Halsvenepulsen viser trykket i høyre forkammer. Den er stuvet ved høyresidig hjertesvikt. Åren brukes ofte til sentralt venekateter.', ['vena jugularis interna', 'jugularis interna'])
o('jugularis-externa', 'Ytre halsvene', 'V. jugularis externa', R, S, V, P('External jugular vein'),
  'Tømmer hodebunnen og de overfladiske delene av ansiktet.', 'V. subclavia.',
  'Rett under huden, på skrå over m. sternocleidomastoideus.', 'Synes ofte på halsen når man ligger flatt eller presser.', ['vena jugularis externa', 'jugularis externa'])
o('v-facialis', 'Ansiktsvenen', 'V. facialis', R, S, V, P('Facial vein', 'Common facial vein', 'Angular vein'),
  'Tømmer ansiktet for blod.', 'V. jugularis interna.',
  'Går fra den indre øyekroken på skrå ned over kinnet, bak a. facialis.',
  'Har forbindelse med sinus cavernosus gjennom venene i øyehulen. En infeksjon rundt nesen og overleppen kan derfor i sjeldne tilfeller spre seg inn i skallen.', ['vena facialis'])

# ---------------- Hjernen ----------------
R = 'hjerne'; S = 'Arteriesirkelen (Willis) og hjernearteriene'
o('cerebri-anterior', 'Fremre hjernearterie', 'A. cerebri anterior', R, S, A, P('Anterior cerebral artery', 'Pericallosal artery', 'Callosomarginal artery'),
  'Forsyner innsiden av pannelappen og isselappen, blant annet området for motorikk og følelse i beinet.', 'A. carotis interna.',
  'Går fremover og buer seg over hjernebjelken i spalten mellom hjernehalvdelene.',
  'Infarkt gir typisk lammelse og nedsatt følelse i motsatt bein, mer enn i armen.', ['arteria cerebri anterior', 'cerebri anterior', 'aca'])
o('cerebri-media', 'Midtre hjernearterie', 'A. cerebri media', R, S, A,
  {'h': ['Middle cerebral artery (M1-segment).r', 'Insular branches of middle cerebral artery (M2).r', 'Middle cerebral artery (M3-segment).r'],
   'v': ['Middle cerebral artery (M1-segment).l', 'Insular branches of middle cerebral artery (M2-segment).l', 'Middle cerebral artery (M3 segment).l']},
  'Forsyner det meste av utsiden av storhjernen: området for motorikk og følelse i ansikt og arm, og språkområdene (vanligvis på venstre side). Små, dype grener går til basalgangliene og capsula interna.', 'A. carotis interna, som den største endegrenen.',
  'Går utover i sidefuren (sulcus lateralis) mellom pannelappen og tinninglappen.',
  'Den arterien som oftest rammes ved hjerneinfarkt. Gir skjevt ansikt, lammelse i motsatt arm og ofte afasi.', ['arteria cerebri media', 'cerebri media', 'mca'])
o('cerebri-posterior', 'Bakre hjernearterie', 'A. cerebri posterior', R, S, A, P('Posterior cerebral artery'),
  'Forsyner bakhodelappen med synsbarken, undersiden av tinninglappen og deler av thalamus.', 'A. basilaris.',
  'Buer seg rundt midthjernen og går bakover mot bakhodelappen.', 'Infarkt gir bortfall av motsatt synsfelt på begge øyne (homonym hemianopsi).', ['arteria cerebri posterior', 'cerebri posterior', 'pca'])
o('communicans-anterior', 'Fremre forbindelsesarterie', 'A. communicans anterior', R, S, A, ['Anterior communicating artery'],
  'Binder sammen høyre og venstre a. cerebri anterior, så blodet kan krysse over hvis en tilførsel er trang.', 'Går mellom de to aa. cerebri anteriores.',
  'Fremst i circulus arteriosus, rett foran synsnervekrysset.', 'Et vanlig sted for aneurisme (utposning). Sprekker den, får man subaraknoidalblødning.', ['arteria communicans anterior', 'communicans anterior', 'acom'])
o('communicans-posterior', 'Bakre forbindelsesarterie', 'A. communicans posterior', R, S, A, P('Posterior communicating artery'),
  'Binder sammen karotiskretsløpet foran og vertebraliskretsløpet bak.', 'Går mellom a. carotis interna og a. cerebri posterior.',
  'På siden i circulus arteriosus, tett ved n. oculomotorius.', 'Et aneurisme her kan trykke på n. oculomotorius og gi utvidet pupill og hengende øyelokk.', ['arteria communicans posterior', 'communicans posterior', 'pcom'])
o('basilaris', 'Basilararterien', 'A. basilaris', R, S, A, ['Basilar artery'],
  'Forsyner hjernebroen, det indre øret og deler av lillehjernen. Deler seg i de to aa. cerebri posteriores.', 'De to aa. vertebrales, som går sammen.',
  'I midtlinjen på forsiden av hjernebroen (pons).', 'Full tilstopping er livstruende og kan gi «locked-in»-syndrom.', ['arteria basilaris', 'basilaris'])
o('cerebelli-pica', 'Bakre nedre lillehjernearterie', 'A. inferior posterior cerebelli', R, S, A, P('Posterior inferior cerebellar artery'),
  'Forsyner den bakre og nedre delen av lillehjernen og siden av den forlengede marg.', 'A. vertebralis.',
  'Slynger seg rundt den forlengede marg til undersiden av lillehjernen.', 'Infarkt gir svimmelhet, ustøhet og svelgevansker (Wallenbergs syndrom). Kalles ofte PICA.', ['pica', 'arteria inferior posterior cerebelli', 'a. cerebelli inferior posterior'])
S = 'Hjernens venesinuser'
o('sinus-sagittalis-superior', 'Øvre sagittale sinus', 'Sinus sagittalis superior', R, S, V, ['Superior sagittal sinus'],
  'Samler blod fra oversiden av storhjernen. Her tas også hjernevæsken opp i blodet.', 'Confluens sinuum bakerst i skallen.',
  'I midtlinjen under skalletaket, i øvre kant av falx cerebri.', 'Brovenene som tømmer seg hit kan ryke ved fall hos eldre og gi subduralt hematom.', [])
o('sinus-rectus', 'Rett sinus', 'Sinus rectus', R, S, V, ['Straight sinus'],
  'Samler blod fra de dype delene av hjernen.', 'Confluens sinuum.', 'I midtlinjen, der falx cerebri møter tentorium cerebelli.', '', [])
o('sinus-transversus', 'Tverrgående sinus', 'Sinus transversus', R, S, V, P('Transverse sinus'),
  'Fører blodet fra confluens sinuum ut til siden.', 'Sinus sigmoideus.', 'Langs bakhodebeinet, i festet til tentorium cerebelli.', 'En blodpropp her (sinusvenetrombose) kan gi hodepine, synsforstyrrelser og kramper.', [])
o('sinus-sigmoideus', 'S-formet sinus', 'Sinus sigmoideus', R, S, V, P('Sigmoid sinus'),
  'Fører blodet fra hjernen ut av skallen.', 'V. jugularis interna, ved foramen jugulare.', 'I en S-formet fure på innsiden av tinningbeinet, rett bak mellomøret.', 'Ligger tett ved cellene i processus mastoideus, så en alvorlig ørebetennelse kan spre seg hit.', [])
o('sinus-cavernosus', 'Kavernøs sinus', 'Sinus cavernosus', R, S, V, P('Cavernous sinus'),
  'Samler blod fra øyehulen og deler av hjernen.', 'Sinus petrosus superior og inferior.', 'På hver side av hypofysen.',
  'A. carotis interna og n. abducens går tvers gjennom den, og n. oculomotorius, n. trochlearis, n. ophthalmicus og n. maxillaris ligger i sideveggen.', [])

# ---------------- Brystet ----------------
R = 'bryst'; S = 'Aorta og grenene til hodet og armene'
o('aorta-ascendens', 'Oppadstigende aorta', 'Aorta ascendens', R, S, A, ['Ascending aorta'],
  'Fører alt blodet til det store kretsløpet. De eneste grenene er de to kransarteriene.', 'Venstre hjertekammer.', 'Går opp fra aortaklaffen bak brystbeinet.',
  'En rift her (aortadisseksjon type A) er en akutt, livstruende tilstand som må opereres.', ['ascendens'])
o('arcus-aortae', 'Aortabuen', 'Arcus aortae', R, S, A, ['Aortic arch'],
  'Gir tre store grener: truncus brachiocephalicus, venstre a. carotis communis og venstre a. subclavia.', 'Fortsetter fra aorta ascendens.', 'Buer seg bakover og mot venstre over venstre hovedbronkie, i høyde med Th4.',
  'Venstre n. laryngeus recurrens slynger seg under buen. En svulst her kan derfor gi heshet.', ['aortabuen'])
o('aorta-thoracica', 'Brystaorta', 'Aorta thoracica', R, S, A, ['Thoracic aorta'],
  'Forsyner brystveggen, spiserøret og bronkiene.', 'Fortsetter fra aortabuen.', 'Går ned langs virvelsøylen, litt til venstre, og gjennom hiatus aorticus i mellomgulvet ved Th12.', '', ['aorta descendens', 'aorta thoracalis', 'nedadstigende aorta'])
o('truncus-brachiocephalicus', 'Arm- og hodestammen', 'Truncus brachiocephalicus', R, S, A, ['Brachiocephalic trunk'],
  'Fører blod til høyre arm og høyre side av hodet. Deler seg i høyre a. subclavia og høyre a. carotis communis.', 'Aortabuen, som den første grenen.', 'Bak den øverste delen av brystbeinet, mot høyre.', 'Finnes bare på høyre side. På venstre side går de to årene rett fra aortabuen.', [])
o('subclavia', 'Kragebeinsarterien', 'A. subclavia', R, S, A, {'h': ['Right subclavian artery'], 'v': ['Left subclavian artery']},
  'Forsyner armen, og gir a. vertebralis til hjernen og a. thoracica interna til brystveggen.', 'Høyre side fra truncus brachiocephalicus, venstre side fra aortabuen.',
  'Buer seg over første ribbein, mellom m. scalenus anterior og m. scalenus medius, sammen med plexus brachialis. Heter a. axillaris etter første ribbein.', '', ['arteria subclavia'])
S = 'Hjertets kransårer'
o('coronaria-dextra', 'Høyre kransarterie', 'A. coronaria dextra', R, S, A, ['Right coronary artery'],
  'Forsyner høyre forkammer og høyre hjertekammer. Hos de fleste forsyner den også undersiden av hjertet, sinusknuten og AV-knuten.', 'Aorta ascendens, rett over aortaklaffen.', 'I furen mellom høyre forkammer og høyre hjertekammer (sulcus coronarius).',
  'Tilstopping gir ofte nedreveggsinfarkt, med ST-heving i avledning II, III og aVF, og kan gi AV-blokk.', ['arteria coronaria dextra', 'rca', 'coronaria dextra'])
o('coronaria-sinistra', 'Venstre kransarterie', 'A. coronaria sinistra', R, S, A, ['Left coronary artery'],
  'Forsyner det meste av venstre hjertekammer. Deler seg raskt i RIVA (LAD) og r. circumflexus.', 'Aorta ascendens, rett over aortaklaffen.', 'Kort stamme mellom truncus pulmonalis og venstre forkammer.', 'En trang hovedstamme er farlig fordi så mye av hjertemuskelen er avhengig av den.', ['arteria coronaria sinistra', 'hovedstammen', 'coronaria sinistra'])
o('riva', 'Fremre nedadstigende kransarterie', 'R. interventricularis anterior', R, S, A, ['Anterior interventricular artery', 'Septal branches of anterior interventricular artery'],
  'Forsyner forveggen av venstre hjertekammer, hjertespissen og det meste av skilleveggen mellom kamrene.', 'A. coronaria sinistra.', 'I furen på forsiden av hjertet mellom de to hjertekamrene.', 'Kalles LAD eller RIVA. Tilstopping gir forveggsinfarkt, med ST-heving i V1 til V4.', ['lad', 'riva', 'ramus interventricularis anterior'])
o('circumflexus', 'Venstre omsluttende kransarterie', 'R. circumflexus', R, S, A, ['Circumflex artery of heart'],
  'Forsyner sideveggen og deler av bakveggen av venstre hjertekammer, og venstre forkammer.', 'A. coronaria sinistra.', 'Går i sulcus coronarius rundt venstre side av hjertet til baksiden.', 'Kalles ofte CX.', ['ramus circumflexus', 'cx', 'circumflexa'])
o('sinus-coronarius', 'Kranssinus', 'Sinus coronarius', R, S, V, ['Coronary sinus'],
  'Samler det meste av det oksygenfattige blodet fra hjertemuskelen.', 'Høyre forkammer.', 'På baksiden av hjertet, i furen mellom venstre forkammer og venstre hjertekammer.', '', ['koronarsinus'])
S = 'Lungekretsløpet'
o('truncus-pulmonalis', 'Lungestammen', 'Truncus pulmonalis', R, S, LA, ['Pulmonary trunk', 'Bifurcation of pulmonary trunk'],
  'Fører oksygenfattig blod fra hjertet til lungene.', 'Høyre hjertekammer.', 'Foran og til venstre for aorta ascendens. Deler seg i høyre og venstre lungearterie under aortabuen.',
  'I fosterlivet leder ductus arteriosus blodet herfra til aorta. Etter fødselen blir den til et bånd (lig. arteriosum).', ['lungepulsaren', 'lungearteriestammen'])
o('a-pulmonalis', 'Lungearterien', 'A. pulmonalis', R, S, LA, {'h': ['Right pulmonary artery'], 'v': ['Left pulmonary artery']},
  'Fører oksygenfattig blod til lungen på samme side. Tegnes blå fordi blodet er oksygenfattig, selv om det er en arterie.', 'Truncus pulmonalis.', 'Går inn i lungen i lungeroten (hilus). Høyre side går bak aorta ascendens og v. cava superior.', 'En blodpropp fra beinet kan sette seg fast her og gi lungeemboli.', ['arteria pulmonalis', 'pulmonalarterien'])
o('vv-pulmonales', 'Lungevenene', 'Vv. pulmonales', R, S, LV,
  {'h': ['Right superior pulmonary vein', 'Right inferior pulmonary vein'], 'v': ['Left superior pulmonary vein', 'Left inferior pulmonary vein']},
  'Fører oksygenrikt blod fra lungene til hjertet. Tegnes røde fordi blodet er oksygenrikt, selv om de er vener.', 'Venstre forkammer.', 'Vanligvis to på hver side, inn på baksiden av hjertet.', 'Atrieflimmer starter ofte i overgangen mellom lungevenene og venstre forkammer.', ['venae pulmonales', 'lungevene', 'vena pulmonalis', 'v. pulmonalis'])
S = 'Brystveggen'
o('thoracica-interna', 'Indre brystarterie', 'A. thoracica interna', R, S, A, P('Internal thoracic artery'),
  'Forsyner fremre brystvegg og brystkjertelen, og fortsetter i bukveggen som a. epigastrica superior.', 'A. subclavia.', 'Går ned på innsiden av brystkassen, rett ved siden av brystbeinet.', 'Brukes ofte som ny åre ved bypassoperasjon på hjertet (kalles da LIMA på venstre side).', ['arteria thoracica interna', 'mammaria interna', 'thoracica interna'])
o('intercostales', 'Ribbeinsarteriene', 'Aa. intercostales posteriores', R, S, A, P('Posterior intercostal arteries'),
  'Forsyner musklene og huden mellom ribbeina, og gir grener til ryggen og ryggmargen.', 'Aorta thoracica (de to øverste kommer fra a. subclavia).', 'I furen langs nedre kant av hvert ribbein, sammen med vene og nerve.', 'Ved pleuratapping stikker man derfor like over øvre kant av ribbeinet, ikke under det.', ['arteriae intercostales posteriores', 'interkostalarteriene', 'intercostales'])
S = 'De store venene'
o('cava-superior', 'Øvre hulvene', 'V. cava superior', R, S, V, ['Superior vena cava'],
  'Fører blod fra hodet, halsen, armene og brystveggen til hjertet.', 'Høyre forkammer.', 'Til høyre for aorta ascendens. Dannes av de to vv. brachiocephalicae.', 'En svulst i mediastinum kan klemme den sammen og gi hevelse i ansikt og armer (vena cava superior-syndrom).', ['vena cava superior'])
o('brachiocephalica', 'Arm- og hodevenen', 'V. brachiocephalica', R, S, V, {'h': ['Right brachiocephalic vein'], 'v': ['Left brachiocephalic vein']},
  'Samler blod fra armen og fra hodet og halsen på samme side.', 'V. cava superior.', 'Bak øverste del av brystbeinet. Dannes der v. jugularis interna og v. subclavia møtes. Den venstre er lengst og krysser foran grenene fra aortabuen.', 'Ved vinkelen mellom de to venene på venstre side tømmer ductus thoracicus lymfen sin.', ['vena brachiocephalica'])
o('v-subclavia', 'Kragebeinsvenen', 'V. subclavia', R, S, V, {'h': ['Right subclavian vein'], 'v': ['Left subclavian vein']},
  'Fører blodet fra armen.', 'Går sammen med v. jugularis interna til v. brachiocephalica.', 'Bak kragebeinet, foran m. scalenus anterior (arterien går bak muskelen).', 'Brukes til sentralt venekateter. Lungetoppen ligger tett ved, så pneumothorax er en kjent komplikasjon.', ['vena subclavia'])
o('azygos', 'Azygosvenen', 'V. azygos', R, S, V, ['Azygos vein'],
  'Samler blod fra bakre brystvegg, spiserøret og bronkiene.', 'V. cava superior.', 'På høyre side av virvelsøylen. Buer seg over høyre lungerot.', 'Virker som omvei for blodet når en av hulvenene er tett.', ['vena azygos'])

# ---------------- Buken ----------------
R = 'buk'; S = 'Aorta og grenene til fordøyelsesorganene'
o('aorta-abdominalis', 'Bukaorta', 'Aorta abdominalis', R, S, A, ['Abdominal aorta'],
  'Forsyner alle organene i buken, bukveggen og beina.', 'Fortsetter fra aorta thoracica ved Th12.', 'Foran virvelsøylen, til venstre for v. cava inferior. Deler seg i de to aa. iliacae communes ved L4.',
  'Et aneurisme (AAA) sitter oftest nedenfor nyrearteriene. Det kan kjennes som en pulserende oppfylling, og ruptur er livstruende.', ['abdominalaorta', 'magepulsaren'], True)
o('truncus-coeliacus', 'Bukhulestammen', 'Truncus coeliacus', R, S, A, ['Coeliac trunk'],
  'Forsyner forgutten: magesekken, leveren, galleblæren, milten og deler av bukspyttkjertelen og tolvfingertarmen.', 'Aorta abdominalis, som den første store, uparede grenen (Th12).', 'Kort stamme rett under mellomgulvet. Deler seg i tre: a. gastrica sinistra, a. splenica og a. hepatica communis.', '', ['truncus coeliacus', 'cøliakastammen'])
o('gastrica-sinistra', 'Venstre magesekkarterie', 'A. gastrica sinistra', R, S, A, ['Left gastric artery'],
  'Forsyner den øvre delen av den lille kurvaturen på magesekken og nederste del av spiserøret.', 'Truncus coeliacus.', 'Går opp mot overgangen mellom spiserøret og magesekken og videre langs den lille kurvaturen.', 'Kan være kilden ved blødende magesår på den lille kurvaturen.', ['arteria gastrica sinistra', 'gastrica sinistra'])
o('splenica', 'Miltarterien', 'A. splenica', R, S, A, ['Splenic artery'],
  'Forsyner milten, det meste av bukspyttkjertelen og deler av magesekken.', 'Truncus coeliacus.', 'Går slynget langs øvre kant av bukspyttkjertelen mot milten.', 'Kalles også a. lienalis. Et magesår på bakveggen kan etse seg inn i åren.', ['a. lienalis', 'arteria lienalis', 'arteria splenica', 'lienalis', 'splenica'])
o('hepatica-communis', 'Felles leverarterie', 'A. hepatica communis', R, S, A, ['Common hepatic artery'],
  'Fører blod mot leveren, tolvfingertarmen og magesekken. Deler seg i a. hepatica propria og a. gastroduodenalis.', 'Truncus coeliacus.', 'Går mot høyre langs øvre kant av bukspyttkjertelen.', '', ['arteria hepatica communis', 'hepatica communis'])
o('hepatica-propria', 'Egentlig leverarterie', 'A. hepatica propria', R, S, A, ['Proper hepatic artery'],
  'Forsyner leveren med oksygenrikt blod og galleblæren gjennom a. cystica.', 'A. hepatica communis.', 'I kanten av det lille nettet (lig. hepatoduodenale), sammen med v. portae og gallegangen.', 'Gir bare omtrent en firedel av blodet til leveren. Resten kommer fra v. portae.', ['arteria hepatica propria', 'leverarterien', 'hepatica propria'])
o('gastroduodenalis', 'Mage- og tolvfingertarmsarterien', 'A. gastroduodenalis', R, S, A, ['Gastroduodenal artery'],
  'Forsyner nedre del av magesekken, tolvfingertarmen og hodet av bukspyttkjertelen.', 'A. hepatica communis.', 'Rett bak første del av tolvfingertarmen.', 'Et sår på bakveggen av tolvfingertarmen kan etse seg inn i åren og gi kraftig blødning.', ['arteria gastroduodenalis', 'gastroduodenalis'])
o('mesenterica-superior', 'Øvre tarmarterie', 'A. mesenterica superior', R, S, A, ['Superior mesenteric artery'],
  'Forsyner midtgutten: det meste av tynntarmen, blindtarmen, colon ascendens og de første to tredelene av colon transversum.', 'Aorta abdominalis, like under truncus coeliacus (L1).', 'Bak halsen av bukspyttkjertelen, foran tredje del av tolvfingertarmen og inn i tarmkrøset.', 'En blodpropp her gir akutt tarmiskemi: sterke magesmerter, men lite funn når man kjenner på magen.', ['arteria mesenterica superior', 'mesenterica superior', 'sma'])
o('ileocolica', 'Tynntarm- og tykktarmsarterien', 'A. ileocolica', R, S, A, ['Ileocolic artery', 'Ileal branch of ileocolic artery', 'Colic branch of ileocolic artery', 'Appendicular artery'],
  'Forsyner siste del av ileum, blindtarmen (caecum) og starten av colon ascendens. Grenen a. appendicularis går til blindtarmsvedhenget.', 'A. mesenterica superior.', 'Går ned mot høyre til overgangen mellom tynntarm og tykktarm.', 'A. appendicularis bindes av når appendiks fjernes.', ['arteria ileocolica', 'ileocolica'])
o('colica-media', 'Midtre tykktarmsarterie', 'A. colica media', R, S, A, ['Middle colic artery'],
  'Forsyner colon transversum.', 'A. mesenterica superior.', 'Går fremover i krøset til colon transversum.', 'Har forbindelse med a. colica sinistra langs tykktarmen (marginalarterien).', ['arteria colica media', 'colica media'])
o('mesenterica-inferior', 'Nedre tarmarterie', 'A. mesenterica inferior', R, S, A, ['Inferior mesenteric artery'],
  'Forsyner bakgutten: siste tredel av colon transversum, colon descendens, sigmoideum og øvre del av endetarmen.', 'Aorta abdominalis ved L3.', 'Går ned mot venstre på bakre bukvegg.', 'Området ved venstre fleksur ligger mellom to forsyningsområder og er utsatt ved lavt blodtrykk (iskemisk kolitt).', ['arteria mesenterica inferior', 'mesenterica inferior', 'ima'])
o('colica-sinistra', 'Venstre tykktarmsarterie', 'A. colica sinistra', R, S, A, ['Left colic artery', 'Ascending branch of left colic artery', 'Descending branch of left colic artery'],
  'Forsyner colon descendens og venstre fleksur.', 'A. mesenterica inferior.', 'Går mot venstre bak bukhinnen, og deler seg i en gren oppover og en nedover.', '', ['arteria colica sinistra', 'colica sinistra'])
S = 'Andre arterier i buken'
o('renalis', 'Nyrearterien', 'A. renalis', R, S, A, {'h': ['Right renal artery', 'Anterior branch of renal artery.r', 'Posterior branch of renal artery.r'], 'v': ['Left renal artery', 'Anterior branch of renal artery.l', 'Posterior branch of renal artery.l']},
  'Forsyner nyren. De to nyrearteriene får til sammen omtrent en femdel av blodet hjertet pumper ut i hvile.', 'Aorta abdominalis ved L1 til L2.', 'Går rett ut til siden bak nyrevenen. Den høyre er lengst og går bak v. cava inferior.', 'Forsnevring (nyrearteriestenose) kan gi høyt blodtrykk gjennom renin-angiotensin-systemet.', ['arteria renalis', 'renalis'])
o('testicularis', 'Testikkel- eller eggstokkarterien', 'A. testicularis / a. ovarica', R, S, A, {'h': ['Right testicular artery.r'], 'v': ['Left testicular artery']},
  'Forsyner testikkelen hos menn (a. testicularis) og eggstokken hos kvinner (a. ovarica). Modellen viser en mannskropp.', 'Aorta abdominalis, like under nyrearteriene.', 'Går langt ned foran m. psoas. Hos menn fortsetter den gjennom lyskekanalen i sædstrengen.', 'Den lange veien kommer av at testiklene og eggstokkene dannes høyt i buken i fosterlivet. Vrir testikkelen seg (torsjon), stoppes blodet.', ['arteria testicularis', 'arteria ovarica', 'a. testicularis', 'a. ovarica', 'testikkelarterien', 'eggstokkarterien', 'testicularis', 'ovarica'])
o('epigastrica-inferior', 'Nedre bukveggsarterie', 'A. epigastrica inferior', R, S, A, P('Inferior epigastric artery'),
  'Forsyner den nedre delen av fremre bukvegg.', 'A. iliaca externa.', 'Går opp på baksiden av m. rectus abdominis.', 'Landemerke ved lyskebrokk: et direkte brokk kommer ut medialt for åren, et indirekte brokk lateralt for den.', ['arteria epigastrica inferior', 'epigastrica inferior'])
S = 'Portakretsløpet'
o('v-portae', 'Portvenen', 'V. portae hepatis', R, S, V, ['Hepatic portal vein'],
  'Fører næringsrikt blod fra tarmen, magesekken, bukspyttkjertelen og milten til leveren.', 'Leveren, der blodet går gjennom sinusoidene og videre i vv. hepaticae.', 'Dannes bak halsen av bukspyttkjertelen der v. mesenterica superior og v. splenica møtes. Går i lig. hepatoduodenale.', 'Ved levercirrhose stiger trykket (portal hypertensjon). Da kan det dannes åreknuter i spiserøret, som kan blø livstruende.', ['vena portae', 'v. portae', 'vena portae hepatis', 'portaaren'])
o('v-mesenterica-superior', 'Øvre tarmvene', 'V. mesenterica superior', R, S, V, ['Superior mesenteric vein'],
  'Tømmer tynntarmen og høyre side av tykktarmen.', 'Går sammen med v. splenica til v. portae.', 'Til høyre for a. mesenterica superior.', '', ['vena mesenterica superior'])
o('v-splenica', 'Miltvenen', 'V. splenica', R, S, V, ['Splenic vein'],
  'Tømmer milten og deler av magesekken og bukspyttkjertelen.', 'Går sammen med v. mesenterica superior til v. portae.', 'Bak bukspyttkjertelen.', 'Kalles også v. lienalis.', ['v. lienalis', 'vena lienalis', 'vena splenica'])
o('v-mesenterica-inferior', 'Nedre tarmvene', 'V. mesenterica inferior', R, S, V, ['Inferior mesenteric vein'],
  'Tømmer venstre side av tykktarmen og øvre del av endetarmen.', 'Vanligvis v. splenica.', 'Bak bukhinnen, til venstre for aorta.', '', ['vena mesenterica inferior'])
S = 'Nedre hulvene og grenene'
o('cava-inferior', 'Nedre hulvene', 'V. cava inferior', R, S, V, ['Inferior vena cava (abdominal part)', 'Inferior vena cava (thoracic part)'],
  'Fører blod fra beina, bekkenet, nyrene og leveren til hjertet.', 'Høyre forkammer.', 'Til høyre for aorta. Dannes av de to vv. iliacae communes ved L5 og går gjennom mellomgulvet ved Th8.', 'Sent i svangerskapet kan livmoren trykke på åren når kvinnen ligger på ryggen. Da hjelper det å legge seg på venstre side.', ['vena cava inferior'])
o('vv-hepaticae', 'Levervenene', 'Vv. hepaticae', R, S, V, ['Hepatic veins'],
  'Tømmer leveren for blod, både det som kom fra v. portae og det som kom fra a. hepatica.', 'V. cava inferior, rett under mellomgulvet.', 'Inne i leveren. De er korte og uten klaffer.', 'Tilstopping gir Budd-Chiaris syndrom, med stor lever, smerter og væske i buken.', ['venae hepaticae', 'levervene', 'vena hepatica'])
o('v-renalis', 'Nyrevenen', 'V. renalis', R, S, V, {'h': ['Right renal vein'], 'v': ['Left renal vein']},
  'Tømmer nyren. Den venstre tar også imot blod fra venstre testikkel eller eggstokk og binyre.', 'V. cava inferior.', 'Foran nyrearterien. Den venstre er lengst og krysser foran aorta, under a. mesenterica superior.', 'Venstre v. testicularis går inn i nyrevenen i rett vinkel. Det er en grunn til at åreknuter i pungen (varikocele) oftest er på venstre side.', ['vena renalis'])

# ---------------- Bekkenet ----------------
R = 'bekken'; S = 'Arterier'
o('iliaca-communis', 'Felles bekkenarterie', 'A. iliaca communis', R, S, A, P('Common iliac artery'),
  'Fører blod til bekkenet og beinet.', 'Aorta abdominalis, som deler seg ved L4.', 'Går ned og ut til iliosakralleddet, der den deler seg i a. iliaca interna og a. iliaca externa. Ureter krysser foran delingen.', '', ['arteria iliaca communis', 'iliaca communis'])
o('iliaca-externa', 'Ytre bekkenarterie', 'A. iliaca externa', R, S, A, P('External iliac artery'),
  'Fører blodet videre til beinet, og gir a. epigastrica inferior til bukveggen.', 'A. iliaca communis.', 'Langs m. psoas til lyskebåndet. Under lyskebåndet skifter den navn til a. femoralis.', '', ['arteria iliaca externa', 'iliaca externa'])
o('iliaca-interna', 'Indre bekkenarterie', 'A. iliaca interna', R, S, A, P('Internal iliac artery', 'Anterior division of internal iliac artery', 'Posterior division of internal iliac artery'),
  'Forsyner bekkenorganene, setet, bekkenbunnen og de ytre kjønnsorganene.', 'A. iliaca communis.', 'Går ned i det lille bekkenet foran iliosakralleddet.', 'Hos kvinner gir den a. uterina, som krysser over ureter («vannet under broen»). Det må kirurgen passe på når livmoren fjernes.', ['arteria iliaca interna', 'iliaca interna'])
o('glutea-superior', 'Øvre setearterie', 'A. glutea superior', R, S, A, P('Superior gluteal artery'),
  'Forsyner m. gluteus medius og minimus og øvre del av m. gluteus maximus.', 'A. iliaca interna.', 'Går ut av bekkenet over m. piriformis.', 'Kan skades ved bekkenbrudd og blø kraftig.', ['arteria glutea superior', 'glutea superior', 'gluteus superior'])
o('glutea-inferior', 'Nedre setearterie', 'A. glutea inferior', R, S, A, P('Inferior gluteal artery'),
  'Forsyner m. gluteus maximus og øvre del av baksiden av låret.', 'A. iliaca interna.', 'Går ut av bekkenet under m. piriformis, nær n. ischiadicus.', '', ['arteria glutea inferior', 'glutea inferior'])
o('pudenda-interna', 'Indre skamarterie', 'A. pudenda interna', R, S, A, P('Internal pudendal artery'),
  'Forsyner bekkenbunnen, endetarmsåpningen og de ytre kjønnsorganene.', 'A. iliaca interna.', 'Går ut under m. piriformis, rundt spina ischiadica og inn i pudendalkanalen sammen med n. pudendus.', '', ['arteria pudenda interna', 'pudenda interna'])
o('obturatoria', 'Obturatorarterien', 'A. obturatoria', R, S, A, P('Obturator artery'),
  'Forsyner musklene på innsiden av låret, og gir en liten gren til lårhodet.', 'A. iliaca interna.', 'Langs sideveggen i bekkenet og ut gjennom canalis obturatorius.', 'Grenen til lårhodet er viktigst hos barn. Hos voksne kommer det meste av blodet fra a. circumflexa femoris medialis.', ['arteria obturatoria', 'obturatoria'])
S = 'Vener'
o('v-iliaca-communis', 'Felles bekkenvene', 'V. iliaca communis', R, S, V, P('Common iliac vein'),
  'Samler blod fra beinet og bekkenet.', 'Går sammen med den andre siden til v. cava inferior ved L5.', 'Bak arterien med samme navn.', 'Den venstre venen kan klemmes under høyre a. iliaca communis. Det er en grunn til at blodpropp er vanligere i venstre bein.', ['vena iliaca communis'])
o('v-iliaca-externa', 'Ytre bekkenvene', 'V. iliaca externa', R, S, V, P('External iliac vein'),
  'Fører blodet fra beinet.', 'Går sammen med v. iliaca interna til v. iliaca communis.', 'Medialt for a. iliaca externa. Fortsetter fra v. femoralis ved lyskebåndet.', '', ['vena iliaca externa'])
o('v-iliaca-interna', 'Indre bekkenvene', 'V. iliaca interna', R, S, V, P('Internal iliac vein'),
  'Tømmer bekkenorganene, setet og bekkenbunnen.', 'Går sammen med v. iliaca externa til v. iliaca communis.', 'I det lille bekkenet, bak arterien.', 'Venene rundt prostata har forbindelse med venene langs virvelsøylen. Slik kan prostatakreft spre seg til ryggen.', ['vena iliaca interna'])

# ---------------- Armen ----------------
R = 'arm'; S = 'Arterier'
o('axillaris', 'Armhulearterien', 'A. axillaris', R, S, A, P('Axillary artery'),
  'Forsyner skulderen, brystveggen på siden og resten av armen.', 'Fortsetter fra a. subclavia ved første ribbein.', 'Gjennom armhulen, omgitt av plexus brachialis. Heter a. brachialis etter nedre kant av m. teres major.', '', ['arteria axillaris', 'axillaris'])
o('circumflexa-humeri-posterior', 'Bakre arterie rundt overarmen', 'A. circumflexa humeri posterior', R, S, A, P('Posterior circumflex humeral artery'),
  'Forsyner deltamuskelen og skulderleddet.', 'A. axillaris.', 'Går bak overarmsbeinets hals (collum chirurgicum) sammen med n. axillaris.', 'Både åren og nerven kan skades ved brudd i collum chirurgicum eller når skulderen går ut av ledd.', ['arteria circumflexa humeri posterior'])
o('brachialis', 'Overarmsarterien', 'A. brachialis', R, S, A, P('Brachial artery'),
  'Forsyner overarmen, og resten av armen gjennom a. radialis og a. ulnaris.', 'Fortsetter fra a. axillaris.', 'På innsiden av overarmen, medialt for biceps, sammen med n. medianus. Deler seg i albuegropen.', 'Brukes når man måler blodtrykk. Pulsen kjennes medialt for bicepssenen. Kan skades ved suprakondylært brudd hos barn.', ['arteria brachialis', 'brachialis'], True)
o('profunda-brachii', 'Dyp overarmsarterie', 'A. profunda brachii', R, S, A, P('Deep brachial artery'),
  'Forsyner triceps og baksiden av overarmen.', 'A. brachialis.', 'Går rundt baksiden av overarmsbeinet sammen med n. radialis.', 'Kan skades sammen med n. radialis ved brudd midt på overarmen.', ['arteria profunda brachii', 'profunda brachii'])
o('radialis', 'Spolebeinsarterien', 'A. radialis', R, S, A, P('Radial artery'),
  'Forsyner tommelsiden av underarmen og hånden. Danner det meste av arcus palmaris profundus.', 'A. brachialis.', 'Langs spolebeinet, under m. brachioradialis. Ved håndleddet ligger den rett under huden og går videre gjennom fossa radialis (tabatière).', 'Det vanligste stedet å ta pulsen. Brukes også til arteriell blodgass og som inngang ved undersøkelse av kransårene.', ['arteria radialis', 'radialis'], True)
o('ulnaris', 'Albuebeinsarterien', 'A. ulnaris', R, S, A, P('Ulnar artery'),
  'Forsyner lillefingersiden av underarmen og hånden. Danner det meste av arcus palmaris superficialis.', 'A. brachialis.', 'Under bøyemusklene på underarmen og videre sammen med n. ulnaris, på utsiden av retinaculum flexorum ved håndleddet.', 'Allens test sjekker om a. ulnaris alene kan forsyne hånden før man stikker i a. radialis.', ['arteria ulnaris', 'ulnaris'], True)
o('arcus-palmaris-superficialis', 'Overfladisk håndflatebue', 'Arcus palmaris superficialis', R, S, A, P('Superficial palmar arch'),
  'Forsyner fingrene gjennom aa. digitales palmares.', 'Mest fra a. ulnaris.', 'I håndflaten, rett under palmaraponeurosen.', 'Ligger lenger ut mot fingrene enn den dype buen.', [])
o('arcus-palmaris-profundus', 'Dyp håndflatebue', 'Arcus palmaris profundus', R, S, A, P('Deep palmar arch'),
  'Forsyner de dype delene av hånden og tommelen.', 'Mest fra a. radialis.', 'Dypt i håndflaten, mot mellomhåndsbeina.', 'De to buene henger sammen, så hånden klarer seg ofte selv om én arterie er skadet.', [])
S = 'Vener'
o('v-axillaris', 'Armhulevenen', 'V. axillaris', R, S, V, P('Axillary vein'),
  'Samler blodet fra hele armen.', 'Heter v. subclavia fra første ribbein.', 'I armhulen, medialt for arterien, tett ved lymfeknutene.', '', ['vena axillaris'])
o('v-cephalica', 'Cephalicavenen', 'V. cephalica', R, S, V, P('Cephalic vein'),
  'Tømmer huden på tommelsiden av armen.', 'V. axillaris.', 'Under huden på utsiden av armen, og videre i furen mellom deltamuskelen og brystmuskelen.', 'Brukes ofte når man legger pacemaker.', ['vena cephalica', 'cephalica'])
o('v-basilica', 'Basilicavenen', 'V. basilica', R, S, V, P('Basilic vein'),
  'Tømmer huden på lillefingersiden av armen.', 'Går sammen med vv. brachiales til v. axillaris.', 'Under huden på innsiden av armen. Går gjennom fascien omtrent midt på overarmen.', 'Mye brukt til PICC-kateter.', ['vena basilica', 'basilica'])
o('v-mediana-cubiti', 'Albuevenen', 'V. mediana cubiti', R, S, V, P('Median cubital vein'),
  'Binder sammen v. cephalica og v. basilica.', 'V. basilica.', 'På skrå over albuegropen, rett under huden.', 'Den vanligste venen å ta blodprøve av. A. brachialis og n. medianus ligger rett under, dekket av bicepsaponeurosen.', ['vena mediana cubiti'])
o('vv-brachiales', 'Overarmsvenene', 'Vv. brachiales', R, S, V, P('Brachial veins'),
  'De dype venene i overarmen.', 'V. axillaris.', 'Følger a. brachialis på begge sider. Slike parede følgevener kalles vv. comitantes.', '', ['venae brachiales', 'vena brachialis', 'v. brachialis'])

# ---------------- Beinet ----------------
R = 'bein'; S = 'Arterier'
o('femoralis', 'Lårarterien', 'A. femoralis', R, S, A, P('Femoral artery'),
  'Hovedarterien til beinet.', 'Fortsetter fra a. iliaca externa under lyskebåndet.', 'I trigonum femorale i lysken, mellom n. femoralis (lateralt) og v. femoralis (medialt). Går videre i adduktorkanalen.', 'Pulsen kjennes midt i lysken. Brukes som inngang til kateter og til blodprøver ved sjokk.', ['arteria femoralis', 'femoralis', 'lyskepulsaren'], True)
o('profunda-femoris', 'Dyp lårarterie', 'A. profunda femoris', R, S, A, P('Deep femoral artery'),
  'Forsyner musklene i låret, også baksiden gjennom aa. perforantes.', 'A. femoralis, noen få centimeter under lyskebåndet.', 'Går dypt ned langs lårbeinet.', 'Blir en viktig omvei for blodet når a. femoralis er tett lenger ned.', ['arteria profunda femoris', 'profunda femoris'])
o('circumflexa-femoris-medialis', 'Indre arterie rundt lårbeinet', 'A. circumflexa femoris medialis', R, S, A, P('Medial circumflex femoral artery'),
  'Den viktigste arterien til lårhodet og lårhalsen hos voksne.', 'A. profunda femoris (av og til a. femoralis).', 'Går bakover rundt lårhalsen.', 'Ved lårhalsbrudd kan grenene ryke, så lårhodet dør (avaskulær nekrose).', ['arteria circumflexa femoris medialis'])
o('poplitea', 'Knehasearterien', 'A. poplitea', R, S, A, P('Popliteal artery'),
  'Forsyner kneet og hele leggen.', 'Fortsetter fra a. femoralis der den går gjennom hiatus adductorius.', 'Dypt i knehasen, nærmest knokkelen. Deler seg i a. tibialis anterior og en felles stamme for a. tibialis posterior og a. fibularis.', 'Pulsen kjennes dypt i knehasen med bøyd kne. Kan rives når kneet går ut av ledd.', ['arteria poplitea', 'poplitea'], True)
o('tibialis-anterior', 'Fremre skinnebeinsarterie', 'A. tibialis anterior', R, S, A, P('Anterior tibial artery'),
  'Forsyner musklene på forsiden av leggen, de som løfter foten.', 'A. poplitea.', 'Går over membrana interossea og ned på forsiden av leggen. Heter a. dorsalis pedis etter ankelen.', 'Ligger i fremre muskellosje, der kompartmentsyndrom er vanligst.', ['arteria tibialis anterior', 'tibialis anterior'])
o('tibialis-posterior', 'Bakre skinnebeinsarterie', 'A. tibialis posterior', R, S, A, P('Posterior tibial artery'),
  'Forsyner baksiden av leggen og fotsålen.', 'A. poplitea.', 'Dypt under leggmusklene, og videre bak den indre ankelknoken sammen med n. tibialis.', 'Pulsen kjennes bak den indre ankelknoken. Den sjekkes ved mistanke om dårlig sirkulasjon i beina.', ['arteria tibialis posterior', 'tibialis posterior'], True)
o('fibularis', 'Leggbeinsarterien', 'A. fibularis', R, S, A, P('Fibular artery'),
  'Forsyner musklene på utsiden av leggen og leggbeinet.', 'A. tibialis posterior.', 'Dypt langs leggbeinet (fibula).', 'Kalles også a. peronea. Et stykke av leggbeinet med denne åren kan flyttes og brukes til å bygge ny kjeve.', ['arteria fibularis', 'a. peronea', 'arteria peronea', 'peronea', 'fibularis'])
o('dorsalis-pedis', 'Fotryggsarterien', 'A. dorsalis pedis', R, S, A, P('Dorsalis pedis artery'),
  'Forsyner fotryggen og tærne.', 'Fortsetter fra a. tibialis anterior ved ankelen.', 'På fotryggen, rett lateralt for senen til stortåens strekkemuskel.', 'Pulsen kjennes på fotryggen. Den mangler hos noen friske, så sjekk alltid a. tibialis posterior også.', ['arteria dorsalis pedis', 'dorsalis pedis'], True)
o('arcus-plantaris', 'Fotsålebuen', 'Arcus plantaris', R, S, A, P('Plantar arch', 'Lateral plantar artery'),
  'Forsyner fotsålen og tærne.', 'A. plantaris lateralis fra a. tibialis posterior, med forbindelse til a. dorsalis pedis.', 'Dypt i fotsålen, på tvers over mellomfotsbeina.', 'I modellen er a. plantaris lateralis tatt med i samme struktur.', ['arcus plantaris profundus', 'a. plantaris lateralis'])
S = 'Vener'
o('v-femoralis', 'Lårvenen', 'V. femoralis', R, S, V, P('Femoral vein'),
  'Fører det meste av blodet fra beinet.', 'V. iliaca externa ved lyskebåndet.', 'Medialt for a. femoralis i lysken.', 'Hører til de dype venene. En blodpropp her er en dyp venetrombose og skal behandles.', ['vena femoralis'])
o('v-poplitea', 'Knehasevenen', 'V. poplitea', R, S, V, P('Popliteal vein'),
  'Samler blodet fra de dype leggvenene og v. saphena parva.', 'V. femoralis.', 'I knehasen, bak arterien og foran n. tibialis.', 'Undersøkes med ultralyd ved mistanke om dyp venetrombose.', ['vena poplitea'])
o('vv-tibiales-posteriores', 'Bakre skinnebeinsvener', 'Vv. tibiales posteriores', R, S, V, P('Posterior tibial veins'),
  'De dype venene på baksiden av leggen.', 'V. poplitea.', 'Følger a. tibialis posterior.', 'Dyp venetrombose starter ofte i leggen. Leggmusklene virker som en pumpe som presser blodet oppover.', ['venae tibiales posteriores', 'vena tibialis posterior', 'v. tibialis posterior'])
o('saphena-magna', 'Stor saphenavene', 'V. saphena magna', R, S, V, P('Great saphenous vein'),
  'Tømmer huden på innsiden av beinet. Kroppens lengste vene.', 'V. femoralis i lysken, gjennom hiatus saphenus.', 'Under huden, foran den indre ankelknoken, bak på innsiden av kneet og opp innsiden av låret.', 'Vanligste sted for åreknuter. Brukes som ny åre ved bypassoperasjon.', ['vena saphena magna', 'saphena magna'])
o('saphena-parva', 'Liten saphenavene', 'V. saphena parva', R, S, V, P('Small saphenous vein'),
  'Tømmer huden på baksiden og utsiden av leggen.', 'V. poplitea i knehasen.', 'Under huden, bak den ytre ankelknoken og opp midt bak på leggen, sammen med n. suralis.', '', ['vena saphena parva', 'saphena parva'])

# Objekter der bare det øverste røret er selve åren. Resten (her en gren nedover underarmen) vises uten navn.
TOP_ONLY = ['Median cubital vein.r', 'Median cubital vein.l']
# Hjertet og nyrene vises som bakgrunn, så man ser hvor årene hører til.
ORGANS = [('Left ventricle', 'hjerte', 'bryst'), ('Right ventricle', 'hjerte', 'bryst'), ('Left atrium', 'hjerte', 'bryst'), ('Right atrium', 'hjerte', 'bryst'),
          ('Kidney.l', 'nyre', 'buk'), ('Kidney.r', 'nyre', 'buk')]
# Årer i Z-Anatomy som ikke tas med i det hele tatt: uten sikkert navn, eller for små til å ses.
import re
SKIP = re.compile(r'^\?|retinal|ciliary|penis|pudendal vein|external pudendal|striate|carpal anast|ethmoidal|nasal branches|pterygoid canal|pontine', re.I)
