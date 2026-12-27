"""Pakker små 3D-modeller til oppgavedelen (oppgaver.html).

Hver modell er et utvalg strukturer hentet fra datafilene til skjelettet, organene og blodårene, slik at en oppgave
bare laster det den trenger. Navn og latin følger med fra kildefilene, så de rettes ett sted.

Kjør fra rotmappen:  python3 tools/oppgave_modeller.py
Skriver oppgaver/modeller/<fil>.bin (gzip) og oppgaver/modeller/modeller.json.

Syntaks for deler: «organer:leveren», «skjelett:brystbein», «blodarer:basilaris».
Slutt med «-h» eller «-v» for bare den ene siden. Deler med to sider tas ellers med på begge sider.
"spor" er strukturene det spørres om, "med" er bare med for sammenhengen.
"""
import json, re
from pathlib import Path
from nettpakke import Kropp, Pakke, lettere

ROT = Path(__file__).resolve().parent.parent
UT = ROT / 'oppgaver' / 'modeller'

def o(*ids): return ['organer:' + i for i in ids]
def s(*ids): return ['skjelett:' + i for i in ids]
def b(*ids): return ['blodarer:' + i for i in ids]

HJERTE = o('hoyre-forkammer', 'hoyre-hjertekammer', 'venstre-forkammer', 'venstre-hjertekammer', 'aorta', 'lungearterien', 'lungevenene',
           'ovre-hulvene', 'nedre-hulvene')
KLAFFER = o('trikuspidalklaffen', 'mitralklaffen', 'pulmonalklaffen', 'aortaklaffen')
LAPPER = o('hoyre-overlapp', 'midtlappen', 'hoyre-underlapp', 'venstre-overlapp', 'venstre-underlapp')
RIBBEIN = [f'ribbein-{n}-{side}' for n in range(1, 13) for side in 'hv']
VIRVLER = [f't{n}' for n in range(1, 13)]

