# Muskelutvalg, navn og forklaringer. parts = objektnavn i Z-Anatomy uten sidesuffiks (.r).
# region: hode, rygg, bryst, arm, bein. lag: 1 = ytterst, 2 = mellom, 3 = dypt.
M = []
def m(id, no, la, region, sub, lag, parts, o, e, f, n, alt=(), side=True, x=''):
    M.append(dict(id=id, no=no, la=la, region=region, sub=sub, lag=lag, parts=list(parts), o=o, e=e, f=f, n=n, alt=list(alt), paired=side, x=x))

# ---------------- HODE OG HALS ----------------
S='Ansiktet'
m('pannemuskel','Pannemuskelen','M. frontalis','hode',S,1,['Frontalis muscle'],
  'Hodeskallens senehinne (galea aponeurotica).','Huden i øyenbrynene og pannen.','Løfter øyenbrynene og rynker pannen på tvers, som når du blir overrasket.','Ansiktsnerven (n. facialis).', alt=['frontalis'])
m('bakhodemuskel','Bakhodemuskelen','M. occipitalis','hode',S,1,['Occipitalis muscle'],
  'Bakhodebeinet og tinningbeinets vortetapp.','Hodeskallens senehinne (galea aponeurotica).','Trekker hodebunnen bakover. Sammen med pannemuskelen danner den m. occipitofrontalis.','Ansiktsnerven (n. facialis).', alt=['occipitalis'])
m('temporoparietalis','Temporoparietalis','M. temporoparietalis','hode',S,1,['Temporoparietalis muscle'],
  'Fascien over øret.','Hodeskallens senehinne (galea aponeurotica).','En tynn muskel på siden av hodet som strammer hodebunnen og kan løfte øret litt.','Ansiktsnerven (n. facialis).')
m('orbicularis-oculi','Ringmuskelen rundt øyet','M. orbicularis oculi','hode',S,1,['Orbital part of orbicularis oculi','Palpebral part of orbicularis oculi'],
  'Den indre kanten av øyehulen og det mediale øyelokksbåndet.','Huden rundt øyet og øyelokkene.','Lukker øyet. Den tynne delen i øyelokket blunker, den ytre delen knipser øynene hardt igjen.','Ansiktsnerven (n. facialis).', alt=['orbicularis oculi','ringmuskel rundt oyet'])
m('orbicularis-oris','Ringmuskelen rundt munnen','M. orbicularis oris','hode',S,1,['Orbicularis oris muscle'],
  'Muskelfibre fra de andre ansiktsmusklene rundt munnen.','Huden og slimhinnen i leppene.','Lukker munnen og spisser leppene, som når du plystrer eller kysser.','Ansiktsnerven (n. facialis).', alt=['orbicularis oris','ringmuskel rundt munnen'])
m('nesemuskel','Nesemuskelen','M. nasalis','hode',S,1,['Nasalis muscle'],
  'Overkjeven ved hjørnetannen.','Neseryggen og nesevingen.','Trekker nesevingene sammen eller utvider neseborene.','Ansiktsnerven (n. facialis).', alt=['nasalis'])
m('procerus','Procerus','M. procerus','hode',S,1,['Procerus muscle'],
  'Nesebeinet og den øvre delen av nesebrusken.','Huden mellom øyenbrynene.','Trekker huden mellom øyenbrynene ned og gir tverrgående rynker over neseroten.','Ansiktsnerven (n. facialis).')
m('corrugator','Øyebrynsrynkeren','M. corrugator supercilii','hode',S,2,['Corrugator supercilii'],
  'Den mediale enden av øyebrynsbuen på pannebeinet.','Huden midt i øyebrynet.','Trekker øyenbrynene ned og inn mot hverandre, slik at du får loddrette rynker når du rynker brynene.','Ansiktsnerven (n. facialis).', alt=['corrugator supercilii'])
m('depressor-septi','Depressor septi nasi','M. depressor septi nasi','hode',S,2,['Depressor septi nasi'],
  'Overkjeven over den mediale fortannen.','Neseskilleveggen og nesevingen.','Trekker nesetippen ned og hjelper nesemuskelen med å utvide neseborene.','Ansiktsnerven (n. facialis).')
m('levator-labii','Overleppeløfteren','M. levator labii superioris','hode',S,1,['Levator labii superioris'],
  'Overkjeven like under øyehulen.','Huden og musklene i overleppen.','Løfter overleppen.','Ansiktsnerven (n. facialis).', alt=['levator labii superioris'])
m('levator-labii-alaeque','Overleppe- og nesevingeløfteren','M. levator labii superioris alaeque nasi','hode',S,1,['Levator nasolabialis'],
  'Overkjevens pannebeinsutløper ved siden av nesen.','Nesevingen og overleppen.','Løfter overleppen og utvider neseboret.','Ansiktsnerven (n. facialis).', alt=['levator labii superioris alaeque nasi'])
m('zygomaticus-major','Store kinnbeinsmuskel','M. zygomaticus major','hode',S,1,['Zygomaticus major muscle'],
  'Kinnbeinet.','Munnviken.','Trekker munnviken opp og ut. Det er hovedmuskelen når du smiler.','Ansiktsnerven (n. facialis).', alt=['zygomaticus major','store kinnmuskel'])
m('zygomaticus-minor','Lille kinnbeinsmuskel','M. zygomaticus minor','hode',S,1,['Zygomaticus minor muscle'],
  'Kinnbeinet, medialt for den store kinnbeinsmuskelen.','Overleppen.','Løfter overleppen og fordyper smilefuren.','Ansiktsnerven (n. facialis).', alt=['zygomaticus minor','lille kinnmuskel'])
m('levator-anguli','Munnviksløfteren','M. levator anguli oris','hode',S,2,['Levator anguli oris'],
  'Hjørnetanngropen på overkjeven.','Munnviken.','Løfter munnviken.','Ansiktsnerven (n. facialis).', alt=['levator anguli oris'])
m('risorius','Risorius','M. risorius','hode',S,1,['Risorius muscle'],
  'Fascien over tyggemuskelen og ørespyttkjertelen.','Munnviken.','Trekker munnviken rett ut til siden, som i et anstrengt smil.','Ansiktsnerven (n. facialis).', alt=['smilemuskelen'])
m('depressor-anguli','Munnvikssenkeren','M. depressor anguli oris','hode',S,1,['Depressor anguli oris'],
  'Den nedre kanten av underkjeven.','Munnviken.','Trekker munnviken ned, som når du er lei deg.','Ansiktsnerven (n. facialis).', alt=['depressor anguli oris'])
m('depressor-labii','Underleppesenkeren','M. depressor labii inferioris','hode',S,1,['Depressor labii inferioris'],
  'Underkjeven mellom haken og hakehullet.','Underleppen.','Trekker underleppen ned og ut.','Ansiktsnerven (n. facialis).', alt=['depressor labii inferioris'])
m('mentalis','Hakemuskelen','M. mentalis','hode',S,2,['Mentalis muscle'],
  'Underkjeven under de nedre fortennene.','Huden på haken.','Løfter og rynker huden på haken og skyver underleppen fram, som når du surmuler.','Ansiktsnerven (n. facialis).', alt=['mentalis'])
m('buccinator','Kinnmuskelen','M. buccinator','hode',S,2,['Bucinator'],
  'Overkjeven og underkjeven ved jekslene og et senebånd bak dem.','Munnviken og leppene.','Presser kinnet inn mot tennene, holder maten på plass når du tygger og blåser luft ut, som når du spiller trompet.','Ansiktsnerven (n. facialis).', alt=['buccinator','bucinator','trompetermuskelen'])
S='Tyggemusklene'
m('masseter','Tyggemuskelen','M. masseter','hode',S,1,['Superficial part of masseter','Deep part of masseter'],
  'Kinnbuen.','Utsiden av kjevevinkelen på underkjeven.','Løfter underkjeven og presser tennene sammen. En av kroppens sterkeste muskler i forhold til størrelsen. Du kjenner den når du biter hardt.','Underkjevenerven, en gren av trillingnerven (n. trigeminus).', alt=['masseter','store tyggemuskel'])
m('temporalis','Tinningmuskelen','M. temporalis','hode',S,1,['Temporalis muscle'],
  'Tinninggropen på siden av hodeskallen.','Muskelutløperen (processus coronoideus) på underkjeven.','Løfter underkjeven og trekker den bakover. Du kjenner den på tinningen når du biter sammen.','Underkjevenerven, en gren av trillingnerven (n. trigeminus).', alt=['temporalis','tinningsmuskelen'])
m('pterygoideus-medialis','Indre vingemuskel','M. pterygoideus medialis','hode',S,3,['Medial pterygoid muscle'],
  'Vingeutløperen på kilebeinet.','Innsiden av kjevevinkelen.','Løfter underkjeven og beveger den til siden når du maler maten.','Underkjevenerven, en gren av trillingnerven (n. trigeminus).', alt=['pterygoideus medialis','mediale vingemuskel'])
m('pterygoideus-lateralis','Ytre vingemuskel','M. pterygoideus lateralis','hode',S,3,['Inferior head of lateral pterygoid muscle','Superior head of lateral pterygoid muscle'],
  'Kilebeinets store vinge og vingeutløper.','Halsen på underkjevens leddutløper og leddskiven i kjeveleddet.','Skyver underkjeven fram og åpner munnen. Den er den eneste tyggemuskelen som åpner kjeven.','Underkjevenerven, en gren av trillingnerven (n. trigeminus).', alt=['pterygoideus lateralis','laterale vingemuskel'])
