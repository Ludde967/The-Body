"""Hjernen og ryggmargen. Delene er fra Z-Anatomy. Ryggmargen vises som et kort, kuttet stykke i høyde med C5, laget av tverrsnittet i Z-Anatomy."""
import numpy as np
O = []
def d(id, no, la, region, sub, kind, z, f, p, x='', alt=(), mid=False, **kw): O.append(dict(id=id, no=no, la=la, region=region, sub=sub, kind=kind, z=z if isinstance(z, list) else [z], f=f, p=p, x=x, alt=list(alt), mid=mid, **kw))
B = dict(tett=9e9, minst=200, mest=90000, glatt=0)                         # hjernebarken er delt opp på forhånd
R = 'bark'; S = 'Pannelappen'; U = [.9, .15, .55]; M = [-1, .12, .1]
def bark(*a, **k): d(a[0], a[1], a[2], R, S, a[3], a[4], *a[5:], valg=B, **k)
bark('gyrus-precentralis', 'Den fremre sentralvindingen', 'Gyrus praecentralis', 'panne', 'Precentral gyrus', 'Primær motorisk bark. Starter viljestyrte bevegelser i motsatt kroppshalvdel.', 'Rett foran sentralfuren.', 'Kroppen er kartlagt opp ned: ansiktet og hånden ligger på utsiden, beinet på innsiden. Slag i a. cerebri media rammer derfor mest ansikt og arm.', ['motorisk bark', 'gyrus precentralis', 'primære motoriske bark'], fra=U)
bark('gyrus-frontalis-superior', 'Øvre pannevinding', 'Gyrus frontalis superior', 'panne', ['Superior frontal gyrus', 'Transverse frontopolar gyrus and sulcus*'], 'Planlegging og oppmerksomhet. Bakre del på innsiden er det supplementære motoriske området, som planlegger bevegelser.', 'Øverst i pannelappen, langs midtlinjen.', fra=U)
bark('gyrus-frontalis-medius', 'Midtre pannevinding', 'Gyrus frontalis medius', 'panne', 'Middle frontal gyrus', 'Arbeidsminne, planlegging og styring av blikket (frontale øyefelt).', 'Mellom øvre og nedre pannefure.', 'Ved skade i det frontale øyefeltet ser pasienten mot den syke siden.', fra=U)
bark('gyrus-frontalis-inferior', 'Nedre pannevinding', 'Gyrus frontalis inferior', 'panne', ['Opercular part of inferior frontal gyrus', 'Triangular part of inferior frontal gyrus', 'Orbital part of  inferior frontal gyrus'], 'I venstre hjernehalvdel ligger Brocas område her. Det setter sammen tale.', 'Nederst på utsiden av pannelappen, over sidefuren.', 'Skade gir Brocas afasi: pasienten forstår, men snakker langsomt og i korte ord.', ['brocas område', 'broca'], fra=U)
bark('gyri-orbitales', 'Øyehulevindingene', 'Gyri orbitales', 'panne', ['Orbital gyri', 'Orbital gyri (Frontomarginal gyrus and sulcus*)'], 'Vurderer belønning, risiko og sosial oppførsel.', 'På undersiden av pannelappen, over øyehulen.', 'Skade kan gi endret personlighet og dårlig impulskontroll.', fra=[.3, -1, .6])
bark('gyrus-rectus', 'Den rette vindingen', 'Gyrus rectus', 'panne', 'Straight gyrus (Gyrus rectus)', 'Hører til den nedre delen av pannelappen, sammen med øyehulevindingene.', 'Innerst på undersiden av pannelappen, ved siden av luktebanen.', fra=[.1, -1, .5])
bark('lobulus-paracentralis', 'Paracentrallappen', 'Lobulus paracentralis', 'panne', 'Paracentral gyrus and sulcus*', 'Styrer og føler beinet og foten, og har viljekontroll over blæren.', 'På innsiden av hjernehalvdelen, rundt enden av sentralfuren.', 'Slag i a. cerebri anterior rammer derfor beinet mest.', fra=M)
S = 'Isselappen'
bark('gyrus-postcentralis', 'Den bakre sentralvindingen', 'Gyrus postcentralis', 'isse', ['Postcentral gyrus', 'Insula (Subcentral gyrus and ant. and post. sulci*)'], 'Primær sansebark. Tar imot berøring, trykk, smerte, temperatur og leddsans fra motsatt kroppshalvdel.', 'Rett bak sentralfuren.', 'Leppene og fingrene har størst plass, fordi de er mest følsomme.', ['sensorisk bark', 'primære somatosensoriske bark'], fra=U)
bark('lobulus-parietalis-superior', 'Øvre isselapp', 'Lobulus parietalis superior', 'isse', 'Superior parietal lobule', 'Setter sammen syn, berøring og leddsans, så du vet hvor kroppen er i rommet.', 'Bak den bakre sentralvindingen, øverst.', fra=[.6, .7, -.5])
bark('gyrus-supramarginalis', 'Supramarginalvindingen', 'Gyrus supramarginalis', 'isse', 'Supramarginal gyrus', 'Språk og planlagte håndbevegelser.', 'Rundt den bakre enden av sidefuren.', 'Skade på venstre side kan gi apraksi: pasienten klarer ikke å utføre kjente bevegelser på oppfordring.', fra=U)
bark('gyrus-angularis', 'Angularvindingen', 'Gyrus angularis', 'isse', 'Angular gyrus', 'Lesing, skriving og regning.', 'Rundt den bakre enden av øvre tinningfure.', 'Skade på venstre side kan gi Gerstmanns syndrom: vansker med å skrive, regne, kjenne igjen fingrene og skille høyre fra venstre.', fra=[1, .2, -.5])
bark('precuneus', 'Precuneus', 'Precuneus', 'isse', ['Precuneus', 'Subparietal sulcus'], 'Hukommelse, selvbevissthet og indre bilder.', 'På innsiden av isselappen, foran cuneus.', fra=M)
S = 'Tinninglappen'
bark('gyrus-temporalis-superior', 'Øvre tinningvinding', 'Gyrus temporalis superior', 'tinning', ['Superior temporal gyrus (Lateral part)', 'Temporal plane'], 'Behandler lyd. Bakre del på venstre side er Wernickes område, som forstår språk.', 'Rett under sidefuren.', 'Skade gir Wernickes afasi: pasienten snakker flytende, men uten mening, og forstår dårlig.', ['wernickes område', 'wernicke'], fra=U)
bark('gyri-temporales-transversi', 'Heschls vindinger', 'Gyri temporales transversi', 'tinning', 'Transverse temporal gyri', 'Primær hørselsbark. Her kommer lyden først fram til barken.', 'Gjemt i sidefuren, oppå tinninglappen.', 'Hvert øre sender til begge sider, så skade på én side gir ikke døvhet.', ['hørselsbarken'], fra=[.8, .8, .2])
bark('gyrus-temporalis-medius', 'Midtre tinningvinding', 'Gyrus temporalis medius', 'tinning', 'Middle temporal gyrus', 'Ordforståelse og gjenkjenning av bevegelse.', 'Midt på utsiden av tinninglappen.', fra=[1, -.1, .2])
bark('gyrus-temporalis-inferior', 'Nedre tinningvinding', 'Gyrus temporalis inferior', 'tinning', 'Inferior temporal gyrus', 'Gjenkjenner former og gjenstander.', 'Nederst på utsiden av tinninglappen.', fra=[1, -.4, .1])
bark('gyrus-fusiformis', 'Spolevindingen', 'Gyrus occipitotemporalis lateralis', 'tinning', ['Lateral occipitotemporal gyrus', 'Occipitotemporal sulcus (Lateral part*)'], 'Gjenkjenner ansikter og skrevne ord.', 'På undersiden av tinninglappen og bakhodelappen.', 'Skade kan gjøre at man ikke kjenner igjen ansikter (prosopagnosi).', ['gyrus fusiformis'], fra=[.3, -1, .05])
bark('gyrus-parahippocampalis', 'Parahippocampalvindingen', 'Gyrus parahippocampalis', 'tinning', 'Medial occipitotemporal gyrus (Parahippocampal*)', 'Porten inn til hippocampus. Viktig for hukommelse og stedsans. Den fremre kroken heter uncus.', 'Innerst på undersiden av tinninglappen.', 'Ved høyt trykk i hodet kan uncus presses ned forbi tentoriet og klemme n. oculomotorius. Da blir pupillen stor på samme side.', ['uncus'], fra=[-.4, -1, .2])
bark('polus-temporalis', 'Tinningpolen', 'Polus temporalis', 'tinning', 'Temporal pole', 'Kobler ansikter og ord med følelser og minner.', 'Den fremste spissen av tinninglappen.', fra=[.7, -.1, 1])
S = 'Bakhodelappen'
bark('cuneus', 'Cuneus', 'Cuneus', 'bakhode', 'Cuneus', 'Synsbark over calcarinafuren. Tar imot den nedre delen av synsfeltet.', 'På innsiden av bakhodelappen, over calcarinafuren.', fra=[-1, .2, -.5])
bark('gyrus-lingualis', 'Tungevindingen', 'Gyrus lingualis', 'bakhode', 'Lingual gyrus', 'Synsbark under calcarinafuren. Tar imot den øvre delen av synsfeltet.', 'På innsiden og undersiden av bakhodelappen.', fra=[-.8, -.6, -.4])
bark('gyri-occipitales', 'Bakhodevindingene', 'Gyri occipitales', 'bakhode', ['Superior occipital gyri', 'Lateral occipital gyrus (Middle occipital gyrus*)', 'Inferior occipital gyrus and sulcus*'], 'Behandler synsinntrykk videre: form, farge og bevegelse.', 'På utsiden av bakhodelappen.', fra=[.8, .1, -1])
bark('polus-occipitalis', 'Bakhodepolen', 'Polus occipitalis', 'bakhode', 'Occipital pole', 'Tar imot synsinntrykk fra midten av synsfeltet, der du ser skarpest.', 'Den bakerste spissen av hjernen.', fra=[.3, .1, -1])
S = 'Innsiden og insula'
bark('gyrus-cinguli', 'Beltevindingen', 'Gyrus cinguli', 'limbisk', ['Cingulate gyrus (Posteroventral part*)', 'Cingulate gyrus and sulcus (Middle anterior part)', 'Cingulate gyrus and sulcus (Middle posterior part)', 'Cingulate gyrus and sulcus (Posterior dorsal part)', 'CING_ANT'], 'Hører til det limbiske systemet. Følelser, motivasjon, smerte og oppmerksomhet.', 'På innsiden av hjernehalvdelen, rundt hjernebjelken.', 'Kan presses under falx cerebri ved høyt trykk på én side.', ['gyrus cingularis', 'gyrus cinguli'], fra=M)
bark('insula', 'Insula', 'Insula', 'limbisk', ['Circular sulcus of insula'], 'Smak, signaler fra de indre organene og følelser som avsky.', 'Gjemt i bunnen av sidefuren, under pannelappen, isselappen og tinninglappen.', fra=[1, .2, .2])
S = 'Furene'
for a in [('sulcus-centralis', 'Sentralfuren', 'Sulcus centralis', 'Central sulcus', 'Skiller pannelappen fra isselappen, og motorisk bark fra sansebark.', 'Fra toppen av hjernen ned mot sidefuren.', 'Kalles også Rolandos fure.', U),
 ('sulcus-precentralis', 'Den fremre sentralfuren', 'Sulcus praecentralis', ['Precentral sulcus (Superior part)*', 'Precentral sulcus (inferior part)*'], 'Avgrenser motorisk bark forover.', 'Foran den fremre sentralvindingen.', '', U),
 ('sulcus-postcentralis', 'Den bakre sentralfuren', 'Sulcus postcentralis', 'Postcentral sulcus', 'Avgrenser sansebarken bakover.', 'Bak den bakre sentralvindingen.', '', U),
 ('sulcus-lateralis', 'Sidefuren', 'Sulcus lateralis', ['Lat_Fis-ant-Horizont', 'Lat_Fis-ant-Vertical', 'Lat_Fis-post'], 'Skiller tinninglappen fra pannelappen og isselappen. A. cerebri media løper her.', 'Den dype furen på siden av hjernen.', 'Kalles også Sylvius\' fure. Insula ligger i bunnen.', U),
 ('sulcus-temporalis-superior', 'Øvre tinningfure', 'Sulcus temporalis superior', 'Superior temporal sulcus', 'Skiller øvre og midtre tinningvinding.', 'På siden av tinninglappen.', '', [1, 0, .1]),
 ('sulcus-intraparietalis', 'Issefuren', 'Sulcus intraparietalis', 'Intraparietal sulcus', 'Skiller øvre og nedre isselapp.', 'På utsiden av isselappen.', '', [.7, .6, -.5]),
 ('sulcus-cinguli', 'Beltefuren', 'Sulcus cinguli', 'Cingulate sulcus (Marginal part*)', 'Ligger over beltevindingen. Den bakre enden viser hvor sentralfuren er på innsiden.', 'På innsiden av hjernehalvdelen.', '', M),
 ('sulcus-parietooccipitalis', 'Isse-bakhode-furen', 'Sulcus parietooccipitalis', 'Parieto-occipital sulcus', 'Skiller isselappen fra bakhodelappen.', 'Best synlig på innsiden.', '', [-1, .3, -.4]),
 ('sulcus-calcarinus', 'Calcarinafuren', 'Sulcus calcarinus', 'Calcarine sulcus', 'Den primære synsbarken ligger på begge sider av denne furen.', 'På innsiden av bakhodelappen.', 'Skade på én side gir tap av motsatt halvdel av synsfeltet på begge øyne (homonym hemianopsi).', [-1, 0, -.4]),
 ('sulcus-collateralis', 'Collateralfuren', 'Sulcus collateralis', ['Collateral sulcus', ' Posterior transverse collateral sulcus'], 'Ligger på utsiden av parahippocampalvindingen.', 'På undersiden av tinninglappen.', '', [0, -1, .1])]:
    bark(a[0], a[1], a[2], 'fure', a[3], a[4], a[5], a[6], fra=a[7])
