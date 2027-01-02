"""Pakker dybdesidene (ledd, lymfe, hjerne, øye og flere) til dybde/<tema>.json og dybde/<tema>.bin.
Bruk: python tools/tillegg_pakk.py <nett.pkl>,<linjer.pkl> <tema> [<tema> …]
  Filene kommer fra tillegg_hent_fra_blender.py og tillegg_linjer_fra_blender.py. Navn og tekster står i tools/tillegg/<tema>.py, der de rettes.
  --tekst  skriver bare tekstene på nytt og beholder geometrien.
Et tema har listen O (delene med navn) og kan ha PYNT (deler uten navn), LEDD (fakta per gruppe) og egne(D) som lager nett selv.
Deler som finnes på begge sider lagres bare for venstre side, og speiles i nettleseren."""
import sys, os, json, pickle, importlib, numpy as np
from concurrent.futures import ProcessPoolExecutor
HER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HER); ROT = os.path.dirname(HER)
from nettpakke import Pakke
from nettverktoy import *
def slaa(deler):
    o = 0; V, F = [], []
    for v, f in deler: V.append(v); F.append(np.asarray(f) + o); o += len(v)
    return np.concatenate(V), np.concatenate(F)
def lag(j):
    k, (v, f), o = j; v, f = sveis(np.asarray(v, float), np.asarray(f), 2e-6); A = areal(v, f)
    if o.get('glatt', 1) and len(f) < 1500:
        while len(f) < min(900, o['mest']) : v, f = del_opp(v, f); v = glatt(v, f, 3)
    v, f = forenkle(v, f, int(np.clip(A*o['tett'], o['minst'], o['mest'])), 4); v, f = sveis(v, f)
    st = np.linalg.norm(np.ptp(v, axis=0)); ao = skygge(v, f, float(np.clip(st*.2, .0006, .02)), 48); c = furer(v, f) if len(f) > 60 else np.zeros(len(v))
    return k, v, f, {'o': np.round(np.clip(ao, 0, 1)*63).astype(int)*4, 'c': np.round((np.nan_to_num(c)+1)*15.5).astype(int)*8}
def main():
    arg = [a for a in sys.argv[1:] if a[0] != '-']; tekst = '--tekst' in sys.argv
    D = None
    if not tekst:
        a, b, *mer = arg[0].split(','); D = pickle.load(open(a, 'rb')); L, H = pickle.load(open(b, 'rb')); D = {**H, **D, '__lin__': L}
        for m in mer: D = {**pickle.load(open(m, 'rb')), **D}                # innvollene og årene, fra tillegg_hent_innvoller.py
    for tema in arg[0 if tekst else 1:]:
        T = importlib.import_module('tillegg.' + tema); ut = f'{ROT}/dybde/{tema}'
        egne = T.egne(D) if hasattr(T, 'egne') and not tekst else {}; jobber = []; deler = []; pynt = []
        std = dict(tett=3e5, minst=300, mest=6000, steg=4e-5); std.update(getattr(T, 'STD', {}))
        def nett(k, navn, mid, valg):
            L = []
            for n in navn:
                if n in egne: L.append(egne[n]); continue
                sider = [n + s for s in ('.l', '.r') if n + s in D] if mid else [n + '.l']
                L += [D[x] for x in (sider if sider and sider[0] in D else [n])]
            jobber.append((k, slaa(L), {**std, **valg}))
        for d in T.O:
            e = {k: v for k, v in d.items() if k not in ('z', 'mid', 'valg', 'snitt') and v not in ('', [], None)}; e['m'] = d['id']
            if not d['mid']: e['par'] = 1
            if not tekst: nett(d['id'], d['z'], d['mid'], d.get('valg', {}))
            for variant, navn in (d.get('snitt') or {}).items():
                e.setdefault('snitt', {})[variant] = f"{d['id']}:{variant}"
                if not tekst: nett(f"{d['id']}:{variant}", navn, True, d.get('valg', {}))
            deler.append(e)
        for i, p in enumerate(getattr(T, 'PYNT', [])):
            e = {k: v for k, v in p.items() if k not in ('z', 'mid', 'valg')}; e['m'] = f'pynt{i}'
            if not p.get('mid', True): e['par'] = 1
            if not tekst: nett(e['m'], p['z'], p.get('mid', True), p.get('valg', {}))
            pynt.append(e)
        if tekst: fil = json.load(open(ut + '.json'))['fil']
        else:
            P = Pakke()
            with ProcessPoolExecutor(4) as ex:
                for k, v, f, a in ex.map(lag, jobber, chunksize=2): P.legg(k, v, f, a, steg=next(j[2]['steg'] for j in jobber if j[0] == k))
            b = P.skriv(ut + '.bin'); fil = dict(fil=f'dybde/{tema}.bin', b=b, nett=P.nett)
            print(tema, len(deler), 'deler', sum(g['n'] for g in P.nett.values())//3, 'trekanter', b, 'bytes')
        J = dict(deler=deler, pynt=pynt, fil=fil)
        if hasattr(T, 'LEDD'): J['grupper'] = {k: dict(la=v[0], felt=[['Type', v[1]], ['Bevegelser', v[2]]], om=v[3]) for k, v in T.LEDD.items()}
        if hasattr(T, 'GRUPPER'): J['grupper'] = T.GRUPPER
        if tekst: J['ekstra'] = json.load(open(ut + '.json')).get('ekstra')
        elif getattr(T, 'EKSTRA', None): J['ekstra'] = T.EKSTRA
        if not J.get('ekstra'): J.pop('ekstra', None)
        json.dump(J, open(ut + '.json', 'w'), ensure_ascii=False, separators=(',', ':'))
if __name__ == '__main__': main()
