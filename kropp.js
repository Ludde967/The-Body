/* 3D-kroppen med alle lagene samlet: hud, skjelett, muskler, årer, nerver og organer, med fader fra hud og innover.
   Brukes av «Hele kroppen» (kropp.html) og av regionsidene (region/side.js). En regionside setter window.__region før denne filen lastes.
   Da bygges bare delene i regionen (feltet «deler» i region/regioner.js), og stedene, navnelappene og oppgavene kommer fra region/verktoy.js. */
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { MeshBVH, acceleratedRaycast } from 'three-mesh-bvh';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { GTAOPass } from 'three/addons/postprocessing/GTAOPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { isolerer, kanPeke } from './oppgaver.js?v=e0d63645';
import { LITE, MotionQuality, dampedUpdate, ledig } from './rask.js?v=59ab94e8';
import { hentPakke, pakkUt, finere } from './nett.js?v=c7177ef0';
import { dybdeside } from './dybde/temaer.js?v=6dd0b21f';
import { fotoKnapp } from './foto.js?v=47c57c2b';
import { klipp, Navnelapper, lagOppgaver, oversikt, stedInfo } from './region/verktoy.js?v=b5a62ecb';
import { studio, organMat, beinMat, flateMat, muskelMat, hudMat, HUDPYNT, PYNT } from './vev.js?v=66fa9208';
THREE.Mesh.prototype.raycast = acceleratedRaycast;

const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const SIDE = {v: 'venstre', h: 'høyre'};
/** Regionen siden viser, eller null når hele kroppen vises. */
const R = window.__region || null, lager = k => { try { return localStorage.getItem(k); } catch { return null; } };
const TELEFON = matchMedia('(pointer: coarse)').matches || navigator.connection?.saveData;

/* ---------- Lagene ---------- */
const LAG = [
  {id: 'hud', navn: 'Hud', farge: '#d9a98d', en: 'hudområder'},
  {id: 'skjelett', navn: 'Skjelett', side: 'skjelett.html', farge: '#e8dcbd', en: 'bein'},
  {id: 'muskler', navn: 'Muskler', side: 'muskler.html', farge: '#b5433a', en: 'muskler'},
  {id: 'aarer', navn: 'Blodårer', side: 'blodarer.html', farge: '#4a6fd6', en: 'blodårer'},
  {id: 'nerver', navn: 'Nerver', side: 'nerver.html', farge: '#e0ac1c', en: 'nerver'},
  {id: 'organer', navn: 'Organer', side: 'organer.html', farge: '#d98a7c', en: 'organer'},
].filter(l => !R || R.deler[l.id]?.length);
const lagAv = Object.fromEntries(LAG.map(l => [l.id, l]));
const paa = {hud: true, skjelett: true, muskler: true, aarer: true, nerver: true, organer: true};
let halv = false;                                                         // musklene vises bare på kroppens venstre side
let SEX = (() => { try { return localStorage.getItem('kroppen-kjonn') === 'f' ? 'f' : 'm'; } catch { return 'm'; } })();

/* Faderen: på hvert trinn tones laget utenpå bort. 0 = bare hud, 5 = bare indre organer. */
const UTEN_ORGANER = R && !R.deler.organer;                                 // da er beina innerst, og årene og nervene vises sammen med dem
const TRINN = UTEN_ORGANER ? ['Hud', 'Muskler', 'Dype muskler', 'Årer og nerver', 'Skjelett'] : ['Hud', 'Muskler', 'Dype muskler', 'Skjelett', 'Årer og nerver', 'Organer'];
const SKALL = {hud: 0, 'muskler1': 1, 'muskler2': 2, 'muskler3': 2, ...(UTEN_ORGANER ? {aarer: 3, nerver: 3, skjelett: 9} : {skjelett: 3, aarer: 4, nerver: 4, organer: 9})};   // laget forsvinner mellom dette trinnet og det neste
const INNERST = TRINN.length - 1, START = R ? 1 : 0;
let dyp = START, dypMaal = START;
/** Hvor tett et lag er nå: 1 = helt, 0 = borte. */
const tetthet = nr => dybde || alene || sted || prove() ? 1 : Math.min(1, Math.max(0, 1 - (dyp - nr)*1.12 + .06));
const skallNr = d => SKALL[d.lag === 'muskler' ? 'muskler' + (d.d.lag || 1) : d.lag];

/* Hvilke årer og nerver som hører til hvert organ. Nøkkelen er organet, eller gruppen det står i. */
const HJERTEKAR = ['coronaria-dextra', 'coronaria-sinistra', 'riva', 'circumflexus', 'sinus-coronarius', 'aorta-ascendens', 'truncus-pulmonalis', 'vv-pulmonales', 'cava-superior', 'cava-inferior'];
const FORSYNING = {
  'Hjertet': [HJERTEKAR, ['vagus', 'truncus-sympathicus']],
  'Lungene og luftveiene': [['truncus-pulmonalis', 'a-pulmonalis', 'vv-pulmonales'], ['vagus', 'truncus-sympathicus']],
  mellomgulvet: [['aorta-thoracica', 'aorta-abdominalis', 'thoracica-interna'], ['phrenicus']],
  spiseroret: [['aorta-thoracica', 'thyroidea-inferior', 'gastrica-sinistra', 'azygos'], ['vagus', 'laryngeus-recurrens']],
  brisselen: [['thoracica-interna', 'brachiocephalica'], []],
  'Storhjernen': [['carotis-interna', 'cerebri-anterior', 'cerebri-media', 'cerebri-posterior', 'communicans-anterior', 'communicans-posterior', 'sinus-sagittalis-superior'], []],
  'Lillehjernen og hjernestammen': [['vertebralis', 'basilaris', 'cerebelli-pica'], ['oculomotorius', 'trochlearis', 'trigeminus', 'abducens', 'facialis', 'vestibulocochlearis', 'glossopharyngeus', 'vagus', 'accessorius', 'hypoglossus']],
  'Dype strukturer': [['cerebri-anterior', 'cerebri-media', 'cerebri-posterior', 'sinus-rectus'], []],
  synsnervekrysningen: [['carotis-interna', 'cerebri-anterior'], ['opticus']],
  'Munnen og svelget': [['carotis-externa'], ['glossopharyngeus', 'vagus']],
  tungen: [['carotis-externa'], ['lingualis', 'hypoglossus', 'glossopharyngeus', 'chorda-tympani']],
  'Spyttkjertlene': [['carotis-externa', 'facialis'], ['chorda-tympani', 'lingualis']],
  orespyttkjertelen: [['carotis-externa', 'temporalis-superficialis'], ['glossopharyngeus']],
  'Strupehodet': [['thyroidea-inferior'], ['vagus', 'laryngeus-recurrens']],
  'Hormonkjertler på halsen': [['thyroidea-inferior', 'jugularis-interna'], ['laryngeus-recurrens']],
  magesekken: [['truncus-coeliacus', 'gastrica-sinistra', 'splenica', 'gastroduodenalis', 'v-portae'], ['vagus']],
  tolvfingertarmen: [['gastroduodenalis', 'mesenterica-superior', 'v-portae'], ['vagus']],
  tynntarmen: [['mesenterica-superior', 'v-mesenterica-superior', 'v-portae'], ['vagus']],
  blindtarmen: [['ileocolica', 'mesenterica-superior', 'v-mesenterica-superior'], ['vagus']],
  'oppadstigende-kolon': [['ileocolica', 'mesenterica-superior', 'v-mesenterica-superior'], ['vagus']],
  'tverrgaende-kolon': [['colica-media', 'mesenterica-superior', 'v-mesenterica-superior'], ['vagus']],
  'nedadstigende-kolon': [['colica-sinistra', 'mesenterica-inferior', 'v-mesenterica-inferior'], []],
  sigmoideum: [['mesenterica-inferior', 'v-mesenterica-inferior'], []],
  leveren: [['hepatica-communis', 'hepatica-propria', 'v-portae', 'vv-hepaticae', 'cava-inferior'], ['vagus']],
  galleblaeren: [['hepatica-propria', 'v-portae'], ['vagus']],
  gallegangen: [['hepatica-propria', 'gastroduodenalis', 'v-portae'], ['vagus']],
  bukspyttkjertelen: [['splenica', 'gastroduodenalis', 'mesenterica-superior', 'v-splenica', 'v-portae'], ['vagus']],
  milten: [['splenica', 'v-splenica'], []],
  'Nyrene og binyrene': [['aorta-abdominalis', 'renalis', 'v-renalis', 'cava-inferior'], ['truncus-sympathicus']],
  'Urinveiene': [['iliaca-interna', 'v-iliaca-interna'], ['pudendus']],
  'Endetarmen og analkanalen': [['mesenterica-inferior', 'iliaca-interna', 'pudenda-interna'], ['pudendus']],
  'Kjønnsorganene (mann)': [['iliaca-interna', 'pudenda-interna'], ['pudendus']],
  testikkelen: [['aorta-abdominalis', 'testicularis'], ['genitofemoralis']],
  bitestikkelen: [['aorta-abdominalis', 'testicularis'], ['genitofemoralis']],
  'Indre kjønnsorganer (kvinne)': [['iliaca-interna', 'v-iliaca-interna'], []],
  eggstokken: [['aorta-abdominalis', 'iliaca-interna'], []],
  'Ytre kjønnsorganer (kvinne)': [['iliaca-interna', 'pudenda-interna'], ['pudendus']],
};
const LEKSJON = {'Hjertet': ['hjertesyklus', 'Se hjertet slå'], 'Lungene og luftveiene': ['lunger', 'Se hvordan lungene puster'], 'Nyrene og binyrene': ['nyrer', 'Se hvordan nyrene virker']};
// Organer som også finnes i åre-laget. De skjules når blodårene er på, så samme åre ikke tegnes to ganger.
const DOBBELT = new Set(['kransarteriene', 'hjertets-vener', 'aorta', 'lungearterien', 'lungevenene', 'ovre-hulvene', 'nedre-hulvene', 'portaren']);

