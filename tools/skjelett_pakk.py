"""Pakker skjelettet og øret til siden.
Bruk: python skjelett_pakk.py <skjelett.pkl> <ore.pkl> [--rask]
  skjelett.pkl  fra skjelett_hent_fra_blender.py (Z-Anatomy)
  ore.pkl       fra ore_hent.py (øregang og nerver)
Skriver bones.json, modeller/skjelett-lett.bin (hele skjelettet, vises først), modeller/skjelett-<område>.bin (full detalj) og modeller/ore.bin.
Navn, latin og inndeling i bones.json beholdes; bare geometrien byttes.
"""
import sys, os, json, pickle, re, numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nettpakke import Pakke
from nettverktoy import *
ROT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FING = ['first', 'second', 'third', 'fourth', 'fifth']; DEL = {'p':'Proximal', 'm':'Middle', 'd':'Distal'}
RIB = ['First','Second','Third','Fourth','Fifth','Sixth','Seventh','Eighth','Ninth','Tenth','Eleventh','Twelfth']
FAST = {'pannebein':['Frontal bone'],'bakhodebein':['Occipital bone'],'kilebein':['Sphenoid bone'],
  'silbein':['Ethmoid bone','Anterior cells of ethmoid bone.l*','Middle cells of ethmoid bone.l*','Posterior cells of ethmoid bone.l*'],
  'tinningbein':['Temporal bone.l'],'overkjeve':['Maxilla.l'],'kinnbein':['Zygomatic bone.l'],'nesebein':['Nasal bone.l'],'tarebein':['Lacrimal bone.l'],'ganebein':['Palatine bone.l'],
  'nesemusling':['Inferior nasal concha bone.l'],'plogskjaerbein':['Vomer'],'underkjeve':['Mandible'],'hammer':['Malleus.l'],'ambolt':['Incus.l'],'stigboyle':['Stapes.l'],'tungebein':['Hyoid bone'],
  'c1':['Atlas (C1)'],'c2':['Axis (C2)'],'korsbein':['Sacrum'],'halebein':['Coccyx'],'brystbein':['Manubrium of sternum','Body of sternum','Xiphoid process'],'kragebein':['Clavicle.l'],'skulderblad':['Scapula.l'],
  'overarmsbein':['Humerus.l'],'spolebein':['Radius.l'],'albuebein':['Ulna.l'],'batbein-hand':['Scaphoid bone.l'],'manebein-hand':['Lunate bone.l'],'trekantbein-hand':['Triquetrum bone.l'],'ertebein-hand':['Pisiform bone.l'],
  'store-mangekant-hand':['Trapezium bone.l'],'lille-mangekant-hand':['Trapezoid bone.l'],'hodebein-hand':['Capitate bone.l'],'hakebein-hand':['Hamate bone.l'],'hoftebein':['Hip bone.l'],'larbein':['Femur.l'],'kneskal':['Patella.l'],
  'skinnebein':['Tibia.l'],'leggbein':['Fibula.l'],'haelbein':['Calcaneus.l'],'ankelbein':['Talus.l'],'batbein-fot':['Navicular bone.l'],'terningbein':['Cuboid bone.l'],'indre-kile':['Medial cuneiform bone.l'],
  'midtre-kile':['Intermediate cuneiform bone.l'],'ytre-kile':['Lateral cuneiform bone.l']}
def objekter(id_):
    b = re.sub(r'-[vh]$', '', id_)
    if b == 'issebein': return ['Parietal bone.l' if id_[-1] == 'v' else 'Parietal bone.r']
    if b in FAST: return FAST[b]
    if m := re.match(r'([ctl])(\d+)$', b): return [f'Vertebra {b.upper()}']
    if m := re.match(r'ribbein-(\d+)$', b): return [RIB[int(m[1])-1] + ' rib.l']
    if m := re.match(r'(metacarp|metatars)-(\d)$', b): return [f"{FING[int(m[2])-1].capitalize()} {'metacarpal' if m[1]=='metacarp' else 'metatarsal'} bone.l"]
    if m := re.match(r'(finger|ta)-(\d)([pmd])$', b): return [f"{DEL[m[3]]} phalanx of {FING[int(m[2])-1]} finger of {'hand' if m[1]=='finger' else 'foot'}.l"]
    raise SystemExit('Mangler objekt for ' + id_)
LANGE = {'humerus','radius','ulna','femur','tibia','fibula','clavicula','metacarpus','metatarsus','phal_h','phal_f'}
D = pickle.load(open(sys.argv[1], 'rb')); ORE = pickle.load(open(sys.argv[2], 'rb')); RASK = '--rask' in sys.argv

def hent(navn):
    vs, fs_, o = [], [], 0
    for n in navn:
        sp = n.endswith('*'); v, f = D[n.rstrip('*')]; v, f = sveis(v, f)
        for s in ((1, -1) if sp else (1,)):
            vs.append(v*[s,1,1]); fs_.append((f if s == 1 else f[:, ::-1]) + o); o += len(v)
    return np.concatenate(vs), np.concatenate(fs_)
