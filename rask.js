/* Felles hjelpere for 3D-sidene.
   Mens modellen beveger seg tegnes samme bilde som når den står stille, bare uten dybdeskygge (AO).
   Bare hvis maskinen ikke henger med, slås lettelser på gradvis (se MotionQuality).
   Tungt arbeid i bakgrunnen venter mens noen snur på modellen (se ledig).
   Så snart bildet står stille, tegnes ett bilde med dybdeskygge. */
import * as THREE from 'three';

const SIMPLIFIER = 'https://cdn.jsdelivr.net/npm/meshoptimizer@1.3.0/meshopt_simplifier.js';

/** Felles uniform for skyggeprogrammene: 1 = lett utgave mens bildet beveger seg. */
export const LITE = {value: 0};

/* Tungt arbeid i bakgrunnen (finere nett, treffsjekk, forenkling) venter mens noen snur på modellen. */
let nede = 0, sistRort = -1e9;
const rort = () => { sistRort = performance.now(); };
addEventListener('pointerdown', e => { if (e.target?.tagName === 'CANVAS') nede = 1; rort(); }, true);
for (const t of ['pointerup', 'pointercancel', 'blur']) addEventListener(t, () => { nede = 0; rort(); }, true);
addEventListener('wheel', rort, {capture: true, passive: true});
const opptatt = () => nede || performance.now() - sistRort < 450;
/** Venter til ingen snur på modellen. */
export const ledig = async () => { while (opptatt()) await new Promise(r => setTimeout(r, 120)); };

const idle = fn => (window.requestIdleCallback ? requestIdleCallback(fn, {timeout: 400}) : setTimeout(fn, 30));

/** Kjør en jobb per element i små biter, så siden ikke fryser. */
export function inChunks(items, fn, budget = 10){
  return new Promise(res => {
    let i = 0;
    const step = () => { if (opptatt()) return void setTimeout(step, 120); const t0 = performance.now(); while (i < items.length && performance.now() - t0 < budget) fn(items[i++]); i < items.length ? idle(step) : res(); };
    idle(step);
  });
}

/* ---------- Forenklede nett ----------
   Hvert nett får to enklere utgaver som deler punktene med originalen. De regnes ut i en egen tråd, så siden aldri stopper opp.
   Under bevegelse velges den enkleste utgaven som avviker mindre enn en piksel fra originalen, så forskjellen ikke synes. */