S='Øyemusklene'
for k,no,la,o_,f in [('rectus-superior','Øvre rette øyemuskel','M. rectus superior','Senringen bak i øyehulen (anulus tendineus communis).','Vender øyet oppover.'),
    ('rectus-inferior','Nedre rette øyemuskel','M. rectus inferior','Senringen bak i øyehulen (anulus tendineus communis).','Vender øyet nedover.'),
    ('rectus-medialis','Indre rette øyemuskel','M. rectus medialis','Senringen bak i øyehulen (anulus tendineus communis).','Vender øyet innover mot nesen.'),
    ('rectus-lateralis','Ytre rette øyemuskel','M. rectus lateralis','Senringen bak i øyehulen (anulus tendineus communis).','Vender øyet utover.')]:
    eng={'rectus-superior':'Superior rectus muscle','rectus-inferior':'Inferior rectus muscle','rectus-medialis':'Medial rectus muscle','rectus-lateralis':'Lateral rectus muscle'}[k]
    nerve='Den sjette hjernenerven (n. abducens).' if k=='rectus-lateralis' else 'Den tredje hjernenerven (n. oculomotorius).'
    m(k,no,la,'hode',S,2,[eng],o_,'Senehinnen (sclera) på øyeeplet.',f,nerve,alt=[la[3:].lower()])
m('obliquus-superior','Øvre skrå øyemuskel','M. obliquus superior','hode',S,2,['Superior oblique muscle'],
  'Kilebeinet bak i øyehulen. Senen går gjennom en liten senetrinse (trochlea) i øyehulens øvre, indre hjørne.','Baksiden av øyeeplet, øverst.','Vender øyet nedover og utover og ruller det innover.','Den fjerde hjernenerven (n. trochlearis).', alt=['obliquus superior'])
m('obliquus-inferior','Nedre skrå øyemuskel','M. obliquus inferior','hode',S,2,['Inferior oblique muscle'],
  'Gulvet i øyehulen, på overkjeven.','Baksiden av øyeeplet, nederst.','Vender øyet oppover og utover og ruller det utover.','Den tredje hjernenerven (n. oculomotorius).', alt=['obliquus inferior'])
m('levator-palpebrae','Øyelokksløfteren','M. levator palpebrae superioris','hode',S,1,['Levator palpebrae superioris'],
  'Kilebeinets lille vinge, over synskanalen.','Det øvre øyelokket.','Løfter det øvre øyelokket og holder øyet åpent.','Den tredje hjernenerven (n. oculomotorius).', alt=['levator palpebrae superioris'])
S='Tunge og svelg'
m('genioglossus','Genioglossus','M. genioglossus','hode',S,3,['Genioglossus muscle'],
  'Innsiden av haken på underkjeven.','Tungen og tungebeinet.','Den største tungemuskelen. Den rekker ut tungen og hindrer at tungen faller bakover og stenger luftveien når du sover.','Tungenerven (n. hypoglossus).')
m('hyoglossus','Hyoglossus','M. hyoglossus','hode',S,3,['Hyoglossus muscle'],
  'Tungebeinet.','Siden av tungen.','Trekker tungen ned og bakover.','Tungenerven (n. hypoglossus).')
m('constrictor-superior','Øvre svelgsnører','M. constrictor pharyngis superior','hode',S,3,['Superior pharyngeal constrictor'],
  'Kilebeinets vingeutløper, underkjeven og tungeroten.','Svelgets midtlinje bak (raphe pharyngis).','Snører sammen den øvre delen av svelget når du svelger og skyver maten nedover.','Svelgnervefletningen fra n. vagus.', alt=['constrictor pharyngis superior'])
m('constrictor-medius','Midtre svelgsnører','M. constrictor pharyngis medius','hode',S,3,['Middle pharyngeal constrictor'],
  'Tungebeinet.','Svelgets midtlinje bak (raphe pharyngis).','Snører sammen den midtre delen av svelget når du svelger.','Svelgnervefletningen fra n. vagus.', alt=['constrictor pharyngis medius'])
m('constrictor-inferior','Nedre svelgsnører','M. constrictor pharyngis inferior','hode',S,3,['Inferior pharyngeal constrictor'],
  'Skjoldbrusken og ringbrusken i strupehodet.','Svelgets midtlinje bak (raphe pharyngis).','Snører sammen den nedre delen av svelget og skyver maten videre ned i spiserøret.','Svelgnervefletningen fra n. vagus.', alt=['constrictor pharyngis inferior'])
m('stylopharyngeus','Stylopharyngeus','M. stylopharyngeus','hode',S,3,['Stylopharyngeus muscle'],
  'Griffelutløperen på tinningbeinet.','Svelgveggen og skjoldbrusken.','Løfter og utvider svelget og strupehodet når du svelger.','Tunge-svelg-nerven (n. glossopharyngeus).')
m('palatopharyngeus','Palatopharyngeus','M. palatopharyngeus','hode',S,3,['Palatopharyngeus muscle'],
  'Den bløte ganen.','Svelgveggen og skjoldbrusken.','Løfter svelget og strupehodet og stenger mot nesesvelget når du svelger.','Svelgnervefletningen fra n. vagus.')
S='Halsen'
m('platysma','Halshudmuskelen','Platysma','hode',S,1,['Platysma'],
  'Fascien over den store brystmuskelen og deltamuskelen.','Underkjeven og huden rundt munnen.','En tynn, bred muskel rett under huden på halsen. Den strammer halshuden og trekker munnvikene ned.','Ansiktsnerven (n. facialis).', alt=['platysma'])
m('sternocleidomastoideus','Sternocleidomastoideus','M. sternocleidomastoideus','hode',S,1,['Sternocleidomastoid muscle'],
  'Brystbeinets håndtak og den indre delen av kragebeinet.','Vortetappen (processus mastoideus) bak øret.','Når én side trekker seg sammen, vipper hodet mot samme side og ansiktet vendes mot motsatt side. Begge sider sammen bøyer hodet fram. Hjelper også til ved kraftig innånding.','Den ellevte hjernenerven (n. accessorius).', alt=['hodevender','hodevenderen','kopphalsmuskel'])
m('digastricus','Digastricus','M. digastricus','hode',S,2,['Anterior belly of digastric muscle','Posterior belly of digastric muscle','Intermediate tendon of digastric muscle'],
  'Fremre buk: innsiden av haken. Bakre buk: innsiden av vortetappen.','En sene i midten som holdes fast til tungebeinet med en senesløyfe.','Løfter tungebeinet når du svelger, og trekker underkjeven ned når du åpner munnen. Muskelen har to buker med en sene imellom.','Fremre buk: trillingnerven (n. trigeminus). Bakre buk: ansiktsnerven (n. facialis).', alt=['tobukede muskel','to-buket muskel'])
m('stylohyoideus','Stylohyoideus','M. stylohyoideus','hode',S,2,['Stylohyoid muscle'],
  'Griffelutløperen på tinningbeinet.','Tungebeinet.','Trekker tungebeinet opp og bakover når du svelger.','Ansiktsnerven (n. facialis).')
m('mylohyoideus','Mylohyoideus','M. mylohyoideus','hode',S,2,['Mylohyoid muscle'],
  'Innsiden av underkjeven.','Tungebeinet og en senestripe i midtlinjen.','Danner gulvet i munnhulen og løfter munngulvet og tungen når du svelger.','Trillingnerven (n. trigeminus).')
m('geniohyoideus','Geniohyoideus','M. geniohyoideus','hode',S,3,['Geniohyoid muscle'],
  'Innsiden av haken.','Tungebeinet.','Trekker tungebeinet fram og opp, eller underkjeven ned.','Første halsnerve via tungenerven (n. hypoglossus).')
m('sternohyoideus','Sternohyoideus','M. sternohyoideus','hode',S,2,['Sternohyoid muscle'],
  'Baksiden av brystbeinets håndtak.','Tungebeinet.','Trekker tungebeinet ned etter at du har svelget.','Halsnerveslyngen (ansa cervicalis).')
m('omohyoideus','Omohyoideus','M. omohyoideus','hode',S,2,['Omohyoid muscle'],
  'Øvre kant av skulderbladet.','Tungebeinet.','Trekker tungebeinet ned. Muskelen har to buker med en mellomsene som holdes på plass over kragebeinet.','Halsnerveslyngen (ansa cervicalis).')
m('sternothyroideus','Sternothyroideus','M. sternothyroideus','hode',S,3,['Sternothyroid muscle'],
  'Baksiden av brystbeinets håndtak.','Skjoldbrusken.','Trekker strupehodet ned.','Halsnerveslyngen (ansa cervicalis).')
m('thyrohyoideus','Thyrohyoideus','M. thyrohyoideus','hode',S,3,['Thyrohyoid muscle'],
  'Skjoldbrusken.','Tungebeinet.','Trekker tungebeinet ned, eller løfter strupehodet når tungebeinet holdes fast.','Første halsnerve via tungenerven (n. hypoglossus).')
m('scalenus-anterior','Fremre trappemuskel','M. scalenus anterior','hode',S,2,['Scalenus anterior muscle'],
  'Tverrutløperne på halsvirvlene C3 til C6.','Første ribbein.','Løfter første ribbein ved kraftig innånding og bøyer nakken til siden. Armens nerver og arterie går i en spalte bak muskelen.','Fremre grener av halsnervene.', alt=['scalenus anterior'])