R2 = 'indre'; S = 'Hjernekjernene'
d('thalamus', 'Thalamus', 'Thalamus', R2, S, 'kjerne', 'Thalamus', 'Koblingsstasjonen til hjernebarken. Alle sanser unntatt lukt går gjennom her.', 'På hver side av 3. hjernekammer.', 'Et lite slag her kan gi tap av all følelse i motsatt kroppshalvdel, og senere sterke smerter.')
d('nucleus-caudatus', 'Halekjernen', 'Nucleus caudatus', R2, S, 'kjerne', 'Caudate nucleus', 'Hører til basalgangliene. Hjelper med å velge og starte bevegelser og vaner.', 'Buer seg langs sidekammeret, utenfor thalamus.', 'Skrumper inn ved Huntingtons sykdom.', ['caudatus'])
d('putamen', 'Putamen', 'Putamen', R2, S, 'kjerne', 'Putamen', 'Hører til basalgangliene og tar imot signaler fra motorisk bark.', 'Under insula, utenfor globus pallidus.', 'Vanligste sted for hjerneblødning ved høyt blodtrykk. Nucleus caudatus og putamen kalles sammen striatum.')
d('globus-pallidus', 'Globus pallidus', 'Globus pallidus', R2, S, 'kjerne', 'Globus pallidus', 'Utgangen fra basalgangliene. Bremser thalamus og dermed bevegelser.', 'Innenfor putamen.', 'Sammen med putamen kalles den linsekjernen (nucleus lentiformis).', ['pallidum'])
d('amygdala', 'Mandelkjernen', 'Corpus amygdaloideum', R2, S, 'kjerne', 'Amygdaloid body', 'Kobler opplevelser til følelser, særlig frykt.', 'Foran hippocampus i tinninglappen.', '', ['amygdala'])
d('hippocampus', 'Hippocampus', 'Hippocampus', R2, S, 'kjerne', 'Hippocampus', 'Lager nye minner av det du opplever.', 'I gulvet av sidekammerets tinninghorn.', 'Rammes tidlig ved Alzheimers sykdom og tåler dårlig oksygenmangel.', ['sjøhesten'])
d('hypothalamus', 'Hypothalamus', 'Hypothalamus', R2, S, 'kjerne', ['egen:hypothalamus'], 'Styrer temperatur, sult, tørst, søvn, det autonome nervesystemet og hypofysen.', 'Under thalamus, på hver side av nedre del av 3. hjernekammer.', '', ['hypotalamus'], True)
d('corpora-mammillaria', 'Brystvortelegemene', 'Corpora mamillaria', R2, S, 'kjerne', 'Mamillary body', 'Del av hukommelseskretsen. Får signaler fra hippocampus gjennom fornix.', 'Under hypothalamus, bak hypofysestilken.', 'Skades ved Wernicke-Korsakoffs syndrom, som skyldes mangel på tiamin (B1).', ['corpus mamillare', 'corpora mammillaria'])
d('corpora-geniculata', 'Knelegemene', 'Corpora geniculata', R2, S, 'kjerne', ['Lateral geniculate body', 'Medial geniculate body'], 'Det laterale sender synsinntrykk til synsbarken. Det mediale sender lyd til hørselsbarken.', 'Bakerst under thalamus.', 'Husk: L for lys, M for musikk.', ['corpus geniculatum laterale', 'corpus geniculatum mediale'])
d('hypofysen', 'Hypofysen', 'Hypophysis', R2, S, 'kjertel', ['Adenohypophysis', 'Neurohypophysis'], 'Styrer de andre hormonkjertlene. Forlappen lager hormonene selv, baklappen frigjør ADH og oksytocin fra hypothalamus.', 'I tyrkersadelen i kilebeinet, under synsnervekrysset.', 'En svulst her trykker på synsnervekrysset og tar ytterkantene av synsfeltet på begge sider.', ['hypophysis cerebri'], True)
d('konglekjertelen', 'Konglekjertelen', 'Glandula pinealis', R2, S, 'kjertel', 'Pineal gland', 'Lager melatonin når det er mørkt.', 'Bak 3. hjernekammer, over midthjernen.', '', ['corpus pineale', 'epifysen'], True)
S = 'Hvit substans'
d('corpus-callosum', 'Hjernebjelken', 'Corpus callosum', R2, S, 'hvit', 'Corpus callosum', 'Omtrent 200 millioner nervefibre som kobler de to hjernehalvdelene sammen.', 'I midten, under beltevindingen.', '', [], True, fra=[-1, .15, .2])
d('fornix', 'Fornix', 'Fornix', R2, S, 'hvit', ['Fornix', 'Hippocampal commissure'], 'Fører signaler fra hippocampus til brystvortelegemene.', 'Buer seg under hjernebjelken.', '', [], True, fra=[-.7, .4, .4])
d('commissura-anterior', 'Fremre hjernekommissur', 'Commissura anterior', R2, S, 'hvit', 'Anterior commissure', 'Kobler tinninglappene og luktebarken på de to sidene.', 'Foran fornix, i forveggen av 3. hjernekammer.', '', [], True)
d('septum-pellucidum', 'Skilleveggen', 'Septum pellucidum', R2, S, 'hvit', 'Septum pellucidum', 'Tynn vegg mellom de fremre delene av sidekamrene.', 'Mellom hjernebjelken og fornix.', '', [], True, fra=[-1, .1, .2])
d('tractus-opticus', 'Synsbanen', 'Chiasma et tractus opticus', R2, S, 'nerve', ['Optic nerve (II)', 'Optic chiasm', 'Optic tract'], 'Fører synsinntrykk fra øynene. I synsnervekrysset bytter fibrene fra de indre netthinnehalvdelene side.', 'Fra øyehulen, over hypofysen, til det laterale knelegemet.', 'Skade på synsnerven gir blindhet på ett øye. Skade bak krysset tar halve synsfeltet på begge.', ['synsnervekrysset', 'chiasma opticum', 'nervus opticus'], True, fra=[.2, -1, .7])
R3 = 'kammer'; S = 'Hjernekamrene'
d('ventriculi-laterales', 'Sidekamrene', 'Ventriculi laterales', R3, S, 'csf', 'Lateral ventricle', 'Her lages det meste av hjernevæsken. Hvert kammer har et pannehorn, et bakhodehorn og et tinninghorn.', 'Ett i hver hjernehalvdel.', 'Blir store ved vannhode (hydrocephalus) og når hjernen skrumper.', ['ventriculus lateralis'], fra=[.9, .3, .5])
d('ventriculus-tertius', 'Tredje hjernekammer', 'Ventriculus tertius', R3, S, 'csf', 'Third ventricle', 'Får væske fra sidekamrene gjennom foramen interventriculare (Monro).', 'En smal spalte mellom de to thalami.', '', ['3. hjernekammer'], True, fra=[.9, .2, .4])
d('aqueductus', 'Hjerneakvedukten', 'Aqueductus mesencephali', R3, S, 'csf', 'Aqueduct of midbrain', 'Fører hjernevæske fra 3. til 4. hjernekammer.', 'Tvers gjennom midthjernen.', 'Det trangeste stedet. Tettes den, hoper væsken seg opp i kamrene over.', ['aqueductus cerebri', 'akvedukten'], True, fra=[1, .1, .2])
d('ventriculus-quartus', 'Fjerde hjernekammer', 'Ventriculus quartus', R3, S, 'csf', 'Fourth ventricle', 'Herfra renner væsken ut rundt hjernen gjennom tre åpninger (én i midten, to på sidene).', 'Mellom hjernestammen og lillehjernen.', '', ['4. hjernekammer'], True, fra=[1, .1, -.2])
d('plexus-choroideus', 'Årenettet i hjernekamrene', 'Plexus choroideus', R3, S, 'pleksus', 'Choroid plexus', 'Lager hjernevæsken, omtrent en halv liter i døgnet. Hele mengden byttes tre til fire ganger daglig.', 'Inne i hjernekamrene.', '', ['plexus choroideus'], fra=[.9, .3, .5])
S = 'Hjernehinnene'
d('falx-cerebri', 'Hjernesigden', 'Falx cerebri', R3, S, 'hinne', 'Falx cerebri', 'Folder av den harde hjernehinnen som skiller de to hjernehalvdelene.', 'I midten, fra pannen til bakhodet.', '', [], True, fra=[1, .1, .2])
d('tentorium-cerebelli', 'Lillehjerneteltet', 'Tentorium cerebelli', R3, S, 'hinne', 'Tentorium cerebelli', 'Skiller storhjernen fra lillehjernen. Hjernestammen går gjennom en åpning foran.', 'Mellom bakhodelappene og lillehjernen.', 'Ved høyt trykk kan hjernevev presses ned gjennom åpningen.', [], True, fra=[.7, .7, -.4])
R4 = 'stamme'; S = 'Midthjernen'; BS = [.8, .1, .7]
d('mesencephalon', 'Midthjernen', 'Mesencephalon', R4, S, 'stamme', 'Midbrain', 'Øverste del av hjernestammen. Styrer øyebevegelser og pupiller.', 'Mellom thalamus og hjernebroen.', '', ['mellomhjernen nedre del'], fra=BS)
d('crus-cerebri', 'Hjernestilken', 'Crus cerebri', R4, S, 'stammebane', 'Base of peduncle', 'Samler banene fra hjernebarken ned til hjernestammen og ryggmargen.', 'Foran på midthjernen.', 'N. oculomotorius kommer ut mellom de to stilkene.', ['pedunculus cerebri'], fra=[.3, -.1, 1])
d('nucleus-ruber', 'Den røde kjernen', 'Nucleus ruber', R4, S, 'rodkjerne', 'Red nucleus', 'Hjelper med å styre armbevegelser, sammen med lillehjernen.', 'Midt i midthjernen.', 'Rødlig på grunn av jern. Substantia nigra ligger rett foran den og mister dopaminceller ved Parkinsons sykdom.', [], fra=BS)
d('colliculi-superiores', 'De øvre firehøydene', 'Colliculi superiores', R4, S, 'stamme', 'Superior colliculus', 'Vender øynene og hodet mot det du ser.', 'Bak på midthjernen, øverst.', '', ['colliculus superior'], fra=[.5, .3, -1])
d('colliculi-inferiores', 'De nedre firehøydene', 'Colliculi inferiores', R4, S, 'stamme', 'Inferior colliculus', 'Koblingsstasjon for hørselen.', 'Bak på midthjernen, nederst.', 'N. trochlearis kommer ut rett under. Den er den eneste hjernenerven som kommer ut bak.', ['colliculus inferior'], fra=[.5, .1, -1])
S = 'Hjernebroen'
d('pons', 'Hjernebroen', 'Pons', R4, S, 'stamme', 'Pons', 'Kobler storhjernen til lillehjernen, og hjelper med å styre pusten.', 'Mellom midthjernen og den forlengede marg.', 'Skade på begge sider foran kan gi «locked-in»: pasienten er våken, men kan bare bevege øynene.', [], fra=BS)
d('pedunculi-cerebellares-superiores', 'Øvre lillehjernestilk', 'Pedunculus cerebellaris superior', R4, S, 'stammebane', 'Superior cerebellar peduncle', 'Hovedveien ut fra lillehjernen, til den røde kjernen og thalamus.', 'Fra lillehjernen opp til midthjernen.', '', [], fra=[.6, .5, -.7])
S = 'Den forlengede marg'
d('medulla-oblongata', 'Den forlengede marg', 'Medulla oblongata', R4, S, 'stamme', 'Medulla oblongata', 'Styrer pust, hjerterytme og blodtrykk, og reflekser som hoste, brekning og svelging.', 'Nederst i hjernestammen, går over i ryggmargen ved det store hullet i skallen.', 'Trykk ovenfra kan stanse pusten.', ['medulla'], fra=BS)
d('pyramis', 'Pyramiden', 'Pyramis medullae oblongatae', R4, S, 'stammebane', 'Pyramid of medulla oblongata', 'Her løper pyramidebanen. Omtrent 85 til 90 prosent av fibrene krysser nederst.', 'Foran på den forlengede marg, nær midtlinjen.', 'Krysningen er grunnen til at venstre hjernehalvdel styrer høyre side.', ['pyramidene'], fra=[.3, 0, 1])
d('oliva', 'Oliven', 'Oliva', R4, S, 'stamme', 'Olive', 'Sender signaler til lillehjernen og hjelper deg å lære bevegelser.', 'På siden av pyramiden.', 'N. hypoglossus kommer ut mellom oliven og pyramiden.', [], fra=[.9, 0, .6])
S = 'Hjernenervekjernene'
for a in [('nucleus-oculomotorius', 'Oculomotoriuskjernen', 'Nucleus nervi oculomotorii', ['Nucleus of oculomotor nerve', 'Accessory nucleus of oculomotor nerve'], 'Styrer de fleste øyemusklene. Edinger-Westphal-kjernen ved siden av trekker pupillen sammen.', 'I midthjernen, ved de øvre firehøydene.'),
 ('nucleus-trochlearis', 'Trochleariskjernen', 'Nucleus nervi trochlearis', 'Nucleus of trochlear nerve', 'Styrer m. obliquus superior på motsatt side.', 'I midthjernen, ved de nedre firehøydene.'),
 ('nucleus-abducens', 'Abducenskjernen', 'Nucleus nervi abducentis', 'Nucleus of abducens nerve', 'Styrer m. rectus lateralis, som ser utover.', 'Nederst i hjernebroen, nær midtlinjen.'),
 ('nucleus-facialis', 'Facialiskjernen', 'Nucleus nervi facialis', 'Motor nucleus of facial nerve', 'Styrer ansiktsmusklene.', 'Nederst i hjernebroen.'),
 ('nuclei-salivatorii', 'Spyttkjernene', 'Nuclei salivatorii', ['Superior salivatory nucleus', 'Inferior salivatory nucleus'], 'Styrer spyttkjertlene og tårekjertelen gjennom n. facialis og n. glossopharyngeus.', 'I overgangen mellom hjernebroen og den forlengede marg.'),
 ('nuclei-vestibulares', 'Balansekjernene', 'Nuclei vestibulares', 'Vestibular nuclei', 'Tar imot balansesignaler fra det indre øret.', 'I gulvet av 4. hjernekammer.'),
 ('nuclei-cochleares', 'Hørselskjernene', 'Nuclei cochleares', ['Anterior cochlear nucleus', 'Posterior cochlear nucleus'], 'Første stasjon for hørselen etter sneglehuset.', 'På siden, der hjernebroen går over i den forlengede marg.'),
 ('nucleus-ambiguus', 'Ambiguuskjernen', 'Nucleus ambiguus', 'Nucleus ambiguus', 'Styrer musklene i svelget og strupehodet gjennom n. glossopharyngeus og n. vagus.', 'Dypt i den forlengede marg.'),
 ('nucleus-dorsalis-vagi', 'Den bakre vaguskjernen', 'Nucleus dorsalis nervi vagi', 'Posterior nucleus of vagus nerve', 'Sender parasympatiske signaler til hjertet, lungene og tarmen.', 'Under gulvet av 4. hjernekammer.'),
 ('nucleus-solitarius', 'Solitariuskjernen', 'Nucleus tractus solitarii', 'Nucleus of solitary tract', 'Tar imot smak og signaler fra de indre organene, blant annet blodtrykket.', 'I den forlengede marg, utenfor vaguskjernen.'),
 ('nucleus-hypoglossus', 'Hypoglossuskjernen', 'Nucleus nervi hypoglossi', 'Nucleus of hypoglossal nerve', 'Styrer tungen.', 'I den forlengede marg, nær midtlinjen.'),
 ('nucleus-accessorius', 'Accessoriuskjernen', 'Nucleus nervi accessorii', 'Nucleus of accessory nerve', 'Styrer m. sternocleidomastoideus og m. trapezius.', 'Øverst i halsmargen.')]:
    d(a[0], a[1], a[2], R4, S, 'motorkjerne' if 'Styrer' in a[4][:7] or 'parasym' in a[4] else 'sansekjerne', a[3], a[4], a[5], fra=[.6, .2, -1], valg=dict(minst=200))