const VEKT = {tendon: 1, across: 40, cav: .5, ao: .3, sec: 1};        // vevsdata som må følge med, ellers smøres f.eks. hvite sener ut over store trekanter
const TRINN = [[.35, .0025], [.09, .012]];                             // [andel av trekantene, største avvik i forhold til størrelsen]
const ARBEID = `import {MeshoptSimplifier as S} from '${SIMPLIFIER}';
const areal = (p, ix) => { let s = 0; for (let i = 0; i < ix.length; i += 3){ const a = ix[i]*3, b = ix[i+1]*3, c = ix[i+2]*3, ux = p[b]-p[a], uy = p[b+1]-p[a+1], uz = p[b+2]-p[a+2], vx = p[c]-p[a], vy = p[c+1]-p[a+1], vz = p[c+2]-p[a+2], x = uy*vz-uz*vy, y = uz*vx-ux*vz, z = ux*vy-uy*vx; s += Math.sqrt(x*x+y*y+z*z); } return s; };
onmessage = async ({data: {id, pos, idx, av, vekt, trinn}}) => {
  await S.ready; const A = areal(pos, idx), skala = S.getScale(pos, 3), ut = []; let fra = idx;
  for (const [andel, feil] of trinn){
    const mal = Math.floor(idx.length*andel/3)*3, [r, e] = vekt.length ? S.simplifyWithAttributes(fra, pos, 3, av, vekt.length, vekt, null, mal, feil, ['LockBorder']) : S.simplify(fra, pos, 3, mal, feil, ['LockBorder']);
    if (r.length > fra.length*.75 || Math.abs(areal(pos, r) - A) > A*.04) break;       // tynne hinner og strenger kollapser: behold det finere nettet
    ut.push({ix: idx instanceof Uint32Array && pos.length/3 > 65535 ? r : new Uint16Array(r), feil: e*skala}); fra = r;
  }
  postMessage({id, ut}, ut.map(u => u.ix.buffer));
};`;
let traad = null, neste = 0; const jobber = new Map(), ko = [];
function startTraad(){
  if (traad !== null) return traad;
  try {
    const u = URL.createObjectURL(new Blob([ARBEID], {type: 'text/javascript'})); traad = new Worker(u, {type: 'module'});
    traad.onmessage = ({data}) => { jobber.get(data.id)?.(data.ut); jobber.delete(data.id); pump(); };
    traad.onerror = e => { console.warn('Forenkling ikke tilgjengelig', e.message); traad = false; for (const f of jobber.values()) f([]); jobber.clear(); for (const j of ko.splice(0)) j.ferdig([]); };
  } catch { traad = false; }
  return traad;
}
function pump(){
  if (jobber.size || !ko.length) return; if (opptatt()) return void setTimeout(pump, 150);
  const {g, ferdig} = ko.shift(), id = ++neste, navn = Object.keys(VEKT).filter(k => g.attributes[k]), n = g.attributes.position.count, av = new Float32Array(n*navn.length);
  navn.forEach((k, j) => { const at = g.attributes[k]; for (let i = 0; i < n; i++) av[i*navn.length + j] = at.getX(i); });
  const pos = g.attributes.position.array.slice(), idx = new Uint32Array(g.index.array); jobber.set(id, ferdig);
  traad.postMessage({id, pos, idx, av, vekt: navn.map(k => VEKT[k]), trinn: TRINN}, [pos.buffer, idx.buffer, av.buffer]);
}
/** Bestill forenklede utgaver av én geometri. Nett som bygges om underveis (drawRange) hoppes over. */
function forenkle(g){
  if (g.userData.lods) return g.userData.lods; const lods = g.userData.lods = [];
  if (!g.index || g.index.count < 2400 || g.drawRange.count !== Infinity || !startTraad()) return lods;
  g.userData.lodKlar = new Promise(res => ko.push({g, ferdig: ut => {
    for (const {ix, feil} of ut){
      const l = new THREE.BufferGeometry(); for (const k in g.attributes) l.setAttribute(k, g.attributes[k]); // samme punktdata på skjermkortet
      l.setIndex(new THREE.BufferAttribute(ix, 1)); if (!g.boundingSphere) g.computeBoundingSphere(); l.boundingSphere = g.boundingSphere; l.boundingBox = g.boundingBox; lods.push({geo: l, feil});
    }
    res();
  }}));
  pump(); return lods;
}
/** Forenkler nettene nå, i stedet for første gang de vises i bevegelse. */
export async function buildLods(meshes){ for (const m of meshes) if (m.isMesh) forenkle(m.geometry); await Promise.all(meshes.map(m => m.geometry?.userData.lodKlar)); }

/** Bygg BVH (rask treffsjekk for musepekeren) i ledig tid i stedet for under lasting. */
export function buildBvhs(meshes){
  return inChunks(meshes, m => { if (!m.geometry.boundsTree) m.geometry.computeBoundsTree(); }, 10);
}

const PHONE = matchMedia('(pointer: coarse)').matches && Math.min(screen.width, screen.height) < 900;

/** Tegning under bevegelse (rotasjon, zoom, kameraflyging): samme bilde som når modellen står stille, bare uten dybdeskygge (AO).
    Kvaliteten settes ned bare når skjermkortet eller prosessoren selv bruker for lang tid på bildet. Ett enkelt sent bilde,
    strømsparing (30 bilder i sekundet) eller andre programmer er ikke grunn nok, for da blir bildet grovt uten å bli jevnere.
    Kvaliteten går aldri opp mens modellen beveger seg, så utseendet ikke hopper fram og tilbake.
      0. alt fullt,  1. forenklede nett (ikke synlig),  2. lettere vevsmønster og kantutjevning,  3-4. lavere oppløsning,
      5. for maskiner uten skjermkort. */
