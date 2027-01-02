"""Fordøyelsen: fra svelget til endetarmen, leveren med segmenter, galleveiene og bukspyttkjertelen. Formene er fra Z-Anatomy.
Veien maten går (til matens-reise.html), slimhinnefoldene og de tre utsnittene (tarmtotten, mageveggen og leverlappen) er tegnet for dette prosjektet."""
import os, sys, json, numpy as np
from .form import EGEN
O = []; EKSTRA = {}
def d(id, no, la, region, sub, kind, z, f, p, x='', alt=(), **kw): O.append(dict(id=id, no=no, la=la, region=region, sub=sub, kind=kind, z=z if isinstance(z, list) else [z], f=f, p=p, x=x, alt=list(alt), mid=True, **{**({'valg': EGEN} if kw.pop('egen', region in ('totter', 'vegg', 'lapp')) else {}), **kw}))
R = 'vei'; S = 'Svelg og spiserør'; F = [.3, .08, 1]; E = lambda n: 'egen:'+n
d('svelget', 'Svelget', 'Pharynx', R, S, 'svelg', E('svelget'), 'Her krysser luft og mat hverandre. Muskler klemmer maten nedover.', 'Bak nesen, munnen og strupehodet.', 'Svelging starter viljestyrt og fortsetter som en refleks i den forlengede marg (n. IX og X).', ['pharynx', 'farynks'], fra=[.9, .1, .4])
d('spiseroret', 'Spiserøret', 'Oesophagus', R, S, 'spiseror', 'Oesophagus', 'Skyver maten ned med bølger (peristaltikk) på 5 til 10 sekunder.', 'Bak luftrøret, gjennom mellomgulvet ved T10, til magesekken. Omtrent 25 cm.', 'Øvre tredel har tverrstripet muskel, nedre tredel glatt. Sur refluks over tid kan gi Barretts slimhinne og kreft.', ['oesophagus', 'øsofagus'], fra=[.7, .1, .7], mikro=[['spiseror', 'flerlaget plateepitel']])
S = 'Magesekken'; M = [['magesekk', 'kjertlene i magesekken']]; V = dict(snitt={'apen': None})
for a in [('cardia', 'Magemunnen', 'Cardia', 'mage1', 'Her kommer maten inn. Den nedre lukkemuskelen hindrer syre i å gå opp.', 'Der spiserøret møter magesekken.', 'Er den slapp, får du halsbrann.'),
 ('fundus', 'Magesekkens topp', 'Fundus gastricus', 'mage2', 'Gir plass til maten. Samler også luft.', 'Kuppelen over magemunnen, under venstre mellomgulv.', 'Luften her ses på røntgen.'),
 ('corpus', 'Magesekkens hoveddel', 'Corpus gastricum', 'mage3', 'Lager saltsyre og pepsinogen, og elter maten.', 'Den store midtre delen.', 'Parietalcellene lager også intrinsic factor, som trengs for å ta opp vitamin B12.'),
 ('antrum', 'Nedre del av magesekken', 'Antrum pyloricum', 'mage4', 'Maler maten til en tynn grøt (chymus). G-cellene her lager gastrin.', 'Den nederste delen, mot høyre.', 'Bakterien Helicobacter pylori sitter gjerne her og er en vanlig årsak til magesår.'),
 ('pylorus', 'Portneren', 'Pylorus', 'mage5', 'Lukkemuskel som slipper ut litt chymus om gangen.', 'Mellom magesekken og tolvfingertarmen, i høyde med L1.', 'Hos spedbarn kan muskelen bli for tykk. Da brekker barnet seg i sprut etter måltidet.')]:
    d(a[0], a[1], a[2], R, S, a[3], E(a[0]), a[4], a[5], a[6], [a[2].split()[0]], snitt={'apen': [E(a[0]+'-apen')]}, mikro=M if a[0] == 'corpus' else [], fra=[.2, .1, 1], egen=True)