m('scalenus-medius','Midtre trappemuskel','M. scalenus medius','hode',S,2,['Scalenus medius muscle'],
  'Tverrutløperne på halsvirvlene C2 til C7.','Første ribbein.','Løfter første ribbein og bøyer nakken til siden.','Fremre grener av halsnervene.', alt=['scalenus medius'])
m('scalenus-posterior','Bakre trappemuskel','M. scalenus posterior','hode',S,2,['Scalenus posterior muscle'],
  'Tverrutløperne på halsvirvlene C4 til C6.','Andre ribbein.','Løfter andre ribbein og bøyer nakken til siden.','Fremre grener av halsnervene.', alt=['scalenus posterior'])
m('longus-capitis','Longus capitis','M. longus capitis','hode',S,3,['Longus capitis muscle'],
  'Tverrutløperne på halsvirvlene C3 til C6.','Undersiden av bakhodebeinet.','Bøyer hodet fram.','Fremre grener av halsnervene.')
m('longus-colli','Longus colli','M. longus colli','hode',S,3,['Longus colli muscle'],
  'Virvelkroppene og tverrutløperne fra C3 til T3.','Virvelkroppene og tverrutløperne fra atlas til C6.','Ligger tett på forsiden av halsvirvlene og bøyer nakken fram. Viktig for å holde nakken stabil.','Fremre grener av halsnervene.')
m('rectus-capitis-anterior','Rectus capitis anterior','M. rectus capitis anterior','hode',S,3,['Rectus anterior capitis muscle'],
  'Atlas (første halsvirvel).','Undersiden av bakhodebeinet.','Bøyer hodet fram i leddet mellom hodet og atlas.','Første og andre halsnerve.')
m('rectus-capitis-lateralis','Rectus capitis lateralis','M. rectus capitis lateralis','hode',S,3,['Rectus lateralis capitis muscle'],
  'Tverrutløperen på atlas.','Bakhodebeinet.','Bøyer hodet litt til siden.','Første og andre halsnerve.')

# ---------------- RYGG OG NAKKE ----------------
S='Ytre ryggmuskler'
m('trapezius','Kappemuskelen','M. trapezius','rygg',S,1,['Descending part of trapezius muscle','Transverse part of trapezius muscle','Ascending part of trapezius muscle'],
  'Bakhodet, nakkebåndet og tornutløperne fra C7 til T12.','Kragebeinet, skulderhøyden (acromion) og skulderbladkammen.','Øvre del løfter skulderen, midtre del trekker skulderbladene sammen og nedre del senker dem. Sammen roterer delene skulderbladet når du løfter armen over hodet.','Den ellevte hjernenerven (n. accessorius).', alt=['trapezius','kappemuskel'])
m('latissimus','Den brede ryggmuskelen','M. latissimus dorsi','rygg',S,1,['Latissimus dorsi muscle'],
  'Tornutløperne fra T7 og nedover, ryggens senehinne, hoftekammen og de nederste ribbeina.','Forsiden av overarmsbeinet, i furen mellom de to knutene.','Trekker armen ned og bakover og roterer den innover, som når du tar et svømmetak eller drar deg opp i en stang.','N. thoracodorsalis.', alt=['latissimus dorsi','brede ryggmuskel'])
m('levator-scapulae','Skulderbladsløfteren','M. levator scapulae','rygg',S,2,['Levator scapulae'],
  'Tverrutløperne på halsvirvlene C1 til C4.','Den øvre, indre kanten av skulderbladet.','Løfter skulderbladet og bøyer nakken til siden. Blir ofte stram og øm ved stress.','N. dorsalis scapulae.', alt=['levator scapulae'])
m('rhomboideus-major','Store rombemuskel','M. rhomboideus major','rygg',S,2,['Rhomboid major muscle'],
  'Tornutløperne på brystvirvlene T2 til T5.','Den indre kanten av skulderbladet.','Trekker skulderbladet inn mot ryggraden og holder det mot brystkassen.','N. dorsalis scapulae.', alt=['rhomboideus major','store romboide muskel'])
m('rhomboideus-minor','Lille rombemuskel','M. rhomboideus minor','rygg',S,2,['Rhomboid minor muscle'],
  'Tornutløperne på C7 og T1.','Den indre kanten av skulderbladet, ved skulderbladkammen.','Trekker skulderbladet inn mot ryggraden.','N. dorsalis scapulae.', alt=['rhomboideus minor','lille romboide muskel'])
m('serratus-post-sup','Øvre bakre sagtakkede muskel','M. serratus posterior superior','rygg',S,2,['Serratus posterior superior muscle'],
  'Tornutløperne fra C7 til T3.','Ribbein 2 til 5.','Løfter ribbeina og hjelper til med innåndingen.','Mellomribbeinsnervene.', alt=['serratus posterior superior'])
m('serratus-post-inf','Nedre bakre sagtakkede muskel','M. serratus posterior inferior','rygg',S,2,['Serratus posterior inferior muscle'],
  'Tornutløperne fra T11 til L2.','Ribbein 9 til 12.','Trekker de nederste ribbeina ned og bakover.','Mellomribbeinsnervene.', alt=['serratus posterior inferior'])
S='Nakken'
m('splenius-capitis','Splenius capitis','M. splenius capitis','rygg',S,2,['Splenius capitis muscle'],
  'Nakkebåndet og tornutløperne fra C7 til T3.','Vortetappen og bakhodebeinet.','Strekker hodet bakover og dreier det mot samme side.','Bakre grener av halsnervene.', alt=['hodets remmemuskel'])
m('splenius-cervicis','Splenius cervicis','M. splenius cervicis','rygg',S,2,['Splenius colli muscle'],
  'Tornutløperne fra T3 til T6.','Tverrutløperne på de øverste halsvirvlene.','Strekker nakken og dreier den mot samme side.','Bakre grener av halsnervene.', alt=['splenius colli'])
m('rectus-capitis-post-major','Rectus capitis posterior major','M. rectus capitis posterior major','rygg',S,3,['Rectus posterior major capitis muscle'],
  'Tornutløperen på axis (andre halsvirvel).','Bakhodebeinet.','En av de korte nakkemusklene. Strekker hodet og dreier det mot samme side, og finjusterer hodets stilling.','N. suboccipitalis.')
m('rectus-capitis-post-minor','Rectus capitis posterior minor','M. rectus capitis posterior minor','rygg',S,3,['Rectus posterior minor capitis muscle'],
  'Den bakre buen på atlas.','Bakhodebeinet.','Strekker hodet og finjusterer hodets stilling.','N. suboccipitalis.')
m('obliquus-capitis-sup','Obliquus capitis superior','M. obliquus capitis superior','rygg',S,3,['Obliquus superior capitis muscle'],
  'Tverrutløperen på atlas.','Bakhodebeinet.','Strekker hodet og bøyer det til siden.','N. suboccipitalis.')
m('obliquus-capitis-inf','Obliquus capitis inferior','M. obliquus capitis inferior','rygg',S,3,['Obliquus inferior capitis muscle'],
  'Tornutløperen på axis.','Tverrutløperen på atlas.','Dreier atlas og dermed hodet mot samme side.','N. suboccipitalis.')
S='Dype ryggmuskler'
m('iliocostalis','Iliocostalis','M. iliocostalis','rygg',S,2,['Iliocostalis lumborum muscle','Iliocostalis thoracis muscle','Iliocostalis colli muscle'],
  'Hoftekammen, korsbeinet og ribbeina.','Ribbeina og tverrutløperne på de nederste halsvirvlene.','Den ytterste søylen av ryggstrekkeren (m. erector spinae). Strekker ryggen og bøyer den til siden.','Bakre grener av spinalnervene.', alt=['ryggstrekker','iliocostalis lumborum'])
m('longissimus','Longissimus','M. longissimus','rygg',S,2,['Longissimus thoracis muscle','Longissimus colli muscle','Longissimus capitis muscle'],
  'Korsbeinet, tverrutløperne på lendevirvlene og brystvirvlene.','Tverrutløperne høyere opp, ribbeina og vortetappen.','Den midterste og lengste søylen av ryggstrekkeren (m. erector spinae). Strekker ryggen og nakken og holder deg oppreist.','Bakre grener av spinalnervene.', alt=['longissimus thoracis'])
m('spinalis','Spinalis','M. spinalis','rygg',S,3,['Spinalis thoracis muscle','Spinalis colli muscle','Spinalis capitis muscle'],
  'Tornutløperne på de øvre lendevirvlene og nedre brystvirvlene.','Tornutløperne høyere opp i ryggen og nakken.','Den innerste søylen av ryggstrekkeren (m. erector spinae). Strekker ryggen.','Bakre grener av spinalnervene.', alt=['spinalis thoracis'])
m('semispinalis','Semispinalis','M. semispinalis','rygg',S,3,['Semispinalis thoracis muscle','Semispinalis colli muscle'],
  'Tverrutløperne på brystvirvlene.','Tornutløperne fire til seks virvler høyere opp.','Strekker brystryggen og nakken og dreier mot motsatt side.','Bakre grener av spinalnervene.')
