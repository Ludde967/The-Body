/* Liten 3D-visning til oppgavene: laster en av modellene fra modeller/, setter nummererte nåler på strukturene
   og svarer på hvilken struktur du peker på.
   Nålene plasseres automatisk: hver struktur tegnes i sin egen farge fra startvinkelen, og nålen settes midt i det
   største synlige området. Slik peker den alltid på noe du faktisk ser. */
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

// [grunnfarge, farge i furene, ruhet]
const VEV = {
  bein:['#e6dac0','#a8946c',.62], hjerte:['#9c3a30','#dcb469',.42], klaff:['#f1e2c4','#c4a27c',.4], arterie:['#c22a22','#7a120f',.32], vene:['#4358ad','#26306a',.34],
  lungearterie:['#4c6bc0','#2a3770',.32], lungevene:['#cf3a32','#701712',.32], lunge:['#d9908b','#8a5a62',.5], luftror:['#ead9c4','#a07f6c',.4], diafragma:['#97392d','#5d211b',.5],
  spiseror:['#cf8474','#80463c',.4], mage:['#e0a594','#94574d',.34], tarm:['#e8ad9b','#a2604f',.32], kolon:['#d6a184','#86573f',.36], lever:['#7a2f23','#3e150f',.26], galle:['#6f8a42','#3c4a24',.26],
  milt:['#7e3549','#3c1822',.3], nyre:['#a04030','#562018',.3], urinvei:['#ecd9b8','#a68c6c',.36], blaere:['#e2b09e','#9a6a5c',.36], binyre:['#e0a03e','#8a5520',.44], kjertel:['#e8b98b','#9c6a48',.46],
  'kjertel-rod':['#c06a52','#6a3328',.42], skjoldkjertel:['#b04838','#5c2219',.36], brusk:['#d2dfe6','#9aa7b2',.34], 'brusk-elastisk':['#e8d5b6','#a48b6c',.36], hjerne:['#d3a79b','#6b4139',.5],
  lillehjerne:['#c99a8e','#5e3830',.5], hjernestamme:['#e8cdbd','#8a6456',.45], hvit:['#f3ead8','#b49a82',.48], kjerne:['#b9978b','#5c3e37',.48], csf:['#9cc3e2','#5f84a6',.25],
  prostata:['#d0977a','#86573f',.42], testis:['#e8e5ec','#a4a0b4',.3], penis:['#d39585','#86574a',.42], livmor:['#dca79c','#9c6a60',.36], livmorhals:['#e6b8ac','#a47468',.36],
  eggstokk:['#ecdad2','#a89089',.44], eggleder:['#dc9f95','#9a5e58',.36], skjede:['#d3918d','#8c4c4a',.42], baand:['#dfc0ad','#9a7462',.4],
};
const lin = h => new THREE.Color(h);
const cache = new Map();
let meta = null;
export const lastModeller = () => meta ||= fetch(new URL('modeller/modeller.json', import.meta.url)).then(r => { if (!r.ok) throw new Error('modeller.json: ' + r.status); return r.json(); });