# kam: retningen kameraet ser fra (x: kroppens venstre er +, y: opp, z: forfra er +). zoom: under 1 er nærmere.
# snitt: [normal, avstand fra origo, *deler] skjærer bort alt foran planet, så du ser inn. Uten deler gjelder det alle.
# klipp: [ymin, ymax] kutter lange kar over og under modellen.
MODELLER = {
  'hjertet-forfra': dict(navn='Hjertet forfra', tema='hjerte', kam=[.12, .1, 1], klipp=[1.19, 1.42], bunt='hjerte',
    spor=HJERTE[:2] + HJERTE[3:6] + HJERTE[7:] , med=HJERTE[2:3] + HJERTE[6:7] + o('kransarteriene', 'hjertets-vener')),
  'hjertet-bakfra': dict(navn='Hjertet bakfra', tema='hjerte', kam=[.1, .12, -1], klipp=[1.19, 1.42], bunt='hjerte',
    spor=o('venstre-forkammer', 'lungevenene', 'hoyre-forkammer', 'venstre-hjertekammer', 'nedre-hulvene', 'ovre-hulvene', 'lungearterien'), med=o('aorta', 'hoyre-hjertekammer', 'kransarteriene', 'hjertets-vener')),
  'hjertet-apnet': dict(navn='Hjertet åpnet', tema='hjerte', kam=[.05, .12, 1], klipp=[1.21, 1.39], bunt='hjerte', snitt=[[0, 0, 1], .03],
    spor=o('hoyre-forkammer', 'hoyre-hjertekammer', 'venstre-forkammer', 'venstre-hjertekammer', 'aorta', 'lungearterien') + KLAFFER[:2] + KLAFFER[3:], med=KLAFFER[2:3] + o('ovre-hulvene', 'lungevenene', 'papillemusklene')),
  'brystkassen': dict(navn='Brystkassen', tema='bevegelse', kam=[.25, .08, 1], bunt='brystkassen', pynt=[('bryst', 'cart'), ('rygg', 'disc')],
    spor=s('brystbein', 'kragebein-v', 'skulderblad-v', 'ribbein-1-h', 'ribbein-5-v', 'ribbein-11-v', 'overarmsbein-h'),
    med=s(*[r for r in RIBBEIN if r not in ('ribbein-1-h', 'ribbein-5-v', 'ribbein-11-v')], *VIRVLER, 'overarmsbein-v', 'kragebein-h', 'skulderblad-h'), klipp=[1.05, 1.6]),
  'hodeskallen': dict(navn='Hodeskallen fra siden', tema='bevegelse', kam=[1, .1, .45], bunt='hodeskallen', pynt=[('hode', 'tooth')],
    spor=s('pannebein', 'issebein-v', 'tinningbein-v', 'bakhodebein', 'kilebein', 'kinnbein-v', 'overkjeve-v', 'underkjeve', 'nesebein-v'),
    med=s('issebein-h', 'tinningbein-h', 'overkjeve-h', 'kinnbein-h', 'nesebein-h', 'silbein', 'tarebein-v', 'tarebein-h', 'ganebein-v', 'ganebein-h', 'plogskjaerbein')),
  'bekkenet': dict(navn='Bekkenet og låret', tema='bevegelse', kam=[.3, .1, 1], klipp=[.38, 1.3], bunt='beinet',
    spor=s('hoftebein-v', 'korsbein', 'l5', 'larbein-v', 'kneskal-v'), med=s('hoftebein-h', 'larbein-h', 'kneskal-h', 'l4')),
  'foten': dict(navn='Foten fra siden', tema='bevegelse', kam=[1, .3, .5], klipp=[-.1, .2], bunt='beinet',
    spor=s('skinnebein-v', 'leggbein-v', 'ankelbein-v', 'haelbein-v', 'batbein-fot-v', 'terningbein-v', 'metatars-5-v'),
    med=s('indre-kile-v', 'midtre-kile-v', 'ytre-kile-v', *[f'metatars-{n}-v' for n in range(1, 5)], *[f'ta-{n}p-v' for n in range(1, 6)], 'ta-1d-v', *[f'ta-{n}{d}-v' for n in range(2, 6) for d in 'md'])),
  'lungene': dict(navn='Lungene og luftveiene', tema='lunger', kam=[0, .05, 1], bunt='lungene',
    spor=LAPPER + o('luftroret', 'mellomgulvet'), med=o('bronkiene')),
  'luftveiene': dict(navn='Luftveiene uten lungene', tema='lunger', kam=[.35, .05, 1], bunt='luftveiene',
    spor=o('strupelokket', 'skjoldbrusken', 'ringbrusken', 'luftroret', 'bronkiene'), med=[]),
  'nyrene': dict(navn='Nyrene og urinveiene', tema='nyrer', kam=[.1, .1, 1], klipp=[.8, 1.24], bunt='nyrene',
    spor=o('nyren', 'binyren', 'urinlederen', 'urinblaeren', 'nyrebekkenet') + b('aorta-abdominalis', 'cava-inferior', 'renalis', 'v-renalis'), med=[]),
  'fordoyelsen': dict(navn='Fordøyelsesorganene', tema='fordoyelse', kam=[.05, .05, 1], klipp=[.8, 1.28], bunt='fordoyelsen',
    spor=o('spiseroret', 'leveren', 'galleblaeren', 'magesekken', 'tynntarmen', 'oppadstigende-kolon', 'tverrgaende-kolon', 'nedadstigende-kolon', 'sigmoideum', 'milten'),
    med=o('tolvfingertarmen', 'bukspyttkjertelen', 'endetarmen', 'blindtarmen')),
  'galleveier': dict(navn='Bukspyttkjertelen og galleveiene', tema='fordoyelse', kam=[.05, .05, 1], bunt='galleveier',
    spor=o('tolvfingertarmen', 'bukspyttkjertelen', 'galleblaeren', 'gallegangen', 'milten', 'portaren'), med=[]),
  'hjernen-utenfra': dict(navn='Hjernen fra siden', tema='nerve', kam=[1, .15, .25], bunt='hjernen',
    spor=o('pannelappen-v', 'isselappen-v', 'tinninglappen-v', 'bakhodelappen-v', 'lillehjernen', 'forlengede-marg'), med=o('hjernebjelken', 'pons')),
  'hjernen-innenfra': dict(navn='Hjernen delt i midten', tema='nerve', kam=[1, .05, .1], bunt='hjernen',
    spor=o('pannelappen-h', 'isselappen-h', 'bakhodelappen-h', 'gyrus-cinguli-h', 'hjernebjelken', 'thalamus-h', 'midthjernen', 'pons', 'forlengede-marg', 'lillehjernen', 'hypofysen', 'epifysen'),
    med=o('tinninglappen-h', 'fornix-h'), snitt=[[1, 0, 0], .0012, 'organer:hjernebjelken', 'organer:midthjernen', 'organer:pons', 'organer:forlengede-marg', 'organer:lillehjernen']),
  'dype-kjerner': dict(navn='De dype kjernene i hjernen', tema='nerve', kam=[1, .35, .7], bunt='dype-kjerner',
    spor=o('thalamus-v', 'nucleus-caudatus-v', 'putamen-v', 'hippocampus-v', 'amygdala-v', 'hypofysen', 'midthjernen', 'pons'), med=o('globus-pallidus-v', 'forlengede-marg')),
  'halsen': dict(navn='Kjertlene i halsen', tema='hormoner', kam=[.3, .1, 1], klipp=[1.4, 1.54], bunt='halsen',
    spor=o('skjoldbruskkjertelen', 'skjoldbrusken', 'luftroret') + b('carotis-communis', 'jugularis-interna'), med=o('strupelokket', 'ringbrusken')),
  'halsen-bakfra': dict(navn='Halsen bakfra', tema='hormoner', kam=[.25, .1, -1], klipp=[1.42, 1.54], bunt='halsen',
    spor=o('biskjoldbruskkjertlene', 'skjoldbruskkjertelen', 'ringbrusken', 'luftroret', 'skjoldbrusken'), med=o('strupelokket')),
  'kvinne': dict(navn='Kvinnens indre kjønnsorganer', tema='kjonn', kam=[.2, .45, 1], bunt='kvinne', kjonn='f',
    spor=o('livmoren', 'livmorhalsen', 'eggstokken', 'egglederen', 'skjeden', 'runde-livmorband', 'eggstokkbandet'), med=[]),
  'mann': dict(navn='Mannens kjønnsorganer fra siden', tema='kjonn', kam=[1, .1, .35], bunt='mann', kjonn='m',
    spor=o('urinblaeren', 'prostata', 'saedblaeren-v', 'saedlederen-v', 'testikkelen-v', 'bitestikkelen-v', 'penis', 'endetarmen'), med=[]),
}