m('multifidus','Multifidus','M. multifidus','rygg',S,3,['Multifidus lumborum muscle','Multifidus thoracis muscle','Multifidus colli muscle'],
  'Korsbeinet og tverrutløperne langs ryggen.','Tornutløperne to til fire virvler høyere opp.','Mange korte bunter som stabiliserer hver enkelt virvel. Er særlig kraftig i korsryggen og viktig ved ryggsmerter.','Bakre grener av spinalnervene.')
m('rotatores','Rotatores','Mm. rotatores','rygg',S,3,['Rotatores'],
  'Tverrutløperne på virvlene.','Roten av tornutløperen på virvelen over.','Små, dype muskler som stabiliserer virvlene og hjelper til når ryggen dreies.','Bakre grener av spinalnervene.')
m('interspinales','Interspinales','Mm. interspinales','rygg',S,3,['Interspinales colli muscles','Interspinales thoracis muscles','Interspinales lumborum muscles'],
  'Tornutløperen på én virvel.','Tornutløperen på virvelen over.','Små muskler mellom tornutløperne som hjelper til med å strekke ryggen.','Bakre grener av spinalnervene.')
m('intertransversarii','Intertransversarii','Mm. intertransversarii','rygg',S,3,['Dorsal parts of lateral intertransversarii lumborum muscles','Ventral parts of lateral intertransversarii lumborum muscles'],
  'Tverrutløperen på én virvel.','Tverrutløperen på virvelen over.','Små muskler mellom tverrutløperne som bøyer ryggen til siden og stabiliserer den.','Grener av spinalnervene.')
m('levatores-costarum','Levatores costarum','Mm. levatores costarum','rygg',S,3,['Levatores longi costarum','Levatores breves costarum'],
  'Tverrutløperne på C7 til T11.','Ribbeinet én eller to under.','Løfter ribbeina litt og bøyer ryggen til siden.','Bakre grener av spinalnervene.')

# ---------------- BRYST OG MAGE ----------------
S='Brystet'
m('pectoralis-major','Store brystmuskel','M. pectoralis major','bryst',S,1,['Clavicular head of pectoralis major muscle','Sternocostal head of pectoralis major muscle','(Abdominal part of pectoralis major muscle)'],
  'Kragebeinet, brystbeinet, brusken til ribbein 1 til 6 og bukmuskelenes senehinne.','Overarmsbeinet, like under den store knuten.','Fører armen inn mot kroppen, roterer den innover og bøyer den fram. Den danner den fremre kanten av armhulen.','N. pectoralis medialis og lateralis.', alt=['pectoralis major','store brystmuskelen'])
m('pectoralis-minor','Lille brystmuskel','M. pectoralis minor','bryst',S,2,['Pectoralis minor muscle'],
  'Ribbein 3 til 5.','Ravnenebbutløperen (processus coracoideus) på skulderbladet.','Trekker skulderbladet fram og ned, og løfter ribbeina ved kraftig innånding.','N. pectoralis medialis.', alt=['pectoralis minor','lille brystmuskelen'])
m('subclavius','Subclavius','M. subclavius','bryst',S,2,['Subclavius muscle'],
  'Første ribbein og brusken der.','Undersiden av kragebeinet.','Holder kragebeinet på plass mot brystbeinet og beskytter karene under det.','N. subclavius.')
m('serratus-anterior','Fremre sagtakkede muskel','M. serratus anterior','bryst',S,1,['Serratus anterior muscle'],
  'Utsiden av ribbein 1 til 9, med sagtakkete flik.','Den indre kanten av skulderbladet, på forsiden.','Trekker skulderbladet fram og holder det inntil brystkassen. Den roterer skulderbladet når du løfter armen over hodet. Lammelse gir «vingeskulder».','N. thoracicus longus.', alt=['serratus anterior','sagtakkemuskelen'])
S='Pustemusklene'
m('mellomgulvet','Mellomgulvet','Diaphragma','bryst',S,3,['Diaphragm'],
  'Sverdutløperen, innsiden av de nederste ribbeina og lendevirvlene.','En senehinne i midten (centrum tendineum).','Kroppens viktigste pustemuskel. Når den trekker seg sammen, flater kuppelen ut og lungene fylles med luft. Spiserøret, aorta og hulvenen går gjennom åpninger i den.','N. phrenicus, fra halsnervene C3 til C5.', alt=['diafragma','diaphragma'], side=False)
m('ytre-intercostal','Ytre mellomribbeinsmuskler','Mm. intercostales externi','bryst',S,1,['External intercostal muscles'],
  'Nedre kant av ett ribbein.','Øvre kant av ribbeinet under. Fibrene går skrått fram og ned.','Løfter ribbeina og hjelper til ved innånding.','Mellomribbeinsnervene.', alt=['intercostales externi','ytre interkostalmuskler'])
m('indre-intercostal','Indre mellomribbeinsmuskler','Mm. intercostales interni','bryst',S,2,['Internal intercostal muscles'],
  'Øvre kant av ett ribbein.','Nedre kant av ribbeinet over. Fibrene går på tvers av de ytre.','Trekker ribbeina ned ved kraftig utånding.','Mellomribbeinsnervene.', alt=['intercostales interni','indre interkostalmuskler'])
m('innerste-intercostal','Innerste mellomribbeinsmuskler','Mm. intercostales intimi','bryst',S,3,['Innermost intercostal muscles'],
  'Innsiden av ribbeina.','Ribbeinet under.','Virker sammen med de indre mellomribbeinsmusklene ved utånding. Nerver og kar går mellom dem og de indre.','Mellomribbeinsnervene.', alt=['intercostales intimi'])
m('transversus-thoracis','Transversus thoracis','M. transversus thoracis','bryst',S,3,['Transversus thoracis muscle'],
  'Innsiden av brystbeinet.','Innsiden av brusken til ribbein 2 til 6.','Trekker ribbeina litt ned ved utånding.','Mellomribbeinsnervene.')
S='Buken'
m('rectus-abdominis','Rette bukmuskel','M. rectus abdominis','bryst',S,1,['Rectus abdominis muscle'],
  'Kjønnsbeinet og symfysen.','Sverdutløperen og brusken til ribbein 5 til 7.','Bøyer overkroppen fram, som i en situp, og presser på bukinnholdet. Senestriper på tvers gir «sixpack»-utseendet.','Mellomribbeinsnervene T7 til T12.', alt=['rectus abdominis','rett bukmuskel','sixpack'])
m('pyramidalis','Pyramidalis','M. pyramidalis','bryst',S,1,['Pyramidalis muscle'],
  'Kjønnsbeinet.','Linea alba.','En liten trekantet muskel foran den rette bukmuskelen som strammer linea alba. Mangler hos noen.','N. subcostalis (T12).')
m('obliquus-externus','Ytre skrå bukmuskel','M. obliquus externus abdominis','bryst',S,1,['External abdominal oblique muscle'],
  'Utsiden av ribbein 5 til 12.','Linea alba, kjønnsbeinet og hoftekammen. Nederst danner senehinnen lyskebåndet.','Bøyer og vrir overkroppen mot motsatt side og presser på bukinnholdet. Fibrene går som hendene i bukselommene.','Mellomribbeinsnervene T7 til T12.', alt=['obliquus externus','ytre skra bukmuskel'])
m('obliquus-internus','Indre skrå bukmuskel','M. obliquus internus abdominis','bryst',S,2,['Internal abdominal oblique muscle'],
  'Hoftekammen, lyskebåndet og ryggens senehinne.','De nederste ribbeina og linea alba.','Bøyer og vrir overkroppen mot samme side. Fibrene går på tvers av den ytre skrå.','Mellomribbeinsnervene og n. iliohypogastricus.', alt=['obliquus internus','indre skra bukmuskel'])
m('transversus-abdominis','Tverrgående bukmuskel','M. transversus abdominis','bryst',S,3,['Transversus abdominis muscle'],
  'Innsiden av de nederste ribbeina, ryggens senehinne, hoftekammen og lyskebåndet.','Linea alba.','Den innerste bukmuskelen. Den strammer magen som et korsett og øker trykket i buken når du hoster, presser eller løfter.','Mellomribbeinsnervene og n. iliohypogastricus.', alt=['transversus abdominis'])
m('quadratus-lumborum','Firkantede lendemuskel','M. quadratus lumborum','bryst',S,3,['Quadratus lumborum muscle'],
  'Hoftekammen.','Tolvte ribbein og tverrutløperne på lendevirvlene.','Bøyer korsryggen til siden og holder tolvte ribbein fast når du puster inn. Ofte involvert ved korsryggsmerter.','N. subcostalis og lendenervene.', alt=['quadratus lumborum','firkantet lendemuskel'])
S='Bekkenbunnen'
m('levator-ani','Levator ani','M. levator ani','bryst',S,2,['Pubococcygeus muscle','Iliococcygeus muscle','Pubo-analis muscle'],
  'Kjønnsbeinet og en senebue langs bekkenveggen.','Halebeinet og en senestripe bak endetarmsåpningen.','Den viktigste muskelen i bekkenbunnen. Den bærer bukorganene, hjelper deg å holde på urin og avføring og slapper av når du går på do.','Grener fra korsnervene S3 og S4.', alt=['bekkenbunnsmuskelen'])