/* ---------- 3D-oppsett ---------- */
const stage = $('stage');
const renderer = new THREE.WebGLRenderer({antialias: false});
const BASE_PR = Math.min(devicePixelRatio, 1.5); renderer.setPixelRatio(BASE_PR);
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
stage.prepend(renderer.domElement);
const scene = new THREE.Scene(); scene.background = new THREE.Color('#1a1d22');
const camera = new THREE.PerspectiveCamera(32, 1, .005, 50);
const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true; controls.minDistance = .03; controls.maxDistance = 6; controls.autoRotateSpeed = 1.2;
studio(renderer, scene, .55);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.shadowMap.autoUpdate = false;
scene.add(new THREE.HemisphereLight('#fff4ea', '#30262a', .4));
const key = new THREE.DirectionalLight('#fff4e8', 2.7); key.position.set(-1.1, 3.1, 2.5); scene.add(key);
key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.shadow.bias = -.0004; key.shadow.normalBias = .0015;
Object.assign(key.shadow.camera, {left: -.6, right: .6, top: 1.1, bottom: -1.1, near: .5, far: 7}); key.target.position.set(0, .86, 0);
if (R){ // skyggene trenger bare dekke regionen, og blir da skarpere
  const k = Math.max(R.hjem.hoyde, R.hjem.bredde)*.75; key.target.position.set(...R.hjem.mot); key.position.add(key.target.position).sub(V(0, .86, 0)); Object.assign(key.shadow.camera, {left: -k, right: k, top: k, bottom: -k}); key.shadow.normalBias = .0006;
} scene.add(key.target);
const fill = new THREE.DirectionalLight('#ffe6d6', .5); fill.position.set(2, 1.2, 2); scene.add(fill);
const rim = new THREE.DirectionalLight('#a9bcff', 1.2); rim.position.set(1.8, 2, -2.5); scene.add(rim);
/** Hovedlyset kommer fra samme side som kameraet, så ryggen ikke blir liggende i skygge. Bare på regionsidene. */
function lysFra(z){ const s = z < -.3 ? -1 : 1; if (lysFra.s === s) return; lysFra.s = s; key.position.z = key.target.position.z + 2.5*s; fill.position.z = 2*s; rim.position.z = -2.5*s; renderer.shadowMap.needsUpdate = true; }
if (R) lysFra(R.hjem.fra[2]);
const gulv = new THREE.Mesh(new THREE.CircleGeometry(.6, 64), new THREE.MeshBasicMaterial({color: '#22262c'})); gulv.rotation.x = -Math.PI/2; if (!R) scene.add(gulv);

/* ---------- Samling av nettene ----------
   Alle delene med samme overflate slås sammen til ett nett, så skjermkortet får rundt 70 tegneoppgaver i stedet for 900.
   Når noe skjules, bygges bare listen over trekanter på nytt. */
