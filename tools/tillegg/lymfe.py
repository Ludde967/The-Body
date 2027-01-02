"""Lymfesystemet: knutene er fra Z-Anatomy, lymfebanene er tegnet for dette prosjektet."""
import numpy as np
O = []
def d(id, no, la, region, sub, kind, z, f, p, x='', alt=(), mid=False, **kw): O.append(dict(id=id, no=no, la=la, region=region, sub=sub, kind=kind, z=z if isinstance(z, list) else [z], f=f, p=p, x=x, alt=list(alt), mid=mid, **kw))
# ---------- Organene ----------
S = 'Lymfatiske organer'
d('thymus', 'Brisselen', 'Thymus', 'organer', S, 'organ', ['Left lobe of thymus', 'Right lobe of thymus'], 'Her modnes T-cellene. De som angriper kroppens eget vev, blir sortert bort.', 'Øverst i brystkassen, bak brystbeinet og foran de store årene.', 'Størst hos barn. Etter puberteten blir den gradvis erstattet av fett. Et primært lymfatisk organ, sammen med beinmargen.', ['tymus'], True, mikro=[['thymus', 'bark, marg og hassallske legemer']])
d('milt', 'Milten', 'Splen (lien)', 'organer', S, 'organ', ['Spleen'], 'Filtrerer blodet: fanger opp bakterier og bryter ned gamle røde blodceller.', 'Øverst til venstre i buken, under mellomgulvet, ved 9. til 11. ribbein.', 'Uten milt er man mer utsatt for kapselkledde bakterier som pneumokokker og bør vaksineres. Milten kan sprekke ved slag mot venstre side.', ['splen', 'lien'], True, mikro=[['milt', 'hvit og rød pulpa']])
d('ganemandel', 'Ganemandelen', 'Tonsilla palatina', 'organer', S, 'organ', ['Palatine tonsil'], 'Fanger opp mikrober fra mat og luft og starter et immunsvar.', 'På hver side av svelget, mellom de to ganebuene.', 'Det er disse som er hovne ved halsbetennelse. En byll ved siden av mandelen gir kjevesperre og grøtete stemme.', ['mandel', 'mandlene', 'tonsille'], mikro=[['mandel', 'krypter og lymfefollikler']], fra=[.5, .1, 1])
d('svelgmandel', 'Svelgmandelen', 'Tonsilla pharyngea', 'organer', S, 'organ', ['egen:svelgmandel'], 'Fanger opp mikrober i luften du puster inn.', 'I taket bakerst i nesesvelget.', 'Når den er forstørret hos barn, kalles den adenoider eller polypper. Den kan gi tett nese, snorking og ørebetennelser.', ['adenoid', 'polypper'], True)
d('tungemandel', 'Tungemandelen', 'Tonsilla lingualis', 'organer', S, 'organ', ['egen:tungemandel'], 'Den nederste delen av ringen av mandler rundt svelget (Waldeyers ring).', 'På den bakerste tredelen av tungen.', '', ['tonsilla lingualis'], True)
# ---------- Lymfebanene ----------
S = 'De store lymfestammene'
d('ductus-thoracicus', 'Brystlymfegangen', 'Ductus thoracicus', 'baner', S, 'bane', ['egen:ductus'], 'Kroppens største lymfeåre. Den tømmer lymfe fra begge beina, buken, venstre arm og venstre side av brystet og hodet, omtrent tre firedeler av kroppen.', 'Fra cisterna chyli ved L1 til L2, opp gjennom mellomgulvet sammen med aorta. Den krysser til venstre side ved T5 og tømmer seg der venstre v. jugularis interna møter v. subclavia.', 'Skades den ved operasjon, lekker det melkehvit lymfe til brysthulen (chylothorax).', ['ductus thoracicus'], True)
d('cisterna-chyli', 'Lymfesekken i buken', 'Cisterna chyli', 'baner', S, 'bane', ['egen:cisterna'], 'Samler lymfe fra beina, bekkenet og tarmen. Etter et fett måltid er lymfen melkehvit av fettdråper (chylus).', 'Foran virvlene L1 og L2, til høyre for aorta.', 'Ser ulik ut fra person til person, og hos mange finnes det ingen tydelig sekk.', ['cisterna chyli'], True)
d('ductus-lymphaticus-dexter', 'Høyre lymfegang', 'Ductus lymphaticus dexter', 'baner', S, 'bane', ['egen:dexter'], 'Tømmer lymfe fra høyre arm og høyre side av hodet, halsen og brystet.', 'En kort gang som tømmer seg der høyre v. jugularis interna møter v. subclavia.', '', ['ductus lymphaticus dexter'], True)
d('truncus-jugularis', 'Halsstammen', 'Truncus jugularis', 'baner', S, 'bane', ['egen:jugularis'], 'Fører lymfe fra hodet og halsen.', 'Langs v. jugularis interna ned til venevinkelen.', '', ['truncus jugularis'])
d('truncus-subclavius', 'Armstammen', 'Truncus subclavius', 'baner', S, 'bane', ['egen:subclavius'], 'Fører lymfe fra armen og det meste av brystet.', 'Fra de øverste knutene i armhulen, langs v. subclavia.', '', ['truncus subclavius'])
d('truncus-bronchomediastinalis', 'Bryststammen', 'Truncus bronchomediastinalis', 'baner', S, 'bane', ['egen:broncho'], 'Fører lymfe fra lungene, hjertet og mediastinum.', 'Langs luftrøret opp til venevinkelen.', '', ['truncus bronchomediastinalis'])
d('truncus-lumbalis', 'Lendestammen', 'Truncus lumbalis', 'baner', S, 'bane', ['egen:lumbalis'], 'Fører lymfe fra beina, bekkenet, nyrene og kjønnskjertlene til cisterna chyli.', 'Langs aorta og nedre hulvene.', '', ['truncus lumbalis'])
d('trunci-intestinales', 'Tarmstammen', 'Truncus intestinalis', 'baner', S, 'bane', ['egen:intestinalis'], 'Fører lymfe fra magesekken, tarmen, leveren og milten. Fettet fra maten kommer denne veien.', 'Langs a. mesenterica superior til cisterna chyli.', '', ['truncus intestinalis'], True)
S = 'Overfladiske lymfebaner'
d('baner-bein', 'Overfladiske lymfebaner i beinet', 'Vasa lymphatica superficialia membri inferioris', 'baner', S, 'bane', ['egen:bein'], 'Fører lymfe fra huden på beinet til lymfeknutene i lysken.', 'De fleste følger v. saphena magna på innsiden av beinet. Noen følger v. saphena parva til knehasen.', 'Blir banene ødelagt eller tette, hoper væske seg opp i vevet (lymfødem).')
d('baner-arm', 'Overfladiske lymfebaner i armen', 'Vasa lymphatica superficialia membri superioris', 'baner', S, 'bane', ['egen:arm'], 'Fører lymfe fra huden på armen til armhulen.', 'Følger v. basilica og v. cephalica.', 'En rød stripe oppover armen fra et infisert sår er betennelse i en lymfebane (lymfangitt), ofte feilaktig kalt blodforgiftning.')
# ---------- Hodet og halsen ----------
H = 'hals'; S = 'Knuter i hodet'
d('occipitales', 'Bakhodeknutene', 'Nodi occipitales', H, S, 'knute', ['Occipital nodes'], 'Tar imot lymfe fra bakre del av hodebunnen.', 'Bak på hodet, der nakkemusklene fester.', 'Hovner typisk ved røde hunder og ved infeksjon i hodebunnen.')
d('mastoidei', 'Knutene bak øret', 'Nodi mastoidei', H, S, 'knute', ['Mastoid nodes'], 'Tar imot lymfe fra baksiden av øret og hodebunnen over.', 'På mastoidbeinet, bak øret.', '', ['retroaurikulære', 'nodi retroauriculares'])
d('parotidei', 'Knutene ved ørespyttkjertelen', 'Nodi parotidei', H, S, 'knute', ['Superficial parotid nodes', 'Intraglandular parotid nodes', 'Pre-auricular nodes', 'Infra-auricular nodes'], 'Tar imot lymfe fra pannen, tinningen, øyelokkene og det ytre øret.', 'Foran øret, på og inne i ørespyttkjertelen.', 'Hovner ved øyekatarr som skyldes virus.', ['preaurikulære'])
d('faciales', 'Ansiktsknutene', 'Nodi faciales', H, S, 'knute', ['Nasolabial node', 'Bucinator node', 'Mandibular node'], 'Små knuter som tar imot lymfe fra øyelokkene, nesen og kinnet.', 'Langs a. facialis i ansiktet. De varierer mye.')
d('submentales', 'Knutene under haken', 'Nodi submentales', H, S, 'knute', ['egen:submentales'], 'Tar imot lymfe fra tungespissen, midten av underleppen og haken.', 'Under haken, mellom de to forreste bukene av m. digastricus.', 'Fra tungespissen kan kreft spre seg til begge sider.')
d('submandibulares', 'Knutene under kjeven', 'Nodi submandibulares', H, S, 'knute', ['egen:submandibulares'], 'Tar imot lymfe fra leppene, tennene, munnhulen, tungekantene og nesen.', 'Ved underkjevespyttkjertelen, under kjevekanten.', 'De hovner ofte ved infeksjoner i tenner og munnhule.')
S = 'Knuter på halsen'
d('cervicales-superficiales', 'Overfladiske halsknuter', 'Nodi cervicales superficiales', H, S, 'knute', ['Superficial lateral cervical nodes', 'Superficial anterior cervical nodes'], 'Tar imot lymfe fra huden på halsen og rundt øret.', 'Langs v. jugularis externa på utsiden av m. sternocleidomastoideus, og langs v. jugularis anterior foran.')
d('jugulodigastricus', 'Mandelknuten', 'Nodus jugulodigastricus', H, S, 'knute', ['Jugulodigastric node'], 'Tar imot lymfe fra ganemandelen og svelget.', 'Under kjevevinkelen, der m. digastricus krysser v. jugularis interna.', 'Dette er den knuten du kjenner først når du har vondt i halsen.', ['jugulodigastricus'])
d('cervicales-profundi', 'Dype halsknuter', 'Nodi cervicales profundi', H, S, 'knute', ['Lateral superior jugular node', 'Anterior inferior jugular nodes', 'Inferior deep lateral cervical nodes'], 'Nesten all lymfe fra hodet og halsen går til slutt gjennom disse knutene.', 'Langs v. jugularis interna, under m. sternocleidomastoideus.', 'Kirurger deler halsen i nivåene I til VI når kreft har spredt seg hit.')
d('supraclaviculares', 'Knutene over kragebeinet', 'Nodi supraclaviculares', H, S, 'knute', ['Supraclavicular nodes'], 'Tar imot lymfe fra halsen, brystet og, på venstre side, fra buken.', 'I gropen over kragebeinet.', 'En hard knute på venstre side kalles Virchows knute og kan skyldes kreft i magesekken eller et annet sted i buken.', ['virchows knute'])
d('retropharyngei', 'Knutene bak svelget', 'Nodi retropharyngeales', H, S, 'knute', ['Retropharyngeal nodes'], 'Tar imot lymfe fra nesesvelget, bihulene og mellomøret.', 'Mellom svelget og virvelsøylen.', 'Hos små barn kan de danne en byll som trykker på luftveien.')
d('paratracheales-hals', 'Knutene foran luftrøret', 'Nodi praetracheales et thyroidei', H, S, 'knute', ['Pretracheal nodes', 'Thyroid nodes', 'Paratracheal cervical nodes'], 'Tar imot lymfe fra skjoldbruskkjertelen, strupehodet og luftrøret.', 'Foran og ved siden av luftrøret, under skjoldbruskkjertelen.', 'Kreft i skjoldbruskkjertelen sprer seg ofte hit først.', ['pretrakeale', 'nodi paratracheales'], False)
# ---------- Armen ----------
H = 'arm'; S = 'Knuter i armen'
d('cubitales', 'Albueknutene', 'Nodi cubitales', H, S, 'knute', ['Cubital nodes', 'Supratrochlear nodes'], 'Tar imot lymfe fra lillefingersiden av hånden og underarmen.', 'På innsiden av armen, like over albuen, ved v. basilica.', 'Kan hovne ved sår på hånden.', ['epitrokleære', 'nodi supratrochleares'])
S = 'Knuter i armhulen'
d('pectorales', 'Fremre armhuleknuter', 'Nodi axillares anteriores (pectorales)', H, S, 'knute', ['Anterior axillary nodes'], 'Tar imot mesteparten av lymfen fra brystkjertelen, og fra huden foran på brystkassen.', 'Langs underkanten av m. pectoralis minor.', 'Brystkreft sprer seg oftest hit først. Den første knuten kalles vaktpostlymfeknuten (sentinel node).', ['pektorale', 'pectorales'])
d('subscapulares', 'Bakre armhuleknuter', 'Nodi axillares posteriores (subscapulares)', H, S, 'knute', ['Central axillary nodes', 'Lateral axillary nodes', 'Apical axillary nodes'], 'Tar imot lymfe fra baksiden av skulderen og ryggen.', 'På bakveggen av armhulen, langs a. subscapularis.', '', ['subskapulære', 'subscapulares'])
d('humerales', 'Ytre armhuleknuter', 'Nodi axillares laterales (humerales)', H, S, 'knute', ['Brachial nodes', 'Posterior axillary nodes'], 'Tar imot det meste av lymfen fra armen.', 'Langs v. axillaris, inn mot overarmsbeinet.', '', ['humerale', 'humerales'])
d('axillares-centrales', 'Midtre armhuleknuter', 'Nodi axillares centrales', H, S, 'knute', ['egen:centrales'], 'Samler lymfe fra de fremre, bakre og ytre knutene.', 'Midt i fettet i armhulen.', 'De er lettest å kjenne når du undersøker armhulen.', ['sentrale'])
d('axillares-apicales', 'Øvre armhuleknuter', 'Nodi axillares apicales', H, S, 'knute', ['Infraclavicular nodes'], 'Tar imot lymfe fra alle de andre knutene i armhulen og sender den videre i truncus subclavius.', 'Øverst i armhulen, under kragebeinet.', '', ['apikale', 'infraklavikulære', 'nodi infraclaviculares'])
d('interpectorales', 'Knutene mellom brystmusklene', 'Nodi interpectorales', H, S, 'knute', ['Interpectoral nodes'], 'En alternativ vei for lymfe fra brystkjertelen.', 'Mellom m. pectoralis major og minor.', 'Kalles også Rotters knuter.', ['rotters knuter'])
# ---------- Brystet ----------
H = 'bryst'; S = 'Knuter i brystveggen'
d('parasternales', 'Knutene langs brystbeinet', 'Nodi parasternales', H, S, 'knute', ['Parasternal nodes'], 'Tar imot lymfe fra den indre delen av brystkjertelen og fra brystveggen.', 'Langs a. thoracica interna, på innsiden av ribbeinsbruskene.', 'Brystkreft i den indre delen av brystet kan spre seg hit.')
d('intercostales', 'Ribbeinsknutene', 'Nodi intercostales', H, S, 'knute', ['Intercostal nodes'], 'Tar imot lymfe fra baksiden av brystveggen og lungehinnen.', 'Bakerst mellom ribbeina, ved virvelsøylen.')
d('phrenici', 'Mellomgulvsknutene', 'Nodi phrenici superiores', H, S, 'knute', ['Superior diaphragmatic nodes', 'Inferior diaphragmatic nodes'], 'Tar imot lymfe fra mellomgulvet og oversiden av leveren.', 'På begge sider av mellomgulvet.', '', [], True)
S = 'Knuter i mediastinum og lungene'
d('bronchopulmonales', 'Lungeknutene', 'Nodi intrapulmonales et bronchopulmonales', H, S, 'knute', ['Intrapulmonary nodes'], 'De første knutene som tar imot lymfe fra lungene.', 'Inne i lungene langs bronkiene, og ved lungeroten (hilus).', 'Store knuter i begge lungehili på røntgen ses blant annet ved sarkoidose.', ['hilusknuter', 'hilære'], True)
d('tracheobronchiales-inferiores', 'Knutene under luftrørsdelingen', 'Nodi tracheobronchiales inferiores', H, S, 'knute', ['Inferior tracheobronchial nodes'], 'Tar imot lymfe fra begge lungene og hjertet.', 'Under carina, der luftrøret deler seg.', 'Forstørrede knuter her kan gjøre vinkelen mellom hovedbronkiene større.', ['subkarinale', 'subcarinale'], True)
d('tracheobronchiales-superiores', 'Knutene over luftrørsdelingen', 'Nodi tracheobronchiales superiores', H, S, 'knute', ['Superior tracheobronchial nodes', 'Node of ligamentum arteriosum', 'Node of arch of azygos vein'], 'Tar imot lymfe fra lungene.', 'I vinkelen mellom luftrøret og hovedbronkiene.', 'Venstre n. laryngeus recurrens går tett forbi. Kreft i knutene kan derfor gi heshet.', [], True)
d('paratracheales', 'Knutene langs luftrøret', 'Nodi paratracheales', H, S, 'knute', ['Paratracheal thoracic nodes'], 'Tar imot lymfe fra lungene på vei opp til bryststammen.', 'På hver side av luftrøret.', 'Ved lungekreft avgjør spredning hit om kreften kan opereres.', [], True)
d('mediastinales-anteriores', 'Fremre mediastinale knuter', 'Nodi brachiocephalici et pericardiales', H, S, 'knute', ['Brachiocephalic nodes', 'Prepericardial nodes', 'Lateral pericardial nodes'], 'Tar imot lymfe fra brisselen, hjerteposen og skjoldbruskkjertelen.', 'Foran de store årene og hjerteposen.', 'Lymfekreft hos unge starter ofte i mediastinum.', [], True)
d('juxtaoesophageales', 'Knutene langs spiserøret', 'Nodi juxtaoesophageales', H, S, 'knute', ['Juxta-oesophageal nodes', 'Prevertebral nodes'], 'Tar imot lymfe fra spiserøret og baksiden av hjerteposen.', 'I bakre mediastinum, langs spiserøret og aorta.', 'Spiserøret har rikelig med lymfebaner, så kreft sprer seg tidlig.', [], True)
# ---------- Buken ----------
H = 'buk'; S = 'Knuter langs aorta'
d('lumbales', 'Lendeknutene', 'Nodi lumbales (paraaortales)', H, S, 'knute', ['Lateral aortic nodes', 'Pre-aortic nodes', 'Retro-aortic nodes', 'Intermediate lumbar nodes', 'Precaval nodes', 'Lateral caval nodes', 'Retrocaval nodes'], 'Tar imot lymfe fra nyrene, binyrene, bekkenet, beina og kjønnskjertlene.', 'Rundt aorta og nedre hulvene.', 'Testiklene og eggstokkene ble dannet her oppe og har lymfen sin hit. Derfor sprer testikkelkreft seg til lendeknutene, ikke til lysken.', ['paraaortale', 'nodi lumbales'], True)
d('coeliaci', 'Cøliakiknutene', 'Nodi coeliaci', H, S, 'knute', ['Coeliac nodes'], 'Tar imot lymfe fra magesekken, leveren, bukspyttkjertelen, milten og tolvfingertarmen.', 'Rundt truncus coeliacus.', '', ['coeliaci'], True)
S = 'Knuter ved magesekken og bukspyttkjertelen'
d('gastrici', 'Mageknutene', 'Nodi gastrici et gastroomentales', H, S, 'knute', ['Right gastric nodes', 'Right gastro-omental nodes', '(Suprapyloric node)', '(Subpyloric nodes)', '(Retropyloric nodes)'], 'Tar imot lymfe fra magesekken.', 'Langs den lille og den store krumningen og ved portneren.', 'Disse fjernes sammen med magesekken ved magekreft.', ['nodi gastrici'], True)
d('pancreatici', 'Bukspyttkjertelknutene', 'Nodi pancreatici et pancreaticoduodenales', H, S, 'knute', ['Superior pancreatic nodes', 'Inferior pancreatic nodes', 'Superior pancreaticoduodenal nodes'], 'Tar imot lymfe fra bukspyttkjertelen og tolvfingertarmen.', 'Langs kantene av bukspyttkjertelen.', '', ['nodi pancreatici'], True)
d('splenici', 'Miltknutene', 'Nodi splenici', H, S, 'knute', ['Splenic nodes'], 'Tar imot lymfe fra milten og den øvre delen av magesekken.', 'Ved miltporten (hilum).', '', [], True)
d('cysticus', 'Galleblæreknuten', 'Nodus cysticus', H, S, 'knute', ['Cystic node'], 'Tar imot lymfe fra galleblæren.', 'Ved halsen på galleblæren.', 'Et landemerke når galleblæren opereres bort, fordi a. cystica ligger tett ved.', [], True)
S = 'Knuter i tarmkrøset'
d('mesenterici-superiores', 'Tynntarmsknutene', 'Nodi mesenterici superiores', H, S, 'knute', ['Juxta-intestinal mesenteric nodes', 'Central superior mesenteric nodes', 'Ileocolic nodes', 'Precaecal nodes', 'Retrocaecal nodes', 'Appendicular nodes'], 'Tar imot lymfe og fett fra tynntarmen, blindtarmen og oppadstigende tykktarm.', 'I krøset, langs grenene til a. mesenterica superior.', 'Hos barn kan hovne knuter her gi smerter som ligner blindtarmbetennelse.', ['mesenteriale'], True)
d('colici', 'Tykktarmsknutene', 'Nodi mesocolici et mesenterici inferiores', H, S, 'knute', ['Paracolic superior mesenteric nodes', 'Middle colic nodes', 'Right colic nodes', 'Left colic nodes', 'Sigmoid nodes'], 'Tar imot lymfe fra tykktarmen.', 'Langs tarmen og årene til den.', 'Ved tarmkreft undersøkes minst 12 knuter for å bestemme stadiet.', ['nodi mesocolici'], True)
# ---------- Bekkenet og beinet ----------
H = 'bekken'; S = 'Knuter i bekkenet'
d('iliaci-communes', 'Felles hofteknuter', 'Nodi iliaci communes', H, S, 'knute', ['Medial common iliac nodes', 'Lateral common iliac nodes', 'Intermediate common iliac nodes', 'Subaortic nodes'], 'Tar imot lymfe fra de ytre og indre hofteknutene.', 'Langs a. iliaca communis, opp mot delingen av aorta.', '', [], True)
d('iliaci-externi', 'Ytre hofteknuter', 'Nodi iliaci externi', H, S, 'knute', ['Intermediate external iliac nodes', 'Medial external iliac nodes', '(Medial lacunar node)', '(Intermediate lacunar node)', '(Lateral lacunar node)', 'Inferior epigastric nodes'], 'Tar imot lymfe fra lysken, blæren, livmorhalsen og prostata.', 'Langs a. og v. iliaca externa.')
d('iliaci-interni', 'Indre hofteknuter', 'Nodi iliaci interni', H, S, 'knute', ['Superior gluteal nodes', 'Inferior gluteal nodes', 'Obturator nodes', 'Lateral sacral nodes'], 'Tar imot lymfe fra organene i bekkenet, setet og den dype delen av mellomkjøttet.', 'Langs a. iliaca interna og grenene.', 'Livmorhalskreft og prostatakreft sprer seg ofte til knutene ved foramen obturatum.')
d('viscerales-pelvis', 'Knutene rundt blæren og endetarmen', 'Nodi paravesicales et pararectales', H, S, 'knute', ['Lateral vesical nodes', 'Prevesical nodes', 'Postvesical nodes', 'Pararectal nodes'], 'Tar imot lymfe fra urinblæren og endetarmen.', 'Tett inntil blæren og endetarmen.', 'Ved endetarmskreft fjernes alt fettet rundt tarmen med knutene i ett stykke.', [], True)
S = 'Knuter i lysken'
d('inguinales-superficiales', 'Overfladiske lyskeknuter', 'Nodi inguinales superficiales', H, S, 'knute', ['Superolateral superficial inguinal nodes', 'Superomedial superficial inguinal nodes', 'Inferior superficial inguinal nodes'], 'Tar imot lymfe fra beinet, setet, bukveggen under navlen, de ytre kjønnsorganene og nedre del av analkanalen.', 'Rett under huden i lysken, langs lyskebåndet og v. saphena magna.', 'Små, myke knuter her er vanlig hos friske. Pungen har lymfen sin hit, men testiklene har det ikke.')
d('inguinales-profundi', 'Dype lyskeknuter', 'Nodi inguinales profundi', H, S, 'knute', ['(Proximal deep inguinal node)', '(Intermediate deep inguinal node)'], 'Tar imot lymfe fra de dype banene i beinet.', 'På innsiden av v. femoralis, under lyskebåndet.', 'Den øverste kalles Cloquets (Rosenmüllers) knute og ligger i lårkanalen.', ['cloquets knute'])
S = 'Knuter i beinet'
d('popliteales', 'Knehaseknutene', 'Nodi poplitei', H, S, 'knute', ['Superficial popliteal nodes', 'Deep popliteal nodes'], 'Tar imot lymfe fra utsiden av foten, leggen og kneet.', 'I fettet i knehasen.', '', ['nodi popliteales'])
d('tibiales', 'Leggknutene', 'Nodi tibiales et fibularis', H, S, 'knute', ['(Anterior tibial node)', '(Posterior tibial node)', '(Fibular node)'], 'Små og ustabile knuter langs de dype årene.', 'Langs leggarteriene. Mange mangler dem.')
GRUPPER = {
 'Knuter i armhulen': dict(la='Nodi axillares', om='Armhulen har 20 til 40 lymfeknuter i fem grupper. Kirurger deler dem i tre nivåer etter hvor de ligger i forhold til m. pectoralis minor: utenfor (I), bak (II) og innenfor (III).', felt=[['Rekkefølge', 'Fremre, bakre og ytre knuter, så midtre, så øvre, og til slutt truncus subclavius']]),
 'De store lymfestammene': dict(la='Trunci et ductus lymphatici', om='Alle lymfebaner samles til slutt i to ganger som tømmer lymfen tilbake i blodet ved venevinkelen på halsen.', felt=[['Mengde', 'To til fire liter lymfe i døgnet']]),
 'Knuter i lysken': dict(la='Nodi inguinales', om='Lysken er filterstasjonen for beinet og området under navlen. Derfra går lymfen videre til de ytre hofteknutene.', felt=[]),
 'Knuter langs aorta': dict(la='Nodi lumbales et coeliaci', om='Lymfen følger arteriene bakover. Et organ har derfor sine viktigste knuter der arterien kommer ut fra aorta.', felt=[]),
}
STD = dict(tett=6e5, minst=90, mest=5000, steg=3e-5, glatt=0)
PYNT = [dict(z=['Ascending aorta', 'Aortic arch', 'Thoracic aorta', 'Abdominal aorta'], kind='arterie'), dict(z=['Superior vena cava', 'Left brachiocephalic vein', 'Right brachiocephalic vein', 'Left subclavian vein', 'Right subclavian vein', 'Internal jugular vein', 'egen:cava'], kind='vene'), dict(z=['Trachea'], kind='luft'), dict(z=['Tongue'], kind='tunge'), dict(z=['egen:hud'], kind='hud', valg=dict(tett=9e3, minst=9000, mest=16000, steg=2e-4))]
def egne(D):
    from .form import kurve, jevn, ror, kule, slaa, speil
    L = D['__lin__']; rng = np.random.default_rng(4); U = {}
    al = D['Anterior longitudinal ligament'][0]*1000
    foran = lambda y, dz=1.5: float(al[np.abs(al[:, 1]-y) < 6][:, 2].max() + dz)    # like foran virvelsøylen
    y = np.array([1168, 1185, 1200, 1225, 1255, 1285, 1310, 1335, 1355, 1375, 1395]); x = np.array([-6, -6, -5.5, -5, -4.5, -4, -2, 3, 7, 9, 11])
    pts = [(a, b, foran(b, 2)) for a, b in zip(x, y)] + [(14, 1412, 0), (18, 1423, 2), (23, 1424, 8), (27, 1417, 14), (27, 1411, 18)]
    U['egen:ductus'] = ror(kurve(pts, 150), np.r_[np.full(140, .0015), np.linspace(.0015, .0019, 10)], 12)
    c = np.array([(-6.5, v, foran(v, 2.5)) for v in (1125, 1140, 1155, 1170)]); p = kurve(c, 30); U['egen:cisterna'] = ror(p, .0016+.0026*np.sin(np.linspace(0, np.pi, 30))**.8, 14)
    U['egen:dexter'] = ror(kurve([(-19, 1424, 4), (-24, 1420, 11), (-26.5, 1412, 17)], 24), .0015, 12)
    vj = lambda n: np.concatenate(L[n])*1000
    j = vj('Internal jugular vein.l'); j = j[np.argsort(-j[:, 1])]; j = j[j[:, 1] > 1428][::8]
    U['egen:jugularis'] = ror(kurve([(a+5.5, b, c_-3.5) for a, b, c_ in j if b < 1535] + [(28, 1418, 12)], 70), .0011, 10)
    s = vj('Left subclavian vein'); s = s[np.argsort(-s[:, 0])][::6]; U['egen:subclavius'] = ror(kurve([(a, b-4.5, c_+3) for a, b, c_ in s[:-1]] + [(28, 1410, 17)], 50), .0011, 10)
    U['egen:broncho'] = ror(kurve([(13, 1368, -6), (14.5, 1385, -4), (16, 1400, 2), (20, 1412, 9), (25, 1412, 16)], 40), .0011, 10)
    U['egen:lumbalis'] = ror(kurve([(17, 1008, 20), (21, 1030, 18), (20, 1060, 14), (17, 1085, 9), (9, 1108, foran(1108)), (-5, 1126, foran(1126, 2))], 60), .0012, 10)
    U['egen:intestinalis'] = ror(kurve([(-8, 1060, 50), (-5, 1085, 46), (-4, 1105, foran(1105, 10)), (-6, 1122, foran(1122, 3)), (-6.5, 1134, foran(1134, 2))], 50), .0012, 10)
    def bunt(linje, n, av, r, a=0, b=1):                                 # flere tynne baner som slynger seg langs en vene
        p = jevn(linje, .008); m = len(p); p = p[int(m*a):max(int(m*b), 4)]; t = np.linspace(0, 1, len(p)); ut = []
        for i in range(n):
            f = rng.uniform(2, 5, 3)*np.pi; q = rng.uniform(0, 6.28, 3); k = av*(.5+.5*np.sin(np.pi*np.clip(t*1.1, 0, 1)))[:, None]; o = (i-(n-1)/2)/max(n-1, 1)*2
            w = p + k*(np.stack([np.sin(f[0]*t+q[0])*.45, np.zeros_like(t), np.sin(f[1]*t+q[1])*.45], 1) + [o*.8, 0, abs(o)*.3]); ut.append(ror(jevn(kurve(w[::2], len(p)*3, False), .004), r, 6))
        return ut
    gs = max(L['Great saphenous vein.l'], key=len); ss = L['Small saphenous vein.l'][0]
    U['egen:bein'] = slaa(bunt(gs, 5, .012, .00055) + bunt(ss, 2, .007, .00055))
    U['egen:arm'] = slaa(bunt(L['Basilic vein.l'][0], 4, .008, .00055) + bunt(L['Cephalic vein.l'][0], 3, .008, .00055))
    kn = lambda P, r=(.0026, .0019, .0021): slaa([kule(np.array(q)/1000, np.array(r)*rng.uniform(.8, 1.2), 14, 9) for q in P])
    U['egen:submentales'] = kn([(5, 1499, 72), (7.5, 1497.5, 64), (4.5, 1497, 57)])
    U['egen:submandibulares'] = kn([(31, 1508, 52), (33, 1511, 44), (34, 1515, 36), (26, 1504, 58)])
    U['egen:centrales'] = kn([(126, 1352, -4), (131, 1343, -8), (121, 1362, 0), (134, 1357, -2), (124, 1342, -12)], (.0034, .0025, .0027))
    # Svelgmandelen i taket av nesesvelget og tungemandelen på tungeroten: små, knudrete puter
    U['egen:svelgmandel'] = slaa([kule(np.array([x_, 1572-abs(x_)*.15+rng.uniform(-.5, .5), z_])/1000, [.0019, .0019, .0026], 10, 7) for x_ in (-6, -3, 0, 3, 6) for z_ in (10, 13.5, 17)])
    tu = D['Tongue'][0]*1000; P = []
    for x_ in (-10, -6, -2, 2, 6, 10):
        for z_ in (27, 31, 35):
            q = tu[np.hypot(tu[:, 0]-x_, tu[:, 2]-z_) < 6]
            if len(q): P.append((x_, q[:, 1].max()-.3, z_))
    U['egen:tungemandel'] = slaa([kule(np.array(q)/1000, [.0021, .0013, .0021], 10, 7) for q in P])
    # Knutene i Z-Anatomy er svært små og kantete. Hver knute blir en jevn ellipsoide på samme sted, omtrent i naturlig størrelse.
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    for d_ in O:
        if d_['kind'] != 'knute' or d_['z'][0].startswith('egen:'): continue
        P = []
        for n in d_['z']:
            for k in ([n + '.l', n + '.r', n] if d_['mid'] else [n + '.l', n]):
                if k not in D: continue
                v, f = D[k]; c = connected_components(coo_matrix((np.ones(len(f)*2), (np.r_[f[:, 0], f[:, 1]], np.r_[f[:, 1], f[:, 2]])), (len(v), len(v))), False)[1]; P += [v[c == i].mean(0)*1000 for i in np.unique(c)]
        r_ = 3.3 if d_['id'].startswith('inguinales') else 1.9 if d_['region'] == 'hals' else 2.7
        if d_['id'] == 'jugulodigastricus': r_ = 3.6
        U['egen:k-' + d_['id']] = kn(P, (r_*.0008, r_*.001, r_*.00075)); d_['z'] = ['egen:k-' + d_['id']]; d_['valg'] = dict(tett=6e6, minst=150, mest=9000)
    U['egen:cava'] = ror(kurve([(-6, 1003, 16), (-13, 1030, 21), (-16, 1070, 17), (-18, 1120, 14), (-20, 1170, 20), (-19, 1215, 28), (-15, 1250, 30)], 50), .0095, 16)
    U['egen:hud'] = slaa([D[k] for k in D if k.startswith('HUD:') and 'air' not in k and 'lash' not in k])
    return U
