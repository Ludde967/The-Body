"""Felles bearbeiding av 3D-nett: sveising, glatting, forenkling, furer og innebygd skygge."""
import numpy as np, fast_simplification as fs

def sveis(v, f, tol=1e-6):
    _, i, inv = np.unique(np.round(np.asarray(v, float) / tol).astype(np.int64), axis=0, return_index=True, return_inverse=True); inv = inv.reshape(-1)
    f = inv[f]; ok = (f[:,0]!=f[:,1]) & (f[:,1]!=f[:,2]) & (f[:,0]!=f[:,2]); return np.asarray(v, float)[i], f[ok]
def areal(v, f): return np.linalg.norm(np.cross(v[f[:,1]]-v[f[:,0]], v[f[:,2]]-v[f[:,0]]), axis=1).sum() / 2
def kanter(f): return np.sort(np.concatenate([f[:,[0,1]], f[:,[1,2]], f[:,[2,0]]]), axis=1)
def del_opp(v, f):
    ue, inv = np.unique(kanter(f), axis=0, return_inverse=True); inv = inv.reshape(-1); n, m = len(v), len(f)
    a, b, c = f.T; ab, bc, ca = inv[:m]+n, inv[m:2*m]+n, inv[2*m:]+n
    return np.concatenate([v, (v[ue[:,0]]+v[ue[:,1]])/2]), np.concatenate([np.c_[a,ab,ca], np.c_[ab,b,bc], np.c_[ca,bc,c], np.c_[ab,bc,ca]])
def glatt(v, f, it=4, lam=.5, mu=-.53):
    """Taubin-glatting: runder av kanter uten at formen krymper. Åpne kanter holdes fast."""
    from scipy.sparse import csr_matrix, diags
    ue, cnt = np.unique(kanter(f), axis=0, return_counts=True); n = len(v)
    A = csr_matrix((np.ones(len(ue)*2), (np.r_[ue[:,0], ue[:,1]], np.r_[ue[:,1], ue[:,0]])), (n, n)); g = np.asarray(A.sum(1)).ravel()
    L = diags(1/np.maximum(g, 1)) @ A; fast = np.zeros(n, bool); fast[ue[cnt == 1].ravel()] = True; fast |= g == 0
    for _ in range(it):
        for k in (lam, mu): d = L @ v - v; d[fast] = 0; v = v + k*d
    return v
def forenkle(v, f, mal, agg=5):
    if len(f) <= mal: return v, f
    a, b = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_reduction=1 - mal/len(f), agg=agg); return a.astype(float), b.astype(np.int64)
def normaler(v, f):
    n = np.zeros_like(v); fn = np.cross(v[f[:,1]]-v[f[:,0]], v[f[:,2]]-v[f[:,0]])
    for k in range(3): np.add.at(n, f[:,k], fn)
    return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-15)
def furer(v, f, runder=3):
    """Innhulhet per punkt, -1 (rygg) til 1 (fure)."""
    from scipy.sparse import csr_matrix, diags
    n = normaler(v, f); e = np.unique(kanter(f), axis=0); m = len(v)
    A = csr_matrix((np.ones(len(e)*2), (np.r_[e[:,0], e[:,1]], np.r_[e[:,1], e[:,0]])), (m, m)); g = np.maximum(np.asarray(A.sum(1)).ravel(), 1); W = diags(1/g) @ A
    l = np.linalg.norm(v[e[:,0]]-v[e[:,1]], axis=1); el = (np.bincount(e[:,0], l, m) + np.bincount(e[:,1], l, m)) / g
    c = ((W @ v - v) * n).sum(1) / np.maximum(el, 1e-9)
    for _ in range(runder): c = .5*c + .5*(W @ c)
    return np.clip(c / (np.percentile(np.abs(c), 95) + 1e-9), -1, 1)
def skygge(v, f, rekkevidde, straler=64, hindre=None):
    """Innebygd dybdeskygge (0 = helt innestengt, 1 = helt fri) fra stråler i halvkulen over hvert punkt."""
    import trimesh
    from trimesh.ray.ray_pyembree import RayMeshIntersector
    H = trimesh.Trimesh(*(hindre or (v, f)), process=False); R = RayMeshIntersector(H, scale_to_box=False); n = normaler(v, f)
    i = np.arange(straler) + .5; ph = np.pi*(1+5**.5)*i; r = np.sqrt(i/straler); z = np.sqrt(1-r*r); L = np.c_[r*np.cos(ph), r*np.sin(ph), z]
    h = np.where(np.abs(n[:,:1]) > .9, [[0., 1, 0]], [[1., 0, 0]]); t = np.cross(n, h); t /= np.maximum(np.linalg.norm(t, axis=1, keepdims=True), 1e-9); b = np.cross(n, t)
    o = v + n * rekkevidde * .012; ut = np.zeros(len(v))
    for d in L:
        D = t*d[0] + b*d[1] + n*d[2]; pos, ray, _ = R.intersects_location(o, D, multiple_hits=False)
        av = np.linalg.norm(pos - o[ray], axis=1); ut[ray] += np.clip(1 - av/rekkevidde, 0, 1)
    return 1 - ut/straler