const DEL = [], byId = new Map(), GRUPPER = [], rot = new THREE.Group(), dybdeRot = new THREE.Group(); scene.add(rot, dybdeRot);
class Gruppe {
  constructor(lag, mat){ Object.assign(this, {lag, mat, biter: [], nv: 0, ni: 0}); GRUPPER.push(this); }
  legg(geo, del, speil){
    const b = {geo, del, speil, v0: this.nv, i0: this.ni, n: geo.index.count}; this.biter.push(b); this.nv += geo.attributes.position.count; this.ni += b.n;
    b.synlig = false; del?.biter.push({g: this, b}); return b;
  }
  ferdig(){
    const ut = new THREE.BufferGeometry(), navn = new Set(this.biter.flatMap(b => Object.keys(b.geo.attributes)));
    for (const k of navn){
      const a0 = this.biter.find(b => b.geo.attributes[k]).geo.attributes[k], a = new a0.array.constructor(this.nv*a0.itemSize), spe = k === 'position' || k === 'normal';
      for (const b of this.biter){
        const s = b.geo.attributes[k]?.array, o = b.v0*a0.itemSize; if (!s) continue; a.set(s, o); // ingen verdi = 0
        if (b.speil && spe) for (let i = 0; i < s.length; i += 3) a[o+i] = -a[o+i];
        if (b.speil && k === 'fx') for (let i = 0; i < s.length; i++) a[o+i] = 254 - a[o+i];
      }
      ut.setAttribute(k, new THREE.BufferAttribute(a, a0.itemSize, a0.normalized));
    }
    this.alle = new Uint32Array(this.ni);
    for (const b of this.biter){
      const s = b.geo.index.array; for (let i = 0; i < s.length; i += 3){ this.alle[b.i0+i] = s[i] + b.v0; this.alle[b.i0+i+1] = s[i + (b.speil ? 2 : 1)] + b.v0; this.alle[b.i0+i+2] = s[i + (b.speil ? 1 : 2)] + b.v0; }
      if (b.midt) this.delMidt(b, ut.attributes.position.array); b.geo = null;
    }
    ut.setIndex(new THREE.BufferAttribute(new Uint32Array(this.ni), 1)); ut.setDrawRange(0, 0);
    ut.boundingSphere = new THREE.Sphere(V(0, .86, 0), 1.2); ut.boundingBox = new THREE.Box3(V(-.6, -.1, -.4), V(.6, 1.8, .4));
    this.mesh = new THREE.Mesh(ut, this.mat); this.mesh.castShadow = this.mesh.receiveShadow = true; this.mesh.raycast = () => {}; rot.add(this.mesh);
  }
  /** Muskler midt i kroppen: trekantene på venstre side legges først, så halve kroppen kan vises. */
  delMidt(b, p){
    const v = [], h = []; for (let i = b.i0; i < b.i0 + b.n; i += 3){ const t = this.alle.slice(i, i+3); (p[t[0]*3] + p[t[1]*3] + p[t[2]*3] > 0 ? v : h).push(...t); }
    this.alle.set(v, b.i0); this.alle.set(h, b.i0 + v.length); b.nv = v.length;
  }
  oppdater(synlig){
    const ix = this.mesh.geometry.index; let n = 0; this.brukt = [];
    for (const b of this.biter){ const m = synlig(b); if (!m) continue; const l = m === 'halv' && b.midt ? b.nv : b.n; ix.array.set(this.alle.subarray(b.i0, b.i0 + l), n); n += l; this.brukt.push(b); }
    ix.needsUpdate = true; ix.clearUpdateRanges(); ix.addUpdateRange(0, n); this.mesh.geometry.setDrawRange(0, n); this.antall = n; this.tegn();
  }
  /** Viser nettet så tett som faderen sier. Et halvgjennomsiktig lag tegnes først i dybden, så bare den ytterste flaten synes. */
  tegn(){
    const t = this.tett = this.antall ? tetthet(SKALL[this.lag === 'muskler' ? 'muskler' + this.slag : this.lag]) : 0;
    this.mesh.visible = t > 0 && (this.naer ?? naer) === naer && !(hudDekker() && !this.pynt); gjennom(this.mesh, t);
  }
  treffklar(){
    const g = new THREE.BufferGeometry(); g.setAttribute('position', this.mesh.geometry.attributes.position); g.setIndex(new THREE.BufferAttribute(this.alle, 1));
    this.bvh = new MeshBVH(g, {indirect: true, maxLeafTris: 12});
  }
  bitFor(tri){ const i = tri*3; let a = 0, z = this.biter.length - 1; while (a < z){ const m = (a + z + 1) >> 1; this.biter[m].i0 <= i ? a = m : z = m - 1; } return this.biter[a]; }
}
const DYBDEMAT = new THREE.MeshBasicMaterial({colorWrite: false, side: THREE.DoubleSide, transparent: true, polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 2});
function gjennom(m, t){
  const halvt = t > 0 && t < 1, f = m.userData.forst;
  if (halvt && !f){ const d = m.userData.forst = new THREE.Mesh(m.geometry, DYBDEMAT); d.raycast = () => {}; d.renderOrder = 10; d.userData.klar = true; m.parent.add(d); }
  if (m.userData.forst){ m.userData.forst.visible = halvt && m.visible; m.userData.forst.geometry = m.geometry; }
  m.userData.klar = halvt; m.renderOrder = halvt ? 11 : 0; m.castShadow = t > .55; if (!t) return;
  m.material.opacity = halvt ? t : 1;
  if (m.material.transparent !== halvt){ m.material.transparent = halvt; m.material.needsUpdate = true; }
}
/* Huden: ett nett for kroppen og egne for øyne, hår og negler. Området du peker på eller velger, farges i skyggeprogrammet. */
const HUD = {rot: new THREE.Group(), nett: null, data: null, mesh: null, geo: {}, st: {}, bvh: {}, del: []}; scene.add(HUD.rot); HUD.rot.visible = false;
const hudSynlig = () => !!HUD.mesh && paa.hud && !dybde && !alene && !sted && !Q && tetthet(0) > 0, hudDekker = () => hudSynlig() && tetthet(0) >= 1;
const HUDFIL = {m: 'mann', f: 'kvinne'};
/** Hudnettet, og hvor i nettet hvert område starter (HUD.st). På regionsidene er bare områdene i regionen med. */
function hudGeo(s, buf, n){
  const g = finere(pakkUt(buf, n), 1e5, TELEFON ? 0 : 1), d = HUD.data.filer.mann.nett.hud.d, x = g.index.count/d[d.length - 1];
  if (!R){ HUD.st[s] = d.map(v => v*x); return g; }
  const biter = []; HUD.st[s] = [0]; let n0 = 0; for (let i = 0; i < d.length - 1; i++){ if (HUD.del[i]){ biter.push([d[i]*x, d[i+1]*x, i]); } }
  const k = klipp(g, BOKS, biter); for (let i = 0; i < d.length - 1; i++) HUD.st[s].push(n0 += k?.userData.antall[i] || 0); return k;
}
async function hentHud(){
  const data = HUD.data = await json('hud.json?v=' + HUD_V), buf = await hentPakke(data.filer.mann.fil + '?v=' + HUD_V, (g, t) => upd('Laster kroppen …', t ? g/t*.9 : .5)), nett = data.filer.mann.nett;
  data.regioner.forEach((r, i) => { if (!med('hud', r)) return; const b = nyDel('hud', r); b.nr = i; b.boks.set(V(...r.mn), V(...r.mx)); ferdigDel(b); HUD.del[i] = b; });
  for (const k in nett){ if (k === 'hud') continue; const pg = kapp(pakkUt(buf, nett[k])); if (!pg) continue; const m = new THREE.Mesh(pg, HUDPYNT[k]()); m.userData.slag = k; m.receiveShadow = k !== 'hornhinne'; m.raycast = () => {}; HUD.rot.add(m); }
  HUD.geo.m = hudGeo('m', buf, nett.hud); HUD.mesh = new THREE.Mesh(HUD.geo.m, hudMat(LITE)); HUD.mesh.receiveShadow = true; HUD.mesh.raycast = () => {}; HUD.rot.add(HUD.mesh);
}
/** Kvinnekroppen hentes først når den trengs. */
async function rettHud(){
  const s = SEX; if (!HUD.mesh) return;
  if (!HUD.geo[s]){ const f = HUD.data.filer[HUDFIL[s]], buf = await hentPakke(f.fil + '?v=' + HUD_V); HUD.geo[s] ??= hudGeo(s, buf, f.nett.hud); if (SEX !== s) return; }
  if (HUD.mesh.geometry === HUD.geo[s] && HUD.sex === s) return; HUD.sex = s;
  HUD.mesh.geometry = HUD.geo[s]; const u = HUD.mesh.material.userData; u.uVorte.value.set(...HUD.data.vorte[HUDFIL[s]], s === 'f' ? .018 : .0125); u.uMann.value = s === 'f' ? 0 : 1; visFader(); if (treffklar) hudTreff(s);
}
const hudTreff = s => { HUD.bvh[s] ??= new MeshBVH(HUD.geo[s], {indirect: true}); };
function tegnHud(){
  HUD.rot.visible = hudSynlig(); if (!HUD.mesh) return; const t = tetthet(0);
  for (const m of [...HUD.rot.children]) if (m.material !== DYBDEMAT){ if (m.userData.slag === 'hornhinne') m.visible = t >= 1; else gjennom(m, t); }
}
/** Farger hudområdet. Trekantene til hvert område ligger samlet i nettet, så det er nok å peke på dem. */
function merkHud(s, d){
  const g = HUD.mesh.geometry, st = HUD.st[HUD.sex], geo = new THREE.BufferGeometry(); for (const k of ['position', 'normal']) geo.setAttribute(k, g.attributes[k]);
  geo.setIndex(new THREE.BufferAttribute(g.index.array.slice(st[d.nr], st[d.nr+1]), 1)); geo.boundingSphere = g.boundingSphere; geo.boundingBox = g.boundingBox; const m = new THREE.Mesh(geo, s.hud); m.raycast = () => {}; m.renderOrder = 2; scene.add(m); s.m.push(m);
}
/** Oppdaterer bildet når faderen flytter seg. Listene over trekanter røres ikke, så det går fort. */
function visFader(){
  for (const g of GRUPPER) if (g.mesh) g.tegn(); tegnHud(); marker('valgt', valgt); marker('peker', peker && peker !== valgt ? peker : null);
  const n = Math.round(dypMaal), i = $('dyp'); if (document.activeElement !== i || Math.abs(i.value/100 - dypMaal) > .02) i.value = Math.round(dypMaal*100); i.setAttribute('aria-valuetext', TRINN[n]);
  $('fader').querySelectorAll('[data-t]').forEach(b => b.setAttribute('aria-current', String(+b.dataset.t === n)));
  const sk = GRUPPER.map(g => g.mesh?.visible && g.mesh.castShadow ? 1 : 0).join('') + (hudSynlig() && tetthet(0) > .55); if (sk !== visFader.sk){ visFader.sk = sk; renderer.shadowMap.needsUpdate = true; }
  aoDone = false; invalidate();
}
function settDyp(t, straks){ dypMaal = Math.min(INNERST, Math.max(0, t)); if (straks || reduce) dyp = dypMaal; lastMotion = performance.now(); visFader(); }
/** Flytter faderen så en del blir synlig. */
function avdekk(b){ const nr = Math.min(skallNr(b), INNERST); if (skallNr(b) < dypMaal - .3 || ytre(nr)) settDyp(nr); }
const ytre = nr => dypMaal < nr - .05 && LAG.some(l => l.id === 'muskler' ? paa.muskler && dypMaal < Math.min(nr, 3) - .05 : paa[l.id] && SKALL[l.id] < nr && dypMaal < SKALL[l.id] + .95);
/* Hvilke deler regionen har. Listene i R.deler har id-er, '@gruppe' (feltet sub) eller '#område' (feltet region). */
const LISTE = R && Object.fromEntries(Object.entries(R.deler).map(([l, v]) => [l, new Set(v)])), BOKS = R && new THREE.Box3(V(...R.boks[0]), V(...R.boks[1]));
function med(lag, d, side){
  if (!R) return true; const l = LISTE[lag]; if (!l || (R.side && side && side !== R.side) || l.has('!' + d.id)) return false;
  return l.has(d.id) || l.has('@' + d.sub) || l.has('#' + d.region);
}
const medPynt = (lag, d) => !R || !!R.deler[lag] && (R.pynt?.[lag] || []).includes(d.region ?? 'alle');
const iBoks = bb => !R || BOKS.containsPoint(bb.getCenter(V(0, 0, 0)));
/** Årer, nerver og organer som fortsetter ut av regionen, kappes i kanten. */
const kappMuskel = (g, d, sp) => { const k = R?.kapp?.[d.id]; if (!k) return g; const b = new THREE.Box3(V(...k[0]), V(...k[1])); return klipp(g, sp ? speilBoks(b) : b); };
const kapp = (g, d) => { const k = R?.kapp?.[d?.id]; return k ? klipp(g, new THREE.Box3(V(...k[0]), V(...k[1]))) : kant(g, d); }, kant = (g, d) => R && !R.hele?.includes(d?.id) ? klipp(g, BOKS) : g;
function nyDel(lag, d, side){
  const k = `${lag}.${d.id}${side ? '-' + side : ''}`;
  const b = {id: k, lag, d, base: d.id, side, ekstra: !!R?.ekstra?.includes(d.id), navn: side ? `${d.no}, ${SIDE[side]}` : d.no, la: d.la, biter: [], boks: new THREE.Box3()};
  DEL.push(b); byId.set(k, b); return b;
}
const ferdigDel = b => { b.midte = b.boks.getCenter(V(0,0,0)); b.str = Math.max(b.boks.getSize(V(0,0,0)).length(), .02); b.size = b.str; };
const speilBoks = bb => new THREE.Box3(V(-bb.max.x, bb.min.y, bb.min.z), V(-bb.min.x, bb.max.y, bb.max.z));
const grupper = new Map(), gruppe = (lag, k, mat) => { const n = lag + k; if (!grupper.has(n)){ const g = new Gruppe(lag, mat()); g.slag = k; grupper.set(n, g); } return grupper.get(n); };