def lag(jobb):
    """Gjør ett bein klart: jevnere flate, passe mange trekanter, furer og innebygd skygge. Gir full og lett utgave."""
    nokkel, navn, tetthet, minst, mest, lett_del = jobb
    v, f = hent(navn); A = areal(v, f); mal = int(np.clip(A*tetthet, minst, mest)); kilde = len(f)
    if kilde < mal*1.6:                                    # grovt kildenett: del opp og rund av, så kantene forsvinner
        while len(f) < mal*1.6 and len(f) < kilde*16: v, f = del_opp(v, f); v = glatt(v, f, 5)
    elif kilde < 40000: v = glatt(v, f, 1)
    v, f = forenkle(v, f, mal); v, f = sveis(v, f)
    st = np.linalg.norm(np.ptp(v, axis=0)); rekk = float(np.clip(st*.22, .0012, .03))
    ao = skygge(v, f, rekk, 24 if RASK else 72); cav = furer(v, f)
    a = lambda ao, cav: {'o': np.round(np.clip(ao, 0, 1)*63).astype(int)*4, 'c': np.round((cav+1)*15.5).astype(int)*8}
    lv, lf = forenkle(v, f, int(max(60, len(f)*lett_del)), 7); lv, lf = sveis(lv, lf)
    from scipy.spatial import cKDTree
    i = cKDTree(v).query(lv)[1]
    c = v.mean(0); w, U = np.linalg.eigh(np.cov((v-c).T)); ax = U[:, 2]; t = (v-c) @ ax
    return nokkel, kilde, (v, f, a(ao, cav)), (lv, lf, a(ao[i], cav[i])), dict(ax=[round(float(x), 4) for x in ax], c=[round(float(x), 5) for x in c+ax*(t.min()+t.max())/2], h=round(float(np.ptp(t)/2), 5))

def main():
    B = json.load(open(ROT + '/bones.json')); jobber = {}; reg = {}
    for b in B['bones']:
        id_ = b['id']; delt = id_.startswith('issebein'); k = id_ if delt or not b['side'] else id_[:-2]
        for x in ('geo', 'm', 'sp', 'ax'): b.pop(x, None)
        b['m'] = k
        if b['side'] == 'h' and not delt: b['sp'] = 1; continue
        r = b['region']; reg[k] = r
        if b['type'] in ('malleus','incus','stapes'): jobber[k] = (k, objekter(id_), 1e9, 6000, 6000, .12); continue
        tett = {'hode':4.2e5, 'rygg':3.2e5, 'bryst':2.6e5, 'arm':3.4e5, 'bein':2.4e5}[r]
        jobber[k] = (k, objekter(id_), tett, 700, 16000, .16)
    decor = []
    def pynt(n, kind, r, sp, tett, minst):
        k = 'pynt:' + n; decor.append(dict(m=k, kind=kind, region=r, sp=sp)); reg[k] = r; jobber[k] = (k, [n], tett, minst, 3000, .16)
    for n in sorted(D):
        l = 1 if n.endswith('.l') else 0
        if re.search(r'incisor|canine|molar', n): pynt(n, 'tooth', 'hode', l, 6e5, 700)
        elif n.startswith('Costal cartilage'): pynt(n, 'cart', 'bryst', l, 2e5, 400)
        elif n.startswith('Intervertebral') or n == 'Pubic symphysis': pynt(n, 'disc', 'bein' if n[0] == 'P' else 'rygg', 0, 1.6e5, 400)
        elif re.search(r'(Thyroid|Cricoid|Arytenoid|Corniculate) cartilage', n): pynt(n, 'cart', 'hode', l, 2.5e5, 300)
        elif n.startswith('Sesamoid'): pynt(n, 'bone', 'bein', l, 3e5, 300)
    with ProcessPoolExecutor(6) as ex: R = {r[0]: r[1:] for r in ex.map(lag, jobber.values(), chunksize=2)}
    ut = ROT + '/modeller'; os.makedirs(ut, exist_ok=True); filer = {}
    lett = Pakke(); full = {r: Pakke() for r in ('hode','rygg','bryst','arm','bein')}
    for k, (kilde, F, L, akse) in R.items():
        lite = reg[k] == 'hode' and k in ('hammer','ambolt','stigboyle')
        lett.legg(k, *L, steg=1e-5 if lite else 1e-4); full[reg[k]].legg(k, *F, steg=5e-6 if lite else 4e-5)
    for b in B['bones']:
        if b['type'] in LANGE: b['ax'] = R[b['m']][3]
    s = lett.skriv(ut + '/skjelett-lett.bin'); filer['lett'] = dict(fil='modeller/skjelett-lett.bin', b=s, nett=lett.nett)
    for r, p in full.items(): s = p.skriv(f'{ut}/skjelett-{r}.bin'); filer[r] = dict(fil=f'modeller/skjelett-{r}.bin', b=s, nett=p.nett)
    ore = Pakke()
    for k, (v, f, mest, steg) in ORE.items():
        v, f = sveis(v, f)
        while len(f) < mest*.8: v, f = del_opp(v, f); v = glatt(v, f, 4)
        v, f = forenkle(v, f, mest); v, f = sveis(v, f); ao = skygge(v, f, float(np.linalg.norm(np.ptp(v, axis=0))*.2), 48)
        ore.legg(k, v, f, {'o': np.round(ao*63).astype(int)*4, 'c': np.round((furer(v, f)+1)*15.5).astype(int)*8}, steg)
    s = ore.skriv(ut + '/ore.bin'); filer['ore'] = dict(fil='modeller/ore.bin', b=s, nett=ore.nett)
    json.dump(dict(bones=B['bones'], decor=decor, filer=filer), open(ROT + '/bones.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    for k, x in filer.items(): print(k, len(x['nett']), 'nett', sum(g['n'] for g in x['nett'].values())//3, 'trekanter', round(x['b']/1024), 'KB')
if __name__ == '__main__': main()