R5 = 'lille'; S = 'Lillehjernens vermis'
d('vermis-superior', 'Øvre del av vermis', 'Vermis cerebelli (lobulus centralis, culmen, declive, folium)', R5, S, 'vermis', ['Lingula of cerebellum', 'Central lobule', 'Culmen', 'Declive', 'Folium of vermis'], 'Styrer holdning og gange.', 'I midten av lillehjernen, øverst.', 'Skades ofte ved langvarig høyt alkoholforbruk. Da blir gangen bredbent og ustø.', ['culmen', 'declive'], True, fra=[-1, .5, -.3])
d('vermis-inferior', 'Nedre del av vermis', 'Vermis cerebelli (tuber, pyramis, uvula)', R5, S, 'vermis', ['Tuber of vermis', 'Pyramis of vermis', 'Uvula of vermis'], 'Styrer kroppens midtlinje.', 'I midten av lillehjernen, nederst.', '', ['uvula vermis', 'pyramis vermis'], True, fra=[.3, -.4, -1])
S = 'Lillehjernens halvdeler'
d('lobus-anterior', 'Lillehjernens forlapp', 'Lobus anterior cerebelli', R5, S, 'lillehjerne', ['Anterior quadrangular lobule', 'Wing of central lobule'], 'Tar imot leddsans fra ryggmargen og justerer muskelspenning.', 'Øverst og foran, under tentoriet.', '', ['lobus anterior'], fra=[.6, .9, .2])
d('lobulus-simplex', 'Den bakre firkantlappen', 'Lobulus simplex', R5, S, 'lillehjerne', 'Posterior quadrangular lobule', 'Første del av baklappen, rett bak primærfuren.', 'På oversiden av lillehjernen.', '', ['lobulus quadrangularis posterior'], fra=[.6, 1, -.3])
d('lobulus-semilunaris-superior', 'Øvre halvmånelapp', 'Lobulus semilunaris superior (crus I)', R5, S, 'lillehjerne', 'Superior semilunar lobule', 'Planlegger bevegelser sammen med hjernebarken.', 'Bak på lillehjernen, over den store horisontale furen.', '', ['crus I'], fra=[.7, .4, -1])
d('lobulus-semilunaris-inferior', 'Nedre halvmånelapp', 'Lobulus semilunaris inferior (crus II)', R5, S, 'lillehjerne', 'Inferior semilunar lobule', 'Planlegger bevegelser sammen med hjernebarken.', 'Bak på lillehjernen, under den store horisontale furen.', '', ['crus II'], fra=[.7, -.3, -1])
d('lobulus-gracilis', 'Den smale lappen', 'Lobulus gracilis (paramedianus)', R5, S, 'lillehjerne', 'Gracile lobule', 'Finjusterer bevegelser i armer og bein på samme side.', 'På undersiden av lillehjernen.', '', ['lobulus paramedianus'], fra=[.5, -1, -.6])
d('lobulus-biventer', 'Den tobukede lappen', 'Lobulus biventer', R5, S, 'lillehjerne', 'Biventral lobule', 'Finjusterer bevegelser i armer og bein på samme side.', 'På undersiden av lillehjernen, utenfor tonsillen.', '', [], fra=[.5, -1, -.3])
d('tonsilla-cerebelli', 'Lillehjernetonsillen', 'Tonsilla cerebelli', R5, S, 'lillehjerne', 'Tonsil of cerebellum', 'Ligger tett ved hjernestammen.', 'Nederst og innerst på undersiden.', 'Ved høyt trykk kan tonsillene presses ned i det store hullet i skallen og klemme pustesenteret.', [], fra=[.2, -1, -.2])
S = 'Lillehjernens balansedel'
d('flocculus', 'Flocculus', 'Flocculus', R5, S, 'vermis', ['Flocculus', 'Peduncle of flocculus'], 'Styrer balanse og øyebevegelser, sammen med nodulus.', 'Foran under lillehjernen, ved hjernebroen.', '', [], fra=[.7, -.8, .6])
d('nodulus', 'Nodulus', 'Nodulus', R5, S, 'vermis', 'Nodule of vermis', 'Styrer balanse. Den eldste delen av lillehjernen.', 'Fremst på den nedre delen av vermis.', '', [], True, fra=[1, -.3, .3])
# ---------- Ryggmargen ----------
R6 = 'marg'; C = dict(fra=[.12, 1, .55], valg=dict(tett=9e9, minst=200, mest=20000, steg=1e-5, glatt=0)); S = 'Grå substans'
def m(id, no, la, kind, z, f, p, x='', alt=()): d(id, no, la, R6, S, kind, 'egen:' + z, f, p, x, alt, **C)
m('cornu-anterius', 'Forhornet', 'Cornu anterius', 'motor', 'Anterior horn of spinal cord', 'Inneholder de motoriske nervecellene som styrer skjelettmusklene.', 'Foran i den grå substansen.', 'Skade her gir slapp lammelse, muskelsvinn og svake reflekser (nedre motornevron). Poliovirus og ALS rammer disse cellene.', ['forhorn', 'framhornet'])
m('cornu-posterius', 'Bakhornet', 'Cornu posterius', 'sans', 'Posterior horn of spinal cord', 'Tar imot sanseinntrykk fra huden og kroppen.', 'Bak i den grå substansen.', 'Her dempes eller slippes smertesignaler videre.', ['bakhorn'])
m('substantia-intermedia', 'Mellomsonen', 'Substantia intermedia', 'graa', 'Lateral intermediate substance', 'Kobler for- og bakhornet. Fra T1 til L2 danner den sidehornet, der de sympatiske nervecellene ligger.', 'Mellom forhornet og bakhornet.', '', ['sidehornet', 'cornu laterale'])
d('canalis-centralis', 'Sentralkanalen', 'Canalis centralis', R6, S, 'csf', 'egen:Central canal', 'En tynn kanal med hjernevæske.', 'Midt i ryggmargen.', 'Utvides den (syringomyeli), skades først smertefibrene som krysser foran. Da mistes smerte- og temperatursans i et kappeformet område.', [], True, **C)
S = 'Oppadstigende baner (sansene)'
m('fasciculus-gracilis', 'Gracilisbanen', 'Fasciculus gracilis', 'sans', 'Gracile fasciculus', 'Fører fin berøring, vibrasjon og leddsans fra beinet og nedre del av kroppen.', 'Innerst i bakstrengen.', 'Krysser først i den forlengede marg. Skades ved mangel på vitamin B12.', ['gracilis'])
m('fasciculus-cuneatus', 'Cuneatusbanen', 'Fasciculus cuneatus', 'sans', 'Cuneate fasciculus', 'Fører fin berøring, vibrasjon og leddsans fra armen og øvre del av kroppen.', 'Ytterst i bakstrengen, bare over T6.', 'Krysser først i den forlengede marg.', ['cuneatus'])
m('tractus-spinothalamicus-lateralis', 'Laterale spinothalamiske bane', 'Tractus spinothalamicus lateralis', 'sans', 'Lateral spinothalamic tract', 'Fører smerte og temperatur til thalamus.', 'Foran i sidestrengen.', 'Krysser med en gang i ryggmargen. Skade på én side gir derfor tap av smertesans på motsatt side.', ['spinothalamicus'])
m('tractus-spinothalamicus-anterior', 'Fremre spinothalamiske bane', 'Tractus spinothalamicus anterior', 'sans', 'Anterior spinothalamic tract', 'Fører grov berøring og trykk til thalamus.', 'I forstrengen.')
m('tractus-spinocerebellaris-posterior', 'Bakre spinocerebellare bane', 'Tractus spinocerebellaris posterior', 'sans', 'Posterior spinocerebellar tract', 'Sender leddsans og muskelstrekk fra beinet til lillehjernen på samme side.', 'Ytterst bak i sidestrengen.')
m('tractus-spinocerebellaris-anterior', 'Fremre spinocerebellare bane', 'Tractus spinocerebellaris anterior', 'sans', 'Anterior spinocerebellar tract', 'Sender leddsans og muskelstrekk til lillehjernen.', 'Ytterst foran i sidestrengen.')
m('tractus-posterolateralis', 'Lissauers bane', 'Tractus posterolateralis', 'sans', 'Posterolateral tract', 'Smertefibrene stiger eller synker ett til to segmenter her før de kobles om.', 'Ved spissen av bakhornet.', '', ['lissauer'])
S = 'Nedadgående baner (bevegelse)'
m('tractus-corticospinalis-lateralis', 'Laterale pyramidebane', 'Tractus corticospinalis lateralis', 'motor', 'Lateral corticospinal tract', 'Den viktigste banen for viljestyrte bevegelser, særlig i hendene.', 'Bak i sidestrengen.', 'Har allerede krysset i den forlengede marg. Skade gir spastisk lammelse, livlige reflekser og Babinskis tegn på samme side under skaden.', ['pyramidebanen', 'corticospinalis lateralis'])
m('tractus-corticospinalis-anterior', 'Fremre pyramidebane', 'Tractus corticospinalis anterior', 'motor', 'Anterior corticospinal tract', 'Styrer musklene i nakken og kroppen.', 'I forstrengen, langs midtspalten.', 'De 10 til 15 prosentene som ikke krysser i den forlengede marg. De fleste krysser der de ender.', ['corticospinalis anterior'])
m('tractus-rubrospinalis', 'Rubrospinale bane', 'Tractus rubrospinalis', 'motor', 'Rubrospinal tract', 'Hjelper med å bøye armen. Liten hos mennesker.', 'Foran den laterale pyramidebanen.')
m('tractus-vestibulospinalis', 'Vestibulospinale baner', 'Tractus vestibulospinales', 'motor', 'Lateral vestibulospinal tract', 'Holder deg oppreist ved å stramme strekkemusklene.', 'I forstrengen.', '', ['tractus vestibulospinalis lateralis'])
m('tractus-reticulospinalis', 'Retikulospinale baner', 'Tractus reticulospinales', 'motor', 'Medial reticulospinal tract', 'Styrer muskelspenning og holdning.', 'I forstrengen.', '', ['tractus reticulospinalis'])
m('tractus-tectospinalis', 'Tektospinale bane', 'Tractus tectospinalis', 'motor', 'Tectospinal tract', 'Vender hodet mot syn og lyd.', 'I forstrengen, nær midtlinjen.')
S = 'Nerverøtter og hinner'
m('radix-anterior', 'Den fremre nerveroten', 'Radix anterior', 'motor', 'forrot', 'Fører motoriske signaler ut til musklene.', 'Ut fra forsiden av ryggmargen.', '', ['forroten', 'radix ventralis'])
m('radix-posterior', 'Den bakre nerveroten', 'Radix posterior', 'sans', 'bakrot', 'Fører sanseinntrykk inn til ryggmargen.', 'Inn på baksiden av ryggmargen.', '', ['bakroten', 'radix dorsalis'])
m('ganglion-spinale', 'Spinalganglion', 'Ganglion spinale', 'ganglion', 'ganglion', 'Her ligger cellekroppene til sansenervene.', 'På den bakre roten, i hullet mellom to virvler.', 'Vannkoppevirus kan hvile her i mange år og gi helvetesild.', ['dorsalrotganglion'])
GRUPPER = {
 'Pannelappen': dict(la='Lobus frontalis', om='Den største lappen. Bevegelse, tale, planlegging og personlighet.', felt=[['Blodforsyning', 'A. cerebri anterior på innsiden, a. cerebri media på utsiden']]),
 'Isselappen': dict(la='Lobus parietalis', om='Hudsans og romforståelse.', felt=[['Blodforsyning', 'A. cerebri media på utsiden, a. cerebri anterior på innsiden'], ['Skade', 'På høyre side kan pasienten overse alt på venstre side (neglekt)']]),
 'Tinninglappen': dict(la='Lobus temporalis', om='Hørsel, språkforståelse, hukommelse og følelser.', felt=[['Blodforsyning', 'A. cerebri media på utsiden, a. cerebri posterior på undersiden']]),
 'Bakhodelappen': dict(la='Lobus occipitalis', om='Synet.', felt=[['Blodforsyning', 'A. cerebri posterior']]),
 'Hjernekjernene': dict(la='Nuclei', om='Grå substans dypt inne i hjernen. Nucleus caudatus, putamen og globus pallidus hører til basalgangliene, som styrer hvilke bevegelser som slipper til.', felt=[]),
 'Hjernekamrene': dict(la='Ventriculi encephali', om='Fire hulrom fylt med hjernevæske. Væsken går fra sidekamrene til 3. kammer, akvedukten og 4. kammer, ut rundt hjernen og tilbake til blodet i de store venene under skallen.', felt=[['Mengde', 'Omtrent 150 ml til enhver tid']]),
 'Hjernenervekjernene': dict(la='Nuclei nervorum cranialium', om='Kjernene til hjernenervene III til XII. De motoriske ligger nærmest midtlinjen, sansekjernene lenger ut.', felt=[]),
 'Grå substans': dict(la='Substantia grisea', om='Cellekroppene i ryggmargen danner en sommerfugl i midten. Snittet er lagt i høyde med C5.', felt=[]),
 'Oppadstigende baner (sansene)': dict(la='Tractus ascendentes', om='Snittet er lagt i høyde med C5. Banene finnes på begge sider. Grensene mellom dem er i virkeligheten glidende.', felt=[]),
 'Nedadgående baner (bevegelse)': dict(la='Tractus descendentes', om='Når halve ryggmargen skades (Brown-Séquards syndrom), mistes kraft og leddsans på samme side, og smerte- og temperatursans på motsatt side.', felt=[]),
}
STD = dict(tett=1.2e6, minst=300, mest=9000, steg=2.5e-5)
PYNT = [dict(z=['egen:hvit'], mid=False, kind='indrehvit', valg=dict(tett=1e6, mest=26000, minst=9000)), dict(z=['egen:margkropp'], kind='marg', region='marg', valg=dict(tett=9e9, minst=200, mest=20000, steg=1e-5, glatt=0)), dict(z=['egen:margned'], kind='margned', region='marg', valg=dict(mest=5000)), dict(z=['egen:pia'], kind='pia', region='marg', valg=dict(mest=5000))]
SNITT, BUNN = 1.470, 1.452
def taubin(V, F, n):
    """Glatter flaten uten at den krymper."""
    from scipy.sparse import coo_matrix, diags
    a = np.r_[F[:, 0], F[:, 1], F[:, 2], F[:, 1], F[:, 2], F[:, 0]]; b = np.r_[F[:, 1], F[:, 2], F[:, 0], F[:, 0], F[:, 1], F[:, 2]]; W = coo_matrix((np.ones(len(a)), (a, b)), (len(V),)*2).tocsr(); W.data[:] = 1
    g = np.asarray(W.sum(1)).ravel(); W = diags(1/np.maximum(g, 1)) @ W; ok = (g > 0)[:, None]
    for _ in range(n):
        for l in (.5, -.53): V = V + np.where(ok, W @ V - V, 0)*l
    return V