const FARGER = {
  nerver: {blandet: ['#dba62a', .4], sensorisk: ['#3f86d8', .4], motorisk: ['#dc6126', .4], autonom: ['#34a062', .4], sentral: ['#d6c9a8', .5], liten: ['#a89a6c', .5]},
};
const HUD_V = '1', DATA_V = '2'; // øk når kropp.json eller modeller/kropp-*.bin endres
const ORG_V = '3', BEIN_V = '4';
let ORGFILER = {};
const json = u => fetch(u).then(r => { if (!r.ok) throw new Error(u + ': ' + r.status); return r.json(); });
async function byggOrganer(P){
  const [data, buf] = await P, nett = data.filer.lett.nett; ORGFILER = data.filer;
  const mat = k => gruppe('organer', k, () => organMat(k, LITE));
  data.decor.forEach(d => { if (!medPynt('organer', d)) return; const b = mat(d.kind).legg(pakkUt(buf, nett[d.m])); b.pynt = d; });
  for (const d of data.organs) for (const side of d.geo.p === undefined ? ['h', 'v'] : [null]){
    if (!med('organer', d, side)) continue;
    const b = nyDel('organer', d, side), ut = k => { const g = kapp(pakkUt(buf, nett[k]), d); if (!g) return {}; b.boks.union(g.boundingBox); return mat(d.kind).legg(g, b); };
    b.nett = d.geo[side || 'p']; const x = ut(b.nett); if (d.geoF){ x.kjonn = 'm'; ut(d.geoF.p).kjonn = 'f'; b.nettF = d.geoF.p; } ferdigDel(b);
  }
}
/** Brusk, skiver og tenner hører til regionen når de ligger i den. */
const beinPynt = (d, sp, g) => !R || !R.utenPynt?.includes(d.kind) && iBoks(sp ? speilBoks(g.boundingBox) : g.boundingBox);
async function byggSkjelett(P){
  const [data, buf] = await P, nett = data.filer.lett.nett;
  for (const b of data.bones){ const d0 = {...b, id: b.side ? b.id.slice(0, -2) : b.id}; if (!med('skjelett', d0, b.side)) continue; const g = pakkUt(buf, nett[b.m]), del = nyDel('skjelett', d0, b.side); del.boks.copy(b.sp ? speilBoks(g.boundingBox) : g.boundingBox); ferdigDel(del); gruppe('skjelett', 'bein', () => beinMat()).legg(g, del, !!b.sp); }
  for (const d of data.decor) for (const sp of d.sp ? [false, true] : [false]){ const g = pakkUt(buf, nett[d.m]); if (beinPynt(d, sp, g)) gruppe('skjelett', d.kind === 'bone' ? 'bein' : d.kind, PYNT[d.kind] || PYNT.cart).legg(g, null, sp).pynt = d; }
}
/** Bytter til skjelettet med full detalj når resten er på plass (bare på PC, 1,7 MB). */
async function finereSkjelett(){
  const data = await json('bones.json?v=' + BEIN_V), hvor = new Map(), pust = async () => { await new Promise(r => setTimeout(r, 20)); await ledig(); };
  const trengs = R && new Set(data.bones.filter(b => byId.has(`skjelett.${b.id}`)).map(b => b.region));
  for (const r of ['bryst', 'hode', 'rygg', 'arm', 'bein']){ if (trengs && !trengs.has(r)) continue; const buf = await hentPakke(data.filer[r].fil + '?v=' + BEIN_V); for (const k in data.filer[r].nett) hvor.set(k, [buf, data.filer[r].nett[k]]); }
  const gamle = GRUPPER.filter(g => g.lag === 'skjelett'), nye = new Map(), deler = new Map(), alle = [...data.bones.map(b => [b, !!b.sp, b]), ...data.decor.flatMap(d => (d.sp ? [false, true] : [false]).map(sp => [d, sp]))];
  let n = 0;
  for (const [d, sp, bein] of alle){
    if (!hvor.has(d.m) || (bein ? !byId.has(`skjelett.${bein.id}`) : !beinPynt(d, sp, pakkUt(...hvor.get(d.m))))) continue; const k = bein || d.kind === 'bone' ? 'bein' : d.kind; if (!nye.has(k)){ nye.set(k, new Gruppe('skjelett', gamle.find(g => g.slag === k).mat)); GRUPPER.pop(); }
    const g = nye.get(k), bit = g.legg(pakkUt(...hvor.get(d.m)), null, sp);
    if (bein){ bit.del = byId.get(`skjelett.${bein.side ? bein.id.slice(0, -2) + '-' + bein.side : bein.id}`); deler.set(bit.del, [{g, b: bit}]); } else bit.pynt = d;
    if (++n % 12 === 0) await pust();
  }
  for (const g of nye.values()){ g.ferdig(); g.mesh.visible = false; await pust(); g.treffklar(); await pust(); }
  // Den lette utgaven beholdes og brukes på avstand, der den fine har flere trekanter enn bildet har piksler
  for (const g of gamle) g.naer = false; for (const g of nye.values()) g.naer = true;
  GRUPPER.push(...nye.values()); deler.forEach((b, d) => { d.biter = b; }); vis();
}
let naer = false;
/** Velger fint eller lett skjelett etter hvor nær kameraet er. */
function velgSkjelett(){
  const a = camera.position.distanceTo(controls.target), n = a < (naer ? 1.75 : 1.55); if (n === naer) return; naer = n;
  for (const g of GRUPPER) if (g.naer !== undefined) g.tegn();
  renderer.shadowMap.needsUpdate = true;
}
/** På regionsidene kommer kameraet nært, så de lette nettene gjøres rundere. */
const naerNett = (buf, n) => R && !TELEFON ? finere(pakkUt(buf, n), 12000, 1) : pakkUt(buf, n);
async function byggKropp(lag, dataP, bufP){
  const [data, buf] = await Promise.all([dataP, bufP]), D = data[lag];
  for (const d of D.deler) if (lag === 'muskler'){
    for (const side of d.par ? ['h', 'v'] : [null]){
      if (!(d.pynt ? medPynt(lag, d) : med(lag, d, side))) continue;
      const sp = side === 'v', g = kappMuskel(naerNett(buf, D.nett[d.id]), d, sp), bit = gruppe(lag, String(d.lag || 1), () => muskelMat(LITE, LOS)), del = d.pynt ? null : nyDel(lag, d, side);
      const bb = sp ? speilBoks(g.boundingBox) : g.boundingBox, b = bit.legg(g, del, sp); b.x = (bb.min.x + bb.max.x)/2; b.midt = !d.par; if (del){ del.boks.copy(bb); ferdigDel(del); }
    }
  } else for (const side of d.par ? ['h', 'v'] : [null]){
    if (!(d.pynt ? medPynt(lag, d) : med(lag, d, side))) continue;
    const f = FARGER.nerver[d.kind] || FARGER.nerver.liten, g = kapp(naerNett(buf, D.nett[d.id + (side ? '-' + side : '')]), d); if (!g) continue;
    const del = d.pynt ? null : nyDel(lag, d, side);
    gruppe(lag, d.kind, () => lag === 'aarer' ? organMat(d.kind, LITE, {side: THREE.DoubleSide}) : flateMat({color: f[0], roughness: f[1], side: THREE.DoubleSide})).legg(g, del).pynt = d.pynt && d; if (del){ del.boks.copy(g.boundingBox); ferdigDel(del); }
  }
}

/* ---------- Hva som vises ---------- */
const LOS = {value: 0};                                                    // 1 = ingen innbakt skygge i musklene
let sted = null, Q = null;                                                 // bare på regionsidene: stedet som vises, og oppgaven
/** Skriveoppgavene, og svaret i klikkoppgavene, viser delen alene. */
const prove = () => R ? isolerer(Q) : false;
let valgt = null, peker = null, alene = false, dybde = null, klart = false; // klart: organet i dybdevisningen er gjennomsiktig
 const skjult = new Set(), klar = new Set();
const kropp = d => !d.sex || d.sex === SEX;
function synlig(b, g){
  const d = b.del, lag = g.lag;
  if (b.kjonn && b.kjonn !== SEX) return false;
  if (dybde) return d ? dybde.vis.has(d) && !skjult.has(d) && !(d.lag === 'organer' && dybde.klar) : false;
  if (d){
    if (skjult.has(d) || !kropp(d.d)) return false;
    if (d.ekstra && !sted?.vis.has(d)) return false;
    if (Q){ const t = Q.target; if (d === t) return true; if (isolerer(Q)) return flash.has(d) || lag === 'skjelett' && t?.lag !== 'organer'; if (Q.area !== 'alle' && lag !== Q.area) return lag === 'skjelett' && Q.area !== 'organer'; return lag !== 'hud'; }
    if (alene && valgt) return d === valgt;
    if (sted) return sted.vis.has(d) || lag === 'skjelett' && !sted.uten.has(d.base) && !(sted.halvBein && d.side && d.side !== sted.side);
    if (!paa[lag]) return false;
    if (lag === 'hud') return hudSynlig();
    if (lag === 'organer' && paa.aarer && klar.has('aarer') && DOBBELT.has(d.base)) return false;
  } else if (!paa[lag] || (alene && valgt) || (sted || Q) && lag !== 'skjelett' || sted && losPynt(b.pynt)) return false;
  if (lag === 'muskler' && halv) return b.midt ? 'halv' : b.x > 0;
  return true;
}
const GULL = new THREE.Color('#ffc533'), BLAA = new THREE.Color('#00a8ff');
const merke = f => new THREE.MeshStandardMaterial({color: f, emissive: f, emissiveIntensity: .22, roughness: .42, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -2, transparent: true, opacity: .78});
const merkHudMat = f => { const m = merke(f); m.opacity = .4; m.emissiveIntensity = .12; return m; };
const merker = {valgt: {mat: merke(GULL), hud: merkHudMat(GULL), m: []}, peker: {mat: merke(BLAA), hud: merkHudMat(BLAA), m: []},
  riktig: {mat: merke(new THREE.Color('#1fbf5b')), m: []}, feil: {mat: merke(new THREE.Color('#ff2a1a')), m: []}, sporsmaal: {mat: merke(new THREE.Color('#ff3fb4')), m: []}};
for (const k of ['riktig', 'feil', 'sporsmaal']) Object.assign(merker[k].mat, {depthTest: false, depthWrite: false, opacity: .6}); // svaret skal synes selv om noe ligger foran
const flash = new Map();                                                    // deler som er farget grønne eller røde i oppgavene
/** Legger farge over én del uten å røre det store nettet. */
function marker(slag, d){
  const s = merker[slag]; s.m.forEach(m => { scene.remove(m); m.geometry.dispose(); }); s.m = [];
  if (!d) return;
  if (dybde?.mesh.has(d)){ return; }
  if (slag === 'riktig' || slag === 'feil' || slag === 'sporsmaal') s.mat.depthTest = false;
  if (d.lag === 'hud'){ if (hudDekker() && HUD.sex === SEX) merkHud(s, d); return; }
  for (const {g, b} of d.biter){
    const v = synlig(b, g); if (!v || !g.mesh || !g.mesh.visible || g.tett < .5) continue;
    const geo = new THREE.BufferGeometry(); for (const k of ['position', 'normal']) geo.setAttribute(k, g.mesh.geometry.attributes[k]);
    geo.setIndex(new THREE.BufferAttribute(g.alle.slice(b.i0, b.i0 + (v === 'halv' && b.midt ? b.nv : b.n)), 1)); geo.boundingSphere = g.mesh.geometry.boundingSphere; geo.boundingBox = g.mesh.geometry.boundingBox;
    const m = new THREE.Mesh(geo, s.mat); m.raycast = () => {}; m.renderOrder = slag === 'peker' ? 3 : 2; scene.add(m); s.m.push(m);
  }
}
function fargeDybde(){
  dybde?.mesh.forEach((m, d) => { const f = dybde.deler.length < 2 ? null : d === peker && d !== valgt ? BLAA : d === valgt && dybde.merk ? GULL : null, u = m.material.userData; // organet vises med sin egen farge til du velger en del
    u.tint.value.copy(f || new THREE.Color(0)); u.amt.value = f ? .45 : 0; m.visible = !skjult.has(d);
    const g = klart && !(d === valgt && dybde.merk && dybde.deler.length > 1); if (m.material.transparent !== g){ m.material.transparent = g; m.material.needsUpdate = true; } m.material.opacity = g ? .3 : 1; m.castShadow = !g; });
}
function vis(){
  for (const g of GRUPPER) if (g.mesh) g.oppdater(b => synlig(b, g));
  gulv.visible = !dybde; fargeDybde(); visFader(); rettHud().catch(e => console.warn('Fikk ikke hentet kvinnekroppen', e));
  LAG.forEach(l => document.querySelector(`#lag [data-lag="${l.id}"]`).setAttribute('aria-pressed', String(paa[l.id])));
  if (R) visRegion();
  $('halvSel').querySelectorAll('button').forEach(b => { b.setAttribute('aria-pressed', String((b.dataset.h === '1') === halv)); b.disabled = !paa.muskler; });
  $('sexSel').querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.s === SEX)));
  $('bAlene').disabled = !valgt || !!dybde || valgt.lag === 'hud'; $('bAlene').setAttribute('aria-pressed', String(alene)); $('bSkjul').disabled = !valgt || valgt.lag === 'hud';
  $('bVisSkjult').hidden = !skjult.size; $('bVisSkjult').textContent = `Vis skjulte (${skjult.size})`;
  stage.classList.toggle('dyp', !!dybde); stage.classList.toggle('sted', !!sted); $('bTilbake').hidden = !dybde && !sted; $('bKlart').hidden = !dybde; $('bKlart').setAttribute('aria-pressed', String(klart));
  renderer.shadowMap.needsUpdate = true; aoDone = false; invalidate();
}

