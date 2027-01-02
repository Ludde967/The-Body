"""Lungene og strupehodet. Lappene, bronkiene, lungeårene, bruskene og strupemusklene er fra Z-Anatomy. Lungesegmentene er lappene delt etter hvilken segmentbronkie som ligger nærmest. Stemmebåndene, lungeblærene og gassutvekslingen er tegnet for dette prosjektet."""
import numpy as np
from .form import EGEN
O = []
def d(id, no, la, region, sub, kind, z, f, p, x='', alt=(), mid=True, **kw): O.append(dict(id=id, no=no, la=la, region=region, sub=sub, kind=kind, z=z if isinstance(z, list) else [z], f=f, p=p, x=x, alt=list(alt), mid=mid, **{**({'valg': EGEN} if str(z).startswith('egen') else {}), **kw}))
R = 'lapper'; S = 'Lungelappene'; M = [['alveoler', 'lungevevet']]
d('hoyre-overlapp', 'Høyre overlapp', 'Lobus superior pulmonis dextri', R, S, 'lapp1', 'Superior lobe of right lung', 'Gassutveksling.', 'Øverst i høyre lunge. Spissen når over kragebeinet.', 'En svulst i spissen (Pancoast) kan trykke på plexus brachialis og gi Horners syndrom.', ['lobus superior'], mikro=M, fra=[-.5, .1, 1])
d('midtlappen', 'Midtlappen', 'Lobus medius', R, S, 'lapp2', 'Middle lobe of right lung', 'Gassutveksling.', 'Foran, bare i høyre lunge. Lyttes ved 4. til 6. ribbein foran.', 'Lungebetennelse her visker ut høyre hjertekant på røntgen.', ['lobus medius'], mikro=M, fra=[-.5, .1, 1])
d('hoyre-underlapp', 'Høyre underlapp', 'Lobus inferior pulmonis dextri', R, S, 'lapp3', 'Inferior lobe of right lung', 'Gassutveksling.', 'Nederst og bak. Lyttes på ryggen.', 'Mat eller væske i vrangstrupen havner oftest her.', mikro=M, fra=[-.6, .1, -1])
d('venstre-overlapp', 'Venstre overlapp', 'Lobus superior pulmonis sinistri', R, S, 'lapp4', 'Superior lobe of left lung', 'Gassutveksling.', 'Øverst og foran. Den nederste tungen heter lingula og tilsvarer midtlappen.', '', ['lingula'], mikro=M, fra=[.5, .1, 1])
d('venstre-underlapp', 'Venstre underlapp', 'Lobus inferior pulmonis sinistri', R, S, 'lapp5', 'Inferior lobe of left lung', 'Gassutveksling.', 'Nederst og bak.', mikro=M, fra=[.6, .1, -1])
S = 'Rundt lungene'
d('lungehinnene', 'Lungehinnene', 'Pleura', R, S, 'pleura', 'Pleura', 'To glatte blader med litt væske mellom. Undertrykket mellom dem holder lungene utspilt.', 'Den indre kler lungene, den ytre kler brystveggen.', 'Kommer det luft mellom bladene (pneumothorax), faller lungen sammen.', ['pleura', 'lungesekken'])
d('mellomgulvet', 'Mellomgulvet', 'Diaphragma', R, S, 'muskel', 'Diaphragm', 'Den viktigste pustemuskelen. Flater seg ut når den trekker seg sammen, så lungene fylles.', 'Under lungene.', 'Nerve: n. phrenicus (C3, C4 og C5 holder mellomgulvet i live).', ['diaphragma'])
R = 'bronkier'; S = 'Luftveiene'; B = dict(fra=[0, .05, 1])
d('luftroret', 'Luftrøret', 'Trachea', R, S, 'rør1', 'Trachea', 'Fører luft ned til lungene. Bruskringene holder det åpent.', 'Fra strupehodet til carina i høyde med Th4 til Th5.', '16 til 20 hesteskoformede ringer, åpne bakover mot spiserøret.', ['trachea'], mikro=[['trakea', 'luftrøret']], **B)
d('hoyre-hovedbronkie', 'Høyre hovedbronkie', 'Bronchus principalis dexter', R, S, 'rør2', ['Right main bronchus', 'Intermediate bronchus.r'], 'Fører luft til høyre lunge.', 'Kortere, videre og mer loddrett enn den venstre.', 'Derfor havner fremmedlegemer oftest her.', **B)
d('venstre-hovedbronkie', 'Venstre hovedbronkie', 'Bronchus principalis sinister', R, S, 'rør3', 'Left main bronchus', 'Fører luft til venstre lunge.', 'Under aortabuen.', 'Går en pustetube for langt ned, ender den ofte i høyre side, og venstre lunge får ikke luft.', **B)
d('lappebronkier', 'Lappebronkiene', 'Bronchi lobares', R, S, 'rør4', ['Right superior lobar bronchus', 'Middle lobar bronchus.r', 'Right inferior lobar bronchus', 'Left superior lobar bronchus', 'Left inferior lobar bronchus'], 'Én til hver lungelapp.', 'Tre på høyre side, to på venstre.', '', ['bronchi lobares'], **B)
SEG = [  # id, navn, latin, mesh, lapp, side, farge, tekst
 ('s1h', 'Spissegmentet (S1)', 'Segmentum apicale', 'Apical segmental bronchus of right lung (BI)', 'Superior lobe of right lung', 'høyre', 'Lengst oppe. Tuberkulose blusser ofte opp igjen her, der det er mest oksygen.'),
 ('s2h', 'Bakre segment (S2)', 'Segmentum posterius', 'Posterior segmental bronchus of right lung (BII)', 'Superior lobe of right lung', 'høyre', 'Bak i overlappen. Væske renner hit når du ligger på siden.'),
 ('s3h', 'Fremre segment (S3)', 'Segmentum anterius', 'Anterior segmental bronchus of right lung (BIII)', 'Superior lobe of right lung', 'høyre', 'Foran i overlappen.'),
 ('s4h', 'Ytre midtlappsegment (S4)', 'Segmentum laterale', 'Lateral segmental bronchus of right lung (BIV)', 'Middle lobe of right lung', 'høyre', 'Ytre del av midtlappen.'),
 ('s5h', 'Indre midtlappsegment (S5)', 'Segmentum mediale', 'Medial segmental bronchus of right lung (BV)', 'Middle lobe of right lung', 'høyre', 'Ligger inntil hjertet. Fortetning her visker ut høyre hjertekant.'),
 ('s6h', 'Øvre underlappsegment (S6)', 'Segmentum superius', 'Superior segmental bronchus of right lung (BVI)', 'Inferior lobe of right lung', 'høyre', 'Øverst i underlappen. Det man puster inn i vrangstrupen, havner ofte her når man ligger på ryggen.'),
 ('s7h', 'Indre basalsegment (S7)', 'Segmentum basale mediale', 'Medial basal segmental bronchus of right lung (BVII)', 'Inferior lobe of right lung', 'høyre', 'Inn mot hjertet.'),
 ('s8h', 'Fremre basalsegment (S8)', 'Segmentum basale anterius', 'Anterior basal segmental bronchus of right lung (BVIII)', 'Inferior lobe of right lung', 'høyre', 'Foran på mellomgulvet.'),
 ('s9h', 'Ytre basalsegment (S9)', 'Segmentum basale laterale', 'Lateral basal segmental bronchus of right lung (BIX)', 'Inferior lobe of right lung', 'høyre', 'Ut mot siden på mellomgulvet.'),
 ('s10h', 'Bakre basalsegment (S10)', 'Segmentum basale posterius', 'Posterior basal segmental bronchus of right lung (BX)', 'Inferior lobe of right lung', 'høyre', 'Bakerst og nederst. Hit renner det når man sitter.'),
 ('s12v', 'Spiss- og bakre segment (S1+2)', 'Segmentum apicoposterius', 'Apicoposterior segmental bronchus of left lung (BI+BII)', 'Superior lobe of left lung', 'venstre', 'To segmenter som deler bronkie på venstre side.'),
 ('s3v', 'Fremre segment (S3)', 'Segmentum anterius', 'Anterior segmental bronchus of left lung (BIII)', 'Superior lobe of left lung', 'venstre', 'Foran i overlappen.'),
 ('s4v', 'Øvre lingulasegment (S4)', 'Segmentum lingulare superius', 'Superior lingular segmental bronchus of left lung (BIV)', 'Superior lobe of left lung', 'venstre', 'Øvre del av lingula.'),
 ('s5v', 'Nedre lingulasegment (S5)', 'Segmentum lingulare inferius', 'Inferior lingular segmental bronchus of left lung (BV)', 'Superior lobe of left lung', 'venstre', 'Ligger inntil hjertet. Fortetning her visker ut venstre hjertekant.'),
 ('s6v', 'Øvre underlappsegment (S6)', 'Segmentum superius', 'Superior segmental bronchus of left lung (BVI)', 'Inferior lobe of left lung', 'venstre', 'Øverst i underlappen.'),
 ('s7v', 'Indre basalsegment (S7)', 'Segmentum basale mediale', 'Medial basal segmental bronchus of left lung (BVII)', 'Inferior lobe of left lung', 'venstre', 'Inn mot hjertet. Regnes ofte sammen med S8 på venstre side.'),
 ('s8v', 'Fremre basalsegment (S8)', 'Segmentum basale anterius', 'Anterior basal segmental bronchus of left lung (BVIII)', 'Inferior lobe of left lung', 'venstre', 'Foran på mellomgulvet.'),
 ('s9v', 'Ytre basalsegment (S9)', 'Segmentum basale laterale', 'Lateral basal segmental bronchus of left lung (BIX)', 'Inferior lobe of left lung', 'venstre', 'Ut mot siden på mellomgulvet.'),
 ('s10v', 'Bakre basalsegment (S10)', 'Segmentum basale posterius', 'Posterior basal segmental bronchus of left lung (BX)', 'Inferior lobe of left lung', 'venstre', 'Bakerst og nederst.')]
