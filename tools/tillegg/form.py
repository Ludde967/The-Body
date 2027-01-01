"""Enkle former til det som ikke finnes i Z-Anatomy: rør langs en linje, knuter og myke kurver. Mål i meter."""
import numpy as np
from scipy.interpolate import CubicSpline
def kurve(pts, n=80, mm=True):
    p = np.array(pts, float) / (1000 if mm else 1); t = np.r_[0, np.cumsum(np.maximum(np.linalg.norm(np.diff(p, axis=0), axis=1), 1e-9)**.5)]
    return CubicSpline(t, p)(np.linspace(0, t[-1], n))
def jevn(p, steg):
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; i = np.r_[True, np.diff(d) > 1e-9]; d, p = d[i], p[i]; n = max(2, int(d[-1]/steg)+1); s = np.linspace(0, d[-1], n)
    return np.stack([np.interp(s, d, p[:, k]) for k in range(3)], 1)
def ror(p, r, n=10, lukk=True):
    """Rør langs p. r er ett tall eller én radius per punkt."""
    p = np.asarray(p, float); r = np.broadcast_to(np.asarray(r, float), len(p)); s = np.diff(p, axis=0); s /= np.maximum(np.linalg.norm(s, axis=1), 1e-12)[:, None]
    t = np.r_[s[:1], s[:-1]+s[1:], s[-1:]]; t /= np.maximum(np.linalg.norm(t, axis=1), 1e-12)[:, None]
    u = np.cross(t[0], [0, 0, 1.] if abs(t[0][2]) < .9 else [1., 0, 0]); u /= np.linalg.norm(u); V, F = [], []; a = np.arange(n)*2*np.pi/n
    for i in range(len(p)):
        u = u - t[i]*(u@t[i]); u /= np.linalg.norm(u); w = np.cross(t[i], u); V.append(p[i] + r[i]*(np.cos(a)[:, None]*u + np.sin(a)[:, None]*w))
    V = np.concatenate(V + [p[:1]-t[:1]*r[0]*.6, p[-1:]+t[-1:]*r[-1]*.6]); j = np.arange(n); k = (j+1) % n; m = len(p)
    for i in range(m-1): F += [np.c_[i*n+j, i*n+k, (i+1)*n+k], np.c_[i*n+j, (i+1)*n+k, (i+1)*n+j]]
    if lukk: c = m*n; F += [np.c_[k, j, np.full(n, c)], np.c_[c-n+j, c-n+k, np.full(n, c+1)]]
    else: V = V[:-2]
    return V, np.concatenate(F)
def kule(c, r, n=16, m=10):
    """Ellipsoide med senter c og halvakser r."""
    c = np.asarray(c, float); r = np.broadcast_to(np.asarray(r, float), 3); th = np.linspace(0, np.pi, m+1)[1:-1]; ph = np.arange(n)*2*np.pi/n
    V = [[0, 1, 0]] + [[np.sin(t)*np.cos(f), np.cos(t), np.sin(t)*np.sin(f)] for t in th for f in ph] + [[0, -1, 0]]; F = []; j = np.arange(n); k = (j+1) % n
    F += [np.c_[np.zeros(n, int), 1+k, 1+j]]
    for i in range(m-2): a = 1+i*n; F += [np.c_[a+j, a+k, a+n+k], np.c_[a+j, a+n+k, a+n+j]]
    a = 1+(m-2)*n; F += [np.c_[a+j, a+k, np.full(n, a+n)]]
    return c + np.array(V)*r, np.concatenate(F)
def slaa(d):
    o = 0; V, F = [], []
    for v, f in d: V.append(v); F.append(np.asarray(f)+o); o += len(v)
    return np.concatenate(V), np.concatenate(F)
speil = lambda m: (m[0]*[-1, 1, 1], m[1][:, ::-1])