def egne(D):
    import trimesh; from shapely.geometry import Polygon; from shapely.ops import unary_union
    from .form import kurve, ror, kule, slaa
    U = {}
    # Hjernebarken: alle lappene deles opp og glattes sammen, så kantene fortsatt passer
    fm = [k for k in D if k.startswith('Cingulate') ]
    brukt = {n for o in O if o.get('valg') is B for n in o['z']}; kjent = {k[:-2] for k in D if k.endswith('.l')}
    cz = [n for n in kjent if n.startswith('Cingul') and n not in brukt] ; U_c = cz
    navn = sorted((brukt & kjent) | set(cz)); rest = [n for n in kjent if n not in navn and any(w in n for w in ('sulc', 'gyr', 'Sulc', 'Gyr')) and not n.startswith('HUD') and D[n+'.l'][0][:, 1].min() > 1.58]
    alle = navn + rest; V, F = slaa([D[n + '.l'] for n in alle]); lab = np.repeat(np.arange(len(alle)), [len(D[n + '.l'][1]) for n in alle])
    _, i, inv = np.unique(np.round(V*2e5), axis=0, return_index=True, return_inverse=True); V = V[i]; F = inv.ravel()[F]
    for it in range(1):
        V, F, ix = trimesh.remesh.subdivide(V, F, return_index=True); ny = np.empty(len(F), int)
        for g, h in ix.items(): ny[h] = lab[g]
        lab = ny
    V = taubin(V, F, 8)
    for j, n in enumerate(alle):
        f = F[lab == j]; u, k = np.unique(f, return_inverse=True); U[n] = (V[u], k.reshape(-1, 3))
    # Den fremre delen av beltevindingen mangler i Z-Anatomy. Den lages av overflaten på den hvite substansen, løftet ut til barkens høyde.
    from scipy.spatial import cKDTree as KD; w, g = D['White matter of telencephalon.l']; w = np.asarray(w, float); _, i2, inv2 = np.unique(np.round(w*2e5), axis=0, return_index=True, return_inverse=True); w = w[i2]; g = inv2.ravel()[g]
    c = w[g].mean(1)*1000; nb = KD(V[np.unique(F)]).query(c/1000)[0]; cc = KD(D['Corpus callosum'][0]).query(c/1000)[0]
    k = (c[:, 0] < 15) & (c[:, 2] > 8) & (c[:, 2] < 60) & (c[:, 1] > 1608) & (c[:, 1] < 1668) & (nb > .0016) & (cc > .0012); g = g[k]
    from scipy.sparse import coo_matrix as CM; from scipy.sparse.csgraph import connected_components as CK
    l = CK(CM((np.ones(len(g)*2), (np.r_[g[:, 0], g[:, 1]], np.r_[g[:, 1], g[:, 2]])), (len(w),)*2), False)[1][g[:, 0]]; u, n_ = np.unique(l, return_counts=True); g = g[np.isin(l, u[n_ > 400])]
    u, h = np.unique(g, return_inverse=True); w = w[u]; h = h.reshape(-1, 3); nn = np.zeros_like(w); q = np.cross(w[h[:, 1]]-w[h[:, 0]], w[h[:, 2]]-w[h[:, 0]])
    for j in range(3): np.add.at(nn, h[:, j], q)
    nn /= np.maximum(np.linalg.norm(nn, axis=1), 1e-12)[:, None]; U['CING_ANT'] = (taubin(w + nn*.0016, h, 6), h); print('fremre beltevinding', len(h), w.min(0), w.max(0))
    # Furer uten eget navn hører til nærmeste vinding, så overflaten blir hel
    MAAL = dict(zip([o['z'][0] for o in O if o.get('valg') is B], [o for o in O if o.get('valg') is B])); sm = {n: U[n][0].mean(0) for o in O if o.get('valg') is B and o['kind'] != 'fure' for n in o['z'] if n in U}
    from scipy.spatial import cKDTree; tr = {n: cKDTree(U[n][0]) for n in sm}
    for r in rest:
        best = max(sm, key=lambda n: (tr[n].query(U[r][0])[0] < 5e-4).sum()); print('  ', r, '->', best); U[best] = slaa([U[best], U[r]])
    v, f = D['White matter of telencephalon.l']; U['egen:hvit'] = (v, f)
    v, f = D['Hypothalamus']; k = v[f].mean(1)[:, 1] > 1.58; f = f[k]; u, g = np.unique(f, return_inverse=True); U['egen:hypothalamus'] = (v[u], g.reshape(-1, 3))
    # Ryggmargen: tverrsnittet i Z-Anatomy trekkes ut til et kort stykke med lokk
    def omriss(n):
        v, f = D[n]; m = trimesh.Trimesh(v, f); m.merge_vertices(); s = m.section([0, 1, 0], [0, SNITT, 0]); P = []
        for p in s.discrete:
            if len(p) > 6: q = Polygon(p[:, [0, 2]]).buffer(0); P += [q] if q.area > 1e-9 else []
        return sorted(P, key=lambda q: -q.area)
    def trekk(q, topp, bunn=BUNN):
        ut = []
        for g in (q.geoms if hasattr(q, 'geoms') else [q]):
            if g.area < 1e-9: continue
            g = g.simplify(1e-5); w, t = trimesh.creation.triangulate_polygon(g, engine='earcut'); n = len(w); w3 = lambda y: np.c_[w[:, 0], np.full(n, y), w[:, 1]]; ut += [(w3(topp), t[:, ::-1]), (w3(bunn), t)]
            for ring in [g.exterior, *g.interiors]:
                c = np.array(ring.coords); m = len(c); a = np.arange(m-1); ut.append((np.r_[np.c_[c[:, 0], np.full(m, topp), c[:, 1]], np.c_[c[:, 0], np.full(m, bunn), c[:, 1]]], np.r_[np.c_[a, a+1, a+m], np.c_[a+1, a+m+1, a+m]]))
        return slaa(ut)
    hv = omriss('White matter of spinal cord')[0]; x0 = hv.centroid.x; brukte = []
    hoyde = {'Anterior horn of spinal cord': 1, 'Posterior horn of spinal cord': 1, 'Lateral intermediate substance': 1}
    for o in O:
        if o['region'] != 'marg' or o['z'][0] in ('egen:forrot', 'egen:bakrot', 'egen:ganglion'): continue
        n = o['z'][0][5:]; P = omriss(n); q = unary_union(P) if n != 'Central canal' else P[0]
        if not o['mid']: q = unary_union([p for p in (q.geoms if hasattr(q, 'geoms') else [q])]).intersection(Polygon([(x0, -1), (1, -1), (1, 1), (x0, 1)]))
        q = q.buffer(-4e-5); brukte.append(q); U[o['z'][0]] = trekk(q, SNITT + (.00022 if n != 'Central canal' else .0003))
    U['egen:margkropp'] = trekk(hv, SNITT); pia = hv.buffer(2e-4).simplify(2e-5); c = np.array(pia.exterior.coords)
    v, f = D['White matter of spinal cord']; k = v[f].mean(1)[:, 1] < BUNN; f = f[k]; u, g = np.unique(f, return_inverse=True); U['egen:margned'] = (v[u], g.reshape(-1, 3))
    v, f = D['Spinal dura']; k = v[f].mean(1)[:, 1] < 1.462; f = f[k]; u, g = np.unique(f, return_inverse=True); U['egen:pia'] = (v[u], g.reshape(-1, 3))
    F_ = []; B_ = []
    for i, y in enumerate((1466, 1464, 1462, 1460)):                       # rottrådene samler seg til én rot på hver side
        t = y - 1464; F_.append(ror(kurve([(3.1, y, -20.8), (5, y-1.3, -19.8), (8, 1461+t*.35, -20.3), (13, 1457+t*.1, -22.6), (19, 1453, -22.5)], 30), np.linspace(.00042, .0006, 30), 8)); B_.append(ror(kurve([(4.2, y, -29.6), (6, y-1.2, -30), (9, 1461+t*.35, -28.6), (13, 1457.5+t*.1, -25.6), (19, 1453.4, -23.3)], 30), np.linspace(.00045, .0007, 30), 8))
    U['egen:forrot'] = slaa(F_); U['egen:bakrot'] = slaa(B_); g, h = kule((0, 0, 0), (.0034, .0019, .0019), 20, 14); a = np.array([6, -4.1, 2.3]); a /= np.linalg.norm(a); b = np.cross(a, [0, 0, 1.]); b /= np.linalg.norm(b); cc = np.cross(a, b)
    U['egen:ganglion'] = (np.array([13.4, 1457.3, -25.4])/1000 + g[:, :1]*a + g[:, 1:2]*b + g[:, 2:]*cc, h)
    return U