m('coccygeus','Halebeinsmuskelen','M. coccygeus','bryst',S,2,['Coccygeus muscle'],
  'Sittebeinstaggen.','Kanten av korsbeinet og halebeinet.','Den bakre delen av bekkenbunnen. Støtter bekkenorganene og halebeinet.','Grener fra korsnervene S4 og S5.', alt=['coccygeus','ischiococcygeus'])
m('sphincter-ani','Ytre lukkemuskel for endetarmen','M. sphincter ani externus','bryst',S,1,['External anal sphincter'],
  'Senestripen foran og bak endetarmsåpningen.','Huden rundt endetarmsåpningen.','En ring av viljestyrt muskel som holder endetarmsåpningen lukket.','N. pudendus.', alt=['sphincter ani externus','ytre lukkemuskel'])

# ---------------- SKULDER, ARM OG HÅND ----------------
S='Skulderen'
m('deltoideus','Deltamuskelen','M. deltoideus','arm',S,1,['Clavicular part of deltoid muscle','Acromial part of deltoid muscle','Scapular spinal part of deltoid muscle'],
  'Kragebeinet, skulderhøyden (acromion) og skulderbladkammen.','Deltamuskelfestet på utsiden av overarmsbeinet.','Gir skulderen den runde formen. Den midtre delen løfter armen ut til siden, den fremre bøyer armen fram og den bakre fører den bakover. Brukes ofte til vaksinesprøyter.','N. axillaris.', alt=['deltoideus','deltamuskel','deltoid'])
m('supraspinatus','Supraspinatus','M. supraspinatus','arm',S,2,['Supraspinatus muscle'],
  'Gropen over skulderbladkammen (fossa supraspinata).','Den øverste delen av den store knuten på overarmsbeinet.','Starter løftet av armen ut til siden og holder overarmshodet i leddskålen. En del av rotatorcuffen. Senen er den som oftest skades i skulderen.','N. suprascapularis.', alt=['overbenkemuskel'])
m('infraspinatus','Infraspinatus','M. infraspinatus','arm',S,1,['Infraspinatus muscle'],
  'Gropen under skulderbladkammen (fossa infraspinata).','Den midtre delen av den store knuten på overarmsbeinet.','Roterer armen utover og stabiliserer skulderleddet. En del av rotatorcuffen.','N. suprascapularis.')
m('teres-minor','Lille runde muskel','M. teres minor','arm',S,2,['Teres minor muscle'],
  'Den ytre kanten av skulderbladet.','Den nederste delen av den store knuten på overarmsbeinet.','Roterer armen utover og stabiliserer skulderleddet. En del av rotatorcuffen.','N. axillaris.', alt=['teres minor'])
m('teres-major','Store runde muskel','M. teres major','arm',S,1,['Teres major muscle'],
  'Den nedre vinkelen av skulderbladet, på baksiden.','Forsiden av overarmsbeinet, like ved den brede ryggmuskelen.','Trekker armen inn og bakover og roterer den innover. Kalles «den brede ryggmuskelens lille hjelper».','N. subscapularis inferior.', alt=['teres major'])
m('subscapularis','Subscapularis','M. subscapularis','arm',S,3,['Subscapularis muscle'],
  'Forsiden av skulderbladet, mot ribbeina.','Den lille knuten på overarmsbeinet.','Roterer armen innover og holder overarmshodet på plass. Den fremre delen av rotatorcuffen.','N. subscapularis.')
S='Overarmen'
m('biceps-brachii','Tohodet overarmsmuskel','M. biceps brachii','arm',S,1,['Long head of biceps brachii','Short head of biceps brachii'],
  'Langt hode: over leddskålen på skulderbladet. Kort hode: ravnenebbutløperen.','Spolebeinsknuten (tuberositas radii) og underarmens fascie.','Bøyer albuen og vender håndflaten opp (supinasjon). Den er sterkest når du gjør begge deler, som når du skrur inn en korketrekker.','N. musculocutaneus.', alt=['biceps','biceps brachii','tohodet armmuskel'])
m('brachialis','Brachialis','M. brachialis','arm',S,2,['Brachialis muscle'],
  'Den nedre halvdelen av forsiden på overarmsbeinet.','Albuebeinsknuten (tuberositas ulnae) og kroneutløperen.','Den viktigste albuebøyeren. Den bøyer albuen uansett hvordan hånden er vendt.','N. musculocutaneus.', alt=['armboyeren'])
m('coracobrachialis','Coracobrachialis','M. coracobrachialis','arm',S,2,['Coracobrachialis muscle'],
  'Ravnenebbutløperen på skulderbladet.','Den indre siden av overarmsbeinet, midt på.','Bøyer armen fram og fører den inn mot kroppen.','N. musculocutaneus.')
m('triceps-brachii','Trehodet overarmsmuskel','M. triceps brachii','arm',S,1,['Long head of triceps brachii','Lateral head of triceps brachii','Medial head of triceps brachii'],
  'Langt hode: under leddskålen på skulderbladet. Ytre og indre hode: baksiden av overarmsbeinet.','Albuespissen (olecranon).','Strekker albuen, som når du gjør armhevinger. Det lange hodet hjelper også til med å føre armen bakover.','N. radialis.', alt=['triceps','triceps brachii','trehodet armmuskel'])
m('anconeus','Anconeus','M. anconeus','arm',S,1,['Anconeus muscle'],
  'Den ytre epikondylen på overarmsbeinet.','Albuespissen og baksiden av albuebeinet.','Hjelper triceps med å strekke albuen og stabiliserer albueleddet.','N. radialis.')
S='Underarmen, forsiden'
m('pronator-teres','Runde innoverdreier','M. pronator teres','arm',S,1,['Superficial head of pronator teres','Deep head of pronator teres'],
  'Den indre epikondylen på overarmsbeinet og kroneutløperen på albuebeinet.','Midt på utsiden av spolebeinet.','Vender håndflaten ned (pronasjon) og hjelper til med å bøye albuen.','N. medianus.', alt=['pronator teres'])
m('flexor-carpi-radialis','Radiale håndleddsbøyer','M. flexor carpi radialis','arm',S,1,['Flexor carpi radialis'],
  'Den indre epikondylen på overarmsbeinet.','Basis av andre og tredje mellomhåndsknokkel.','Bøyer håndleddet og fører hånden mot tommelsiden.','N. medianus.', alt=['flexor carpi radialis'])
m('palmaris-longus','Lange håndflatemuskel','M. palmaris longus','arm',S,1,['Palmaris longus muscle'],
  'Den indre epikondylen på overarmsbeinet.','Håndflatens senehinne (aponeurosis palmaris).','Strammer håndflatens senehinne og bøyer håndleddet litt. Mangler hos omtrent hver sjuende person. Senen brukes ofte til senetransplantasjon.','N. medianus.', alt=['palmaris longus'])
m('flexor-carpi-ulnaris','Ulnare håndleddsbøyer','M. flexor carpi ulnaris','arm',S,1,['Humeral head of flexor carpi ulnaris','Ulnar head of flexor carpi ulnaris'],
  'Den indre epikondylen på overarmsbeinet og albuespissen.','Ertebeinet, hakebeinet og femte mellomhåndsknokkel.','Bøyer håndleddet og fører hånden mot lillefingersiden.','N. ulnaris.', alt=['flexor carpi ulnaris'])
m('fds','Overfladiske fingerbøyer','M. flexor digitorum superficialis','arm',S,2,['Humero-ulnar head of flexor digitorum superficialis','Radial head of flexor digitorum superficialis'],
  'Den indre epikondylen, kroneutløperen og spolebeinet.','Midtfalanksene på fingrene 2 til 5. Senene deler seg og slipper de dype senene gjennom.','Bøyer fingrenes midtledd og grunnledd, og håndleddet.','N. medianus.', alt=['flexor digitorum superficialis','overfladisk fingerboyer'])
m('fdp','Dype fingerbøyer','M. flexor digitorum profundus','arm',S,3,['Flexor digitorum profundus'],
  'Forsiden av albuebeinet og mellombeinshinnen.','Ytterfalanksene på fingrene 2 til 5.','Den eneste muskelen som bøyer fingrenes ytterledd. Den bøyer også de andre fingerleddene.','N. medianus og n. ulnaris.', alt=['flexor digitorum profundus','dyp fingerboyer'])
m('fpl','Lange tommelbøyer','M. flexor pollicis longus','arm',S,3,['Flexor pollicis longus'],
  'Forsiden av spolebeinet og mellombeinshinnen.','Ytterfalanksen på tommelen.','Bøyer tommelens ytterledd.','N. medianus.', alt=['flexor pollicis longus','lang tommelboyer'])
m('pronator-quadratus','Firkantede innoverdreier','M. pronator quadratus','arm',S,3,['Pronator quadratus'],
  'Den nedre fjerdedelen av albuebeinet, på forsiden.','Den nedre fjerdedelen av spolebeinet, på forsiden.','Den viktigste muskelen for å vende håndflaten ned.','N. medianus.', alt=['pronator quadratus'])
S='Underarmen, baksiden'
m('brachioradialis','Brachioradialis','M. brachioradialis','arm',S,1,['Brachioradialis muscle'],
  'Den ytre kanten av overarmsbeinet, over den ytre epikondylen.','Nederst på spolebeinet, ved griffelutløperen.','Bøyer albuen, særlig med tommelen pekende opp, som når du holder et glass.','N. radialis.', alt=['brachioradialis','armspolemuskel'])