# Vanlige navn som også skal godtas når studenten skriver, i tillegg til dem i kildefilene
EKSTRA = {
  'hoyre-forkammer': ['høyre atrium'], 'venstre-forkammer': ['venstre atrium'], 'hoyre-hjertekammer': ['høyre ventrikkel'], 'venstre-hjertekammer': ['venstre ventrikkel'],
  'lungearterien': ['pulmonalarterien', 'lungestammen', 'arteria pulmonalis'], 'ovre-hulvene': ['øvre hulvene', 'vena cava superior'], 'nedre-hulvene': ['nedre hulvene', 'vena cava inferior'],
  'mitralklaffen': ['bikuspidalklaffen', 'valva bicuspidalis'], 'mellomgulvet': ['diafragma'], 'luftroret': ['trakea'], 'nyren': ['nyre'], 'bukspyttkjertelen': ['pankreas'],
  'tolvfingertarmen': ['duodenum'], 'skjoldbruskkjertelen': ['tyreoidea', 'thyroidea'], 'spiseroret': ['øsofagus', 'esophagus'], 'magesekken': ['ventriculus', 'ventrikkel'],
  'cava-inferior': ['nedre hulvene', 'vena cava inferior'], 'aorta-abdominalis': ['aorta'], 'overkjeve': ['overkjeve', 'overkjeven'],
  'tynntarmen': ['jejunum', 'ileum', 'intestinum tenue'], 'milten': ['lien', 'splen'], 'forlengede-marg': ['medulla oblongata'], 'synsnervekrysningen': ['chiasma'],
}

def les():
    K = Kropp(ROT)
    return K, {'skjelett': {x['id']: x for x in K.bein['bones']}, 'organer': {x['id']: x for x in K.org['organs']}, 'blodarer': {x['id']: x for x in K.kar['vessels']}}

def finn(kilder, ref):
    """Gir (kilde, oppføring, [(side, nett)])"""
    kilde, id_ = ref.split(':'); poster = kilder[kilde]
    if id_ in poster:
        d = poster[id_]
        if kilde == 'skjelett': return kilde, d, [('', d)]
        return kilde, d, [('', d['geo'] if kilde == 'blodarer' else d['geo']['p'])] if 'p' in d['geo'] else [(k, d['geo'][k]) for k in 'hv']
    base, side = id_[:-2], id_[-1]; d = poster[base]
    return kilde, d, [(side, d['geo'][side])]