/* ---------- Liste og fakta ---------- */
const aapne = new Set(), GRENSE = 60;
const dobbel = b => b.lag === 'organer' && DOBBELT.has(b.base) && klar.has('aarer'); // står i listen over blodårer i stedet
const antall = l => { const d = DEL.filter(b => b.lag === l && kropp(b.d) && !dobbel(b) && !b.ekstra); return l === 'skjelett' || l === 'hud' ? d.length : new Set(d.map(b => b.base)).size; }; // 206 bein teller begge sidene
function tegnListe(){
  const q = $('q').value.trim().toLowerCase();
  $('list').innerHTML = LAG.map(l => {
    const alle = DEL.filter(b => b.lag === l.id && kropp(b.d) && !dobbel(b) && !b.ekstra); if (!alle.length) return '';
    const treff = q ? alle.filter(b => `${b.navn} ${b.la} ${b.d.sub || ''} ${(b.d.alt || []).join(' ')}`.toLowerCase().includes(q)) : alle; if (!treff.length) return '';
    const aapen = q || aapne.has(l.id), vises = !aapen ? [] : q ? treff.slice(0, GRENSE) : treff, subs = [...new Set(vises.map(b => b.d.sub))];
    return `<details data-r="${l.id}" ${aapen ? 'open' : ''}><summary><i class="prikk" style="--f:${l.farge}"></i>${l.navn}<span>${q ? treff.length + ' treff' : antall(l.id) + ' ' + l.en}</span></summary>` +
      subs.map(s => `<h3>${esc(s || '')}</h3><ul>` + vises.filter(b => b.d.sub === s).map(b => `<li><button data-id="${b.id}" ${b === valgt ? 'aria-current="true"' : ''}><span>${esc(b.navn)}</span><i>${esc(b.la)}</i></button></li>`).join('') + '</ul>').join('') +
      (treff.length > vises.length && aapen ? `<p class="empty">Skriv mer for å se resten av treffene.</p>` : '') + '</details>';
  }).join('') || `<p class="empty">${DEL.length ? 'Ingenting passer søket.' : 'Laster …'}</p>`;
}
$('q').addEventListener('input', tegnListe);
$('list').addEventListener('click', e => { const k = e.target.closest('button[data-id]'); if (k) velg(byId.get(k.dataset.id), true); });
$('list').addEventListener('toggle', e => { const r = e.target.dataset?.r; if (!r || $('q').value.trim()) return; const var_ = aapne.has(r); e.target.open ? aapne.add(r) : aapne.delete(r); if (e.target.open && !var_) tegnListe(); }, true);

const lenkeTil = b => `${lagAv[b.lag].side}#${b.base}${b.side ? '-' + b.side : ''}`;
const fakta = r => `<dl class="facts">${r.filter(x => x[1]).map(x => `<dt>${x[0]}</dt><dd>${esc(x[1])}</dd>`).join('')}</dl>`;
function brikker(tittel, l){ return l.length ? `<h2 class="lmh">${tittel}</h2><div class="brikker">${l.map(b => `<button data-id="${b.id}" ${b === valgt ? 'aria-current="true"' : ''} class="${skjult.has(b) ? 'borte' : ''}">${esc(b.navn)}</button>`).join('')}</div>` : ''; }
function tegnInfo(){
  const el = $('info'), b = valgt;
  if (R && !b){ el.innerHTML = sted ? stedInfo(R, sted, DEL, esc) : oversikt(R, {antall, LAG, esc}); return; }
  if (!b && !dybde){
    el.innerHTML = `<h1>Hele kroppen</h1><p class="latin">Corpus humanum</p>
      <p>Dra faderen ved siden av kroppen for å gå fra huden og innover: først musklene, så skjelettet, årene og nervene, og til slutt de indre organene. Du kan også slå hvert lag av og på nederst i modellen. Klikk på et organ og velg «Gå i dybden» for å se det alene med delene, årene og nervene sine.</p>
      <div class="stats">${LAG.slice(1, 4).map(l => `<div><b>${antall(l.id) || '–'}</b><span>${l.en}</span></div>`).join('')}</div>`;
    return;
  }
  const d = b?.d, l = b && lagAv[b.lag]; let h = '';
  if (b){
    h = `<h1>${esc(d.no)}</h1><p class="latin">${esc(d.la)}</p><div class="meta"><span class="tag on">${l.navn}</span>${d.sub ? `<span class="tag">${esc(d.sub)}</span>` : ''}${b.side ? `<span class="tag">${SIDE[b.side]} side</span>` : ''}</div>`;
    if (d.f && b.lag !== 'muskler') h += `<p>${esc(d.f)}</p>`;
    if (b.lag === 'muskler') h += fakta([['Utspring', d.o], ['Feste', d.e], ['Funksjon', d.f], ['Nerve', d.n]]);
    if (b.lag === 'aarer') h += fakta([['Kommer fra', d.u], ['Plassering', d.p]]);
    if (b.lag === 'nerver') h += fakta([['Kommer fra', d.u], ['Muskler', d.m], ['Følelse', d.s], ['Plassering', d.p]]);
    if (b.lag === 'organer') h += fakta([['Plassering', d.p], ['Verdt å vite', d.x]]);
    const inne = dybde && b.lag === 'organer' && dybde.deler.includes(b), le = b.lag === 'organer' && LEKSJON[d.sub];
    h += `<div class="row">${b.lag === 'organer' && !R && !inne && !DOBBELT.has(b.base) ? '<button class="btn" data-gjor="dybde">Gå i dybden</button>' : ''}${l.side ? `<a class="btn ghost" href="${lenkeTil(b)}">Åpne på siden for ${l.navn.toLowerCase()}</a>` : `<button class="btn" data-gjor="inn">Se hva som ligger under</button>`}${b.lag === 'organer' && dybdeside(d) ? `<a class="btn ghost" href="${dybdeside(d).id}.html">På nært hold: ${esc(dybdeside(d).navn)}</a>` : ''}${le ? `<a class="btn ghost" href="leksjon.html?l=${le[0]}">${le[1]}</a>` : ''}</div>`;
    if (b.lag === 'organer' || b.lag === 'skjelett') h += fotoKnapp(b.base);
    if (R) h += stederMed(b);
  } else h = `<h1>${esc(dybde.navn)}</h1><p>Klikk på en del i modellen eller i listen under.</p>`;
  if (dybde) h += brikker('Deler', dybde.deler) + brikker('Blodårer', dybde.aarer) + brikker('Nerver', dybde.nerver);
  el.innerHTML = h;
}
$('info').addEventListener('click', e => {
  const s = e.target.closest('[data-sted]'); if (s) return visSted(s.dataset.sted);
  const k = e.target.closest('button[data-id]'); if (k){ const b = byId.get(k.dataset.id); skjult.delete(b); velg(b, true); return; }
  if (e.target.closest('[data-gjor=inn]')){ const b = valgt; flyTil(b.midte, avstand(b)); valgt = null; settDyp(1); vis(); tegnInfo(); tegnListe(); adresse(); return; }
  if (e.target.closest('[data-gjor=dybde]')) gaaIDybden(valgt);
});

/* ---------- Valg ---------- */
const avstand = b => Math.max(b.str*2.5, .09) * Math.max(1, .85/camera.aspect);
function velg(b, fly_){
  if (b && dybde && !dybde.vis.has(b)) lukkDybde(false);
  if (b && sted && !sted.vis.has(b) && !(b.lag === 'skjelett' && !sted.uten.has(b.base))){ sted = null; fly_ = true; }
  if (b && !kropp(b.d)) SEX = b.d.sex;
  valgt = b || null; if (!b) alene = false; if (dybde) dybde.merk = true;
  if (b){
    skjult.delete(b);
    if (!dybde && !alene && !sted){
      paa[b.lag] = true; if (b.lag === 'organer' && DOBBELT.has(b.base)) paa.aarer = false;
      if (b.lag === 'muskler' && b.side === 'h') halv = false;
      if (fly_) avdekk(b);
    }
    try { localStorage.setItem('kroppen-sist', JSON.stringify({id: b.id, name: b.navn, page: R ? R.fil : 'kropp.html'})); } catch {}
  }
  vis(); tegnInfo(); tegnListe(); adresse();
  if (b && fly_) flyTil(b.midte, avstand(b), R && besteRetning(b));
}
function adresse(){ const h = dybde ? 'dybde:' + dybde.fra.id : valgt ? valgt.id : sted ? sted.id : ''; if (location.hash.slice(1) !== h) history.replaceState(null, '', h ? '#' + h : location.pathname + location.search); }