m('ecrl','Lange radiale håndleddsstrekker','M. extensor carpi radialis longus','arm',S,1,['Extensor carpi radialis longus'],
  'Den ytre kanten av overarmsbeinet, like over den ytre epikondylen.','Basis av andre mellomhåndsknokkel.','Strekker håndleddet og fører hånden mot tommelsiden.','N. radialis.', alt=['extensor carpi radialis longus'])
m('ecrb','Korte radiale håndleddsstrekker','M. extensor carpi radialis brevis','arm',S,1,['Extensor carpi radialis brevis'],
  'Den ytre epikondylen på overarmsbeinet.','Basis av tredje mellomhåndsknokkel.','Strekker håndleddet. Senefestet er utsatt ved «tennisalbue».','N. radialis.', alt=['extensor carpi radialis brevis'])
m('extensor-digitorum','Fingerstrekkeren','M. extensor digitorum','arm',S,1,['Extensor digitorum'],
  'Den ytre epikondylen på overarmsbeinet.','Baksiden av fingrene 2 til 5, via strekkeapparatet.','Strekker fingrene og håndleddet.','N. radialis.', alt=['extensor digitorum','felles fingerstrekker'])
m('edm','Lillefingerstrekkeren','M. extensor digiti minimi','arm',S,1,['Extensor digiti minimi'],
  'Den ytre epikondylen på overarmsbeinet.','Baksiden av lillefingeren.','Strekker lillefingeren.','N. radialis.', alt=['extensor digiti minimi'])
m('ecu','Ulnare håndleddsstrekker','M. extensor carpi ulnaris','arm',S,1,['Humeral head of extensor carpi ulnaris','Ulnar head of extensor carpi ulnaris'],
  'Den ytre epikondylen og baksiden av albuebeinet.','Basis av femte mellomhåndsknokkel.','Strekker håndleddet og fører hånden mot lillefingersiden.','N. radialis.', alt=['extensor carpi ulnaris'])
m('supinator','Utoverdreieren','M. supinator','arm',S,3,['Supinator'],
  'Den ytre epikondylen og albuebeinet.','Den øvre tredjedelen av spolebeinet.','Vender håndflaten opp (supinasjon).','N. radialis.', alt=['supinator'])
m('apl','Lange tommelutfører','M. abductor pollicis longus','arm',S,2,['Abductor pollicis longus'],
  'Baksiden av albuebeinet, spolebeinet og mellombeinshinnen.','Basis av første mellomhåndsknokkel.','Fører tommelen ut fra hånden og stabiliserer tommelens rotledd.','N. radialis.', alt=['abductor pollicis longus'])
m('epb','Korte tommelstrekker','M. extensor pollicis brevis','arm',S,2,['Extensor pollicis brevis'],
  'Baksiden av spolebeinet og mellombeinshinnen.','Grunnfalanksen på tommelen.','Strekker tommelens grunnledd. Senen avgrenser «tobakksgropen».','N. radialis.', alt=['extensor pollicis brevis'])
m('epl','Lange tommelstrekker','M. extensor pollicis longus','arm',S,2,['Extensor pollicis longus'],
  'Baksiden av albuebeinet og mellombeinshinnen.','Ytterfalanksen på tommelen.','Strekker tommelens ytterledd. Senen avgrenser «tobakksgropen» på den andre siden.','N. radialis.', alt=['extensor pollicis longus'])
m('extensor-indicis','Pekefingerstrekkeren','M. extensor indicis','arm',S,3,['Extensor indicis'],
  'Baksiden av albuebeinet og mellombeinshinnen.','Baksiden av pekefingeren.','Strekker pekefingeren, slik at du kan peke.','N. radialis.', alt=['extensor indicis'])
S='Hånden'
m('apb','Korte tommelutfører','M. abductor pollicis brevis','arm',S,1,['Abductor pollicis brevis'],
  'Båtbeinet, trapesbeinet og bøyesenebåndet i håndleddet.','Grunnfalanksen på tommelen.','Fører tommelen ut fra håndflaten. En del av tommelballen.','N. medianus.', alt=['abductor pollicis brevis'])
m('fpb','Korte tommelbøyer','M. flexor pollicis brevis','arm',S,2,['Superficial head of flexor pollicis brevis','Deep head of flexor pollicis brevis'],
  'Bøyesenebåndet og trapesbeinet.','Grunnfalanksen på tommelen.','Bøyer tommelens grunnledd. En del av tommelballen.','N. medianus og n. ulnaris.', alt=['flexor pollicis brevis'])
m('opponens-pollicis','Tommelmotstilleren','M. opponens pollicis','arm',S,3,['Opponens pollicis muscle'],
  'Trapesbeinet og bøyesenebåndet.','Første mellomhåndsknokkel.','Fører tommelen over håndflaten mot de andre fingrene (opposisjon), slik at du kan gripe.','N. medianus.', alt=['opponens pollicis'])
m('adductor-pollicis','Tommelinnføreren','M. adductor pollicis','arm',S,3,['Oblique head of adductor pollicis','Transverse head of adductor pollicis'],
  'Håndrotsbeina og andre og tredje mellomhåndsknokkel.','Grunnfalanksen på tommelen.','Trekker tommelen inn mot pekefingeren, som i et nøkkelgrep.','N. ulnaris.', alt=['adductor pollicis'])
m('adm-hand','Lillefingerutføreren','M. abductor digiti minimi (manus)','arm',S,1,['Abductor digiti minimi of hand'],
  'Ertebeinet.','Grunnfalanksen på lillefingeren.','Sprer lillefingeren ut fra de andre. En del av lillefingerballen.','N. ulnaris.', alt=['abductor digiti minimi'])
m('fdm-hand','Korte lillefingerbøyer','M. flexor digiti minimi brevis (manus)','arm',S,2,['Flexor digiti minimi of hand'],
  'Hakebeinet og bøyesenebåndet.','Grunnfalanksen på lillefingeren.','Bøyer lillefingerens grunnledd.','N. ulnaris.', alt=['flexor digiti minimi brevis','flexor digiti minimi'])
m('odm-hand','Lillefingermotstilleren','M. opponens digiti minimi','arm',S,3,['Opponens digiti minimi muscle of hand'],
  'Hakebeinet og bøyesenebåndet.','Femte mellomhåndsknokkel.','Fører lillefingeren fram mot tommelen og gjør håndflaten hul.','N. ulnaris.', alt=['opponens digiti minimi'])
m('lumbricales-hand','Markmusklene i hånden','Mm. lumbricales (manus)','arm',S,2,['Lumbrical muscles of hand'],
  'Senene til den dype fingerbøyeren.','Strekkeapparatet på fingrene 2 til 5.','Bøyer grunnleddene og strekker midt- og ytterleddene samtidig, som når du holder en bok. Navnet kommer av at de ligner meitemark.','N. medianus og n. ulnaris.', alt=['lumbricales','markmuskler'])
m('interossei-dorsales-hand','Dorsale interossei i hånden','Mm. interossei dorsales (manus)','arm',S,3,['Dorsal interossei muscles of hand'],
  'Sidene av to nabomellomhåndsknokler.','Grunnfalanksene og strekkeapparatet.','Sprer fingrene fra hverandre (husk DAB: dorsale abduserer).','N. ulnaris.', alt=['interossei dorsales'])
m('interossei-palmares','Palmare interossei','Mm. interossei palmares','arm',S,3,['Palmar interossei muscles'],
  'Siden av mellomhåndsknokkel 2, 4 og 5.','Grunnfalanksene og strekkeapparatet.','Fører fingrene inn mot langfingeren (husk PAD: palmare adduserer).','N. ulnaris.', alt=['interossei palmares'])

# ---------------- HOFTE, BEIN OG FOT ----------------
S='Hofte og sete'
m('iliacus','Tarmbeinsmuskelen','M. iliacus','bein',S,3,['Iliacus muscle'],
  'Innsiden av tarmbeinet (fossa iliaca).','Den lille rullehumpen på lårbeinet, sammen med psoas.','Bøyer hoften. Sammen med store lendemuskel danner den m. iliopsoas, kroppens sterkeste hoftebøyer.','N. femoralis.', alt=['iliacus'])
m('psoas-major','Store lendemuskel','M. psoas major','bein',S,3,['Psoas major'],
  'Virvelkroppene og tverrutløperne fra T12 til L5.','Den lille rullehumpen på lårbeinet.','Bøyer hoften og bøyer korsryggen litt fram. Del av m. iliopsoas.','Fremre grener av lendenervene L1 til L3.', alt=['psoas major','psoas'])
m('gluteus-maximus','Store setemuskel','M. gluteus maximus','bein',S,1,['Gluteus maximus muscle'],
  'Baksiden av tarmbeinet, korsbeinet og halebeinet.','Setemuskelfestet på lårbeinet og iliotibialtrakten.','Kroppens største muskel. Strekker hoften kraftig, som når du reiser deg, går i trapper eller løper.','N. gluteus inferior.', alt=['gluteus maximus','store setemuskelen'])
m('gluteus-medius','Mellomste setemuskel','M. gluteus medius','bein',S,2,['Gluteus medius muscle'],
  'Utsiden av tarmbeinet.','Den store rullehumpen på lårbeinet.','Fører beinet ut til siden og holder bekkenet vannrett når du står på ett bein. Svakhet gir vaggende gange (Trendelenburgs tegn).','N. gluteus superior.', alt=['gluteus medius'])
