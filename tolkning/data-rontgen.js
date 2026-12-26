/* Røntgen: stegene i Lær og kasusene i Øv. Merker er i prosent av bildet, se kjerne.js. Første svar i «valg» er det riktige. */
const LIDC = {hvem:'Armato mfl., LIDC-IDRI, The Cancer Imaging Archive', url:'https://doi.org/10.7937/K9/TCIA.2015.LO9QL9SX', tittel:'LIDC-IDRI', lisens:'CC BY 3.0', endret:'Lysstyrken er justert'};
const BJR = {hvem:'Milos mfl., BJR Open 2023', url:'https://doi.org/10.1259/bjro.20220026', tittel:'Imaging in patients with acute dyspnea', lisens:'CC BY 4.0', endret:'Utsnitt av figur 1'};
export const LIDC_KILDE = LIDC;

export const FRONT = [{src:'normal', navn:'Forfra', alt:'Normalt røntgenbilde av brystkassen forfra'}, {src:'normal-side', navn:'Fra siden', alt:'Røntgenbilde av brystkassen fra siden'}];

export const LAER = [
  {kort:'Gråtonene', tittel:'Hvitt er tett, svart er luft', html:`<p>Røntgenstråler går gjennom kroppen og treffer en plate bak. Det som stopper strålene, blir hvitt. Det som slipper dem gjennom, blir svart.</p>
    <p>Du ser en kant bare der to ulike tettheter møtes. Hjertet har en skarp kant fordi det ligger inntil luft. Blir lungen ved siden av full av væske, forsvinner kanten. Det kalles <b>silhuettegnet</b>.</p>`,
    funn:[{t:'<b>Luft</b> er svart: lungene.', m:[{e:[31,42,9,14]}]}, {t:'<b>Bløtvev og væske</b> er lysegrått: hjertet og leveren.', m:[{e:[62,60,8,7]}]}, {t:'<b>Bein</b> er nesten hvitt: ribbein, kragebein og virvler.', m:[{e:[31,18.5,13,3.5]}]}]},
  {kort:'Er bildet godt nok?', tittel:'Sjekk bildet før du tolker det', html:`<p>Et dårlig bilde kan se ut som sykdom. Bruk ti sekunder på dette først:</p>
    <ul><li><b>Rett person og side.</b> L på bildet betyr pasientens venstre. Du ser pasienten forfra, så høyre side er til venstre for deg.</li>
    <li><b>Dreining.</b> Virveltaggene skal ligge midt mellom de indre endene av kragebeina.</li>
    <li><b>Innpust.</b> Du bør kunne telle ni til ti bakre ribbein over mellomgulvet. Dårlig innpust gir stort hjerte og tette lunger som ikke er ekte.</li>
    <li><b>Retning.</b> PA (stråler bakfra) er best. På et AP-bilde, ofte tatt i sengen, ser hjertet større ut enn det er.</li></ul>`,
    funn:[{t:'Sidemerket <b>L</b>: pasientens venstre.', m:[{e:[87,7,5,5]}]}, {t:'De indre endene av kragebeina, like langt fra midten.', m:[{e:[45,20,4,4]}, {e:[61,20,4,4]}]}]},
  {kort:'A: Luftveier', tittel:'A for luftveier', html:`<p>Gå alltid i samme rekkefølge: <b>A, B, C, D, E</b>. Da glemmer du ikke noe når ett funn roper høyt.</p>
    <p>Følg luftrøret ned. Det er et mørkt bånd midt i halsen, og kan ligge litt mot høyre nederst.</p>
    <ul><li><b>Dyttet bort</b> fra syk side: mye væske eller trykkpneumothorax.</li><li><b>Dratt mot</b> syk side: lungen har falt sammen (atelektase) eller er fjernet.</li></ul>`,
    funn:[{t:'<b>Luftrøret</b> (trachea), midtstilt.', m:[{e:[53,17,4,13]}]}, {t:'<b>Lungeportene</b> (hilus). Den venstre ligger ofte litt høyere enn den høyre.', m:[{e:[39.5,47,4,8]}, {e:[64,42,4,7]}]}]},
  {kort:'B: Lungene', tittel:'B for lungene (breathing)', html:`<p>Sammenlign høyre og venstre, felt for felt: øverst, midt på og nederst. Følg så lungekanten hele veien rundt.</p>
    <ul><li><b>For hvitt?</b> Tenk på væske, betennelse, sammenfall eller svulst.</li><li><b>For svart, uten kartegninger ytterst?</b> Tenk på pneumothorax.</li></ul>
    <div class="husk"><b>Steder der funn gjemmer seg</b>Lungetoppene, bak hjertet, under mellomgulvet og ved lungeportene. Se der én gang til.</div>`,
    funn:[{t:'Øvre felt på begge sider.', m:[{e:[32,25,10,8]}, {e:[72,25,10,8]}]}, {t:'Midtre felt på begge sider.', m:[{e:[29,43,10,8]}, {e:[76,43,10,8]}]}, {t:'Nedre felt på begge sider.', m:[{e:[27,60,10,8]}, {e:[82,60,8,8]}]}]},
  {kort:'C: Hjertet', tittel:'C for hjertet og karene (circulation)', html:`<p>Mål bredden av hjertet og bredden av brystkassen på det bredeste, på innsiden av ribbeina. På et PA-bilde av en voksen skal hjertet være <b>under halvparten</b>. Det kalles hjerte-thorax-ratio.</p>
    <p>Se etter en skarp hjertekant på begge sider. Er høyre hjertekant borte, sitter forandringen i midtlappen. Er venstre borte, sitter den i lingula.</p>`,
    funn:[{t:'<b>Hjertets bredde.</b>', m:[{l:[41,63,77,63]}]}, {t:'<b>Brystkassens bredde.</b> Her er hjertet litt under halvparten.', m:[{l:[15.5,70,92,70]}]}, {t:'<b>Aortabuen</b>, en liten kul øverst på venstre side.', m:[{e:[61,32,3.5,5]}]}]},
  {kort:'D: Mellomgulvet', tittel:'D for mellomgulvet (diaphragma)', html:`<p>Høyre side ligger vanligvis litt høyere enn den venstre, fordi leveren ligger under. Begge vinklene ytterst skal være spisse og svarte.</p>
    <ul><li><b>Avrundet vinkel</b> betyr oftest væske i lungehulen. Det må rundt 200 ml til før det synes forfra.</li><li><b>Luft under mellomgulvet</b> hos en stående pasient kan bety hull på magesekk eller tarm. Det haster.</li></ul>`,
    funn:[{t:'De spisse <b>costofrenikusvinklene</b> ytterst.', m:[{e:[16,74,4,5]}, {e:[92,74,4,5]}]}, {t:'<b>Luft i magesekken</b> under venstre mellomgulv er normalt.', m:[{e:[70,77,5,4]}]}]},
  {kort:'E: Alt annet', tittel:'E for alt annet', html:`<p>Nå ser du på det du ikke lette etter:</p>
    <ul><li><b>Skjelettet:</b> følg hvert ribbein, kragebein og skulderblad etter brudd og flekker.</li><li><b>Bløtvevet:</b> luft under huden, bryster, halsen.</li><li><b>Utstyr:</b> tuber, sonder, sentrale katetre og pacemaker. Ligger spissen riktig?</li></ul>
    <p>Til slutt: finnes det et eldre bilde? Å sammenligne er ofte det nyttigste du kan gjøre.</p>
    <div class="husk"><b>Slik svarer du</b>«PA-bilde av voksen, god kvalitet. Midtstilt trachea, klare lunger, normalt stort hjerte, frie sinus. Ingen brudd. Konklusjon: normalt.»</div>`, funn:[]},
  {kort:'Brudd', tittel:'Skjelettbilder: alltid to plan', html:`<p>Et brudd kan være usynlig fra én side. Derfor tas skjelettbilder <b>forfra og fra siden</b>, og med leddet over og under.</p>
    <ul><li><b>Følg kanten</b> av hvert bein med blikket. Et hakk eller en strek er mistenkelig.</li><li><b>Hvor er bruddet?</b> Bein, ende eller skaft, og går det inn i leddet?</li><li><b>Står det skjevt?</b> Beskriv hvor den ytre delen har flyttet seg i forhold til den indre.</li><li><b>Bløtvevet:</b> hevelse viser hvor du skal lete.</li></ul>`, bilde:[{src:'handledd', alt:'Røntgenbilde av et håndledd med brudd, forfra og fra siden'}],
    funn:[{t:'<b>Forfra:</b> du ser at spolebeinet er brukket nær håndleddet.', m:[{e:[31,47,10,9]}]}, {t:'<b>Fra siden:</b> først her ser du at bruddet står skjevt bakover.', m:[{e:[76,47,9,9]}]}]},
];

