/* Leser 3D-nettene i modeller/ (pakket av tools/nettpakke.py).
   Punktene ligger som forskjell fra forrige punkt og trekantene som avstand fra nyeste punkt, så filene blir små. */
import * as THREE from 'three';

/** Henter en fil og pakker ut gzip. framdrift(hentet, totalt) kalles underveis. */
export async function hentPakke(url, framdrift){
  const res = await fetch(url); if (!res.ok) throw new Error(url + ': ' + res.status);
  let u8;
  if (framdrift && res.body){
    const tot = +res.headers.get('content-length') || 0, r = res.body.getReader(), deler = []; let n = 0;
    for (;;){ const {done, value} = await r.read(); if (done) break; deler.push(value); n += value.length; framdrift(n, tot); }
    u8 = new Uint8Array(n); let o = 0; for (const d of deler){ u8.set(d, o); o += d.length; }
  } else u8 = new Uint8Array(await res.arrayBuffer());
  if (u8[0] !== 0x1f || u8[1] !== 0x8b) return u8; // allerede pakket ut av nettleseren
  return new Uint8Array(await new Response(new Blob([u8]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
}

/** Bygger geometrien til ett nett. Verdier per punkt: o = innebygd skygge, c = furer, s = senevev. */
export function pakkUt(b, g){
  const n = g.v, pos = new Float32Array(n*3), hi = n*3;
  for (let k = 0; k < 3; k++){
    let q = 0; const o = g.p + k*n, m = g.mn[k];
    for (let i = 0; i < n; i++){ const z = b[o+i] | b[o+hi+i] << 8; q += (z >> 1) ^ -(z & 1); pos[i*3+k] = m + q*g.s; }
  }
  const m = g.n, idx = n > 65535 ? new Uint32Array(m) : new Uint16Array(m), p = g.i; let topp = 0;
  for (let i = 0; i < m; i++){ let c = b[p+i] | b[p+m+i] << 8; if (g.w) c |= b[p+2*m+i] << 16; idx[i] = topp - c; if (c === 0) topp++; }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setIndex(new THREE.BufferAttribute(idx, 1));
  const byte = (navn, felt, std) => {
    const a = new Uint8Array(n);
    if (g[felt] === undefined) a.fill(std); else { let v = 0; for (let i = 0; i < n; i++) a[i] = v = (v + b[g[felt]+i]) & 255; }
    geo.setAttribute(navn, new THREE.BufferAttribute(a, 1, true));
  };
  byte('ao', 'o', 252); byte('cav', 'c', 124); if (g.t !== undefined) byte('sec', 't', 0);
  if (g.r !== undefined) byte('reg', 'r', 0); // nummeret til hudområdet
  if (g.fx !== undefined) for (const k of ['fx', 'fy', 'fz']) byte(k, k, 127); // retningen til muskelfibrene
  if (g.tl !== undefined){ // plassen på tvers av fibrene, i 0,1 mm, delt i lav og høy byte
    const a = new Float32Array(n); let l = 0, h = 0; for (let i = 0; i < n; i++){ l = (l + b[g.tl+i]) & 255; h = (h + b[g.th+i]) & 255; a[i] = ((l | h << 8) - 32768)*1e-4; }
    geo.setAttribute('tverr', new THREE.BufferAttribute(a, 1));
  }
  geo.computeVertexNormals();
  geo.boundingBox = new THREE.Box3(new THREE.Vector3(...g.mn), new THREE.Vector3(...g.mx));
  geo.boundingSphere = geo.boundingBox.getBoundingSphere(new THREE.Sphere());
  return geo;
}

/** Gjør et grovt nett rundere (Phong-tessellering): hver trekant deles i fire, og de nye punktene legges på den krumme flaten som normalene beskriver.
    Skarpe kanter og åpne render står i ro. Kjøres til nettet har rundt `mal` trekanter, høyst `runder` ganger. */
export function finere(geo, mal = 9000, runder = 2){
  for (let r = 0; r < runder && geo.index.count/3 < mal; r++){
    const A = geo.attributes, P = A.position.array, N = A.normal.array, I = geo.index.array, nv = P.length/3, kant = new Map(), par = [], nI = new Uint32Array(I.length*4);
    const midt = (a, b) => { const k = a < b ? a*nv + b : b*nv + a; let e = kant.get(k); if (!e){ e = {i: nv + par.length/2, n: 0}; kant.set(k, e); par.push(a, b); } e.n++; return e.i; };
    for (let i = 0, o = 0; i < I.length; i += 3){ const a = I[i], b = I[i+1], c = I[i+2], x = midt(a, b), y = midt(b, c), z = midt(c, a); nI.set([a, x, z, x, b, y, z, y, c, x, y, z], o); o += 12; }
    const m = par.length/2, ut = new THREE.BufferGeometry(), nP = new Float32Array((nv + m)*3); nP.set(P);
    for (const e of kant.values()){
      const j = e.i - nv, a = par[j*2]*3, b = par[j*2+1]*3, o = e.i*3, dx = P[b]-P[a], dy = P[b+1]-P[a+1], dz = P[b+2]-P[a+2];
      let x = P[a] + dx/2, y = P[a+1] + dy/2, z = P[a+2] + dz/2;
      if (e.n === 2 && N[a]*N[b] + N[a+1]*N[b+1] + N[a+2]*N[b+2] > .72){
        const s = (dx*N[a] + dy*N[a+1] + dz*N[a+2])*.1875, t = (dx*N[b] + dy*N[b+1] + dz*N[b+2])*.1875; // midten flyttet mot tangentplanene i begge endene
        x += t*N[b] - s*N[a]; y += t*N[b+1] - s*N[a+1]; z += t*N[b+2] - s*N[a+2];
      }
      nP[o] = x; nP[o+1] = y; nP[o+2] = z;
    }
    for (const k in A){
      if (k === 'position' || k === 'normal') continue; const g = A[k], q = g.itemSize, a = new g.array.constructor((nv + m)*q); a.set(g.array);
      if (k === 'reg'){ for (let j = 0; j < m; j++) a[nv + j] = g.array[par[j*2]]; ut.setAttribute(k, new THREE.BufferAttribute(a, q, g.normalized)); continue; } // et nummer har ingen mellomting
      for (let j = 0; j < m; j++) for (let c = 0; c < q; c++) a[(nv + j)*q + c] = (g.array[par[j*2]*q + c] + g.array[par[j*2+1]*q + c])/2;
      ut.setAttribute(k, new THREE.BufferAttribute(a, q, g.normalized));
    }
    ut.setAttribute('position', new THREE.BufferAttribute(nP, 3)); ut.setIndex(new THREE.BufferAttribute(nv + m > 65535 ? nI : new Uint16Array(nI), 1)); ut.computeVertexNormals();
    ut.boundingBox = geo.boundingBox; ut.boundingSphere = geo.boundingSphere; geo = ut;
  }
  return geo;
}