/* ---------- Gå i dybden ---------- */
const buffere = new Map();
const hentOmraade = r => { if (!buffere.has(r)) buffere.set(r, hentPakke(ORGFILER[r].fil + '?v=' + ORG_V).catch(e => { buffere.delete(r); throw e; })); return buffere.get(r); };
async function gaaIDybden(b){
  if (!b) return; lukkDybde(false);
  const egen = FORSYNING[b.base], sett = egen || FORSYNING[b.d.sub] || [[], []];
  // Organer med egen forsyning (lever, magesekk …) vises alene. Ellers er gruppen selve organet: hjertet med kamrene, hjernen med lappene.
  const ALENE = new Set(['Fordøyelsen', 'Lever, galle og bukspytt', 'Andre organer i brysthulen']);
  const deler = DEL.filter(x => x.lag === 'organer' && kropp(x.d) && (ALENE.has(b.d.sub) || b.base === 'mellomgulvet' ? x.base === b.base : x.d.sub === b.d.sub && x.base !== 'mellomgulvet') && !(DOBBELT.has(x.base) && sett[0].length));
  const finn = (lag, l) => l.flatMap(id => DEL.filter(x => x.lag === lag && x.base === id));
  const D = dybde = {fra: b, navn: deler.length > 1 ? b.d.sub : b.d.no, deler, aarer: finn('aarer', sett[0]), nerver: finn('nerver', sett[1]), mesh: new Map(), klar: false};
  D.vis = new Set([...deler, ...D.aarer, ...D.nerver]); alene = false; skjult.clear(); valgt = b;
  const boks = new THREE.Box3(); deler.forEach(x => boks.union(x.boks)); D.midte = boks.getCenter(V(0,0,0)); D.str = boks.getSize(V(0,0,0)).length();
  vis(); tegnInfo(); tegnListe(); adresse(); flyTil(D.midte, Math.max(D.str*2.1, .12)*Math.max(1, .85/camera.aspect));
  try {
    const r = b.d.region, buf = await hentOmraade(r), nett = ORGFILER[r].nett; if (dybde !== D) return;
    for (const x of deler){
      const n = nett[SEX === 'f' && x.nettF ? x.nettF : x.nett]; if (!n) continue;
      const g = pakkUt(buf, n), m = new THREE.Mesh(g, organMat(x.d.kind, LITE)); g.boundsTree = new MeshBVH(g); m.userData.del = x; m.castShadow = m.receiveShadow = true; dybdeRot.add(m); D.mesh.set(x, m);
      await new Promise(r => setTimeout(r)); if (dybde !== D) return;
    }
    D.klar = true; vis();
  } catch (e){ console.warn('Fikk ikke hentet detaljene', e); }
}
function lukkDybde(tegn = true){
  if (!dybde) return; dybde.mesh.forEach(m => { dybdeRot.remove(m); m.geometry.dispose(); m.material.dispose(); }); [...dybdeRot.children].forEach(m => dybdeRot.remove(m));
  dybde = null; skjult.clear(); if (tegn){ vis(); tegnInfo(); tegnListe(); adresse(); }
}

/* ---------- Kamera ---------- */
let fly = null;
function flyTil(t, dist, retning){
  const dir = retning || camera.position.clone().sub(controls.target).normalize();
  fly = {t0: performance.now(), fromP: camera.position.clone(), fromT: controls.target.clone(), toT: t.clone(), toP: t.clone().add(dir.multiplyScalar(dist))};
}
// Siktet er litt lavt, så føttene går fri av knappene
const hjem = () => { if (R){ const H = R.hjem, f = Math.tan(THREE.MathUtils.degToRad(camera.fov/2)), t = V(...H.mot); t.y -= H.hoyde*.05; return {t, p: t.clone().add(V(...(H.fra || [.25, .06, 1])).normalize().multiplyScalar(Math.max(H.hoyde/2/f, H.bredde/2/(f*camera.aspect))*1.24))}; }
  const f = Math.tan(THREE.MathUtils.degToRad(camera.fov/2)), t = V(0, .80, 0), d = Math.max(.9/f, .4/(f*camera.aspect))*1.2; return {t, p: t.clone().add(V(.22, .06, 1).normalize().multiplyScalar(d))}; };
const tilHjem = () => { const h = hjem(); fly = {t0: performance.now(), fromP: camera.position.clone(), fromT: controls.target.clone(), toT: h.t, toP: h.p}; };
const OMR = [['Hele kroppen'], ['Hodet', [0, 1.62, 0], .3], ['Halsen', [0, 1.47, 0], .24], ['Brystet', [0, 1.28, 0], .44], ['Magen', [0, 1.06, 0], .4], ['Bekkenet', [0, .9, 0], .36], ['Armen', [.27, 1.08, 0], .74], ['Beinet', [.1, .42, 0], .98]];
if (!R) $('regions').innerHTML = OMR.map((o, i) => `<button class="chip" data-i="${i}">${o[0]}</button>`).join('');
$('regions').addEventListener('click', e => { const k = e.target.closest('button'); if (!k) return; if (R) return visSted(k.dataset.s || null); if (dybde) lukkDybde(); const [, t, h] = OMR[k.dataset.i]; if (!t) return tilHjem();
  const f = Math.tan(THREE.MathUtils.degToRad(camera.fov/2)); flyTil(V(...t), Math.max(h/2/f, h*.36/(f*camera.aspect))*1.15); });

/* ---------- Peking og klikk ---------- */
const ray = new THREE.Raycaster(), ptr = new THREE.Vector2(), canvas = renderer.domElement, tip = $('tip'); let ned = null, sist = null, treffklar = false;
function treff(e){
  const r = canvas.getBoundingClientRect(); ptr.set(((e.clientX-r.left)/r.width)*2-1, -((e.clientY-r.top)/r.height)*2+1); ray.setFromCamera(ptr, camera); ray.near = camera.near;
  let best = Infinity, del = null;
  if (dybde){ ray.firstHitOnly = true; const h = ray.intersectObjects(dybdeRot.children.filter(m => m.visible), false)[0]; if (h){ best = h.distance; del = h.object.userData.del; } }
  if (!dybde && hudSynlig() && tetthet(0) >= .5 && HUD.bvh[SEX]){
    const g = HUD.geo[SEX], h = HUD.bvh[SEX].raycastFirst(ray.ray, THREE.DoubleSide); if (h && g === HUD.mesh.geometry && h.distance > camera.near) return hudDel(g, h);
  }
  for (const g of GRUPPER){
    if (!g.bvh || !g.mesh.visible || g.tett < .5) continue;
    for (const h of g.bvh.raycast(ray.ray, THREE.DoubleSide)){
      if (h.distance >= best || h.distance < camera.near) continue; const b = g.bitFor(h.faceIndex), s = synlig(b, g); if (!s || (s === 'halv' && b.midt && h.point.x < 0)) continue;
      best = h.distance; del = b.del;
    }
  }
  return del;
}
/** Hudområdet i treffpunktet, ut fra nummeret på trekanten. */
function hudDel(g, h){ const st = HUD.st[HUD.sex], t = h.faceIndex*3; let n = 0; while (st[n+1] <= t) n++; return HUD.del[n]; }
canvas.addEventListener('pointerdown', e => { ned = e.isPrimary ? {x: e.clientX, y: e.clientY, touch: e.pointerType === 'touch'} : null; });
canvas.addEventListener('pointercancel', () => { ned = null; });
canvas.addEventListener('pointerup', e => { if (ned && Math.hypot(e.clientX-ned.x, e.clientY-ned.y) < (ned.touch ? 12 : 6)){ const b = treff(e); if (Q){ if (b) quiz.click(b); } else if (b && b === valgt) flyTil(b.midte, avstand(b)); else velg(b, false); } ned = null; });
canvas.addEventListener('pointermove', e => { sist = e; });
const slutt = () => { sist = null; tip.style.display = 'none'; if (peker){ peker = null; fargeDybde(); marker('peker', null); invalidate(); } };
canvas.addEventListener('pointerleave', slutt);
let pekT = 0;
function pekSteg(now){
  if (!treffklar || !sist || sist.pointerType === 'touch' || ned || now - pekT < 60) return; pekT = now; const e = sist; sist = null; const b = treff(e);
  if (!kanPeke(Q)) return void (tip.style.display = 'none');
  if (b !== peker){ peker = b; fargeDybde(); marker('peker', b !== valgt ? b : null); aoDone = false; lastMotion = now; invalidate(); }
  if (b && !Q){ const r = stage.getBoundingClientRect(); tip.style.display = 'block'; tip.style.left = (e.clientX-r.left)+'px'; tip.style.top = (e.clientY-r.top)+'px'; tip.innerHTML = `${esc(b.navn)}<i>${esc(b.la)}</i>`; } else tip.style.display = 'none';
}