m('gluteus-minimus','Lille setemuskel','M. gluteus minimus','bein',S,3,['Gluteus minimus muscle'],
  'Utsiden av tarmbeinet, under den mellomste setemuskelen.','Forsiden av den store rullehumpen.','Fører beinet ut til siden og roterer det innover. Hjelper til med å holde bekkenet stabilt.','N. gluteus superior.', alt=['gluteus minimus'])
m('tfl','Tensor fasciae latae','M. tensor fasciae latae','bein',S,1,['Tensor fasciae latae'],
  'Den fremre øvre hoftebeinstaggen.','Iliotibialtrakten.','Strammer lårets fascie og hjelper til med å bøye hoften og føre beinet ut. Stabiliserer kneet.','N. gluteus superior.', alt=['tensor fasciae latae','tfl'])
m('piriformis','Pæreformede muskel','M. piriformis','bein',S,3,['Piriformis muscle'],
  'Forsiden av korsbeinet.','Toppen av den store rullehumpen.','Roterer hoften utover. Isjiasnerven går rett under, og noen ganger gjennom, muskelen.','Grener fra korsnervene S1 og S2.', alt=['piriformis'])
m('gemellus-superior','Øvre tvillingmuskel','M. gemellus superior','bein',S,3,['Superior gemellus muscle'],
  'Sittebeinstaggen.','Den store rullehumpen, sammen med obturator internus.','Roterer hoften utover.','Nerven til obturator internus.', alt=['gemellus superior'])
m('obturator-internus','Indre hoftehullsmuskel','M. obturator internus','bein',S,3,['Obturator internus'],
  'Innsiden av hoftebeinet rundt hoftehullet.','Den store rullehumpen.','Roterer hoften utover. Senen bøyer rundt sittebeinet som over en trinse.','Nerven til obturator internus.', alt=['obturator internus'])
m('gemellus-inferior','Nedre tvillingmuskel','M. gemellus inferior','bein',S,3,['Inferior gemellus muscle'],
  'Sitteknuten.','Den store rullehumpen, sammen med obturator internus.','Roterer hoften utover.','Nerven til quadratus femoris.', alt=['gemellus inferior'])
m('quadratus-femoris','Firkantede lårmuskel','M. quadratus femoris','bein',S,3,['Quadratus femoris muscle'],
  'Sitteknuten.','Baksiden av lårbeinet mellom rullehumpene.','Roterer hoften utover.','Nerven til quadratus femoris.', alt=['quadratus femoris'])
m('obturator-externus','Ytre hoftehullsmuskel','M. obturator externus','bein',S,3,['Obturator externus'],
  'Utsiden av hinnen over hoftehullet.','Gropen på innsiden av den store rullehumpen.','Roterer hoften utover.','N. obturatorius.', alt=['obturator externus'])
S='Låret, forsiden'
m('sartorius','Skreddermuskelen','M. sartorius','bein',S,1,['Sartorius muscle'],
  'Den fremre øvre hoftebeinstaggen.','Innsiden av skinnebeinet, rett under kneet (pes anserinus).','Kroppens lengste muskel. Bøyer hofte og kne og roterer låret utover, som når du sitter med beina i kryss som en skredder.','N. femoralis.', alt=['sartorius','skreddermuskel'])
m('rectus-femoris','Rette lårmuskel','M. rectus femoris','bein',S,1,['Rectus femoris muscle'],
  'Den fremre nedre hoftebeinstaggen og over hofteskålen.','Kneskålen, og via kneskålsbåndet skinnebeinsknuten.','Strekker kneet og bøyer hoften. Det eneste av de fire hodene i m. quadriceps femoris som går over to ledd.','N. femoralis.', alt=['rectus femoris','rett larmuskel','quadriceps'])
m('vastus-lateralis','Ytre vide lårmuskel','M. vastus lateralis','bein',S,1,['Vastus lateralis muscle'],
  'Den store rullehumpen og utsiden av lårbeinet.','Kneskålen, og via kneskålsbåndet skinnebeinsknuten.','Strekker kneet. Det største hodet i m. quadriceps femoris.','N. femoralis.', alt=['vastus lateralis'])
m('vastus-medialis','Indre vide lårmuskel','M. vastus medialis','bein',S,1,['Vastus medialis muscle'],
  'Innsiden av lårbeinet (linea aspera).','Kneskålen, og via kneskålsbåndet skinnebeinsknuten.','Strekker kneet og holder kneskålen på plass. Danner «dråpen» over kneet.','N. femoralis.', alt=['vastus medialis'])
m('vastus-intermedius','Mellomste vide lårmuskel','M. vastus intermedius','bein',S,3,['Vastus intermedius muscle'],
  'Forsiden av lårbeinet.','Kneskålen, og via kneskålsbåndet skinnebeinsknuten.','Strekker kneet. Ligger under den rette lårmuskelen.','N. femoralis.', alt=['vastus intermedius'])
S='Låret, innsiden'
m('pectineus','Kammuskelen','M. pectineus','bein',S,2,['Pectineus muscle'],
  'Kammen på kjønnsbeinet (pecten ossis pubis).','Under den lille rullehumpen på lårbeinet.','Fører låret inn og bøyer hoften.','N. femoralis og n. obturatorius.', alt=['pectineus'])
m('adductor-longus','Lange innfører','M. adductor longus','bein',S,1,['Adductor longus'],
  'Kjønnsbeinet, ved symfysen.','Midtre del av linea aspera på lårbeinet.','Fører låret inn mot det andre beinet. Senen er utsatt for strekk i lysken hos fotballspillere.','N. obturatorius.', alt=['adductor longus','lang adduktor'])
m('adductor-brevis','Korte innfører','M. adductor brevis','bein',S,2,['Adductor brevis'],
  'Kjønnsbeinet.','Øvre del av linea aspera.','Fører låret inn.','N. obturatorius.', alt=['adductor brevis','kort adduktor'])
m('adductor-magnus','Store innfører','M. adductor magnus','bein',S,2,['Adductor magnus','(Adductor minimus)'],
  'Kjønnsbeinet, sittebeinet og sitteknuten.','Hele linea aspera og en knute over den indre leddknuten (tuberculum adductorium).','Den største innføreren. Fører låret inn, og den bakre delen strekker hoften.','N. obturatorius og n. ischiadicus.', alt=['adductor magnus','stor adduktor'])
m('gracilis','Gracilis','M. gracilis','bein',S,1,['Gracilis muscle'],
  'Kjønnsbeinet.','Innsiden av skinnebeinet, rett under kneet (pes anserinus).','Fører låret inn og bøyer kneet. En lang, slank muskel på innsiden av låret.','N. obturatorius.', alt=['den slanke muskelen'])
S='Låret, baksiden'
m('biceps-femoris','Tohodet lårmuskel','M. biceps femoris','bein',S,1,['Long head of biceps femoris','Short head of biceps femoris'],
  'Langt hode: sitteknuten. Kort hode: linea aspera.','Leggbeinshodet.','Bøyer kneet og strekker hoften. Den ytre av hamstringsmusklene.','N. ischiadicus.', alt=['biceps femoris','hamstring'])
m('semitendinosus','Halvsenede muskel','M. semitendinosus','bein',S,1,['Semitendinosus muscle'],
  'Sitteknuten.','Innsiden av skinnebeinet, rett under kneet (pes anserinus).','Bøyer kneet og strekker hoften. Den nederste halvdelen er en lang sene, derav navnet.','N. ischiadicus.', alt=['semitendinosus','halvsenet muskel'])
m('semimembranosus','Halvhinnede muskel','M. semimembranosus','bein',S,2,['Semimembranosus muscle'],
  'Sitteknuten.','Baksiden av skinnebeinets indre leddknute.','Bøyer kneet og strekker hoften. Ligger under den halvsenede muskelen.','N. ischiadicus.', alt=['semimembranosus','halvhinnet muskel'])
S='Leggen'
m('tibialis-anterior','Fremre skinnebeinsmuskel','M. tibialis anterior','bein',S,1,['Tibialis anterior muscle'],
  'Utsiden av skinnebeinet og mellombeinshinnen.','Det indre kileformede beinet og første mellomfotsknokkel.','Løfter foten (dorsalfleksjon) og vender fotsålen innover. Svakhet gjør at tærne subber i bakken.','N. fibularis profundus.', alt=['tibialis anterior'])
m('edl','Lange tåstrekker','M. extensor digitorum longus','bein',S,1,['Extensor digitorum longus','Tendon of extensor digitorum longus'],
  'Skinnebeinets ytre leddknute, leggbeinet og mellombeinshinnen.','Oversiden av tærne 2 til 5.','Strekker tærne og løfter foten.','N. fibularis profundus.', alt=['extensor digitorum longus','lang tastrekker'])
m('ehl','Lange stortåstrekker','M. extensor hallucis longus','bein',S,2,['Extensor hallucis longus'],
  'Midt på leggbeinet og mellombeinshinnen.','Ytterfalanksen på stortåa.','Strekker stortåa og løfter foten.','N. fibularis profundus.', alt=['extensor hallucis longus'])
m('fibularis-tertius','Tredje leggbeinsmuskel','M. fibularis tertius','bein',S,1,['Fibularis tertius muscle'],
  'Den nedre delen av leggbeinet.','Femte mellomfotsknokkel.','Løfter foten og vender fotsålen utover.','N. fibularis profundus.', alt=['fibularis tertius','peroneus tertius'])