d('segmentbronkier', 'Segmentbronkiene', 'Bronchi segmentales', R, S, 'rør5', [s[3] for s in SEG], 'Én til hvert lungesegment.', 'Ti på høyre side og åtte til ti på venstre.', 'Astma trekker sammen de små greinene videre ut (bronkiolene), som ikke har brusk.', ['bronchi segmentales'], **B)
S = 'Blodårene i lungene'; ART, VEN = [], []
d('lungearterier', 'Lungearteriene', 'Arteriae pulmonales', R, S, 'lungeart', ART, 'Fører oksygenfattig blod ut til lungeblærene.', 'Følger bronkiene inn i midten av hvert segment.', 'Lav oksygen i en lungedel får arteriene der til å trekke seg sammen, så blodet sendes dit det er luft.', ['aa. pulmonales'], **B)
d('lungevener', 'Lungevenene', 'Venae pulmonales', R, S, 'lungeven', VEN, 'Fører oksygenrikt blod til venstre forkammer.', 'Går mellom segmentene, ikke sammen med bronkiene.', 'Derfor bruker kirurgen venene som grense mellom segmentene.', ['vv. pulmonales'], **B)
R = 'segment'
for i, (id, no, la, m, lapp, side, x) in enumerate(SEG): d(id, f'{no}, {side}', f"{la} pulmonis {'dextri' if side == 'høyre' else 'sinistri'}", R, f"{'Høyre' if side == 'høyre' else 'Venstre'} lunge", f'seg{i % 10 + 1}', 'egen:'+id, 'Et eget område med egen bronkie og egen arterie.', x, '', [no.split(' (')[1][:-1]+' '+side, no.split(' (')[0]], fra=[-.5 if side == 'høyre' else .5, .1, -1 if any(k in id for k in ('s2h', 's6', 's10', 's9')) else 1])
R = 'strupe'; S = 'Bruskene'; L_ = [['leksjon', '']]; G = dict(fra=[.5, .2, 1])
d('skjoldbrusken', 'Skjoldbrusken', 'Cartilago thyroidea', R, S, 'brusk1', 'Thyroid cartilage', 'Beskytter stemmebåndene, som er festet på innsiden.', 'Foran på halsen. Forkanten er adamseplet.', '', ['cartilago thyroidea'], **G)
d('ringbrusken', 'Ringbrusken', 'Cartilago cricoidea', R, S, 'brusk2', 'Cricoid cartilage', 'Den eneste hele bruskringen i luftveiene.', 'Under skjoldbrusken, i høyde med C6.', '', ['cartilago cricoidea'], **G)
d('pyramidebrusken', 'Pyramidebrusken', 'Cartilago arytenoidea', R, S, 'brusk3', 'Arytenoid cartilage', 'Dreier og glir, så stemmebåndene åpnes og lukkes.', 'Oppå bakkanten av ringbrusken, én på hver side.', '', ['cartilago arytenoidea', 'tutbrusken'], mid=False, fra=[.4, .5, -1])
d('strupelokket', 'Strupelokket', 'Epiglottis', R, S, 'brusk4', 'Epiglottis', 'Vipper ned over luftveien når du svelger.', 'Bak tungeroten.', 'Akutt betennelse (epiglotitt) kan stenge luftveien på få timer.', ['epiglottis'], fra=[.3, .4, -1])
d('tungebeinet', 'Tungebeinet', 'Os hyoideum', R, S, 'bein', 'Hyoid bone', 'Feste for tungen og halsmusklene. Løfter strupehodet når du svelger.', 'Over skjoldbrusken. Henger i muskler og leddbånd.', '', ['os hyoideum', 'hyoid'], **G)
S = 'Stemmen'
d('stemmebandet', 'Stemmebåndet', 'Plica vocalis', R, S, 'stemme', 'egen:stemme', 'Svinger når luften presses forbi, og lager lyden. Strammere bånd gir lysere tone.', 'Fra pyramidebrusken til innsiden av skjoldbrusken.', 'Spalten mellom dem heter rima glottidis og er det trangeste stedet hos voksne. Heshet i over tre uker skal undersøkes.', ['plica vocalis', 'stemmebånd', 'ligamentum vocale'], mid=False, fra=[.15, 1, -.35])
d('falske-stemmeband', 'Det falske stemmebåndet', 'Plica vestibularis', R, S, 'stemme2', 'egen:falsk', 'Hjelper til å lukke luftveien når du svelger eller løfter tungt.', 'Rett over det ekte stemmebåndet.', '', ['plica vestibularis', 'lommebånd'], mid=False, fra=[.15, 1, -.35])
d('cricothyroid-membran', 'Hinnen mellom skjoldbrusken og ringbrusken', 'Ligamentum cricothyroideum medianum', R, S, 'band', 'Median cricothyroid ligament', 'Binder skjoldbrusken til ringbrusken.', 'Foran, rett under huden. Kjennes som en grop under adamseplet.', 'Her lages nødåpningen (koniotomi) når luftveien er stengt over.', ['ligamentum cricothyroideum', 'membrana cricothyroidea'], fra=[.2, 0, 1])
S = 'Strupemusklene'
d('cricothyroideus', 'Stemmestrammeren', 'Musculus cricothyroideus', R, S, 'mus1', ['Straight part of cricothyroid muscle', 'Oblique part of cricothyroid muscle'], 'Strammer stemmebåndene, så tonen blir lysere.', 'Foran, fra ringbrusken til skjoldbrusken.', 'Nerve: n. laryngeus superior. De andre strupemusklene får n. laryngeus recurrens.', ['m. cricothyroideus', 'cricothyroideus'], mid=False, fra=[.7, 0, 1])
d('cricoarytenoideus-posterior', 'Stemmeåpneren', 'Musculus cricoarytenoideus posterior', R, S, 'mus2', 'Posterior crico-arytenoid muscle', 'Den eneste muskelen som åpner stemmespalten.', 'Bak på ringbrusken.', 'Skade på n. laryngeus recurrens på begge sider gjør at den ikke virker, og da blir det vanskelig å puste.', ['m. cricoarytenoideus posterior', 'posticus'], mid=False, fra=[.25, .2, -1])
d('cricoarytenoideus-lateralis', 'Stemmelukkeren', 'Musculus cricoarytenoideus lateralis', R, S, 'mus3', 'Lateral crico-arytenoid muscle', 'Lukker stemmespalten.', 'På siden av ringbrusken, under skjoldbrusken.', '', ['m. cricoarytenoideus lateralis'], mid=False, fra=[1, .2, -.5])
d('thyroarytenoideus', 'Stemmemuskelen', 'Musculus thyroarytenoideus', R, S, 'mus4', 'External part of thyro-arytenoid muscle', 'Gjør stemmebåndet kortere og slappere, så tonen blir mørkere.', 'Inne i og utenfor stemmebåndet.', '', ['m. thyroarytenoideus', 'm. vocalis'], mid=False, fra=[.6, .7, .3])
d('arytenoideus', 'Tverrmuskelen', 'Musculus arytenoideus transversus', R, S, 'mus5', 'Transverse arytenoid muscle', 'Trekker pyramidebruskene sammen.', 'Bak, mellom pyramidebruskene.', '', ['m. arytenoideus transversus'], fra=[.1, .4, -1])
def t(id, no, la, kind, f, p, x='', alt=(), **k): d(id, no, la, R, S, kind, 'egen:'+id, f, p, x, alt, **k)
R = 'alveol'; S = 'Lungeblærene'
t('terminal-bronkiole', 'Endebronkiolen', 'Bronchiolus terminalis', 'bronkiole', 'Den siste greinen som bare leder luft.', 'Omtrent 0,5 mm bred, uten brusk.', 'Her har muskelen mest å si. Betablokkere kan gi kramper i bronkiolene hos dem som har astma.', ['bronchiolus terminalis'])
t('glatt-muskel', 'Glatt muskel', 'Musculus bronchiolaris', 'mus1', 'Trekker sammen eller åpner bronkiolen.', 'I ring rundt bronkiolen.', 'Salbutamol får den til å slappe av (beta-2-reseptor).')
t('alveoler', 'Lungeblærene', 'Alveoli pulmonis', 'alveol', 'Her går oksygen over i blodet og karbondioksid ut.', 'I klaser rundt endene av luftveiene.', 'Omtrent 480 millioner, med en overflate på 70 til 100 kvadratmeter. Ved emfysem ødelegges veggene.', ['alveole', 'alveoler', 'alveoli pulmonis'], mikro=M)
t('alveolegang', 'Alveolegangen', 'Ductus alveolaris', 'gang', 'Leder luften inn til hver klase.', 'I midten av klasen. Veggen er full av åpninger til lungeblærer.', '', ['ductus alveolaris'])
t('lungearteriole', 'Lungearteriole', 'Arteriola pulmonalis', 'lungeart', 'Fører oksygenfattig blod til kapillærene.', 'Følger bronkiolen.')
t('lungevenyle', 'Lungevenyle', 'Venula pulmonalis', 'lungeven', 'Fører oksygenrikt blod bort.', 'I utkanten av klasen.')
t('kapillarnett', 'Kapillærnettet', 'Rete capillare alveolare', 'kapillær', 'Et tett nett der blodet møter luften.', 'Rundt hver lungeblære.', 'Blodet er her i bare 0,75 sekunder, men blir mettet på en tredel av tiden.', ['kapillærnett'])
R = 'gass'; S = 'Gassutvekslingen'
t('type-1-celle', 'Type 1-celle', 'Pneumocytus typus I', 'type1', 'En flat celle som gassene går rett gjennom.', 'Dekker 95 prosent av lungeblæren.', '', ['type 1-pneumocytt', 'pneumocytus typus i'])
t('type-2-celle', 'Type 2-celle', 'Pneumocytus typus II', 'type2', 'Lager surfaktant, og kan bli til nye type 1-celler.', 'Kubeformet, i hjørnene av lungeblæren.', 'Modnes først mot slutten av svangerskapet. Derfor kan for tidlig fødte få pustevansker.', ['type 2-pneumocytt', 'pneumocytus typus ii'])
t('surfaktant', 'Surfaktant', 'Surfactans', 'vaske', 'Senker overflatespenningen, så lungeblærene ikke klapper sammen når du puster ut.', 'En tynn film innerst.', '', ['surfactant'])
t('alveolar-makrofag', 'Støvcellen', 'Macrophagocytus alveolaris', 'makro', 'Spiser støv og bakterier.', 'Kryper rundt inne i lungeblæren.', 'Ved hjertesvikt spiser de røde blodceller («hjertesviktceller»).', ['alveolær makrofag', 'alveolar makrofag'])
t('basalmembran', 'Basalmembranen', 'Membrana basalis', 'basal', 'Lim mellom lungecellen og kapillæren.', 'De to cellelagene deler én felles membran.', 'Hele veien fra luft til blod er under 0,5 mikrometer. Væske eller arrvev her gir tungpust.', ['membrana basalis'])
t('endotel', 'Kapillærveggen', 'Endothelium', 'endotel', 'Ett lag flate celler rundt blodet.', 'Ytterst i kapillæren.', '', ['endothelium', 'endotelet'])
t('rode-blodceller', 'De røde blodcellene', 'Erythrocyti', 'blod', 'Bærer oksygen bundet til hemoglobin.', 'I kapillæren, én og én i rekke.', '', ['erytrocytter', 'erythrocytus'])
t('oksygen', 'Oksygen', 'O₂', 'o2', 'Går fra luften til blodet, fordi trykket er høyere i luften (omtrent 13 mot 5 kPa).', 'Fra lungeblæren og inn i de røde blodcellene.', '', ['oksygen', 'o2'])
t('karbondioksid', 'Karbondioksid', 'CO₂', 'co2', 'Går fra blodet til luften. Gjør det 20 ganger lettere enn oksygen.', 'Fra blodet og ut i lungeblæren.', 'Derfor faller oksygenet før karbondioksidet stiger ved lungesykdom.', ['co2', 'karbondioksid'])
t('elastiske-fibre', 'Elastiske fibre', 'Fibrae elasticae', 'elast', 'Trekker lungen sammen igjen når du puster ut.', 'I veggen mellom lungeblærene.', 'Brytes ned av røyking og ved alfa-1-antitrypsinmangel (emfysem).', ['elastin'])
GRUPPER = {
 'Lungelappene': dict(la='Lobi pulmonum', om='Tre lapper på høyre side og to på venstre, der hjertet tar plass. Lappene skilles av furer.', felt=[]),
 'Høyre lunge': dict(la='Pulmo dexter', om='Ti segmenter. Hvert segment kan fjernes alene uten at resten tar skade.', felt=[]),
 'Venstre lunge': dict(la='Pulmo sinister', om='Åtte til ti segmenter, fordi noen deler bronkie.', felt=[]),
 'Strupemusklene': dict(la='Musculi laryngis', om='Alle lukker eller strammer, bortsett fra én som åpner.', felt=[]),
 'Lungeblærene': dict(la='Alveoli pulmonis', om='Enden av luftveiene, sterkt forstørret. Den ene klasen er åpnet.', felt=[]),
 'Gassutvekslingen': dict(la='Claustrum aerosanguineum', om='Veggen mellom luft og blod, skåret over. Luften er øverst.', felt=[]),
}
STD = dict(tett=6e5, minst=500, mest=12000, steg=4e-5)
PYNT = [dict(z=['Trachea', 'Right main bronchus', 'Intermediate bronchus.r', 'Left main bronchus', 'Right superior lobar bronchus', 'Middle lobar bronchus.r', 'Right inferior lobar bronchus', 'Left superior lobar bronchus', 'Left inferior lobar bronchus'], kind='rør', region='segment'), dict(z=['egen:trakea-topp'], kind='rør', region='strupe')]
def egne(D):
    from .form import kurve, ror, kule, slaa, enhet, prisme, klipp, ramme, dreid
    from nettverktoy import sveis, glatt, del_opp
    from scipy.spatial import cKDTree
    import re
    U = {}; ut = lambda k, m: U.__setitem__('egen:'+k, m); rng = np.random.default_rng(7); K = lambda p, n=40: kurve(np.array(p, float), n, False)
    ART[:] = [k for k in D if re.search(r'(lobar|segmental|lingular) artery of (left|right) lung|(Left|Right) pulmonary artery|Bifurcation of pulmonary', k)]; VEN[:] = [k for k in D if re.search(r'vein of (left|right) lung|(Left|Right) (superior|inferior) pulmonary vein', k)]
    next(o for o in O if o['id'] == 'lungearterier')['z'] = ART; next(o for o in O if o['id'] == 'lungevener')['z'] = VEN; print(len(ART), len(VEN))
    # ---------- Segmentene ----------
    for lapp in {s[4] for s in SEG}:
        v, f = sveis(*D[lapp], 1e-5); v, f = del_opp(v, f); v = glatt(v, f, 2); ss = [s for s in SEG if s[4] == lapp]; A = []
        for s in ss:
            b = D[s[3]][0]; a = cKDTree(b).query(v)[0]; A.append(a)
        A = np.array(A)
        for _ in range(12):                                                # glatter avstandene litt, så grensene blir rolige
            B_ = np.zeros_like(A); n_ = np.zeros(len(v)); [(np.add.at(B_.T, f[:, i], A.T[f[:, j]]), np.add.at(n_, f[:, i], 1)) for i in range(3) for j in range(3) if i != j]; A = .5*A+.5*B_/n_
        for i, s in enumerate(ss): q = A[i]-np.delete(A, i, 0).min(0); q = np.where(np.abs(q) < 1e-9, 1e-9, q); ut(s[0], klipp(v, f, q)); print(s[0], len(U['egen:'+s[0]][1]), end=' ')
    tv, tf = D['Trachea']; k = tv[tf].mean(1)[:, 1] > 1.425; i = np.unique(tf[k]); w = np.full(len(tv), -1); w[i] = range(len(i)); ut('trakea-topp', (tv[i], w[tf[k]]))
    # ---------- Stemmebåndene ----------
    ar = D['Arytenoid cartilage.l'][0]*1e3; th = D['Thyroid cartilage'][0]*1e3; vp = ar[ar[:, 2].argmax()]; fr = th[(np.abs(th[:, 0]) < 1.5) & (np.abs(th[:, 1]-vp[1]-.5) < 2)]; z1 = fr[:, 2].min() if len(fr) else 27; print('\nstemme', vp, z1)
    def band(y0, ut0, tykk):                                               # en fold fra pyramidebrusken til skjoldbrusken, med kant inn mot midten
        zz = np.linspace(vp[2]-.5, z1+.4, 30); P, V_, F_ = [], [], []
        for a, z in enumerate(zz):
            k = a/29; x0 = (1-k)*max(vp[0]-.3, 2.2)+k*.35+ut0*np.sin(k*np.pi)**.6*.5+ut0*(1-k)*.6; x1 = (1-k)*(vp[0]+2.4)+k*2.2+1.8*np.sin(k*np.pi); y = y0+.25*k
            V_ += [[x0, y+.15, z], [x0+.25, y+tykk*.35, z], [x1, y+tykk*.55, z], [x1, y-tykk, z], [x0+.5, y-tykk*.5, z]]
        V_ = np.array(V_)
        for a in range(29):
            for j in range(5): p, q = a*5+j, a*5+(j+1) % 5; F_ += [[p, q, q+5], [p, q+5, p+5]]
        F_ += [[0, 2, 1], [0, 3, 2], [0, 4, 3], [145, 146, 147], [145, 147, 148], [145, 148, 149]]; return V_*1e-3, np.array(F_)
    v, f = band(vp[1], 0, 2.2); ut('stemme', (v, f)); ut('falsk', band(vp[1]+4.2, 2.6, 1.8))
    # ---------- Lungeblærene: kuler som smelter sammen til klaser ----------
    def T(base, id, *X): a, g = slaa(X); ut(id, ((a+base)*1e-3, g))
    b1 = np.array([-60., 1000, 0]); klaser = [((-9.5, -7, 0), (5, 6, 4.6), 0), ((8.5, -9.5, 0), (5.6, 7, 5), 1), ((.5, -17, -2.5), (4.8, 5.4, 4.2), 0)]; KL = []
    for c, r, apen in klaser:
        c, r = np.array(c, float), np.array(r, float); n = 64; i = np.arange(n)+.5; th_ = np.arccos(1-2*i/n); ph = np.pi*(1+5**.5)*i; KL.append((c, r, apen, c+np.c_[np.sin(th_)*np.cos(ph), np.cos(th_), np.sin(th_)*np.sin(ph)]*r*.8, np.full(n, 1.42)*rng.uniform(.9, 1.12, n)))
    al, kap, gang = [], [], []
    for c, r, apen, C, rr in KL:
        tr = cKDTree(C)
        for i in range(len(C)):
            nb = [j for j in tr.query_ball_point(C[i], 3.4) if j != i]; m = kule(C[i], rr[i], 20, 14)
            for j in nb:
                e = C[j]-C[i]; L = np.linalg.norm(e); h = (L*L+rr[i]**2-rr[j]**2)/(2*L); s = (m[0]-C[i])@(e/L)-h; s = np.where(np.abs(s) < 1e-9, 1e-9, s)
                if (s < 0).all(): continue
                if (s > 0).all(): m = None; break
                m = klipp(*m, s)
            if m is None: continue
            s = -np.linalg.norm((m[0]-c)/(r*.62), axis=1)+1; s = np.where(np.abs(s) < 1e-9, 1e-9, s)             # åpningen inn mot gangen
            if (s > 0).all(): continue
            m = klipp(*m, s) if (s > 0).any() else m
            if apen:
                s = m[0][:, 2]-c[2]-.9+.25*(m[0][:, 0]-c[0]); s = np.where(np.abs(s) < 1e-9, 1e-9, s)
                if (s > 0).all(): continue
                m = klipp(*m, s) if (s > 0).any() else m
            al.append(m)
            ak = [enhet(rng.normal(size=3)) for _ in range(4)]
            for q in ak:
                u = enhet(np.cross(q, [.3, 1, .2])); w = np.cross(q, u); a = np.linspace(0, 2*np.pi, 49); o = rng.uniform(-.5, .5); p = C[i]+rr[i]*1.04*(np.sqrt(1-o*o)*(np.cos(a)[:, None]*u+np.sin(a)[:, None]*w)+o*q)
                ok = np.array([(np.linalg.norm(C[nb]-x, axis=1) > rr[nb]*1.02).all() for x in p]) & (np.linalg.norm((p-c)/r, axis=1) > .8)
                if apen: ok &= p[:, 2]-c[2]-.9+.25*(p[:, 0]-c[0]) < -.25
                k = np.flatnonzero(np.diff(np.r_[0, ok.astype(int), 0]))
                for x, y in zip(k[::2], k[1::2]):
                    if y-x > 4: kap.append(ror(p[x:y], .115, 6))
    T(b1, 'alveoler', *al); T(b1, 'kapillarnett', *kap); top = np.array([0, 9., 0]); st = K([top, (0, 4, 0), (-.2, 0, 0)], 40); kn = np.array([-.2, 0, 0])
    T(b1, 'terminal-bronkiole', ror(K([top, (0, 4, 0), kn], 50), 1.75, 30), )
    for c, r, apen, C, rr in KL: inn = np.array([c[0]*.45, c[1]*.4, c[2]*.5]); e = c+(inn-c)*.55; gang.append(ror(K([kn+[0, .6, 0], inn*.6+[0, -.4, 0], inn, e], 40), np.linspace(1.6, 1.35, 40), 24, lukk=not apen))
    T(b1, 'alveolegang', *gang); sp = np.linspace(0, 1, 260); T(b1, 'glatt-muskel', *[ror(np.c_[1.9*np.cos(sp*44+o), 8.7-sp*8.2, 1.9*np.sin(sp*44+o)], .24, 7) for o in (0,)])
    pa = [(-3.3, 9, 1), (-3.2, 4, 1.2), (-3.4, 0, 2.4)]; pv = [(3.6, 9, .6), (3.4, 4, 1), (2.9, 0, 2.2)]
    pr = lambda c, r, d_: np.array(c)+np.array(r)*enhet(d_)*1.13
    T(b1, 'lungearteriole', ror(K(pa, 40), .62, 16), *[ror(K([pa[-1], s, *e], 50), np.linspace(.5, .2, 50), 12) for s, e in (((-5, -1, 3.4), [pr(*KL[0][:2], (-.1, .5, 1)), pr(*KL[0][:2], (-.35, -.3, 1))]), ((-1.4, -4, 3.8), [(-.6, -9, 3.8), pr(*KL[2][:2], (-.1, .45, 1))]), ((1.2, -2.6, 3.6), [pr(*KL[1][:2], (-.75, .75, .5))]))])
    T(b1, 'lungevenyle', ror(K(pv, 40), .66, 16), *[ror(K([pv[-1], s, *e], 50), np.linspace(.52, .2, 50), 12) for s, e in (((5.5, -1.2, 2.6), [pr(*KL[1][:2], (.2, 1, .1)), pr(*KL[1][:2], (.8, .5, .0))]), ((1.8, -5, 4), [(1.9, -10, 4), pr(*KL[2][:2], (.5, .2, 1))]), ((0, -1.4, 4.2), [(-3.6, -3, 4.8), pr(*KL[0][:2], (.5, .1, 1))]))])
    # ---------- Gassutvekslingen: luft øverst, kapillær i midten, luft nederst ----------
    b2 = np.array([60., 1000, 0]); Z0, Z1 = -5, 5; xs = np.linspace(-15, 15, 90); tak = lambda x: 3.1+.35*np.cos(x*.35); bunn = lambda x: -3.1-.3*np.cos(x*.4+.6)
    lag = lambda f0, f1, x=xs, z0=Z0, z1=Z1: prisme(np.r_[np.c_[x, f1(x)], np.c_[x[::-1], f0(x[::-1])]], z0, z1, 2, .01)
    hull = lambda x: np.exp(-((x-8.6)/1.9)**4)                              # plassen til type 2-cellen
    va, vb = xs[xs < 6.5], xs[xs > 10.7]
    T(b2, 'endotel', lag(tak, lambda x: tak(x)+.3), lag(lambda x: bunn(x)-.3, bunn), kule((-9, tak(-9)+.02, 1), (1.7, .55, 1.3), 18, 10), kule((3.5, bunn(3.5), -1), (1.7, .55, 1.3), 18, 10))
    T(b2, 'basalmembran', lag(lambda x: tak(x)+.32, lambda x: tak(x)+.52), lag(lambda x: bunn(x)-.52, lambda x: bunn(x)-.32))
    T(b2, 'type-1-celle', lag(lambda x: tak(x)+.54, lambda x: tak(x)+.9, va), lag(lambda x: tak(x)+.54, lambda x: tak(x)+.9, vb), lag(lambda x: bunn(x)-.9, lambda x: bunn(x)-.54), kule((-2.2, tak(-2.2)+1.0, .6), (1.9, .62, 1.5), 20, 12), kule((-7, bunn(-7)-1.0, 0), (1.9, .6, 1.5), 20, 12))
    y0 = tak(8.6)+.54; cb = [(6.6, y0), (10.6, y0), (10.75, y0+1.4), (10.3, y0+2.7), (8.6, y0+3.05), (6.9, y0+2.7), (6.45, y0+1.4)]; cb = np.array(cb); cc = kurve(np.r_[cb, cb[:1]], 60, False) if False else cb
    lam = [kule((x, y0+y, Z1-.75), (r, r*.9, .95), 14, 9) for x, y, r in ((7.4, 1.9, .42), (8.3, 2.3, .38), (9.9, 1.8, .45), (9.3, 2.35, .36), (7.3, 1.05, .36))]
    T(b2, 'type-2-celle', prisme(cc, Z0+1.6, Z1-.7, 2, .01), kule((8.75, y0+1.15, Z1-.75), (.85, .78, .35), 18, 12), *lam, *[ror(np.array([[x, y0+2.72+.3*(1-((x-8.6)/2)**2), z], [x, y0+3.25+.3*(1-((x-8.6)/2)**2), z]]), .09, 6) for x in np.arange(7.1, 10.3, .42) for z in np.arange(-3, 4.2, .7)])
    film = lambda x: tak(x)+1.25+2.55*hull(x)+.45*np.exp(-((x+2.2)/2)**2); T(b2, 'surfaktant', lag(film, lambda x: film(x)+.22, np.linspace(-15, 15, 160)))
    eb = []
    for i, (x, a, z) in enumerate(((-12, .25, .5), (-7.6, -.2, -.3), (-3.1, .15, .6), (1.4, -.25, 0), (6, .2, .4), (10.6, -.1, -.2))):
        r = 2.25; pr_ = np.array([(q*r, (.34+.5*q**2*1.3)*np.sqrt(max(0, 1-q**2))*1.45) for q in np.linspace(0, 1, 18)]); pr2 = np.r_[pr_, (pr_*[1, -1])[::-1]]; pr2[:, 0] = np.maximum(pr2[:, 0], .001); eb.append(dreid(pr2, (x, 0, z), ramme((np.sin(a)*.5+.85, np.cos(a)*.45, .15)), n=44))
    T(b2, 'rode-blodceller', *eb); ma = np.array([-10.6, tak(-10.6)+2.75, 1.5]); T(b2, 'alveolar-makrofag', kule(ma, (1.75, 1.35, 1.6), 30, 20), *[ror(K([ma+e*1.1, ma+e*1.9+[0, -.35, 0], ma+e*2.7+[0, -1.0, 0]], 14), np.linspace(.5, .14, 14), 10) for e in (np.array([1, -.1, .3]), np.array([-1, -.1, .4]), np.array([.4, -.1, 1.]), np.array([-.5, .1, -.9]))])
    def mol(c, r, n): a = enhet(rng.normal(size=3)); return [kule(np.array(c)+a*r*1.05*k, r*(1 if k or n == 2 else 1.15), 10, 7) for k in ((-.62, .62) if n == 2 else (-1.15, 0, 1.15))]
    T(b2, 'oksygen', *[m for x in (-5.2, 2.6, 13) for y in np.linspace(7.6, 1.7, 7) for m in mol((x+rng.uniform(-.35, .35), y, Z1-.5+rng.uniform(.2, 1)), .27, 2)]); T(b2, 'karbondioksid', *[m for x in (.2, 5) for y in np.linspace(-1.4, 7.4, 8) for m in mol((x+rng.uniform(-.35, .35), y, Z1-.5+rng.uniform(.2, 1)), .25, 3)])
    T(b2, 'elastiske-fibre', *[ror(np.c_[xs, bunn(xs)-1.35+.12*np.sin(xs*1.3+o)-.25*(o % 2), np.full(90, z)+.5*np.sin(xs*.5+o)], .13, 7) for o, z in enumerate((4.6, 2.6, .6, -1.4, -3.4))])
    return U