// Navn på det normale bildet (Utforsk)
export const NAVN = [
  [ {n:'Luftrøret', la:'Trachea', p:[53,14]}, {n:'Høyre kragebein', la:'Clavicula dextra', p:[31,18]}, {n:'Høyre lunge', la:'Pulmo dexter', p:[28,40]}, {n:'Venstre lunge', la:'Pulmo sinister', p:[79,42]},
    {n:'Aortabuen', la:'Arcus aortae', p:[61,31]}, {n:'Høyre lungeport', la:'Hilum pulmonis dextri', p:[39.5,46]}, {n:'Høyre forkammer', la:'Atrium dextrum', p:[43,58]}, {n:'Venstre hjertekammer', la:'Ventriculus sinister', p:[71,62]},
    {n:'Høyre mellomgulvskuppel', la:'Diaphragma', p:[30,69]}, {n:'Magesekken med luft', la:'Gaster', p:[70,77]}, {n:'Venstre costofrenikusvinkel', la:'Recessus costodiaphragmaticus', p:[92,74]} ],
  [ {n:'Brystbeinet', la:'Sternum', p:[25,45]}, {n:'Rommet bak brystbeinet', la:'Spatium retrosternale', p:[35,40]}, {n:'Hjertet', la:'Cor', p:[40,60]}, {n:'Lungeportene', la:'Hila pulmonum', p:[56,46]}, {n:'Rommet bak hjertet', la:'Spatium retrocardiacum', p:[68,62]}, {n:'Virvelsøylen', la:'Columna vertebralis', p:[81,55]}, {n:'Mellomgulvet', la:'Diaphragma', p:[52,74]} ],
];

