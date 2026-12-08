/* Felles hjelpere for 3D-sidene.
   Mens modellen beveger seg tegnes samme bilde som når den står stille, bare uten dybdeskygge (AO).
   Bare hvis maskinen ikke henger med, slås lettelser på gradvis (se MotionQuality).
   Så snart bildet står stille, tegnes ett bilde med dybdeskygge. */
import * as THREE from 'three';

const SIMPLIFIER = 'https://cdn.jsdelivr.net/npm/meshoptimizer@1.3.0/meshopt_simplifier.js';

/** Felles uniform for skyggeprogrammene: 1 = lett utgave mens bildet beveger seg. */
export const LITE = {value: 0};

const idle = fn => (window.requestIdleCallback ? requestIdleCallback(fn, {timeout: 400}) : setTimeout(fn, 30));

/** Kjør en jobb per element i små biter, så siden ikke fryser. */
export function inChunks(items, fn, budget = 10){
  return new Promise(res => {
    let i = 0;
    const step = () => { const t0 = performance.now(); while (i < items.length && performance.now() - t0 < budget) fn(items[i++]); i < items.length ? idle(step) : res(); };
    idle(step);
  });
}

function area(p, ix){
  let s = 0;
  for (let i = 0; i < ix.length; i += 3){
    const a = ix[i]*3, b = ix[i+1]*3, c = ix[i+2]*3;
    const ux = p[b]-p[a], uy = p[b+1]-p[a+1], uz = p[b+2]-p[a+2], vx = p[c]-p[a], vy = p[c+1]-p[a+1], vz = p[c+2]-p[a+2];
    const x = uy*vz-uz*vy, y = uz*vx-ux*vz, z = ux*vy-uy*vx; s += Math.sqrt(x*x+y*y+z*z);
  }
  return s / 2;
}

/** Lag forenklede nett (omtrent ratio av trekantene) som deler punktene med originalen. */
export async function buildLods(meshes, {ratio = .4, error = .002, min = 900, attrs = []} = {}){
  let S;
  try { ({MeshoptSimplifier: S} = await import(SIMPLIFIER)); await S.ready; } catch (e) { console.warn('Forenkling ikke tilgjengelig', e); return 0; }
  let saved = 0; const done = new Map();
  await inChunks(meshes, mesh => {
    const g = mesh.geometry; if (!g.index || g.index.count < min) return;
    if (done.has(g)){ mesh.userData.lod = done.get(g); return; }
    const pos = g.attributes.position.array, idx = new Uint32Array(g.index.array);
    // vevsdata per punkt (sener, bindevev, furer) må følge med, ellers smøres f.eks. hvite bånd ut over større trekanter
    const use = attrs.filter(([k]) => g.attributes[k]), n = g.attributes.position.count, na = use.length;
    const target = Math.floor(idx.length * ratio / 3) * 3;
    let out, err;
    if (na){
      const av = new Float32Array(n * na);
      use.forEach(([k], j) => { const at = g.attributes[k]; for (let i = 0; i < n; i++) av[i*na + j] = at.getX(i); });
      [out, err] = S.simplifyWithAttributes(idx, pos, 3, av, na, use.map(a => a[1]), null, target, error, ['LockBorder']);
    } else [out, err] = S.simplify(idx, pos, 3, target, error, ['LockBorder']);
    if (out.length > idx.length * .8) return;
    const A0 = area(pos, idx), A1 = area(pos, out);
    if (Math.abs(A1 - A0) > A0 * .03) return;                           // tynne hinner og strenger kollapser: behold originalen
    const lod = new THREE.BufferGeometry();
    for (const k in g.attributes) lod.setAttribute(k, g.attributes[k]); // samme punktdata på skjermkortet
    lod.setIndex(new THREE.BufferAttribute(g.index.array instanceof Uint16Array ? new Uint16Array(out) : out, 1));
    if (!g.boundingSphere) g.computeBoundingSphere();
    lod.boundingSphere = g.boundingSphere; lod.boundingBox = g.boundingBox;
    lod.userData.err = err; mesh.userData.lod = lod; done.set(g, lod); saved += idx.length - out.length;
  }, 12);
  return saved / 3;
}

/** Bygg BVH (rask treffsjekk for musepekeren) i ledig tid i stedet for under lasting. */
export function buildBvhs(meshes){
  return inChunks(meshes, m => { if (!m.geometry.boundsTree) m.geometry.computeBoundsTree(); }, 10);
}