d('magefolder', 'Slimhinnefoldene', 'Plicae gastricae (rugae)', R, S, 'folder', E('folder'), 'Folder som glatter seg ut når magesekken fylles. Fra en halv desiliter til over én liter.', 'Innsiden av magesekken.', 'Slimet og bikarbonatet på overflaten verner mot syren. Betennelsesdempende medisiner (NSAIDs) svekker dette vernet.', ['rugae'], fra=[.2, .1, 1], egen=True)
S = 'Tynntarmen'
d('duodenum', 'Tolvfingertarmen', 'Duodenum', R, S, 'tynn1', E('duodenum'), 'Her blandes maten med galle og bukspytt. Det meste av fordøyelsen starter her.', 'En C rundt hodet på bukspyttkjertelen. 25 til 30 cm.', 'Jern og kalsium tas opp her. Øverste del er et vanlig sted for sår.', ['duodenum'], mikro=[['duodenum', 'Brunners kjertler']], fra=[.15, .05, 1])
d('jejunum', 'Øvre del av tynntarmen', 'Jejunum', R, S, 'tynn2', E('jejunum'), 'Tar opp det meste av karbohydratene, proteinene og fettet.', 'Mest øverst til venstre i buken. Omtrent to femdeler av tynntarmen.', 'Har høye totter og mange folder.', ['jejunum'], mikro=[['tynntarm', 'totter og krypter']], fra=[.1, .05, 1])
d('ileum', 'Nedre del av tynntarmen', 'Ileum', R, S, 'tynn3', E('ileum'), 'Tar opp vitamin B12 og gallesalter.', 'Mest nederst til høyre i buken, til tykktarmen.', 'Har mye lymfevev (Peyers plakk). Crohns sykdom rammer oftest den siste delen.', ['ileum'], fra=[.1, .05, 1])
S = 'Tykktarmen'; T = [['tykktarm', 'krypter med begerceller']]
d('caecum', 'Blindtarmen', 'Caecum', R, S, 'tykk1', E('caecum'), 'Starten på tykktarmen. En klaff (valva ileocaecalis) hindrer tilbakestrøm.', 'Nederst til høyre i buken.', 'Det vi til daglig kaller blindtarmbetennelse, sitter i vedhenget.', ['coecum'], fra=[-.3, .05, 1])
d('appendix', 'Blindtarmsvedhenget', 'Appendix vermiformis', R, S, 'tykk2', 'Vermiform appendix', 'Inneholder lymfevev og gode bakterier.', 'Henger fra blindtarmen.', 'Ved betennelse (appendisitt) starter smerten ofte rundt navlen og flytter seg til McBurneys punkt nede til høyre.', ['appendiks'], fra=[-.3, .05, 1])
d('colon-ascendens', 'Oppadstigende tykktarm', 'Colon ascendens', R, S, 'tykk3', E('asc'), 'Suger opp vann og salter.', 'Høyre side av buken, opp til leveren.', 'Ligger retroperitonealt. Blod fra a. mesenterica superior.', ['colon ascendens'], mikro=T, fra=[-.3, .05, 1])
d('colon-transversum', 'Tverrgående tykktarm', 'Colon transversum', R, S, 'tykk4', 'Transverse colon', 'Suger opp vann. Bakterier lager vitamin K og gass.', 'Tvers over buken, under magesekken.', 'Nær miltbøyningen skifter blodforsyningen fra a. mesenterica superior til inferior. Området er utsatt ved lavt blodtrykk.', ['colon transversum'], fra=F)
d('colon-descendens', 'Nedadstigende tykktarm', 'Colon descendens', R, S, 'tykk3', E('desc'), 'Gjør innholdet fastere.', 'Venstre side av buken.', 'Ligger retroperitonealt.', ['colon descendens'], fra=[.4, .05, 1])
d('sigmoideum', 'S-tarmen', 'Colon sigmoideum', R, S, 'tykk4', E('sigm'), 'Lagrer avføringen før den går til endetarmen.', 'Nederst til venstre i buken.', 'Små utposninger (divertikler) er vanligst her og kan bli betent.', ['colon sigmoideum', 'sigmoideum'], fra=[.3, .05, 1])
d('rectum', 'Endetarmen', 'Rectum', R, S, 'tykk5', E('rect'), 'Når den fylles, kjenner du at du må på do.', 'I bekkenet, foran korsbeinet. 12 til 15 cm.', 'Veggen strekkes, og den indre lukkemuskelen slapper av av seg selv.', ['rektum', 'rectum'], fra=[.9, .05, .5])
d('analkanalen', 'Analkanalen', 'Canalis analis', R, S, 'tykk1', E('anal'), 'Har to lukkemuskler. Den indre styres av seg selv, den ytre styrer du.', 'De siste 3 til 4 centimeterne.', 'Over linea dentata er slimhinnen uten smertesans, under den gjør det vondt. Derfor er ytre hemoroider vonde og indre ofte ikke.', ['canalis analis'], fra=[.9, .05, .5])
R = 'kjertler'; S = 'Leverens segmenter'; G = [.15, .05, 1]
SEG = [('I', 'Posterior segment of liver (I)', 'Lobus caudatus', 'Bakerst, mot nedre hulvene. Tømmer blodet rett i hulvenen.'), ('II', 'Left posterior lateral segment of liver (II)', 'Segmentum posterius laterale sinistrum', 'Øverst og ytterst til venstre.'), ('III', 'Left anterior lateral segment of liver (III)', 'Segmentum anterius laterale sinistrum', 'Nederst og ytterst til venstre.'), ('IV', 'Left medial segment of liver (IV)', 'Segmentum mediale sinistrum', 'I midten, mellom falciformbåndet og galleblæren. Lobus quadratus er den nedre delen.'), ('V', 'Anterior medial segment of liver (V)', 'Segmentum anterius mediale dextrum', 'Foran og nederst, ved galleblæren.'), ('VI', 'Anterior lateral segment of liver (VI)', 'Segmentum anterius laterale dextrum', 'Nederst og ytterst til høyre.'), ('VII', 'Posterior lateral segment of liver (VII)', 'Segmentum posterius laterale dextrum', 'Øverst og bakerst til høyre.'), ('VIII', 'Posterior medial segment of liver (VIII)', 'Segmentum posterius mediale dextrum', 'Øverst i høyre lapp, under mellomgulvet.')]
for i, (r, z, la, p) in enumerate(SEG): d('lever-'+r.lower(), f'Leversegment {r}', f'{la} ({r})', R, S, f'lever{i+1}', z, ['Leveren lager galle, renser blodet, lagrer sukker og lager proteiner som albumin.', 'Hvert segment har egen gren av portåren, leverarterien og gallegangen.'][i > 0], p, 'Fordi segmentene er selvstendige, kan kirurgen fjerne ett uten å skade resten. Leveren vokser ut igjen.' if i < 2 else '', [f'segment {r}'] + (['lobus caudatus'] if r == 'I' else []), mikro=[['lever', 'leverlapper']] if i == 0 else [], fra=[.1, -.4, -1] if r == 'I' else [-.2, .1, 1])
S = 'Galleveiene'
d('galleblaeren', 'Galleblæren', 'Vesica biliaris (fellea)', R, S, 'galle', 'Gallbladder', 'Lagrer galle og gjør den sterkere. Trekker seg sammen når det kommer fett i tolvfingertarmen (hormonet CCK).', 'Under leveren, ved segment IV og V.', 'Gallestein som kiler seg fast, gir takvise smerter under høyre ribbeinsbue etter fet mat.', ['vesica fellea', 'galleblære'], fra=[-.2, -.4, 1])
d('gallegangen', 'Gallegangen', 'Ductus hepaticus et choledochus', R, S, 'galle2', E('gallegang'), 'Fører galle fra leveren og galleblæren til tolvfingertarmen.', 'Ned bak tolvfingertarmen og gjennom hodet på bukspyttkjertelen.', 'Stopper den til, blir huden gul, urinen mørk og avføringen lys.', ['ductus choledochus'], fra=G, egen=True)
S = 'Bukspyttkjertelen'; P = [['pankreas', 'kjertelvev og Langerhanske øyer']]
d('pancreas-hode', 'Hodet på bukspyttkjertelen', 'Caput pancreatis', R, S, 'pank1', E('hode'), 'Lager bukspytt med enzymer som bryter ned fett, protein og stivelse.', 'Inne i buen til tolvfingertarmen.', 'Kreft her klemmer ofte på gallegangen og gir gulsott uten smerter.', ['caput pancreatis'], mikro=P, fra=G, egen=True)
d('pancreas-kropp', 'Kroppen på bukspyttkjertelen', 'Corpus pancreatis', R, S, 'pank2', E('kropp'), 'Lager både bukspytt og hormoner.', 'Tvers over virvelsøylen, bak magesekken.', 'Betennelse (pankreatitt) gir beltesmerter. Gallestein og alkohol er de vanligste årsakene.', ['corpus pancreatis'], fra=G, egen=True)
d('pancreas-hale', 'Halen på bukspyttkjertelen', 'Cauda pancreatis', R, S, 'pank3', E('hale'), 'Har flest Langerhanske øyer, som lager insulin og glukagon.', 'Strekker seg mot milten.', '', ['cauda pancreatis'], fra=G, egen=True)
d('bukspyttgangen', 'Bukspyttgangen', 'Ductus pancreaticus', R, S, 'gang', E('pgang'), 'Fører bukspyttet til tolvfingertarmen.', 'Gjennom hele kjertelen. Munner ut sammen med gallegangen i papilla Vateri.', 'Enzymene er inaktive til de når tarmen. Der slår enteropeptidase på trypsin.', ['ductus pancreaticus'], fra=G, egen=True)
R = 'totter'; S = 'Tarmveggen nært'
def t(id, no, la, kind, f, p, x='', alt=(), fra=(.3, .25, 1), **k): d(id, no, la, R, S, kind, E(id), f, p, x, alt, fra=list(fra), **k)
t('tarmtotter', 'Tarmtottene', 'Villi intestinales', 'epitel', 'Gjør overflaten mange ganger større. Cellene har i tillegg mikrovilli (børstesømmen), der de siste enzymene sitter.', 'Innsiden av tynntarmen.', 'Ved cøliaki ødelegger gluten tottene, og næringen blir ikke tatt opp.', ['villi', 'enterocytter'], mikro=[['tynntarm', 'totter i mikroskopet']])
t('begerceller', 'Begerceller', 'Exocrinocyti caliciformes', 'slim', 'Lager slim som gjør overflaten glatt.', 'Mellom enterocyttene. Flere jo lenger ned i tarmen du kommer.')
t('tottens-kapillarer', 'Tottens kapillærer', 'Rete capillare villi', 'arterie', 'Tar opp sukker og aminosyrer og sender dem til leveren med portåren.', 'Under epitelet i hver totte.')
t('lymfekapillar', 'Tottens lymfekar', 'Vas lymphaticum centrale (lacteal)', 'lymfe', 'Tar opp fett, pakket i kylomikroner.', 'I midten av hver totte.', 'Fettet går utenom leveren, gjennom brystlymfegangen og rett til blodet.', ['lacteal', 'chylkar'])
t('krypter', 'Kryptene', 'Glandulae intestinales (Lieberkühn)', 'krypt', 'Stamceller her fornyer hele overflaten på 3 til 5 dager. Panethceller i bunnen dreper bakterier.', 'Mellom tottene.', '', ['lieberkühns krypter'])
t('submucosa', 'Det løse laget under slimhinnen', 'Tela submucosa', 'sub', 'Bindevev med større årer, lymfe og nerver (Meissners plexus).', 'Under slimhinnen.', '', ['submucosa'])
t('ringmuskel', 'Ringmuskelen', 'Tunica muscularis, stratum circulare', 'muskel1', 'Snører tarmen sammen og blander innholdet.', 'Den indre muskelen.', '', ['sirkulære muskellag'])
t('auerbach', 'Nervenettet i tarmveggen', 'Plexus myentericus (Auerbach)', 'nerve', 'Styrer bevegelsene i tarmen, også uten hjelp fra hjernen.', 'Mellom de to muskellagene.', 'Mangler cellene fra fødselen av, blir tarmen stående sammensnørt (Hirschsprungs sykdom).', ['auerbachs plexus', 'plexus myentericus'])
t('lengdemuskel', 'Lengdemuskelen', 'Tunica muscularis, stratum longitudinale', 'muskel2', 'Forkorter tarmen og skyver innholdet videre.', 'Den ytre muskelen.')
t('serosa', 'Bukhinnen på tarmen', 'Tunica serosa', 'serosa', 'En glatt hinne som lar tarmene gli mot hverandre.', 'Ytterst.')
R = 'vegg'; S = 'Mageveggen nært'
t('overflateceller', 'Overflatecellene', 'Epitheliocyti superficiales', 'slim', 'Lager slim og bikarbonat som verner mot syren.', 'På overflaten og ned i gropene.', mikro=M)
t('halsceller', 'Slimceller i halsen', 'Mucocyti cervicales', 'hals', 'Lager slim. Stamcellene ligger også her.', 'Øverst i kjertelen.')
t('parietalceller', 'Parietalceller', 'Exocrinocyti parietales', 'parietal', 'Lager saltsyre og intrinsic factor.', 'Mest i den midtre delen av kjertelen.', 'Protonpumpehemmere (omeprazol) stopper syrepumpen her. Uten intrinsic factor får man B12-mangel (pernisiøs anemi).', ['parietalcelle'])
t('hovedceller', 'Hovedceller', 'Exocrinocyti principales', 'hoved', 'Lager pepsinogen, som syren gjør om til pepsin. Pepsin bryter ned protein.', 'Nederst i kjertelen.')
t('endokrine-celler', 'Hormonceller', 'Endocrinocyti gastrici', 'endokrin', 'G-celler lager gastrin, ECL-celler lager histamin og D-celler lager somatostatin. Gastrin og histamin øker syren, somatostatin bremser.', 'Spredt nederst i kjertlene.', '', ['g-celler', 'ecl-celler'])
t('muscularis-mucosae', 'Slimhinnens egen muskel', 'Lamina muscularis mucosae', 'muskel1', 'Et tynt lag glatt muskel som rører på slimhinnen.', 'Under kjertlene.')
t('magemuskel', 'Magesekkens tre muskellag', 'Tunica muscularis gastrica', 'muskel2', 'Skrått, ringformet og langsgående lag elter maten.', 'Under submucosa.', 'Magesekken er det eneste stedet i fordøyelseskanalen med tre lag.')
R = 'lapp'; S = 'Leverlappen nært'; k = dict(fra=(.15, .75, 1))
t('leverceller', 'Leverceller', 'Hepatocyti', 'lever1', 'Lager galle, proteiner og urea, lagrer glykogen og bryter ned medisiner og alkohol.', 'I plater som stråler ut fra midten.', 'Cellene nærmest sentralvenen får minst oksygen og skades først av paracetamol i for høy dose.', ['hepatocytter'], mikro=[['lever', 'leveren i mikroskopet']], **k)
t('sentralvenen', 'Sentralvenen', 'Vena centralis', 'vene', 'Samler blodet fra lappen og fører det mot levervenene.', 'Midt i leverlappen.', **k)
t('portvenegren', 'Gren av portåren', 'Vena interlobularis', 'portvene', 'Fører næringsrikt blod fra tarmen. Gir tre firedeler av blodet til leveren.', 'I hvert hjørne av lappen (portatriaden).', '', ['vena portae'], **k)
t('leverarteriegren', 'Gren av leverarterien', 'Arteria interlobularis', 'arterie', 'Fører oksygenrikt blod.', 'I hvert hjørne av lappen.', **k)
t('gallegang-liten', 'Liten gallegang', 'Ductus interlobularis bilifer', 'galle', 'Samler gallen. Den renner motsatt vei av blodet.', 'I hvert hjørne av lappen.', **k)
t('sinusoider', 'Sinusoidene', 'Vasa sinusoidea', 'sinus', 'Vide kapillærer der blodet renner sakte mellom levercellene, fra hjørnene og inn til midten.', 'Mellom platene med leverceller.', 'Ved skrumplever (cirrhose) tetter arrvev disse, og trykket i portåren stiger.', **k)
t('kupfferceller', 'Kupfferceller', 'Macrophagocyti stellati', 'kupffer', 'Makrofager som spiser bakterier og gamle røde blodceller.', 'På veggen i sinusoidene.', **k)
GRUPPER = {
 'Magesekken': dict(la='Gaster (ventriculus)', om='Lagrer maten, dreper mikrober med syre og starter nedbrytningen av protein.', felt=[['pH', '1,5 til 3,5'], ['Tid', '2 til 5 timer'], ['Blodforsyning', 'Grener fra truncus coeliacus'], ['Nerve', 'N. vagus øker syre og bevegelse']]),
 'Tynntarmen': dict(la='Intestinum tenue', om='Her tas nesten all næring opp. Lengden er 3 til 5 meter i levende live, og lengre når musklene er slappe.', felt=[['Tid', '3 til 5 timer'], ['Blodforsyning', 'A. mesenterica superior'], ['Overflate', 'Omtrent 30 m²']]),
 'Tykktarmen': dict(la='Intestinum crassum', om='Tar opp vann og salter. Billioner av bakterier bryter ned fiber og lager vitamin K.', felt=[['Lengde', 'Omtrent 1,5 meter'], ['Tid', '12 til 48 timer'], ['Kjennetegn', 'Tre muskelbånd (taeniae), poser (haustra) og små fettvedheng']]),
 'Leverens segmenter': dict(la='Segmenta hepatis (Couinaud)', om='Åtte selvstendige deler, nummerert med klokka sett forfra. Leveren får 70 til 75 prosent av blodet fra portåren.', felt=[]),
 'Galleveiene': dict(la='Ductus biliferi', om='Gallen gjør fettet til små dråper, så enzymene kommer til. 95 prosent av gallesaltene tas opp igjen i ileum.', felt=[]),
 'Bukspyttkjertelen': dict(la='Pancreas', om='Både en fordøyelseskjertel og en hormonkjertel. Bukspyttet er basisk og nøytraliserer syren fra magesekken.', felt=[['Enzymer', 'Lipase (fett), amylase (stivelse), trypsin og kymotrypsin (protein)'], ['Mengde', 'Omtrent 1,5 liter i døgnet']]),
 'Tarmveggen nært': dict(la='Paries intestini tenuis', om='Et lite stykke av tynntarmen, sterkt forstørret. Veggen har fire lag: slimhinne, submucosa, muskel og bukhinne.', felt=[]),
 'Mageveggen nært': dict(la='Glandula gastrica propria', om='Tre kjertler fra den midtre delen av magesekken, åpnet så du ser cellene.', felt=[['Syren', 'Stimuleres av gastrin, histamin og acetylkolin']]),
 'Leverlappen nært': dict(la='Lobulus hepaticus', om='Leveren består av omtrent én million slike sekskantede lapper, 1 til 2 mm brede. Blodet renner inn mot midten, gallen renner utover.', felt=[]),
}
STD = dict(tett=6e5, minst=1500, mest=14000, steg=3e-5)
PYNT = [dict(z=['Free taenia', 'Omental taenia'], kind='taenia', region='vei', valg=dict(mest=9000)), dict(z=['egen:tenner'], kind='tann', region='munn'), dict(z=['Tongue'], kind='tunge', region='munn'), dict(z=['egen:hode'], kind='hud', region='munn', valg=dict(mest=9000))]
def midt(v, f, start, n=40, ring=None):
    """Midtlinje i et rør: ringer med lik avstand langs flaten fra startpunktet."""
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import dijkstra, connected_components; from nettverktoy import sveis
    v, f = sveis(v, f, 1e-5); a = np.r_[f[:, 0], f[:, 1], f[:, 2]]; b = np.r_[f[:, 1], f[:, 2], f[:, 0]]; G = coo_matrix((np.linalg.norm(v[a]-v[b], axis=1)+1e-9, (a, b)), (len(v),)*2).tocsr(); c = connected_components(G, False)[1]; stor = np.bincount(c).argmax(); i = np.where(c == stor)[0]
    s = i[np.linalg.norm(v[i]-start, axis=1).argsort()[:25]]; D = dijkstra(G, False, s, min_only=True); D = np.where(np.isfinite(D), D, 0); D[c != stor] = -1; k = np.linspace(0, D.max(), n+1); return v, f, D, np.array([v[(D >= k[j]) & (D <= k[j+1])].mean(0) for j in range(n)])