export const KASUS = [
  {id:'1', hvem:'Mann, 34 år', kort:'Plutselig tung pust', historie:'Han ble brått tungpustet, uten å ha skadet seg. Du hører nesten ingen pustelyd på høyre side.', bilder:[{src:'pneumothorax', alt:'Røntgen av brystkassen, mann 34 år'}],
    valg:['Trykkpneumothorax på høyre side','Lungebetennelse på høyre side','Normalt bilde','Pleuravæske på venstre side'],
    funn:[{t:'Høyre side er helt svart, <b>uten kartegninger</b> ut mot brystveggen.', m:[{e:[19,45,13,30]}]}, {t:'Den sammenfalte lungen ligger som en liten klump inn mot midten.', m:[{e:[38,56,7,14]}]}, {t:'Høyre mellomgulv er <b>presset ned</b>, et tegn på overtrykk.', m:[{e:[21,77,16,7]}]}],
    forklaring:'<p>Luft har kommet inn i lungehulen og slipper ikke ut igjen. Trykket stiger, og hjertet får mindre blod tilbake.</p><p>Har pasienten lavt blodtrykk eller er svært dårlig, skal luften tappes <b>uten å vente på røntgen</b>.</p>', kilde:BJR},
  {id:'2', hvem:'Mann, 64 år', kort:'Fire dager med hoste og tung pust', historie:'Røykt i mange år og jobber som sveiser. Har hatt tørrhoste, slapphet og stadig tyngre pust i fire dager.', bilder:[{src:'pneumoni', alt:'Røntgen av brystkassen, mann 64 år'}],
    valg:['Lungebetennelse i høyre lunge','Pneumothorax på høyre side','Lungeødem på begge sider','Normalt bilde'],
    funn:[{t:'En <b>tett, hvit fortetning</b> i midtre og nedre del av høyre lunge.', m:[{e:[26,65,13,17]}]}, {t:'Høyre hjertekant og høyre mellomgulv er visket ut. Det er <b>silhuettegnet</b>.', m:[{e:[36,79,9,10]}]}, {t:'Venstre lunge er luftholdig til sammenligning.', m:[{e:[77,45,9,20]}]}],
    forklaring:'<p>Alveolene er fulle av puss og væske i stedet for luft (konsolidering). Dyrkning viste pneumokokker. Artikkelen beskriver også mistanke om litt væske i lungehulen.</p><p>Bildet er av lavere kvalitet enn de andre, slik det ofte er når et bilde er sendt fra et annet sted.</p>', kilde:{hvem:'Peneva mfl., Frontiers in Medicine 2026', url:'https://doi.org/10.3389/fmed.2026.1864223', tittel:'Severe pneumococcal pneumonia', lisens:'CC BY 4.0', endret:'Utsnitt av figur 1, gjort om til gråtoner'}},
  {id:'3', hvem:'Kvinne, 76 år', kort:'Kjent brystkreft, tyngre pust', historie:'Hun har brystkreft med spredning og har blitt stadig tyngre i pusten. Det er dempet lyd når du banker på venstre side.', bilder:[{src:'vaeske', alt:'Røntgen av brystkassen, kvinne 76 år'}],
    valg:['Mye pleuravæske på venstre side','Venstre lunge har falt helt sammen','Pneumothorax på høyre side','Lungebetennelse i høyre lunge'],
    funn:[{t:'Hele venstre side er <b>jevnt hvit</b>, uten kartegninger.', m:[{e:[74,48,20,36]}]}, {t:'Luftrøret og hjertet er <b>skjøvet mot høyre</b>, bort fra den hvite siden.', m:[{e:[36,57,8,17]}]}],
    forklaring:'<p>En helt hvit side kan være væske eller en sammenfalt lunge. Se på midten: <b>væske dytter, sammenfall drar</b>. Her er midten dyttet bort.</p><p>Ultralyd bekrefter væsken og viser hvor det er trygt å tappe. Væsken undersøkes for kreftceller.</p>', kilde:BJR},
  {id:'4', hvem:'Mann, 55 år', kort:'Hjerteinfarkt og akutt tung pust', historie:'Han har hatt et stort hjerteinfarkt og er gjenopplivet. Bildet er tatt liggende i sengen.', bilder:[{src:'odem', alt:'Røntgen av brystkassen, mann 55 år, liggende'}],
    valg:['Lungeødem på grunn av hjertesvikt','Pneumothorax på begge sider','Normalt bilde','En svulst i venstre lunge'],
    funn:[{t:'Tåkete fortetninger på <b>begge sider</b>, tettest inn mot lungeportene.', m:[{e:[32,46,11,20]}, {e:[74,48,12,22]}]}, {t:'Bred hjerteskygge. Husk at hjertet ser større ut på et liggende bilde.', m:[{e:[58,65,20,12]}]}, {t:'Ledninger og slanger fra overvåkingen. De ligger utenpå eller i pasienten og skal nevnes.', m:[{e:[47,28,4,24]}]}],
    forklaring:'<p>Venstre hjertekammer klarer ikke å pumpe unna. Trykket stiger bakover til lungene, og væske presses ut i vevet og alveolene.</p><p>Typiske tegn i rekkefølge: brede kar øverst, Kerley B-linjer nederst ytterst, så tåkete «flaggermusvinger» og væske i lungehulene.</p>', kilde:BJR},
  {id:'5', hvem:'Kvinne, 47 år', kort:'Tungpustet og hovne bein i to måneder', historie:'Hun blir tungpustet av nesten ingenting, må sove med hodet høyt, og har hevelse i hele kroppen.', bilder:[{src:'svikt', alt:'Røntgen av brystkassen, kvinne 47 år'}],
    valg:['Forstørret hjerte og væske i begge lungehuler','Pneumothorax på venstre side','Lungebetennelse i begge lungetoppene','Normalt bilde, dårlig innpust'],
    funn:[{t:'Hjertet fyller <b>langt over halvparten</b> av brystkassens bredde.', m:[{l:[23,57,89,57]}]}, {t:'På høyre side når væsken langt opp, og mellomgulvet er borte.', m:[{e:[25,52,11,8]}]}, {t:'Venstre costofrenikusvinkel er også <b>avrundet</b>.', m:[{e:[89,63,5,7]}]}],
    forklaring:'<p>Stort hjerte og væske på begge sider passer med hjertesvikt. Væske på begge sider kommer oftest av hjertesvikt, mens væske på bare én side oftere må undersøkes for infeksjon eller kreft.</p><p>Neste undersøkelse er ultralyd av hjertet.</p>', kilde:{hvem:'Lage og Gutierrez, Arq Bras Cardiol 2017', url:'https://doi.org/10.5935/abc.20170106', tittel:'Case 3/2017', lisens:'CC BY 4.0'}},
  {id:'6', hvem:'Kvinne, 25 år', kort:'Undersøkelse av lungene', historie:'Bildet er tatt som del av en undersøkelse av lungene. Gå gjennom A til E før du svarer.', bilder:[{src:'normal2', alt:'Røntgen av brystkassen, 25 år'}],
    valg:['Ingen sikre funn','Fri luft under mellomgulvet','Pleuravæske på høyre side','Forstørret hjerte'],
    funn:[{t:'Den svarte stripen under venstre mellomgulv er <b>luft i magesekken</b>, og er normal.', m:[{e:[71,64.5,13,4]}]}, {t:'Vinklene er spisse, og lungene har kartegninger helt ut.', m:[{e:[4,70,5,6]}, {e:[92,69,5,6]}]}],
    forklaring:'<p>Luften i magesekken har en rett nedre kant, der den møter væsken i magen. Fri luft i buken legger seg derimot som en tynn halvmåne <b>rett under</b> mellomgulvet, og sees best på høyre side, over leveren.</p><p>Å si at noe er normalt er vanskelig. Derfor trenger du en fast rekkefølge.</p>', kilde:LIDC},
  {id:'7', hvem:'Kvinne, 44 år', kort:'Undersøkelse av lungene', historie:'Bildet er tatt som del av en undersøkelse av lungene. Sammenlign høyre og venstre side.', bilder:[{src:'svulst', alt:'Røntgen av brystkassen, kvinne 44 år'}],
    valg:['En rund fortetning ved høyre lungeport','Pneumothorax på venstre side','Lungeødem på begge sider','Ingen sikre funn'],
    funn:[{t:'En <b>rund, tett skygge</b> i høyre lunge, like utenfor lungeporten. Den finnes ikke på den andre siden.', m:[{e:[36.5,48,7,7]}]}, {t:'Brystene gir en jevn, lysere skygge nederst på begge sider. Det er normalt.', m:[{e:[17,70,13,9]}, {e:[85,70,12,9]}]}],
    forklaring:'<p>En rund fortetning over 3 cm kalles en oppfylling, under 3 cm en nodul. Den kan være kreft til det motsatte er vist, men også infeksjon eller en godartet svulst.</p><p>Neste steg er CT av brystkassen, og å lete etter gamle bilder.</p>', kilde:LIDC},
  {id:'8', hvem:'Mann, 48 år', kort:'Falt og tok seg for med hånden', historie:'Håndleddet er hovent og skjevt, og det gjør vondt å bevege det. Den lille pilen sto på bildet i artikkelen det kommer fra.', bilder:[{src:'handledd', alt:'Røntgen av håndleddet forfra og fra siden'}],
    valg:['Brudd nederst i spolebeinet (Colles-brudd)','Brudd i båtbeinet','Brudd midt på underarmen','Leddet er ute av stilling, uten brudd'],
    funn:[{t:'Bruddet går tvers over <b>spolebeinet</b>, et par centimeter fra leddet.', m:[{e:[31,49,10,8]}]}, {t:'Fra siden ser du at den ytre delen er vippet <b>bakover</b>, mot håndbaken.', m:[{e:[73,46,8,8]}]}, {t:'Et løst beinstykke på håndflatesiden.', m:[{e:[84,49,4,4]}]}],
    forklaring:'<p>Colles-brudd er vippet mot håndbaken og kommer av fall på strak hånd. Er det vippet mot håndflaten, kalles det Smith-brudd.</p><p>Undersøk alltid følelse, bevegelse og sirkulasjon i fingrene. Nervus medianus ligger like ved.</p>', kilde:{hvem:'Yasukochi mfl., Cureus 2026', url:'https://doi.org/10.7759/cureus.108058', tittel:'Distal radius fracture', lisens:'CC BY 4.0', endret:'Utsnitt av figur 1, gjort om til gråtoner'}},
  {id:'9', hvem:'Kvinne, 73 år', kort:'Falt hjemme, klarer ikke å gå', historie:'Hun snublet på gulvet. Nå har hun vondt i høyre hofte og klarer ikke å stå på beinet.', bilder:[{src:'hofte', alt:'Røntgen av høyre hofte forfra'}],
    valg:['Brudd i lårhalsen','Brudd midt på lårbeinet','Hofteleddet er ute av stilling','Slitasje i hofteleddet, uten brudd'],
    funn:[{t:'Lårhalsen er <b>brutt</b>. Lårhodet ligger igjen i hofteskålen.', m:[{e:[51,49,8,8]}]}, {t:'Resten av lårbeinet har glidd <b>oppover og dreid utover</b>, så den store knuten står høyt.', m:[{e:[38,52,6,8]}]}],
    forklaring:'<p>Derfor er beinet ofte kortere og fotspissen peker utover når du ser på pasienten.</p><p>Blodet til lårhodet går langs lårhalsen. Når bruddet har flyttet seg, kan lårhodet dø, og eldre får derfor ofte protese. Pasienten bør opereres raskt.</p>', kilde:{hvem:'Adenikinju mfl., Case Rep Orthop 2019', url:'https://doi.org/10.1155/2019/7328526', tittel:'Displaced femoral neck fracture', lisens:'CC BY 4.0', endret:'Gjort om til gråtoner'}},
  {id:'10', hvem:'Mann, 49 år', kort:'Vondt i magen og oppblåst', historie:'Han har hatt magesmerter og stadig mer oppblåst mage. Bildet er tatt mens han står.', bilder:[{src:'ileus', alt:'Røntgen av magen, stående'}],
    valg:['Hinder i tynntarmen','Hinder i tykktarmen','Fri luft i buken','Normal tarmluft'],
    funn:[{t:'<b>Vide tarmslynger</b> midt i buken.', m:[{e:[69,46,17,12]}]}, {t:'<b>Tynne streker tvers over hele tarmen</b>. Det er foldene i tynntarmen.', m:[{e:[66,39,12,4.5]}]}, {t:'<b>Rette væskespeil</b>: luft over, væske under.', m:[{e:[27,66,14,7]}, {e:[63,55,10,4]}]}],
    forklaring:'<p>Tynntarmen ligger sentralt og har folder på tvers av hele tarmen. Tykktarmen ligger ytterst, og foldene går bare delvis over.</p><p>Tommelfingerregel for hva som er for vidt: <b>3–6–9</b>. Tynntarm over 3 cm, tykktarm over 6 cm, blindtarm over 9 cm. Neste steg er CT, som viser hvor hinderet er. Her var årsaken trange partier etter tuberkulose i tarmen.</p>', kilde:{hvem:'Hatgoankar mfl., Cureus 2024', url:'https://doi.org/10.7759/cureus.51836', tittel:'Small bowel obstruction', lisens:'CC BY 4.0'}},
];