/* ---------- Knapper ---------- */
$('lag').insertAdjacentHTML('beforeend', LAG.map(l => `<button data-lag="${l.id}" aria-pressed="true"><i class="prikk" style="--f:${l.farge}"></i>${l.navn}</button>`).join(''));
$('lag').addEventListener('click', e => { const k = e.target.closest('[data-lag]'); if (!k) return; const l = k.dataset.lag; if (dybde) lukkDybde(false); alene = false; const nr = Math.min(SKALL[l] ?? 1, INNERST); if (paa[l] && (dekket(l) || skrellet(l))) settDyp(nr); else paa[l] = !paa[l]; if (valgt && !paa[valgt.lag]) valgt = null; vis(); tegnInfo(); tegnListe(); adresse(); });
/* Et lag som er på, men ligger skjult under de andre eller er tonet bort, hentes fram i stedet for å slås av */
const skrellet = l => dypMaal > (l === 'muskler' ? 2 : SKALL[l]) + .5, dekket = l => ytre(Math.min(SKALL[l] ?? 1, INNERST)) && (hudDekker() || l !== 'muskler');
$('fader').querySelector('.navn').innerHTML = TRINN.map((t, i) => `<button data-t="${i}" style="top:${i*100/INNERST}%">${t}</button>`).join('');
$('fader').addEventListener('click', e => { const k = e.target.closest('[data-t]'); if (k){ alene = false; settDyp(+k.dataset.t); vis(); } });
$('dyp').max = INNERST*100; $('dyp').value = START*100;
$('dyp').addEventListener('input', e => { const v = e.target.value/100, n = Math.round(v); if (alene){ alene = false; vis(); } settDyp(Math.abs(v - n) < .07 ? n : v, true); });
$('halvSel').addEventListener('click', e => { const k = e.target.closest('[data-h]'); if (!k || k.disabled) return; halv = k.dataset.h === '1'; vis(); });
$('sexSel').addEventListener('click', e => { const k = e.target.closest('[data-s]'); if (!k) return; if (dybde) lukkDybde(false); SEX = k.dataset.s; try { localStorage.setItem('kroppen-kjonn', SEX); } catch {} if (valgt && !kropp(valgt.d)) valgt = null; if (sted) sted = lagSted(sted); vis(); tegnInfo(); tegnListe(); adresse(); });
$('bAlene').addEventListener('click', () => { if (!valgt) return; alene = !alene; vis(); if (alene) flyTil(valgt.midte, avstand(valgt)); });
$('bSkjul').addEventListener('click', () => { if (!valgt) return; skjult.add(valgt); alene = false; valgt = null; vis(); tegnInfo(); tegnListe(); });
$('bVisSkjult').addEventListener('click', () => { skjult.clear(); vis(); tegnInfo(); });
$('bKlart').addEventListener('click', () => { klart = !klart; vis(); });
$('bTilbake').addEventListener('click', () => { if (sted) return visSted(null); valgt = null; lukkDybde(); tilHjem(); });
$('bSpin').addEventListener('click', e => { controls.autoRotate = !controls.autoRotate; e.currentTarget.setAttribute('aria-pressed', String(controls.autoRotate)); });
$('bReset').addEventListener('click', () => { lukkDybde(false); valgt = null; alene = false; halv = false; sted = null; dyp = dypMaal = START; skjult.clear(); LAG.forEach(l => paa[l.id] = true); vis(); tegnInfo(); tegnListe(); adresse(); tilHjem(); });
addEventListener('keydown', e => { if (e.key !== 'Escape') return; if (Q) return; if (dybde){ valgt = null; lukkDybde(); tilHjem(); } else if (sted && !valgt) visSted(null); else velg(null); });
function fraAdresse(){ const h = decodeURIComponent(location.hash.slice(1)); if (R && h === 'oppgaver') return settFane(true); if (R?.steder.some(s => s.id === h)) return void (sted?.id !== h && visSted(h)); const dyp = h.startsWith('dybde:'), b = byId.get(dyp ? h.slice(6) : h); if (!b || (dyp ? dybde?.fra === b : b === valgt)) return; if (!kropp(b.d)) SEX = b.d.sex; dyp ? gaaIDybden(b) : velg(b, true); }
addEventListener('hashchange', fraAdresse);

/* ---------- Størrelse og løkke ---------- */
let dirty = true, lastMotion = 0, aoDone = false; function invalidate(){ dirty = true; }
const maal = () => new THREE.WebGLRenderTarget(1, 1, {type: THREE.HalfFloatType, samples: 4});
const composer = new EffectComposer(renderer, maal()); composer.addPass(new RenderPass(scene, camera));
const ao = new GTAOPass(scene, camera, 1, 1); ao.updateGtaoMaterial({radius: .025, distanceExponent: 1.4, thickness: 1, scale: 1.2, samples: 12}); if (R) ao.updateGtaoMaterial({radius: Math.min(.025, R.hjem.hoyde*.05)}); ao.blendIntensity = .85;
{ // lag som er halvveis tonet bort, skal ikke gi dybdeskygge
  const skjul = ao.overrideVisibility.bind(ao); ao.overrideVisibility = () => { skjul(); scene.traverse(o => { if (o.isMesh && (o.userData.klar || o.material.transparent)) o.visible = false; }); };
}
composer.addPass(ao); composer.addPass(new OutputPass());
const hurtig = new EffectComposer(renderer, maal()); hurtig.addPass(new RenderPass(scene, camera)); hurtig.addPass(new OutputPass());
const alleNett = () => [...rot.children, ...dybdeRot.children, ...(HUD.rot.visible ? HUD.rot.children : [])], useAO = !matchMedia('(pointer: coarse)').matches;
const fast = new MotionQuality(hurtig, {meshes: alleNett, basePR: BASE_PR, key: 'kvalitet-kropp'}), oppdaterKamera = dampedUpdate(controls, camera);
function storrelse(){ invalidate(); const w = stage.clientWidth, h = stage.clientHeight; renderer.setSize(w, h, false); composer.setPixelRatio(BASE_PR); composer.setSize(w, h); fast.setSize(w, h); camera.aspect = w/h; camera.updateProjectionMatrix(); }
new ResizeObserver(storrelse).observe(stage); storrelse();
{ const h = hjem(); controls.target.copy(h.t); camera.position.copy(h.p); }
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
controls.addEventListener('change', () => { lastMotion = performance.now(); aoDone = false; });
function loop(){
  const now = performance.now(); let rorer = !!fly;
  if (fly){ const k = reduce ? 1 : Math.min((now - fly.t0)/750, 1), s = k < .5 ? 4*k*k*k : 1-((-2*k+2)**3)/2; camera.position.lerpVectors(fly.fromP, fly.toP, s); controls.target.lerpVectors(fly.fromT, fly.toT, s); if (k >= 1) fly = null; }
  if (dyp !== dypMaal){ const d = dypMaal - dyp, s = Math.min(Math.max(now - (loop.t || now), 1), 50)/1000*Math.max(1.6, Math.abs(d)*2.6); dyp = Math.abs(d) <= s ? dypMaal : dyp + Math.sign(d)*s; visFader(); rorer = true; } loop.t = now;
  pekSteg(now); if (oppdaterKamera(now)) rorer = true; velgSkjelett(); if (rorer){ lastMotion = now; aoDone = false; }
  const ro = !aoDone && !ned && now - lastMotion > 300;
  if (rorer || dirty || ro){ if (rorer || !ro && !aoDone) fast.render(now); else { ao.enabled = useAO; aoDone = fast.still(composer, ao, now); } dirty = false; window.__bilder = (window.__bilder || 0) + 1; }
  if (R) navn.oppdater(!sted || !!Q, rorer);
  requestAnimationFrame(loop);
}
/* ---------- Regionen: steder, navnelapper og oppgaver ---------- */
let norskNavn = lager('kroppen-lapper') === 'no';                            // navnelappene er på latin til du bytter, slik de står i fagteksten
const navn = R && new Navnelapper(stage, camera, canvas), quiz = R && lagOppgaver({el: $('quiz'), R, DEL, LAG, kropp: b => kropp(b.d) && !dobbel(b), flash, esc,
  start(q){ Q = q; valgt = null; sted = null; alene = false; skjult.clear(); LAG.forEach(l => paa[l.id] = true); tilHjem(); },
  vis(t, skriv){ flash.clear(); if (skriv) flyTil(t.midte, avstand(t)*1.3, besteRetning(t)); else settDyp(Math.min(skallNr(t), INNERST)); vis(); },
  farg: vis, utsnitt: (m, d, t) => flyTil(m, d*Math.max(1, .85/camera.aspect), besteRetning(t)), stopp(){ Q = null; flash.clear(); settDyp(START); vis(); tilHjem(); }});