const STEPS = [
  {lod:0, lite:0, msaa:4, scale:1}, {lod:1, lite:0, msaa:4, scale:1}, {lod:1, lite:1, msaa:2, scale:1},
  {lod:1, lite:1, msaa:2, scale:.82}, {lod:1, lite:1, msaa:2, scale:.66}, {lod:1, lite:1, msaa:0, scale:.5, flat:1},
];
const KULE = new THREE.Sphere(), PUNKT = new THREE.Vector3(), MIDT = a => [...a].sort((x, y) => x - y)[a.length >> 1];
export class MotionQuality {
  constructor(composer, {meshes, basePR, key = 'kvalitet'}){
    Object.assign(this, {composer, meshes, basePR, key: key + '-v2'});
    // 32 biter per piksel i stedet for 64: like pent uten gjennomsiktighet i selve bildet, og halve jobben for skjermkortet
    for (const rt of [composer.renderTarget1, composer.renderTarget2]){ rt.texture.format = THREE.RGBFormat; rt.texture.type = THREE.HalfFloatType; rt.texture.internalFormat = 'R11F_G11F_B10F'; rt.dispose(); }
    const gl = this.gl = composer.renderer.getContext(), info = gl.getExtension('WEBGL_debug_renderer_info');
    this.ext = gl.getExtension('EXT_disjoint_timer_query_webgl2'); this.venter = [];
    this.programvare = /swiftshader|llvmpipe|software|basic render/i.test(info ? gl.getParameter(info.UNMASKED_RENDERER_WEBGL) : '');
    let saved = null; try { saved = localStorage.getItem(this.key); } catch {}
    // neste besøk prøver ett hakk bedre enn sist, i tilfelle maskinen bare var opptatt
    this.level = this.programvare ? 5 : saved == null ? (PHONE ? 2 : 1) : Math.min(STEPS.length - 1, Math.max(1, (+saved || 1) - 1));
    this.on = false; this.swapped = []; this.nullstill(); this.proves = null; this.laast = false; this.rolige = 0; this.ton = 1; this.stillT = 0;
    this.apply(); window.__kvalitet = this;                            // til testing
  }
  nullstill(){ this.dt = []; this.gpu = []; this.cpu = []; this.hopp = 4; this.last = 0; }
  apply(){
    const st = STEPS[this.level], c = this.composer;
    for (const rt of [c.renderTarget1, c.renderTarget2]) if (rt.samples !== st.msaa){ rt.samples = st.msaa; rt.dispose(); }
    c.setPixelRatio(this.basePR * st.scale);
  }
  setSize(w, h){ this.composer.setSize(w, h); this.nullstill(); }
  get step(){ return STEPS[this.level]; }
  /** Tegn ett bilde under bevegelse. */
  render(now){
    this.ton = 0; this.stillT = 0;
    if (!this.on){ this.on = true; this.nullstill(); if (this.rolige > 240 && this.level > 1 && !this.programvare){ this.rolige = 0; this.sett(this.level - 1); } }
    else this.adapt(now);
    const st = this.step, gl = this.gl, ext = this.ext, t0 = performance.now(); LITE.value = st.lite;
    const sw = this.swapped; sw.length = 0;
    if (st.lod){
      const kam = this.kamera ||= this.composer.passes.find(p => p.camera)?.camera, tol = st.lite ? 1.4 : .8; kam.updateMatrixWorld();
      const pxm = this.composer._height*this.composer._pixelRatio*kam.projectionMatrix.elements[5]/2;     // piksler per meter én meter unna
      for (const m of this.meshes()){
        if (!m.visible || !m.isMesh) continue;
        const g = m.geometry, lods = forenkle(g), rs = m.receiveShadow; let lod = null;
        if (lods.length){
          KULE.copy(g.boundingSphere).applyMatrix4(m.matrixWorld); const naer = Math.max(KULE.center.distanceTo(PUNKT.setFromMatrixPosition(kam.matrixWorld)) - KULE.radius, kam.near);
          for (const l of lods) if (l.feil*pxm/naer < tol) lod = l.geo;
        }
        if (lod || st.flat && rs){ sw.push(m, g, rs); if (lod) m.geometry = lod; if (st.flat) m.receiveShadow = false; }
      }
    }
    let q = null;
    if (ext && this.venter.length < 6 && !gl.getQuery(ext.TIME_ELAPSED_EXT, gl.CURRENT_QUERY)){ q = gl.createQuery(); gl.beginQuery(ext.TIME_ELAPSED_EXT, q); }
    this.composer.render();
    if (q){ gl.endQuery(ext.TIME_ELAPSED_EXT); this.venter.push(q); }
    for (let i = 0; i < sw.length; i += 3){ sw[i].geometry = sw[i+1]; sw[i].receiveShadow = sw[i+2]; }
    sw.length = 0; this.legg(this.cpu, performance.now() - t0);
  }
  legg(a, v){ a.push(v); if (a.length > 24) a.shift(); }
  les(){
    const gl = this.gl, ext = this.ext, tull = ext && gl.getParameter(ext.GPU_DISJOINT_EXT);
    while (this.venter.length && gl.getQueryParameter(this.venter[0], gl.QUERY_RESULT_AVAILABLE)){
      const q = this.venter.shift(), ms = gl.getQueryParameter(q, gl.QUERY_RESULT)/1e6; gl.deleteQuery(q); if (!tull) this.legg(this.gpu, ms);
    }
  }
  sett(l){ this.level = l; this.nullstill(); this.apply(); }
  adapt(now){
    this.les(); const dt = this.last ? now - this.last : 0; this.last = now;
    if (this.hopp > 0){ this.hopp--; this.gpu.length = this.cpu.length = 0; return; }      // de første bildene er ikke typiske
    if (dt > 0 && dt < 400) this.legg(this.dt, dt);
    if (this.dt.length < 14) return;
    const m = MIDT(this.dt), arbeid = Math.max(this.gpu.length > 5 ? MIDT(this.gpu) : 0, MIDT(this.cpu)), maalt = this.gpu.length > 5;
    if (this.proves){                                                                       // hjalp det å gå ned? Hvis ikke, er det noe annet som bremser
      const f = this.proves; this.proves = null;
      if (m > f.dt*.88){ this.laast = true; return this.sett(f.level); }
      try { localStorage.setItem(this.key, this.level); } catch {}
    }
    const treg = m > 21.5 && (!maalt || arbeid > 11);
    if (treg && !this.laast && this.level < STEPS.length - 1){ const fra = this.level; this.rolige = 0; this.sett(Math.min(STEPS.length - 1, fra + (m > 45 ? 2 : 1))); if (!maalt) this.proves = {dt: m, level: fra}; else try { localStorage.setItem(this.key, this.level); } catch {} }
    else if (!treg && (!maalt || arbeid < 7)) this.rolige++;
    else this.rolige = 0;
  }
  /** Tilbake til full kvalitet (kalles før stillbildet tegnes). */
  end(){ if (this.on){ this.on = false; LITE.value = 0; } }
  /** Tegner stillbildet. Dybdeskyggen tones inn over noen bilder, så utseendet ikke hopper når modellen stopper. Gir true når bildet er ferdig. */
  still(composer, ao, now){
    this.end(); if (!ao.enabled){ composer.render(); return true; }
    const full = ao.fullStyrke ??= ao.blendIntensity; this.ton = Math.min(1, this.ton + (this.stillT ? Math.min(now - this.stillT, 40) : 16)/260); this.stillT = now;
    ao.blendIntensity = full*this.ton*(2 - this.ton); composer.render(); return this.ton >= 1;
  }
  /** Gjør skyggeprogrammene og bildeflatene klare på forhånd, så den første bevegelsen ikke hakker. */
  async warm(renderer, scene, camera){
    const list = this.step.flat ? this.meshes().filter(m => m.receiveShadow) : []; list.forEach(m => m.receiveShadow = false);
    try { await renderer.compileAsync(scene, camera); } catch {}
    list.forEach(m => m.receiveShadow = true);
    await ledig();
  }
}

/** Kamerakontroll med demping som virker likt uansett bildefrekvens, og som stopper helt når restbevegelsen
    er under en halv piksel. Ellers fortsetter en treg maskin å «gli» i mange sekunder, og stillbildet i full kvalitet kommer sent. */
export function dampedUpdate(controls, camera, base = .05){
  const pp = new THREE.Vector3(), pt = new THREE.Vector3(); let last = 0;
  return now => {
    const dt = last ? Math.min(now - last, 100) : 16.7; last = now;
    controls.dampingFactor = 1 - Math.pow(1 - base, dt / 16.7);
    pp.copy(camera.position); pt.copy(controls.target);
    if (!controls.update()) return false;
    const d = Math.max(camera.position.distanceTo(controls.target), 1e-6);
    const step = (camera.position.distanceTo(pp) + controls.target.distanceTo(pt)) / d;
    if (controls.enableDamping && !controls.autoRotate && step / controls.dampingFactor < 4e-4){
      controls.enableDamping = false; controls.update(); controls.enableDamping = true;
    }
    return true;
  };
}
