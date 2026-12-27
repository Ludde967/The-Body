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
