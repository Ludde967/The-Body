"""Samler øret i samme koordinater som skjelettet. Bruk: python ore_hent.py <skjelett.pkl> <mappe med OpenEar ETA .ply> <ore.pkl>

- Trommehinnen, sneglehuset og bueganggene: Z-Anatomy.
- Øregangen, ansiktsnerven og chorda tympani: skannet øre fra OpenEar (Sieber m.fl. 2019, CC BY 4.0), lagt på plass ved å passe
  knoklene og trommehinnen mot Z-Anatomy (avvik ca. 0,3 mm).
"""
import sys, pickle, numpy as np, trimesh
from scipy.spatial import cKDTree
D = pickle.load(open(sys.argv[1], 'rb')); ETA = sys.argv[2]
def stiv(P, Q):
    a, b = P.mean(0), Q.mean(0); U, _, V = np.linalg.svd((P-a).T @ (Q-b)); S = np.diag([1, 1, np.sign(np.linalg.det(V.T@U.T))]); R = V.T@S@U.T
    return lambda x: (x-a)@R.T + b
def icp(T, par, andel=.85, n=80):
    for _ in range(n):
        p, q = [], []
        for src, tre, mal in par:
            d, i = tre.query(T(src)); j = np.argsort(d)[:int(len(d)*andel)]; p.append(src[j]); q.append(mal[i[j]])
        p, q = np.concatenate(p), np.concatenate(q); T = stiv(p, q)
    print('avvik mm', round(1000*float(np.sqrt(((T(p)-q)**2).sum(1).mean())), 3)); return T
L = lambda n: trimesh.load(f'{ETA}/{n}.ply')
PAR = {'Malleus':'Malleus.l','Incus':'Incus.l','Stapes':'Stapes.l','Tympanic_Drum':'Tympanic membrane.l','Scala_Tympani':'Cochlea.l'}
A = {k: L(k) for k in PAR}; T = stiv(np.array([A[k].centroid/1000 for k in PAR]), np.array([trimesh.Trimesh(*D[v]).centroid for v in PAR.values()]))
T = icp(T, [(A[k].vertices[::3]/1000, cKDTree(D[PAR[k]][0]), D[PAR[k]][0]) for k in list(PAR)[:4]])
o = {'trommehinne': (*D['Tympanic membrane.l'], 3000, 5e-6), 'sneglehus': (*D['Cochlea.l'], 9000, 8e-6), 'buegang': (*D['Vestibule.l'], 9000, 8e-6)}
for k, n, m in (('oregang','External_Auditory_Canal',7000), ('ansiktsnerve','Facial_Nerve',6000), ('chorda','Chorda_Tympani',2500)): x = L(n); o[k] = (T(x.vertices/1000), x.faces, m, 1e-5)
pickle.dump(o, open(sys.argv[3], 'wb'))