MAKS = 160000  # trekanter per pakke, så en oppgave laster raskt også på mobil

def main():
    UT.mkdir(parents=True, exist_ok=True)
    K, kilder = les(); bunter = {}; ut = {}
    T1, T12 = [K.bein['filer']['lett']['nett'][kilder['skjelett'][x]['m']][k][1] for x, k in (('t1', 'mn'), ('t12', 'mn'))]
    for mid, m in MODELLER.items():
        bunt = bunter.setdefault(m['bunt'], {'nett': {}, 'deler': {}})
        def ta(ref):
            kilde, d, geoer = finn(kilder, ref); base = f"{kilde}:{d['id']}"; ider = []
            for side, geo in geoer:
                nokkel = base + ('-' + side if side else '')
                if nokkel not in bunt['deler']:
                    if m.get('kjonn') == 'f' and 'geoF' in d: geo = d['geoF']['p']
                    kind = d.get('kind') or 'bein'
                    bunt['deler'][nokkel] = {'kind': kind} | ({'ax': d['ax'] if not d.get('sp') else {'ax': [-d['ax']['ax'][0], *d['ax']['ax'][1:]], 'c': [-d['ax']['c'][0], *d['ax']['c'][1:]], 'h': d['ax']['h']}} if d.get('ax') else {})
                    bunt['nett'][nokkel] = K.knokkel(geo) if kilde == 'skjelett' else K.organ(geo) if kilde == 'organer' else K.aare(geo)
                ider.append(nokkel)
            ledd = re.sub(r'\s*\(.*?\)', '', d['no'])
            return {'id': ref, 'no': ledd, 'la': d['la'], 'alt': d.get('alt', []) + EKSTRA.get(re.sub('-[hv]$', '', d['id']), []), 'deler': ider}
        spor = [ta(r) for r in m['spor']]; med = [i for r in m['med'] for i in ta(r)['deler']]
        # Navn som er like (venstre og høyre side av samme bein) får siden med i navnet
        for f in ('no', 'la'):
            like = {}
            for x in spor: like.setdefault(x[f], []).append(x)
            for gruppe in like.values():
                if len(gruppe) > 1:
                    for x in gruppe: x[f] += {'h': ' (høyre)', 'v': ' (venstre)'}[x['id'][-1]] if f == 'no' else {'h': ' dextra', 'v': ' sinistra'}[x['id'][-1]]
        # brusk og tenner hører med, men spørres det ikke om
        for d in K.bein['decor']:
            if (d['region'], d['kind']) not in m.get('pynt', ()): continue
            if d['kind'] == 'disc' and not T12 < K.bein['filer']['lett']['nett'][d['m']]['mn'][1] < T1: continue  # bare skivene mellom brystvirvlene
            for sp in (0, 1) if d['sp'] else (0,):
                nokkel = d['m'] + ('-h' if sp else ''); med.append(nokkel)
                if nokkel not in bunt['deler']: bunt['deler'][nokkel] = {'kind': d['kind']}; bunt['nett'][nokkel] = K.knokkel({'m': d['m'], 'sp': sp})
        ut[mid] = {k: m[k] for k in ('navn', 'tema', 'kam', 'bunt', 'klipp', 'snitt', 'zoom') if k in m} | {'spor': spor, 'med': med}
    for navn, bunt in bunter.items():
        tot = sum(len(f) for _, f, _ in bunt['nett'].values()); p = Pakke()
        for k, (v, f, a) in bunt['nett'].items(): bunt['deler'][k]['geo'] = p.legg(k, *lettere(v, f, a, max(400, int(len(f)*min(1, MAKS/tot)))))
        p.skriv(UT / f'{navn}.bin')
        print(navn, len(bunt['deler']), 'deler', round((UT / f'{navn}.bin').stat().st_size / 1024), 'KB')
    (UT / 'modeller.json').write_text(json.dumps({'modeller': ut, 'bunter': {n: x['deler'] for n, x in bunter.items()}}, ensure_ascii=False, separators=(',', ':')))

if __name__ == '__main__': main()