m('fibularis-longus','Lange leggbeinsmuskel','M. fibularis longus','bein',S,1,['Fibularis longus muscle'],
  'Leggbeinshodet og den øvre delen av leggbeinet.','Første mellomfotsknokkel og det indre kileformede beinet. Senen går under foten.','Vender fotsålen utover og strekker foten ned. Støtter fotbuen på tvers.','N. fibularis superficialis.', alt=['fibularis longus','peroneus longus'])
m('fibularis-brevis','Korte leggbeinsmuskel','M. fibularis brevis','bein',S,2,['Fibularis brevis muscle'],
  'Den nedre delen av leggbeinet.','Basis av femte mellomfotsknokkel.','Vender fotsålen utover og strekker foten ned. Senen kan rive med seg et beinstykke ved overtråkk.','N. fibularis superficialis.', alt=['fibularis brevis','peroneus brevis'])
m('gastrocnemius','Tvillingleggmuskelen','M. gastrocnemius','bein',S,1,['Medial head of gastrocnemius','Lateral head of gastrocnemius'],
  'Like over leddknutene på lårbeinet, med ett hode på hver side.','Hælbeinet, via akillessenen.','Strekker ankelen (plantarfleksjon), som når du står på tå, og hjelper til med å bøye kneet. Danner leggens rundhet.','N. tibialis.', alt=['gastrocnemius','tvillingleggmuskel'])
m('soleus','Flyndremuskelen','M. soleus','bein',S,2,['Soleus muscle'],
  'Baksiden av skinnebeinet og leggbeinshodet.','Hælbeinet, via akillessenen.','Strekker ankelen og holder deg stødig når du står. Sammen med tvillingleggmuskelen danner den m. triceps surae. Kalles «det andre hjertet» fordi den pumper blod tilbake fra beina.','N. tibialis.', alt=['soleus','flyndremuskel'])
m('akillessenen','Akillessenen','Tendo calcaneus','bein',S,1,['Calcaneal tendon'],
  'Samler senene fra tvillingleggmuskelen og flyndremuskelen.','Baksiden av hælbeinet (tuber calcanei).','Kroppens tykkeste og sterkeste sene. Den overfører kraften fra leggmusklene til hælen når du går, hopper og løper.','Ingen egen nerve. Det er en sene, ikke en muskel.', alt=['tendo calcaneus','akilles','achillessenen','tendo achillis'])
m('plantaris','Plantaris','M. plantaris','bein',S,2,['Plantaris muscle'],
  'Over den ytre leddknuten på lårbeinet.','Hælbeinet, via en lang, tynn sene.','En liten muskel med veldig lang sene som hjelper svakt til med å strekke ankelen. Mangler hos noen.','N. tibialis.')
m('popliteus','Knehasemuskelen','M. popliteus','bein',S,3,['Popliteus muscle'],
  'Den ytre leddknuten på lårbeinet.','Baksiden av skinnebeinet, over soleus.','«Låser opp» kneet når du begynner å bøye det fra helt strak stilling, ved å rotere skinnebeinet.','N. tibialis.', alt=['popliteus','knehasemuskel'])
m('tibialis-posterior','Bakre skinnebeinsmuskel','M. tibialis posterior','bein',S,3,['Tibialis posterior muscle'],
  'Baksiden av skinnebeinet, leggbeinet og mellombeinshinnen.','Båtbeinet og flere fotrotsbein under foten.','Vender fotsålen innover og strekker foten ned. Viktig støtte for fotens lengdebue.','N. tibialis.', alt=['tibialis posterior'])
m('fdl','Lange tåbøyer','M. flexor digitorum longus','bein',S,3,['Flexor digitorum longus'],
  'Baksiden av skinnebeinet.','Ytterfalanksene på tærne 2 til 5.','Bøyer tærne og hjelper til med å strekke foten ned.','N. tibialis.', alt=['flexor digitorum longus','lang taboyer'])
m('fhl','Lange stortåbøyer','M. flexor hallucis longus','bein',S,3,['Flexor hallucis longus'],
  'Baksiden av leggbeinet.','Ytterfalanksen på stortåa.','Bøyer stortåa og gir det siste frasparket når du går.','N. tibialis.', alt=['flexor hallucis longus','lang stortaboyer'])
S='Foten'
m('edb','Korte tåstrekker','M. extensor digitorum brevis','bein',S,1,['Extensor digitorum brevis'],
  'Oversiden av hælbeinet.','Senene til den lange tåstrekkeren, tær 2 til 4.','Strekker tærne. Den eneste muskelen på oversiden av foten.','N. fibularis profundus.', alt=['extensor digitorum brevis','kort tastrekker'])
m('ehb','Korte stortåstrekker','M. extensor hallucis brevis','bein',S,1,['Extensor hallucis brevis'],
  'Oversiden av hælbeinet.','Grunnfalanksen på stortåa.','Strekker stortåas grunnledd.','N. fibularis profundus.', alt=['extensor hallucis brevis'])
m('abductor-hallucis','Stortåutføreren','M. abductor hallucis','bein',S,1,['Abductor hallucis'],
  'Hælknuten og fotsålens senehinne.','Grunnfalanksen på stortåa.','Fører stortåa ut fra de andre tærne og støtter fotens lengdebue.','N. plantaris medialis.', alt=['abductor hallucis'])
m('fdb','Korte tåbøyer','M. flexor digitorum brevis','bein',S,1,['Flexor digitorum brevis'],
  'Hælknuten og fotsålens senehinne.','Midtfalanksene på tærne 2 til 5.','Bøyer tærne og støtter fotbuen.','N. plantaris medialis.', alt=['flexor digitorum brevis','kort taboyer'])
m('adm-foot','Lilletåutføreren','M. abductor digiti minimi (pedis)','bein',S,1,['Abductor digiti minimi of foot'],
  'Hælknuten.','Grunnfalanksen på lilletåa.','Fører lilletåa ut og støtter den ytre kanten av foten.','N. plantaris lateralis.', alt=['abductor digiti minimi'])
m('quadratus-plantae','Quadratus plantae','M. quadratus plantae','bein',S,2,['Quadratus plantae muscle'],
  'Undersiden av hælbeinet.','Senen til den lange tåbøyeren.','Retter opp trekket fra den lange tåbøyeren, slik at tærne bøyes rett.','N. plantaris lateralis.', alt=['flexor accessorius'])
m('lumbricales-foot','Markmusklene i foten','Mm. lumbricales (pedis)','bein',S,2,['Lumbrical muscles of foot'],
  'Senene til den lange tåbøyeren.','Tærne 2 til 5.','Bøyer tærnes grunnledd og strekker de ytre leddene.','N. plantaris medialis og lateralis.', alt=['lumbricales'])
m('fhb','Korte stortåbøyer','M. flexor hallucis brevis','bein',S,2,['Medial head of flexor hallucis brevis','Lateral head of flexor hallucis brevis'],
  'Undersiden av terningbeinet og de kileformede beina.','Grunnfalanksen på stortåa, via to små sesambein.','Bøyer stortåas grunnledd.','N. plantaris medialis.', alt=['flexor hallucis brevis'])
m('adductor-hallucis','Stortåinnføreren','M. adductor hallucis','bein',S,3,['Oblique head of adductor hallucis','Transverse head of adductor hallucis'],
  'Mellomfotsknoklene 2 til 4 og leddbånd under tærne.','Grunnfalanksen på stortåa.','Trekker stortåa mot de andre tærne og støtter fotens tverrbue.','N. plantaris lateralis.', alt=['adductor hallucis'])
m('fdm-foot','Korte lilletåbøyer','M. flexor digiti minimi brevis (pedis)','bein',S,2,['Flexor digiti minimi of foot'],
  'Basis av femte mellomfotsknokkel.','Grunnfalanksen på lilletåa.','Bøyer lilletåas grunnledd.','N. plantaris lateralis.', alt=['flexor digiti minimi brevis'])
m('interossei-dorsales-foot','Dorsale interossei i foten','Mm. interossei dorsales (pedis)','bein',S,3,['Dorsal interossei muscles of foot'],
  'Sidene av to nabomellomfotsknokler.','Grunnfalanksene på tærne 2 til 4.','Sprer tærne fra hverandre.','N. plantaris lateralis.', alt=['interossei dorsales'])
m('interossei-plantares','Plantare interossei','Mm. interossei plantares','bein',S,3,['Plantar interossei muscles'],
  'Innsiden av mellomfotsknokkel 3 til 5.','Grunnfalanksene på tærne 3 til 5.','Fører tærne inn mot andre tå.','N. plantaris lateralis.', alt=['interossei plantares'])
m('iliotibialtrakten','Iliotibialtrakten','Tractus iliotibialis','bein','Låret, forsiden',1,['Iliotibial tract'],
  'Hoftekammen, som en forsterkning av lårets fascie.','Den ytre leddknuten på skinnebeinet (Gerdys knute).','Et kraftig senebånd på utsiden av låret som stabiliserer hofte og kne. Den store setemuskelen og tensor fasciae latae trekker i den. Kan gi smerter på utsiden av kneet hos løpere.','Ingen egen nerve. Det er et senebånd, ikke en muskel.', alt=['tractus iliotibialis','it-baandet','it-bandet','iliotibialbandet'])

DECOR_TENDON = ['Epicranial aponeurosis','Linea alba']