/** Ribbeinsbrusk og tenner skjules sammen med beinet de sitter på. */
const losPynt = p => p && ([['Costal', 'brystbein'], ['Lower', 'underkjeve'], ['Upper', 'overkjeve']].some(([n, b]) => p.m.includes(n) && sted.uten.has(b)));
/** Et sted med delene det viser: grensene og innholdet. */
function lagSted(s){
  const finn = l => (l || []).flatMap(k => DEL.filter(b => b.id.startsWith(k) && (b.id === k || /^-[hv]$/.test(b.id.slice(k.length))) && kropp(b.d) && !(s.side && b.side && b.side !== s.side)));
  const grense = finn(s.grense), innhold = finn(s.innhold); return {...s, grense: s.grense, alleGrense: grense, alleInnhold: innhold, vis: new Set([...grense, ...innhold, ...finn(s.ogsaa)]), uten: new Set(s.uten || [])};
}
function visSted(id){
  const s = id && R.steder.find(x => x.id === id); valgt = null; alene = false; skjult.clear(); sted = s ? lagSted(s) : null; if (Q) return;
  lysFra((s || R.hjem).fra[2]); vis(); tegnInfo(); tegnListe(); adresse(); if (!s) return tilHjem();
  const f = Math.tan(THREE.MathUtils.degToRad(camera.fov/2)); flyTil(V(...s.mot), Math.max(s.hoyde/2/f, s.hoyde*.42/(f*camera.aspect))*1.2, V(...s.fra).normalize());
}
/** Kalles hver gang det som vises, endrer seg. */
function visRegion(){
  LOS.value = sted ? .7 : 0;
  $('regions').querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String((b.dataset.s || null) === (sted?.id || null))));
  $('bSpraak').hidden = !sted; $('bSpraak').setAttribute('aria-pressed', String(norskNavn)); stage.classList.toggle('quizzing', !!Q); marker('riktig', [...flash].find(([, c]) => c === 'riktig')?.[0]); marker('feil', [...flash].find(([, c]) => c === 'feil')?.[0]);
  marker('sporsmaal', Q?.mode === 'write' && Q.target && !flash.has(Q.target) ? Q.target : null);
  // Lappen peker på det stedet på delen som er nærmest midten og som ikke er skjult av noe annet (ytterst: nærmest enden)
  const inne = sted?.innenfor && new THREE.Box3(V(...sted.innenfor[0]), V(...sted.innenfor[1])), str = new THREE.Raycaster(), punkt = b => { const l = [], c = V(...sted.mot), d = V(...sted.fra).normalize(), p = V(0, 0, 0);
    for (const {g, b: bit} of b.biter){ const P = g.mesh?.geometry.attributes.position.array; if (!P || !synlig(bit, g)) continue; for (let i = bit.i0; i < bit.i0 + bit.n; i += Math.max(3, Math.ceil(bit.n/1500)*3)){ const j = g.alle[i]*3; p.set(P[j], P[j+1], P[j+2]); if (sted.innenfor && !inne.containsPoint(p)) continue; p.sub(c); l.push([(sted.ytterst ? -1 : 1)*p.length() - p.dot(d)*.7, V(P[j], P[j+1], P[j+2])]); } }
    l.sort((x, y) => x[0] - y[0]); if (!treffklar || !l.length) return l[0]?.[1]; str.ray.direction.copy(d);
    for (let i = 0; i < 24; i++){ const q = l[Math.floor((i/24)**2*l.length*.8)][1]; str.ray.origin.copy(q).addScaledVector(d, .0006); if (!GRUPPER.some(g => g.bvh && g.mesh.visible && g.bvh.raycast(str.ray, THREE.DoubleSide).some(h => { const t = g.bitFor(h.faceIndex); return t.del !== b && synlig(t, g); }))) return q; }
    return l[0][1]; };
  navn.sett(sted && !Q ? [...sted.alleInnhold.map(b => [b, 1]), ...sted.alleGrense.map(b => [b, 0])].filter(([b]) => !skjult.has(b)).map(([b, inne]) => ({id: b.id, tekst: norskNavn ? sted.navnelapp?.[b.id.replace(/-[hv]$/, '')] || b.d.no : b.d.la, inne, farge: b.lag === 'aarer' ? (b.d.kind === 'vene' ? '#7f9cf0' : '#ef6a5c') : lagAv[b.lag].farge, p: sted.punkt?.[b.id.replace(/-[hv]$/, '')] ? V(...sted.punkt[b.id.replace(/-[hv]$/, '')]) : punkt(b)})).filter(x => x.p) : []);
}
const stederMed = b => { const l = R.steder.filter(s => lagSted(s).vis.has(b) && [...(s.innhold || []), ...(s.grense || [])].some(k => b.id.replace(/-[hv]$/, '') === k)); return l.length ? `<h2 class="lmh">Steder der du finner den</h2><div class="brikker">${l.map(s => `<button data-sted="${s.id}">${esc(s.navn)}</button>`).join('')}</div>` : ''; };
/** Retningen der minst ligger foran delen. Prøver ulike vinkler rundt regionen, og holder seg helst nær den du har. */
function besteRetning(b){
  const fra = camera.position.clone().sub(controls.target).normalize(); if (!treffklar) return fra; const pkt = [], str = new THREE.Raycaster(); let best = fra, m = Infinity;
  for (const {g, b: bit} of b.biter) if (g.mesh) for (let i = 0; i < 6; i++){ const j = g.alle[bit.i0 + Math.floor((i + .5)/6*bit.n)]*3, P = g.mesh.geometry.attributes.position.array; pkt.push(V(P[j], P[j+1], P[j+2])); }
  for (const d of [fra, ...[0, 45, 90, 135, 180, 225, 270, 315].map(v => V(Math.sin(v*Math.PI/180), .12, Math.cos(v*Math.PI/180)).normalize())]){
    let n = (1 - d.dot(fra))*.6;
    for (const p of pkt){ str.ray.origin.copy(p).addScaledVector(d, .002); str.ray.direction.copy(d); if (GRUPPER.some(g => g.bvh && g.mesh.visible && g.tett >= .5 && g.bvh.raycast(str.ray, THREE.DoubleSide).some(h => { const t = g.bitFor(h.faceIndex); return t.del !== b && h.distance > .0005 && synlig(t, g); }))) n += 12/pkt.length; }
    if (n < m - .01){ m = n; best = d; }
  }
  return best.clone();
}
function settFane(q){
  $('tabExplore').setAttribute('aria-selected', String(!q)); $('tabQuiz').setAttribute('aria-selected', String(q)); $('quiz').hidden = !q; $('info').hidden = $('explore').hidden = q;
  if (q){ valgt = null; sted = null; alene = false; vis(); tegnInfo(); quiz.menu(); } else { if (Q) quiz.stop(true); $('quiz').innerHTML = ''; }
}
if (R){
  $('regions').innerHTML = `<button class="chip">${esc(R.hele_navn)}</button>` + R.steder.map(s => `<button class="chip" data-s="${s.id}">${esc(s.navn)}</button>`).join('');
  $('tabExplore').addEventListener('click', () => settFane(false)); $('tabQuiz').addEventListener('click', () => settFane(true));
  $('bSpraak').addEventListener('click', () => { norskNavn = !norskNavn; try { localStorage.setItem('kroppen-lapper', norskNavn ? 'no' : 'la'); } catch {} vis(); });
  stage.addEventListener('click', e => { const k = e.target.closest('[data-navn]'); if (k) velg(byId.get(k.dataset.navn), false); });
}
tegnInfo(); requestAnimationFrame(loop);

/* ---------- Lasting ----------
   Organene og skjelettet kommer først, så er siden i bruk. Årer, nerver og muskler legges på etter hvert som de er hentet. */
const upd = (t, f) => { $('loadTxt').textContent = t; $('loadBar').style.width = Math.round(f*100) + '%'; };
(async () => {
  const kd = json('kropp.json?v=' + DATA_V), kb = Object.fromEntries(['muskler', 'aarer', 'nerver'].filter(l => lagAv[l]).map(l => [l, hentPakke(`modeller/kropp-${l}.bin?v=${DATA_V}`)]));
  Object.values(kb).forEach(p => p.catch(() => {})); kd.catch(() => {});
  const org = lagAv.organer ? Promise.all([json('organs.json?v=' + ORG_V), hentPakke('modeller/organer-lett.bin?v=' + ORG_V)]) : Promise.resolve(null), bein = Promise.all([json('bones.json?v=' + BEIN_V), hentPakke('modeller/skjelett-lett.bin?v=' + BEIN_V)]);
  const lagKlart = lag => { GRUPPER.filter(g => g.lag === lag).forEach(g => g.ferdig()); klar.add(lag); document.querySelector(`#lag [data-lag="${lag}"]`).classList.remove('henter'); vis(); tegnListe(); if (!valgt && !dybde) tegnInfo(); };
  LAG.forEach(l => document.querySelector(`#lag [data-lag="${l.id}"]`).classList.add('henter'));
  org.catch(() => {}); bein.catch(() => {});
  try { await hentHud(); lagKlart('hud'); $('loading').remove(); } catch (e){ console.error('Fikk ikke hentet huden', e); dyp = dypMaal = Math.max(1, dypMaal); paa.hud = false; }
  if (lagAv.organer){ await byggOrganer(org); lagKlart('organer'); } await byggSkjelett(bein); lagKlart('skjelett'); $('loading')?.remove(); window.__ready = true;
  const pust = () => new Promise(r => setTimeout(r, 30));
  for (const l of ['aarer', 'nerver', 'muskler']) if (lagAv[l]) try { await pust(); await byggKropp(l, kd, kb[l]); lagKlart(l); } catch (e){ console.error('Fikk ikke hentet', l, e); }
  fraAdresse();
  if (HUD.mesh){ await rettHud().catch(() => {}); if (HUD.geo[SEX]) hudTreff(SEX); }
  for (const g of GRUPPER){ await pust(); if (g.mesh) g.treffklar(); } treffklar = true; if (sted) vis();
  await fast.warm(renderer, scene, camera);
  { // skyggeprogrammene for halvgjennomsiktige lag gjøres klare, så faderen ikke hakker første gang
    const mat = new Set(GRUPPER.map(g => g.mat)); if (HUD.mesh) HUD.rot.children.forEach(m => mat.add(m.material)); mat.delete(DYBDEMAT);
    const l = [...mat].filter(m => !m.transparent); l.forEach(m => { m.transparent = true; m.needsUpdate = true; }); await renderer.compileAsync(scene, camera).catch(() => {}); l.forEach(m => { m.transparent = false; m.needsUpdate = true; });
    // hvert trinn tegnes én gang i et bitte lite bilde, så nettene ligger klare på skjermkortet
    const lite = new THREE.WebGLRenderTarget(4, 4, {type: THREE.HalfFloatType});
    for (const d of TRINN.slice(1).map((t, i) => i + .5)){ await pust(); await ledig(); if (dybde || sted || Q || dyp !== dypMaal) break; const foer = dyp; dyp = d; visFader(); renderer.shadowMap.needsUpdate = true; renderer.setRenderTarget(lite); renderer.render(scene, camera); renderer.setRenderTarget(null); dyp = foer; visFader(); renderer.shadowMap.needsUpdate = true; }
    lite.dispose(); visFader();
  }
  if (!TELEFON) await finereSkjelett().catch(e => console.warn('Fikk ikke hentet det fine skjelettet', e)); window.__fullt = true;
})().catch(err => { $('loadTxt').textContent = 'Kunne ikke laste 3D-modellen. Last siden på nytt. (' + err.message + ')'; console.error(err); });
window.__kropp = {DEL, byId, GRUPPER, HUD, settDyp, tetthet, get dyp(){ return dyp; }, renderer, treff, velg, gaaIDybden, paa, vis, controls, camera, get valgt(){ return valgt; }, get sted(){ return sted; }, get Q(){ return Q; }, get quiz(){ return quiz; }, visSted: R && visSted, scene, THREE, flyTil, tegn(){ fast.end(); ao.enabled = true; composer.render(); }, get dybde(){ return dybde; }}; // til testing