async function lastBunt(navn){
  const res = await fetch(new URL(`modeller/${navn}.bin`, import.meta.url)); if (!res.ok) throw new Error(navn + ': ' + res.status);
  const u8 = new Uint8Array(await res.arrayBuffer());
  if (u8[0] !== 0x1f || u8[1] !== 0x8b) return u8.buffer;
  return new Response(new Blob([u8]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
}
function geometri(buf, g, kind, innsiden){
  const q = new Uint16Array(buf, g.p, g.v * 3), pos = new Float32Array(g.v * 3), col = new Float32Array(g.v * 3);
  const [a, b] = VEV[kind] || VEV.baand, ca = lin(a), cb = lin(b), c = g.c === undefined || innsiden ? null : new Int8Array(buf, g.c, g.v);
  for (let i = 0; i < g.v; i++){
    for (let k = 0; k < 3; k++) pos[i*3+k] = g.mn[k] + q[i*3+k] / 65535 * (g.mx[k] - g.mn[k]);
    const f = c ? c[i] / 127 : 0, t = Math.min(1, Math.max(0, (f - .1) / .65)), lys = 1 + Math.max(0, -f) * .08;
    col[i*3] = (ca.r + (cb.r - ca.r) * t) * lys; col[i*3+1] = (ca.g + (cb.g - ca.g) * t) * lys; col[i*3+2] = (ca.b + (cb.b - ca.b) * t) * lys;
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
  geo.setIndex(new THREE.BufferAttribute((g.i32 ? new Uint32Array(buf, g.i, g.n) : new Uint16Array(buf, g.i, g.n)).slice(), 1));
  geo.computeVertexNormals(); geo.computeBoundingBox(); return geo;
}

// Legger en farge over vevsfargen, så grønt blir grønt også på en rød arterie
function medFarge(mat){
  const u = mat.userData.farge = {uFarge:{value:new THREE.Color(0)}, uMengde:{value:0}};
  mat.onBeforeCompile = sh => { Object.assign(sh.uniforms, u);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec3 uFarge; uniform float uMengde;')
      .replace('#include <color_fragment>', '#include <color_fragment>\ndiffuseColor.rgb = mix(diffuseColor.rgb, uFarge, uMengde);'); };
  mat.customProgramCacheKey = () => 'farge'; return mat;
}
const ID_RES = 320, FARGE = {valgt:lin('#ffc533'), ok:lin('#1fbf5b'), feil:lin('#ff2a1a'), pek:lin('#00a8ff')};

export class Modell {
  /* host: elementet visningen fyller. onPek(sporId | null): du trykket på en struktur. onNal(nr): du trykket på en nål */
  constructor(host, {onPek, onNal} = {}){
    this.host = host; this.onPek = onPek; this.onNal = onNal; this.deler = new Map(); this.spor = []; this.naler = [];
    const r = this.r = new THREE.WebGLRenderer({antialias:true}); r.setPixelRatio(Math.min(devicePixelRatio, 2));
    r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.05; r.localClippingEnabled = true;
    r.domElement.className = 'm3d-canvas'; host.append(r.domElement);
    this.lag = document.createElement('div'); this.lag.className = 'm3d-naler'; host.append(this.lag);
    const s = this.scene = new THREE.Scene(); s.background = new THREE.Color('#1a1f25');
    const pm = new THREE.PMREMGenerator(r); s.environment = pm.fromScene(new RoomEnvironment(), .04).texture; s.environmentIntensity = .45; pm.dispose();
    s.add(new THREE.HemisphereLight('#fff4ea', '#2a2226', .7));
    this.lys = new THREE.DirectionalLight('#fff6ec', 2.1); s.add(this.lys, this.lys.target);
    this.kam = new THREE.PerspectiveCamera(28, 1, .005, 10);
    const c = this.ctl = new OrbitControls(this.kam, r.domElement); c.enableDamping = true; c.enablePan = false; c.addEventListener('change', () => this.tegnSnart());
    this.ray = new THREE.Raycaster();
    this.ro = new ResizeObserver(() => this.storrelse()); this.ro.observe(host);
    let ned = null;
    r.domElement.addEventListener('pointerdown', e => { ned = [e.clientX, e.clientY]; });
    r.domElement.addEventListener('pointerup', e => { if (!ned || Math.hypot(e.clientX - ned[0], e.clientY - ned[1]) > 7) return; ned = null; this.onPek?.(this.under(e.clientX, e.clientY)); });
    // Peker du med mus på noe du kan velge, blir det blått. Treffsjekken kjøres høyst én gang per bilde
    r.domElement.addEventListener('pointermove', e => { if (e.pointerType !== 'touch') this.mus = e.buttons ? null : [e.clientX, e.clientY]; });
    r.domElement.addEventListener('pointerleave', () => { this.mus = null; this.pekPa(null); });
    this.lag.addEventListener('click', e => { const n = e.target.closest('[data-nal]'); if (n) this.onNal?.(+n.dataset.nal); });
    const loop = () => { this.raf = requestAnimationFrame(loop); if (this.ctl.update()) this.trenger = true; if (this.mus){ const [x, y] = this.mus; this.mus = null; this.pekPa(this.kanPeke ? this.under(x, y) : null); } if (this.trenger){ this.trenger = false; this.tegn(); } };
    this.raf = requestAnimationFrame(loop);
  }
  tegnSnart(){ this.trenger = true; }
  storrelse(){
    const w = this.host.clientWidth, h = this.host.clientHeight; if (!w || !h) return;
    this.r.setSize(w, h, false); this.kam.aspect = w / h; this.kam.updateProjectionMatrix(); if (this.ramme && !this.rort()) this.hjem(); this.tegn();
  }
  rort(){ return this.startPos && this.kam.position.distanceTo(this.startPos) > 1e-4; }

  async last(id){
    const M = await lastModeller(), m = M.modeller[id]; if (!m) throw new Error('Ukjent modell: ' + id);
    if (!cache.has(m.bunt)) cache.set(m.bunt, lastBunt(m.bunt).catch(e => { cache.delete(m.bunt); throw e; }));
    const buf = await cache.get(m.bunt); if (this.slutt) return m;
    this.tom(); this.id = id; this.m = m; this.pekt = null; this.mus = null;
    const planer = [];
    if (m.klipp) planer.push(new THREE.Plane(new THREE.Vector3(0, 1, 0), -m.klipp[0]), new THREE.Plane(new THREE.Vector3(0, -1, 0), m.klipp[1]));
    const snitt = m.snitt && new THREE.Plane(new THREE.Vector3(...m.snitt[0]).negate(), m.snitt[1]), bareSnitt = m.snitt ? m.snitt.slice(2) : [];
    this.spor = m.spor; const eier = new Map(); m.spor.forEach((s, i) => s.deler.forEach(d => eier.set(d, i)));
    const boks = new THREE.Box3(), punkt = this.punkt = [];
    for (const navn of new Set([...m.spor.flatMap(s => s.deler), ...m.med])){
      const d = M.bunter[m.bunt][navn], geo = geometri(buf, d.geo, d.kind, snitt && d.kind === 'hjerte'), pl = [...planer];
      if (snitt && (!bareSnitt.length || bareSnitt.includes(navn))) pl.push(snitt);
      const mat = medFarge(new THREE.MeshStandardMaterial({vertexColors:true, roughness:(VEV[d.kind] || VEV.baand)[2], side:THREE.DoubleSide, clippingPlanes:pl}));
      const mesh = new THREE.Mesh(geo, mat); mesh.userData = {navn, spor: eier.has(navn) ? eier.get(navn) : -1}; this.scene.add(mesh); this.deler.set(navn, mesh);
      const pos = geo.attributes.position, steg = Math.max(1, Math.floor(pos.count / 400));
      for (let i = 0; i < pos.count; i += steg){ const v = new THREE.Vector3().fromBufferAttribute(pos, i); if (pl.every(p => p.distanceToPoint(v) >= 0)){ boks.expandByPoint(v); punkt.push(v); } }
    }
    this.ramme = boks; this.storrelse(); this.hjem(); this.settNaler(); this.tegn();
    return m;
  }
  tom(){ for (const m of this.deler.values()){ this.scene.remove(m); m.geometry.dispose(); m.material.dispose(); } this.deler.clear(); this.naler = []; this.lag.textContent = ''; }
  stopp(){ this.slutt = true; cancelAnimationFrame(this.raf); this.ro.disconnect(); this.tom(); this.ctl.dispose(); this.r.dispose(); this.r.forceContextLoss(); this.r.domElement.remove(); this.lag.remove(); }

  // Kameraet settes så hele modellen akkurat får plass, sett fra modellens egen vinkel
  hjem(){
    const mid = this.ramme.getCenter(new THREE.Vector3()), d = new THREE.Vector3(...this.m.kam).normalize(), k = this.kam;
    k.up.set(0, 1, 0); if (Math.abs(d.y) > .93) k.up.set(0, 0, 1);
    k.position.copy(mid).add(d); k.lookAt(mid); k.updateMatrixWorld();
    const inv = k.matrixWorldInverse.clone(), v = new THREE.Vector3(), tan = Math.tan(k.fov * Math.PI / 360); let avst = 0;
    // Midtstill i bildet, og finn avstanden der alle punktene får plass
    const flat = this.punkt.map(p => v.copy(p).applyMatrix4(inv).clone()), midt = f => (Math.min(...flat.map(f)) + Math.max(...flat.map(f))) / 2, mx = midt(p => p.x), my = midt(p => p.y);
    mid.addScaledVector(v.setFromMatrixColumn(k.matrixWorld, 0), mx).addScaledVector(v.setFromMatrixColumn(k.matrixWorld, 1), my);
    for (const p of flat) avst = Math.max(avst, (p.z + 1) + Math.abs(p.y - my) / tan, (p.z + 1) + Math.abs(p.x - mx) / (tan * k.aspect));
    avst *= (this.m.zoom || 1.06);
    this.ctl.target.copy(mid); k.position.copy(mid).addScaledVector(d, avst); k.lookAt(mid);
    k.near = avst / 50; k.far = avst * 10; k.updateProjectionMatrix(); this.ctl.minDistance = avst * .25; this.ctl.maxDistance = avst * 1.8; this.ctl.update();
    this.startPos = k.position.clone(); this.tegnSnart();
  }

  // Tegner strukturnumrene som farger til et lite bilde, og finner punktet lengst inne i hver struktur
  settNaler(){
    const n = ID_RES, rt = new THREE.WebGLRenderTarget(n, n), bytt = [];
    const bak = this.scene.background, asp = this.kam.aspect; this.scene.background = null;
    for (const m of this.deler.values()){ bytt.push([m, m.material]); m.material = new THREE.MeshBasicMaterial({side:THREE.DoubleSide, clippingPlanes:m.material.clippingPlanes, toneMapped:false}); m.material.color.setRGB((m.userData.spor + 2) / 255, 0, 0, THREE.LinearSRGBColorSpace); }
    this.r.setRenderTarget(rt); this.r.setClearColor(0, 1); this.r.clear(); this.r.render(this.scene, this.kam);
    const px = new Uint8Array(n * n * 4); this.r.readRenderTargetPixels(rt, 0, 0, n, n, px); this.r.setRenderTarget(null); rt.dispose();
    for (const [m, mat] of bytt){ m.material.dispose(); m.material = mat; } this.scene.background = bak;
    // Avstand til nærmeste piksel som ikke er samme struktur (to gjennomløp)
    const D = new Float32Array(n * n), id = i => px[i * 4];
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++){ const i = y * n + x; if (!id(i) || !x || !y || x === n-1 || y === n-1) continue;
      D[i] = Math.min(id(i-1) === id(i) ? D[i-1] : 0, id(i-n) === id(i) ? D[i-n] : 0, id(i-n-1) === id(i) ? D[i-n-1] : 0, id(i-n+1) === id(i) ? D[i-n+1] : 0) + 1; }
    for (let y = n - 2; y > 0; y--) for (let x = n - 2; x > 0; x--){ const i = y * n + x; if (!id(i)) continue;
      D[i] = Math.min(D[i], (id(i+1) === id(i) ? D[i+1] : 0) + 1, (id(i+n) === id(i) ? D[i+n] : 0) + 1, (id(i+n+1) === id(i) ? D[i+n+1] : 0) + 1, (id(i+n-1) === id(i) ? D[i+n-1] : 0) + 1); }
    const best = this.spor.map(() => [0, 0]);
    for (let i = 0; i < n * n; i++){ const s = id(i) - 2; if (s >= 0 && D[i] > best[s][0]) best[s] = [D[i], i]; }
    this.lag.textContent = '';
    this.naler = this.spor.map((s, k) => {
      const [d, i] = best[k]; if (!d) { console.warn('Ikke synlig:', this.id, s.id); return null; }
      const nd = new THREE.Vector2(((i % n) + .5) / n * 2 - 1, (Math.floor(i / n) + .5) / n * 2 - 1);
      const t = this.treff(nd, k); if (!t) return null;
      return {k, p:t.point, d, e:null};
    });
  }
  synlige(){ return this.naler.map((x, k) => x ? k : -1).filter(k => k >= 0); }
  // Vis nåler: [{k (strukturnummer), tekst, klasse}]
  visNaler(liste){
    this.lag.textContent = ''; this.naler.forEach(x => { if (x) x.e = null; });
    this.strek = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); this.strek.setAttribute('aria-hidden', 'true'); this.lag.append(this.strek);
    for (const {k, tekst, klasse, navn} of liste){ const x = this.naler[k]; if (!x) continue;
      const e = document.createElement('button'); e.type = 'button'; e.className = 'nal ' + (klasse || ''); e.dataset.nal = k; e.textContent = tekst; e.setAttribute('aria-label', 'Punkt ' + tekst + (navn ? ', ' + navn : ''));
      if (navn){ const s = document.createElement('span'); s.textContent = navn; e.append(s); }
      this.lag.append(e); x.e = e; }
    this.plasser();
  }
  // Nåler som ville ligget oppå hverandre, skyves fra hverandre og får en strek inn til punktet sitt
  plasser(){
    const w = this.host.clientWidth, h = this.host.clientHeight, v = new THREE.Vector3(), vis = this.naler.filter(x => x?.e), R = 31, kant = 17;
    for (const x of vis){ v.copy(x.p).project(this.kam); x.ax = x.sx = (v.x + 1) / 2 * w; x.ay = x.sy = (1 - v.y) / 2 * h; }
    for (let n = 0; n < 40; n++){ let flyttet = false;
      for (let i = 0; i < vis.length; i++) for (let j = i + 1; j < vis.length; j++){ const a = vis[i], b = vis[j]; let dx = b.sx - a.sx, dy = b.sy - a.sy, d = Math.hypot(dx, dy); if (d >= R) continue;
        if (d < .5){ dx = 1; dy = .3 * (i - j); d = Math.hypot(dx, dy); } const s = (R - d) / 2 / d; a.sx -= dx * s; a.sy -= dy * s; b.sx += dx * s; b.sy += dy * s; flyttet = true; }
      for (const x of vis){ x.sx = Math.min(w - kant, Math.max(kant, x.sx)); x.sy = Math.min(h - kant, Math.max(kant, x.sy)); }
      if (!flyttet) break; }
    let strek = '';
    for (const x of vis){ x.e.style.transform = `translate(${x.sx.toFixed(1)}px,${x.sy.toFixed(1)}px) translate(-50%,-50%)`;
      if (Math.hypot(x.sx - x.ax, x.sy - x.ay) > 9) strek += `<line x1="${x.sx.toFixed(1)}" y1="${x.sy.toFixed(1)}" x2="${x.ax.toFixed(1)}" y2="${x.ay.toFixed(1)}"/><circle cx="${x.ax.toFixed(1)}" cy="${x.ay.toFixed(1)}" r="3.5"/>`; }
    if (this.strek) this.strek.innerHTML = strek;
  }
  // Nåler på baksiden blir svake. Sjekkes når modellen har stått stille litt, fordi treffsjekken er treg under bevegelse
  dempSkjulte(){
    const v = new THREE.Vector3();
    for (const x of this.naler){ if (!x?.e) continue; v.copy(x.p).project(this.kam); const t = this.treff(new THREE.Vector2(v.x, v.y));
      x.e.classList.toggle('bak', !this.alene && !!t && t.distance < this.kam.position.distanceTo(x.p) * .985 && t.object.userData.spor !== x.k); }
  }
  treff(nd, bare){
    this.ray.setFromCamera(nd, this.kam); const deler = [...this.deler.values()].filter(m => bare === undefined || m.userData.spor === bare);
    return this.ray.intersectObjects(deler, false).find(t => t.object.material.clippingPlanes.every(p => p.distanceToPoint(t.point) >= 0));
  }
  under(cx, cy){
    const b = this.r.domElement.getBoundingClientRect(), t = this.treff(new THREE.Vector2((cx - b.left) / b.width * 2 - 1, 1 - (cy - b.top) / b.height * 2));
    return t && t.object.userData.spor >= 0 ? t.object.userData.spor : null;
  }
  // Nålen nærmest et punkt på skjermen (når du slipper et navn)
  nalVed(cx, cy, maks = 44){
    const b = this.host.getBoundingClientRect(); let best = null, bd = maks;
    for (const x of this.naler){ if (!x?.e) continue; const d = Math.min(Math.hypot(x.sx + b.left - cx, x.sy + b.top - cy), Math.hypot(x.ax + b.left - cx, x.ay + b.top - cy)); if (d < bd){ bd = d; best = x.k; } }
    return best;
  }
  pekPa(k){ if (k === (this.pekt ?? null)) return; this.pekt = k; this.r.domElement.style.cursor = k === null ? '' : 'pointer'; this.farg(this.kart, this.alene); }
  // Farger: {strukturnummer: 'valgt' | 'ok' | 'feil'}. alene: alt uten farge blir gjennomsiktig
  farg(kart = {}, alene = false){
    this.kart = kart; this.alene = alene;
    for (const m of this.deler.values()){ const s = m.userData.spor, f = FARGE[kart[s] || (this.kanPeke && s >= 0 && s === this.pekt ? 'pek' : '')], svak = alene && !f, mat = m.material;
      const u = mat.userData.farge; if (f) u.uFarge.value.copy(f); u.uMengde.value = f ? .75 : 0; mat.emissive.copy(f || new THREE.Color(0)); mat.emissiveIntensity = f ? .2 : 0;
      if (mat.transparent !== svak){ mat.transparent = svak; mat.opacity = svak ? .1 : 1; mat.depthWrite = !svak; mat.needsUpdate = true; } }
    this.tegnSnart();
  }
  tegn(){
    const d = new THREE.Vector3().subVectors(this.kam.position, this.ctl.target), len = d.length() || 1, opp = this.kam.up;
    const h = new THREE.Vector3().crossVectors(opp, d).normalize();
    this.lys.target.position.copy(this.ctl.target); this.lys.position.copy(this.ctl.target).add(d).addScaledVector(opp, len * .7).addScaledVector(h, -len * .5);
    this.r.render(this.scene, this.kam); this.plasser();
    clearTimeout(this.demp); this.demp = setTimeout(() => { if (!this.slutt) this.dempSkjulte(); }, 160);
  }
}