/** Telefon eller nettbrett: start ett hakk lettere (uten kantutjevning under bevegelse), så første rotasjon ikke hakker. */
const PHONE = matchMedia('(pointer: coarse)').matches && Math.min(screen.width, screen.height) < 900;

/** Tegning under bevegelse (rotasjon, zoom, kameraflyging).
    Utgangspunktet er nesten samme bilde som stillbildet: full oppløsning og kantutjevning, uten dybdeskygge (AO).
    Hvis maskinen ikke henger med, slås lettelser på trinnvis (raskt ned, sakte opp igjen):
      0. alt fullt,  1. forenklede nett + lettere vevsmønster (nesten ikke synlig),  2. uten kantutjevning,
      3-4. lavere oppløsning (85 % / 70 %).
    Nivået huskes mellom besøk, så en treg maskin starter på riktig nivå neste gang. */
const STEPS = [
  {lod:0, lite:0, msaa:4, scale:1}, {lod:1, lite:1, msaa:4, scale:1}, {lod:1, lite:1, msaa:0, scale:1},
  {lod:1, lite:1, msaa:0, scale:.85}, {lod:1, lite:1, msaa:0, scale:.7},
];
export class MotionQuality {
  constructor(composer, {meshes, basePR, key = 'kvalitet'}){
    Object.assign(this, {composer, meshes, basePR, key});
    const saved = localStorage.getItem(key);
    this.level = saved == null ? (PHONE ? 2 : 1) : Math.min(STEPS.length - 1, Math.max(0, +saved || 0));
    this.on = false; this.swapped = []; this.ema = 0; this.n = 0; this.last = 0; this.good = 0;
    this.apply();
  }
  apply(){
    const st = STEPS[this.level], c = this.composer;
    for (const rt of [c.renderTarget1, c.renderTarget2]) if (rt.samples !== st.msaa){ rt.samples = st.msaa; rt.dispose(); }
    c.setPixelRatio(this.basePR * st.scale);
  }
  setSize(w, h){ this.composer.setSize(w, h); }
  get step(){ return STEPS[this.level]; }
  /** Tegn ett bilde under bevegelse. */
  render(now){
    if (!this.on){ this.on = true; this.last = 0; this.n = 0; this.ema = 0; }
    else this.adapt(now);
    const st = this.step; LITE.value = st.lite;
    const sw = this.swapped; sw.length = 0;
    if (st.lod) for (const m of this.meshes()){
      if (!m.visible) continue;
      const lod = m.userData.lod, rs = m.receiveShadow;
      if (lod || rs){ sw.push(m, m.geometry, rs); if (lod) m.geometry = lod; m.receiveShadow = false; }
    }
    this.composer.render();
    for (let i = 0; i < sw.length; i += 3){ sw[i].geometry = sw[i+1]; sw[i].receiveShadow = sw[i+2]; }
    sw.length = 0;
  }
  /** Gå ned i kvalitet så snart bildene kommer for sjelden (to hakk hvis det er svært tregt),
      og bare opp igjen etter et par sekunder med god margin. */
  adapt(now){
    if (this.last){ const dt = Math.min(now - this.last, 150); this.ema = this.ema ? this.ema * .7 + dt * .3 : dt; this.n++; }
    this.last = now;
    if (this.n < 6) return;
    let l = this.level;
    if (this.ema > 22 && l < STEPS.length - 1){ l = Math.min(STEPS.length - 1, l + (this.ema > 34 ? 2 : 1)); }
    else if (this.ema < 16.9){ if (++this.good > 120 && l > 0){ l--; } }
    else this.good = 0;
    if (l !== this.level){
      this.level = l; this.n = 0; this.ema = 0; this.good = 0; this.apply();
      try { localStorage.setItem(this.key, l); } catch {}
    }
  }
  /** Tilbake til full kvalitet (kalles før stillbildet tegnes). */
  end(){ if (this.on){ this.on = false; LITE.value = 0; } }
  /** Kompiler skyggeprogrammene uten selvskygge på forhånd, så en eventuell lettelse ikke hakker første gang. */
  async warm(renderer, scene, camera){
    const list = this.meshes().filter(m => m.receiveShadow);
    list.forEach(m => m.receiveShadow = false);
    try { await renderer.compileAsync(scene, camera); } catch {}
    list.forEach(m => m.receiveShadow = true);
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