def egne(D):
    from .form import kurve, jevn, ror, kule, slaa, dreid, prisme, plate2, enhet, klipp, tett_hull
    from nettpakke import les; from nettverktoy import sveis, del_opp, glatt; from scipy.spatial import cKDTree
    U = {}; L = D['__lin__']; rot = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); js = json.load(open(rot+'/organs.json'))['filer']; rng = np.random.default_rng(6)
    pk = {**les(f"{rot}/{js['bekken']['fil']}", js['bekken']['nett']), **les(f"{rot}/{js['hals']['fil']}", js['hals']['nett']), **les(f"{rot}/{js['buk']['fil']}", js['buk']['nett'])}; ut = lambda k, m: U.__setitem__('egen:'+k, m)
    for a, b in (('svelget', 'svelget'), ('desc', 'nedadstigende-kolon'), ('sigm', 'sigmoideum'), ('rect', 'endetarmen'), ('anal', 'analkanalen'), ('duodenum', 'tolvfingertarmen')): ut(a, pk[b][:2])
    def del_(v, f, mask): g = f[mask]; u, h = np.unique(g, return_inverse=True); return v[u], h.reshape(-1, 3)
    ut('tenner', slaa([D[f'{a} {b}.{s}'] for a in ('Upper', 'Lower') for b in ('medial incisor', 'lateral incisor', 'canine', 'first premolar', 'second premolar', 'first molar tooth', 'second molar tooth') for s in 'lr']))
    ut('hode', slaa([D[k] for k in D if k.startswith('HUD:') and len(D[k][0]) and D[k][0][:, 1].min() > 1.44 and 'air' not in k and 'lash' not in k and 'brow' not in k]))
    v, f = D['Ascending colon']; y = v[f].mean(1)[:, 1]; ut('caecum', del_(v, f, y < .965)); ut('asc', del_(v, f, y >= .965))
    jl = jevn(L['Jejunum'][0], .002); duo = pk['tolvfingertarmen'][0]; v, f = D['Jejunum']; jl = jl if np.linalg.norm(jl[0]-[.032, 1.10, .03]) < np.linalg.norm(jl[-1]-[.032, 1.10, .03]) else jl[::-1]; nr = cKDTree(jl).query(v[f].mean(1))[1]; q = int(len(jl)*.4); ut('jejunum', del_(v, f, nr < q)); ut('ileum', del_(v, f, nr >= q))
    # ---------- Magesekken: fem deler, folder og åpen utgave ----------
    sv, sf = sveis(*D['Stomach'], 1e-5); oe = D['Oesophagus'][0]; oe_ned = oe[oe[:, 1] < oe[:, 1].min()+.004].mean(0); db = duo[:, 1] > duo[:, 1].max()-.016; py = sv[cKDTree(duo).query(sv)[0].argsort()[:60]].mean(0); print('cardia', oe_ned, 'pylorus', py)
    sv, sf = tett_hull(sv, sf, np.array([.030, 1.156, .061])); sv, sf = del_opp(sv, sf); 
    def myk(x, n, fl=None): # jevner et felt over flaten
        fl = sf if fl is None else fl; a, b = np.r_[fl[:, 0], fl[:, 1], fl[:, 2]], np.r_[fl[:, 1], fl[:, 2], fl[:, 0]]; d = np.bincount(a, minlength=len(x))+np.bincount(b, minlength=len(x))+1e-9
        for _ in range(n): x = .5*x+.5*(np.bincount(a, x[b], len(x))+np.bincount(b, x[a], len(x)))/d
        return x
    hv = np.linalg.norm(sv-[.032, 1.170, .064], axis=1); g3 = np.c_[tuple(myk(sv[:, j], 140) for j in range(3))]; q3 = np.clip((.050-hv)/.026, 0, 1)[:, None]; q3 = q3*q3*(3-2*q3); sv = glatt(sv, sf, 3)*(1-q3)+(g3+np.array([0, 0, .0012]))*q3; v2, _, dp, ml = midt(sv, sf, py, 26); print('lengde', dp.max())
    glatt_ = lambda m: np.array([np.average(m[max(0, i-2):i+3], axis=0) if 1 < i < len(m)-2 else m[i] for i in range(len(m))])
    vd = myk(dp[cKDTree(v2).query(sv)[1]], 40); vc = np.linalg.norm(sv-oe_ned, axis=1); nn = np.cross(sv[sf[:, 1]]-sv[sf[:, 0]], sv[sf[:, 2]]-sv[sf[:, 0]])
    if (nn*sv[sf[:, 0]]).sum() < 0: sf = sf[:, ::-1]; nn = -nn
    vn = np.zeros_like(sv); [np.add.at(vn, sf[:, j], nn) for j in range(3)]; vn = np.c_[tuple(myk(vn[:, j], 6) for j in range(3))]; vn /= np.linalg.norm(vn, axis=1)[:, None]
    tt = np.clip(vd/dp.max()*26-.5, 0, 25); mg = glatt_(ml); akse = np.c_[tuple(np.interp(tt, np.arange(26), mg[:, j]) for j in range(3))]; tg = np.gradient(mg, axis=0); tg = np.c_[tuple(np.interp(tt, np.arange(26), tg[:, j]) for j in range(3))]; tg /= np.linalg.norm(tg, axis=1)[:, None]
    sk = np.minimum(np.minimum((sv-akse)@np.array([-.1, .1, 1.])-.002, (vc-.019)*1.0), (vd-.034)*.7); sk = myk(sk, 30); sk = np.where(sk == 0, 1e-9, sk)
    r = sv-akse; a1 = np.cross(tg, [0, 0, 1.]); a1 /= np.linalg.norm(a1, axis=1)[:, None]; a2 = np.cross(tg, a1); an = np.arctan2((r*a2).sum(1), (r*a1).sum(1)); u_ = tt/25; fas = an*13+1.1*np.sin(u_*17+an)+.8*np.sin(u_*37+2*an+1); w = np.cos(fas)*.75+.25*np.cos(an*17+3*np.sin(u_*19)); w = np.clip(w+.35, 0, 1.3)**1.3; amp = np.clip((vd-.012)/.03, 0, 1)*np.clip((.97-u_)/.13, .12, 1)*np.clip((vc-.008)/.016, 0, 1); inn = sv-vn*(.0017+.0042*myk(w*amp, 2))[:, None]
    def merke(v): i = cKDTree(sv).query(v, k=3); g = 1/(i[0]+1e-7); g /= g.sum(1)[:, None]; return (vc[i[1]]*g).sum(1), (vd[i[1]]*g).sum(1)
    def fem(v, f, et):
        for j, n in enumerate(('cardia', 'pylorus', 'antrum', 'fundus', 'corpus')):
            if j == 4: ut(n+et, (v, f)); break
            c_, d_ = merke(v); s_ = [c_-.019, d_-.02, d_-.062, oe_ned[1]+.004-v[:, 1]][j]; s_ = np.where(np.abs(s_) < 1e-9, 1e-9, s_); ut(n+et, klipp(v, f, s_)); v, f = klipp(v, f, -s_)
    fem(sv, sf, ''); av, af = klipp(sv, sf, sk); fv, ff = klipp(inn, sf, sk); ff = ff[:, ::-1]
    # Snittkanten: bånd mellom yttersiden og innsiden, så veggen får tykkelse
    e = np.r_[af[:, :2], af[:, 1:], af[:, [2, 0]]]; kj_ = set(map(tuple, e.tolist())); e = np.array([x for x in e.tolist() if (x[1], x[0]) not in kj_]); m_ = len(sv); e = e[(e >= 0).all(1)]; e = e[np.minimum(merke(av[e[:, 0]])[0]-.012, merke(av[e[:, 0]])[1]-.012) > 0]
    kant = (np.r_[av, fv]+np.array([-.1, .1, 1.])*1.2e-5, np.r_[np.c_[e[:, 1], e[:, 0], e[:, 0]+len(av)], np.c_[e[:, 1], e[:, 0]+len(av), e[:, 1]+len(av)]]); fem(av, af, '-apen'); ut('folder', slaa([(fv, ff), kant]))
    # ---------- Ganger og bukspyttkjertel ----------
    b = jevn(L['Bile duct'][0], .002); ut('gallegang', slaa([ror(l, .0024 if len(l) == max(map(len, L['Bile duct'])) else .0017, 12) for l in L['Bile duct'] if len(l) > 3])); ut('pgang', slaa([ror(l, max(.0005, .0013 if len(l) > 200 else .0006), 8) for l in L['Pancreatic duct'] if len(l) > 3]))
    pv, pf = sveis(*D['Pancreas'], 1e-5); x = pv[pf].mean(1)[:, 0]; ut('hode', U['egen:hode']); hode_hud = U['egen:hode']; U['egen:hud-hode'] = hode_hud; PYNT[3]['z'] = ['egen:hud-hode']; ut('hode', del_(pv, pf, x < -.004)); ut('kropp', del_(pv, pf, (x >= -.004) & (x < .042))); ut('hale', del_(pv, pf, x >= .042))
    # ---------- Veien maten går ----------
    ned = lambda p, a: p if np.linalg.norm(p[0]-a) < np.linalg.norm(p[-1]-a) else p[::-1]; P = []; stopp = {}
    def legg(navn, p): stopp[navn] = len(P); P.extend(p if not P else ned(np.asarray(p), np.asarray(P[-1])))
    legg('munn', np.array([(0, 1534, 104), (0, 1536, 88), (0, 1539, 70), (0, 1541, 50)])/1e3); legg('svelg', np.array([(0, 1539, 30), (0, 1527, 14), (0, 1508, 7), (0, 1490, 2)])/1e3)
    ov = oe; legg('spiseror', [ov[(ov[:, 1] > a) & (ov[:, 1] < a+.02)].mean(0) for a in np.linspace(1.455, 1.196, 18)])
    legg('magesekk', np.r_[[oe_ned+[.012, -.006, 0]], ml[(np.arange(26)+.5)/26*dp.max() < .9*dp[np.argsort(np.linalg.norm(v2-oe_ned, axis=1))[:30]].mean()][::-1]]); legg('duodenum', midt(*pk['tolvfingertarmen'][:2], py, 18)[3]); legg('jejunum', jl[:q:6]); legg('ileum', jl[q::6])
    cv, cf = D['Ascending colon']; lav = cv[cv[:, 1] < .945].mean(0); legg('caecum', midt(cv, cf, np.array([-.088, .924, .01]), 14)[3]); tv, tf = D['Transverse colon']; legg('colon', midt(tv, tf, np.asarray(P[-1]), 14)[3]); legg('colon2', midt(*pk['nedadstigende-kolon'][:2], np.asarray(P[-1]), 14)[3]); legg('sigmoideum', midt(*pk['sigmoideum'][:2], np.asarray(P[-1]), 14)[3]); legg('rectum', midt(*pk['endetarmen'][:2], np.asarray(P[-1]), 9)[3]); legg('anal', np.array([P[-1]+np.array([0, -.016, .006]), P[-1]+np.array([0, -.034, .010])]))
    P = np.array(P); EKSTRA.update(vei=[[round(float(x)*1e3, 1) for x in p] for p in P], stopp=stopp, galle=[[round(float(x)*1e3, 1) for x in p] for p in ned(jevn(max(L['Bile duct'], key=len), .006), b[b[:, 1].argmax()])], pankreas=[[round(float(x)*1e3, 1) for x in p] for p in jevn(max(L['Pancreatic duct'], key=len), .006)]); h_ = np.linalg.norm(np.diff(P, axis=0), axis=1); print(stopp, 'hopp', [(int(i), round(h_[i]*1e3), (P[i]*1e3).round().tolist(), (P[i+1]*1e3).round().tolist()) for i in np.where(h_ > .024)[0]])
    # ---------- Utsnittene (1 mm i tegningen er sterkt forstørret) ----------
    K = lambda p, n=30: kurve(np.array(p, float)*1e3, n); el = lambda c_, r_, n=12, m=8: kule(c_, r_, n, m); base = np.array([0, 700, 0.])
    def T(M, id, X): a, g = slaa(X); ut(id, ((a+base+M)*1e-3, g))
    def plate(x0, x1, y0, y1, z0, z1, bol=0.):
        xs = np.linspace(x0, x1, 40); return prisme(np.r_[np.c_[xs, y1+bol*np.sin(xs*.9)], np.c_[xs[::-1], y0+bol*np.sin(xs[::-1]*.9+1)]], z0, z1, 2, .02)
    M1 = np.array([-60, 0, 0.]); vx = [(-15, 0), (-7.5, .6), (0, -.2), (7.5, .5), (15, 0)]; B = 6.5; epi, beg, kap, lym, kry = [], [], [], [], []
    for rad, zz in enumerate((3.2, -3.2)):
        for i, (x0, dy) in enumerate(vx):
            x0 = x0+(3.75 if rad else 0); h_ = 17+dy*2+rng.uniform(-1, 1); pr = [(2.35, 0), (2.5, 4), (2.55, 9), (2.5, h_-4), (2.1, h_-1.6), (1.2, h_-.35), (.02, h_)]; pi_ = [(1.55, 0), (1.7, 4), (1.75, 9), (1.7, h_-4.2), (1.3, h_-2.2), (.6, h_-1.3), (.02, h_-1.1)]; c0 = np.array([x0, 0, zz]); A = (np.array([0, 0, 1.]), np.array([1., 0, 0]), np.array([0, 1., 0])); aa, bb = (48, 312) if rad == 0 else (0, 360)
            epi.append(dreid(np.r_[kurve(np.c_[pr, np.zeros(7)], 40, False)[:, :2], kurve(np.c_[pi_, np.zeros(7)], 40, False)[::-1, :2]], c0, A, aa, bb, 60, bolge=lambda a, p: .07*np.sin(a*22)*(p[:, 0] > 1.9)+.05*np.sin(p[:, 1]*4.2)*(p[:, 0] > 1.9), luft=.03))
            for _ in range(11): a = np.radians(rng.uniform(aa+6, bb-6)); y = rng.uniform(1.5, h_-3.5); beg.append(el(c0+[2.42*np.sin(a), y, 2.42*np.cos(a)], (.34, .5, .34), 10, 7))
            if rad == 0:
                lym.append(ror(K([c0+[0, -4, .2], c0+[0, 2, .2], c0+[.1, 8, .2], c0+[0, h_-3.6, .2]], 30), np.r_[np.full(29, .52), .4], 12)); X_ = []
                for s in (-1, 1): X_.append(ror(K([c0+[s*1.15, -4.5, .5], c0+[s*1.2, 3, .6], c0+[s*1.15, 9, .6], c0+[s*1.0, h_-3, .6], c0+[0, h_-1.9, .7]], 40), .2, 8))
                for y in np.arange(1.5, h_-3.5, 1.9): X_.append(ror(K([c0+[-1.17, y, .6], c0+[-.5, y+.5, 1.15], c0+[.5, y+.3, 1.15], c0+[1.17, y+.9, .6]], 14), .12, 6))
                kap += X_
    for x0 in np.arange(-18.75, 19, 7.5)[(np.arange(6) > 0)*1 > 0][:4]: kry.append(dreid([(1.15, .2), (1.25, -2), (1.3, -4.5), (.9, -5.7), (.02, -6.1), (.02, -5.3), (.35, -5), (.5, -4), (.45, 0)], np.array([x0, 0, 5.2]), (np.array([0, 0, 1.]), np.array([1., 0, 0]), np.array([0, 1., 0])), 55, 305, 40, luft=.03)); kry += [el((x0+.75*np.sin(a), -5.1, 5.2+.75*np.cos(a)), (.4, .45, .4), 10, 7) for a in (1.2, 2.4, 3.9, 5.1)]
    T(M1, 'tarmtotter', epi+[plate(-19.5, 19.5, -.9, .25, -6.5, 5.1)]); T(M1, 'begerceller', beg); T(M1, 'tottens-kapillarer', kap+[ror(K([(-19.7, -8, 6.4), (-8, -7.8, 6.6), (4, -8.1, 6.6), (19.7, -7.9, 6.4)], 50), .5, 10)]); T(M1, 'lymfekapillar', lym+[ror(K([(-19.7, -9.3, 6.4), (0, -9.1, 6.6), (19.7, -9.3, 6.4)], 50), .55, 10)]+[ror(K([(x0, -4, zz+3.4*0+.2), (x0+.4, -7, 5.6), (x0+1, -9, 6.5)], 16), .42, 9) for (x0, _), zz in zip(vx, [3.2]*5)]); T(M1, 'krypter', kry)
    T(M1, 'submucosa', [plate(-19.5, 19.5, -10.4, -6.4, -6.5, 6.2, .1), plate(-19.5, 19.5, -6.35, -1, -6.5, 4.9)])
    T(M1, 'ringmuskel', [plate(-19.5, 19.5, -13.6, -10.5, -6.5, 6.3)]+[el((x, y, 6.35), (.62, .42, .3), 9, 6) for j, y in enumerate((-11.2, -12.1, -13)) for x in np.arange(-19+(j % 2)*.7, 19.3, 1.4)])
    T(M1, 'auerbach', [el((x+dx, -14.05+dy, 6.5), (.62, .42, .45), 11, 7) for x in (-13, -4, 5, 14) for dx, dy in ((-.8, 0), (.1, .2), (.9, -.1))]+[ror(K([(-19.7, -14, 6.35), (-9, -14.1, 6.5), (1, -14, 6.5), (10, -14.1, 6.5), (19.7, -14, 6.35)], 60), .2, 7)])
    T(M1, 'lengdemuskel', [plate(-19.5, 19.5, -16.8, -14.5, -6.5, 6.3)]+[ror(K([(x, y, 6.3), (x+2.2, y+.12, 6.45), (x+4.3, y, 6.3)], 12), np.r_[.05, np.full(10, .27), .05], 7) for j, y in enumerate((-15, -15.65, -16.3)) for x in np.arange(-19.3+(j % 2)*2, 15.4, 4.7)]); T(M1, 'serosa', [plate(-19.5, 19.5, -17.5, -16.9, -6.5, 6.4)])
    # Mageveggen: tre kjertler, hver med celler langs begge sider av et åpent rør
    M2 = np.array([0, 0, 0.]); ov, ha, pa, ho, en = [], [], [], [], []
    for gx in (-9, 0, 9):
        mx = lambda y: gx+.5*np.sin(y*.35+gx); rr = lambda y: np.interp(y, [-20, -18.5, -8, -5, 0], [.9, 1.5, 1.35, 1.6, 2.9])
        for s in (-1, 1):
            for dz, nrm in ((0, 1.), (-1.25, .8), (-2.3, .35)):
                for j, y in enumerate(np.arange(-19.3, .4, 1.02)):
                    c_ = np.array([mx(y)+s*rr(y)*nrm+(s*.35 if nrm == 1 else 0), y, 4.2+dz-(1-nrm)*.3]); h = (j*7+int(gx)+(s > 0)*3+int(dz*4)) % 10
                    if y > -5: ov.append(el(c_, (.95, .6, .75), 11, 7))
                    elif y > -7.6: ha.append(el(c_, (.78, .58, .7), 11, 7))
                    elif h == 4 and y < -12: en.append(el(c_+[s*.25, 0, .1], (.5, .45, .5), 10, 7))
                    elif (y > -14 and h % 5 < 3) or h == 1: pa.append(el(c_+[s*.25, 0, .1], (.98, .68, .85), 13, 9))
                    else: ho.append(el(c_, (.82, .56, .72), 11, 7))
        ho += [el((mx(-20)+a, -20.1, 4.1), (.6, .6, .7), 10, 7) for a in (-.55, .55)]
    for x in np.arange(-13.4, 13.5, 1.0):
        if min(abs(x-g) for g in (-9, 0, 9)) > 2.9:
            for z in (4.2, 3, 1.8): ov.append(el((x, .75, z), (.52, .85, .6), 10, 7))
    T(M2, 'overflateceller', ov); T(M2, 'halsceller', ha); T(M2, 'parietalceller', pa); T(M2, 'hovedceller', ho); T(M2, 'endokrine-celler', en); T(M2, 'muscularis-mucosae', [plate(-14, 14, -22.4, -21.2, -4, 4.4, .12)])
    T(M2, 'magemuskel', [plate(-14, 14, -29, -26.9, -4, 4.4), plate(-14, 14, -31.3, -29.2, -4, 4.4), plate(-14, 14, -33.7, -31.5, -4, 4.4)]+[ror(np.array([[x, -27.6, 4.3], [x+1.5, -28.3, 4.5]]), .28, 7) for x in np.arange(-13.6, 12.4, 1.1)]+[el((x, y, 4.45), (.42, .34, .25), 8, 5) for y in (-29.8, -30.7) for x in np.arange(-13.5, 13.8, 1.0)]+[ror(K([(x, y, 4.35), (x+1.9, y+.1, 4.5), (x+3.8, y, 4.35)], 10), np.r_[.05, np.full(8, .24), .05], 7) for y in (-32.1, -33) for x in np.arange(-13.7, 10.4, 4.1)])
    PYNT.append(dict(z=['egen:magebunn'], kind='sub', region='vegg', valg=EGEN)); T(M2, 'magebunn', [plate(-14, 14, -26.7, -22.6, -4, 4.2, .1), plate(-14, 14, -21.1, .2, -4, .9)])
    # Leverlappen: sekskant med plater av celler
    M3 = np.array([60, -8, 0.]); R_ = 15.; hj = [(R_*np.cos(a), R_*np.sin(a)) for a in np.radians(np.arange(0, 360, 60)+30)]; hx = lambda a: R_*np.cos(np.pi/6)/np.cos((a+1e-9) % (np.pi/3)-np.pi/6); cel, sin_, kup = [], [], []
    def hr(a): return R_*np.cos(np.pi/6)/np.cos(((a-np.pi/6) % (np.pi/3))-np.pi/6)
    for j in range(60):
        a = 2*np.pi*j/60; mx_ = hr(a)-1.1; r0 = 2.9 if j % 2 == 0 else 6.2
        if j % 4 == 3: r0 = 9.6
        for r_ in np.arange(r0, mx_, 1.12):
            for y in (-1.3, 0, 1.3):
                if min(np.hypot(r_*np.cos(a)-p, r_*np.sin(a)-q_) for p, q_ in hj) > 1.7: cel.append(el((r_*np.cos(a), y+.1*np.sin(j+r_), r_*np.sin(a)), (.56, .62, .56), 8, 6))
        a += np.pi/60
        if j % 2 == 0:
            n_ = 14; rr_ = np.linspace(1.7, hr(a)-.5, n_); p = np.c_[rr_*np.cos(a+.03*np.sin(rr_*1.3)), .6+.35*np.sin(rr_*.9+j), rr_*np.sin(a+.03*np.sin(rr_*1.3))]; sin_.append(ror(kurve(p, 34, False), .27, 7))
            if j % 6 == 0: r_ = rng.uniform(5, 11); c_ = np.array([r_*np.cos(a), 1.05, r_*np.sin(a)]); kup += [el(c_, (.45, .32, .45), 11, 7)]+[ror(np.array([c_, c_+[.9*np.cos(b_), .05, .9*np.sin(b_)]]), [.18, .04], 6) for b_ in np.arange(0, 6.2, 1.25)]
    T(M3, 'leverceller', cel); T(M3, 'sinusoider', sin_); T(M3, 'kupfferceller', kup); rr_ = lambda p, q_, r_, y0=-5, y1=3.6: ror(np.array([[p, y, q_] for y in np.linspace(y0, y1, 6)]), r_, 18)
    T(M3, 'sentralvenen', [rr_(0, 0, 1.7)]); T(M3, 'portvenegren', [rr_(p*1.05, q_*1.05, 1.15)for p, q_ in hj]); o_ = lambda p, q_, t_, r_: (p*1.05+r_*np.cos(np.arctan2(q_, p)+t_), q_*1.05+r_*np.sin(np.arctan2(q_, p)+t_)); T(M3, 'leverarteriegren', [rr_(*o_(p, q_, 1.15, 1.75), .48) for p, q_ in hj]); T(M3, 'gallegang-liten', [rr_(*o_(p, q_, -1.15, 1.8), .55) for p, q_ in hj])
    return U
