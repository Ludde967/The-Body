/* Felles 3D-side for dybdesidene: ledd, lymfesystemet, hjernen, sansene, huden og fordøyelsen.
   Hver side er en liten HTML-fil som kaller side({...}) med navn, områder, farger og knapper. Innholdet ligger i dybde/<tema>.json og .bin,
   og lages av tools/tillegg_pakk.py fra tekstene i tools/tillegg/<tema>.py. Oppgaver, søk og mobilvisning er de samme som på de andre 3D-sidene. */
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { computeBoundsTree, acceleratedRaycast } from 'three-mesh-bvh';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { GTAOPass } from 'three/addons/postprocessing/GTAOPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { Quiz, isolerer, kanPeke, svarUtsnitt } from '../oppgaver.js?v=e0d63645';
import { MotionQuality, buildLods, buildBvhs, dampedUpdate, LITE, ledig } from '../rask.js?v=59ab94e8';
import { hentPakke, pakkUt, finere } from '../nett.js?v=c7177ef0';
import { studio, beinMat, flateMat, organMat, PYNT } from '../vev.js?v=66fa9208';
import { zoomerFor } from './zoomer.js?v=4086a51e';
import { vevFor, ALLTID_KODE, KODE_PAA } from './vevkart.js?v=0bc9fded';
THREE.BufferGeometry.prototype.computeBoundsTree = computeBoundsTree; THREE.Mesh.prototype.raycast = acceleratedRaycast;

export const DATA_V = '1';                                                 // øk når noe i dybde/*.json eller *.bin endres
const BEIN_V = '4', SIDE = {v:'venstre', h:'høyre'};
const $ = id => document.getElementById(id), V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const SEL = new THREE.Color('#ff3fb4'), HOV = new THREE.Color('#19d3c5'), OK = new THREE.Color('#1fbf5b'), NO = new THREE.Color('#ff2a1a');

/** Rammen rundt modellen. Lages med en gang, så mobil.js finner den. */
function ramme(S){
  const chip = (id, t, mer = '') => `<button class="chip" id="${id}" ${mer}>${t}</button>`;
  document.querySelector('main').innerHTML = `<section class="stage" id="stage" aria-label="3D-modell: ${esc(S.tittel)}">
    <div class="loading" id="loading"><span id="loadTxt">Laster 3D-modellen …</span><div class="bar"><i id="loadBar"></i></div></div>
    <div class="regions" id="regions" role="group" aria-label="Fokus på område"></div>
    <div class="hint">Klikk for å velge, klikk igjen for å gå nærmere · dra for å rotere · rull for å zoome</div>
    <div class="tools">${zoomerFor(S.fil).length ? chip('bZoom', 'Zoom til vevet', 'disabled title="Zoom fra organet og helt inn til mikroskopbildet"') : ''}${(S.knapper || []).map(k => chip('k-' + k.id, k.navn, `aria-pressed="${k.paa !== false}"`)).join('')}
      ${chip('bIso', `Vis bare valgt ${S.ord[0]}`, 'aria-pressed="false" disabled')}${chip('bHide', `Skjul valgt ${S.ord[0]}`, 'disabled')}${chip('bUnhide', 'Vis skjulte', 'hidden')}
      ${chip('bKode', 'Fargekoder', 'aria-pressed="false" hidden title="Gi delene hver sin farge, så de er lettere å skille"')}${chip('bSpin', 'Roter', 'aria-pressed="false"')}${chip('bReset', 'Nullstill')}</div>
    <div class="tip" id="tip"></div></section>
  <aside><div class="tabs" role="tablist" aria-label="Visning"><button role="tab" id="tabExplore" aria-selected="true">Utforsk</button><button role="tab" id="tabQuiz" aria-selected="false">Oppgaver</button></div>
    <div class="quiz" id="quiz" hidden aria-live="polite"></div><div class="info" id="info" aria-live="polite"></div>
    <div class="list" id="explore"><input class="search" id="q" type="search" placeholder="${esc(S.sok || 'Søk i listen')}" aria-label="Søk i listen"><div id="list"></div></div></aside>`;
  const st = document.createElement('style');
  st.textContent = `:root{--acc:${S.farge};--accInk:${S.farge}}` + Object.entries(S.kinds).map(([k, v]) => `.k-${k}{--k:${v.farge}}`).join('');
  document.head.append(st);
}

/** Slår sammen nett med punkt og normal til ett. liste: [geometri, speilvendt]. */
function samle(liste){
  let nv = 0, ni = 0; for (const [g] of liste){ nv += g.attributes.position.count; ni += g.index.count; }
  const p = new Float32Array(nv*3), n = new Float32Array(nv*3), ix = new Uint32Array(ni); let v = 0, i = 0;
  for (const [g, sp] of liste){
    const a = g.attributes.position.array, b = g.attributes.normal.array, k = g.index.array; p.set(a, v*3); n.set(b, v*3);
    if (sp) for (let j = v*3; j < v*3 + a.length; j += 3){ p[j] = -p[j]; n[j] = -n[j]; }
    for (let j = 0; j < k.length; j += 3){ ix[i++] = k[j] + v; ix[i++] = k[j + (sp ? 2 : 1)] + v; ix[i++] = k[j + (sp ? 1 : 2)] + v; }
    v += a.length/3; g.dispose();
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.BufferAttribute(n, 3)); g.setIndex(new THREE.BufferAttribute(ix, 1)); g.computeBoundingBox(); g.computeBoundingSphere(); return g;
}

export function side(S){
  ramme(S);
  const REG = S.regions, regNavn = Object.fromEntries(REG.map(r => [r.id, r.navn])), entall = S.ord[0], flertall = S.ord[1];

  /* ---------- 3D-oppsett ---------- */
  const stage = $('stage'), renderer = new THREE.WebGLRenderer({antialias:false, stencil:true});
  const BASE_PR = Math.min(devicePixelRatio, 1.5); renderer.setPixelRatio(BASE_PR);
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05; stage.prepend(renderer.domElement);
  const scene = new THREE.Scene(); scene.background = new THREE.Color('#1a1d22');
  const camera = new THREE.PerspectiveCamera(32, 1, S.naer || .005, 50), controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true; controls.minDistance = S.minAvstand || .02; controls.maxDistance = 6; controls.autoRotateSpeed = 1.2;
  studio(renderer, scene, .55);
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.shadowMap.autoUpdate = false;
  scene.add(new THREE.HemisphereLight('#fff4ea', '#30262a', .5));
  const H = S.hjem, key = new THREE.DirectionalLight('#fff4e8', 2.5), m0 = V(...H.mot), R = H.hoyde/2; // lyset og skyggene følger størrelsen på modellen
  key.position.copy(m0).add(V(...(S.lys || [-.7, 1.5, 1.6])).multiplyScalar(R*2)); key.target.position.copy(m0); scene.add(key, key.target);
  key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.shadow.bias = -.0003; key.shadow.normalBias = .0012*Math.min(1, R*1.2);
  Object.assign(key.shadow.camera, {left:-R*1.15, right:R*1.15, top:R*1.25, bottom:-R*1.25, near:R*.2, far:R*9});
  const fill = new THREE.DirectionalLight('#ffe6d6', .6); fill.position.set(2, 1.2, 2); const rim = new THREE.DirectionalLight('#a9bcff', 1.1); rim.position.set(1.8, 2, -2.5); scene.add(fill, rim);

  /* ---------- Delene ---------- */
  const rot = new THREE.Group(), beinG = new THREE.Group(), pyntG = new THREE.Group(); scene.add(rot, beinG, pyntG);
  const ORG = [], DEF = new Map(), byId = new Map(), DECOR = [], BEIN = []; let GRUPPER = {};
  const nameOf = (d, s, l = 'no') => { const n = l === 'la' ? d.la : d.no; return s ? `${n}, ${SIDE[s]}` : n; };
  const VEVMAT = []; let kodet = KODE_PAA.has(S.data);                         // vevsmaterialene, og om delene viser fargekoden sin
  const fargelegg = () => { for (const {m, k, kind} of VEVMAT) m.userData.palett(kodet || ALLTID_KODE.test(kind) ? k.mat || k.farge : null, KODE_PAA.has(S.data) ? .8 : .88); document.body.classList.toggle('uten-kode', VEVMAT.length > 0 && !kodet); };
  function materiale(kind, id, region){
    const k = S.kinds[kind] || S.pyntKinds?.[kind] || {farge:'#8d8468'}, op = k.op ?? 1, felles = {side:THREE.DoubleSide}, vev = k.vev || (!k.flat && !k.rand && !REG.find(r => r.id === region)?.alene && vevFor(S.data, kind, id));
    const m = vev ? organMat(vev, LITE, felles) : flateMat({color:k.mat || k.farge, roughness:k.ru ?? .42, clearcoat:k.blank ?? 0, clearcoatRoughness:.25, ...felles});
    if (vev) VEVMAT.push({m, k, kind});
    if (k.flat) m.flatShading = true;                                       // kantete snitt, som tverrsnittet av ryggmargen
    if (k.rand){                                                           // bare omrisset synes, som et glasskall rundt modellen
      m.side = THREE.FrontSide; const for_ = m.onBeforeCompile; m.customProgramCacheKey = () => 'rand-v1';
      m.onBeforeCompile = sh => { for_(sh); sh.fragmentShader = sh.fragmentShader.replace('#include <opaque_fragment>', 'diffuseColor.a *= .12 + 1.6*pow(1.0 - abs(dot(normalize(normal), normalize(vViewPosition))), 2.2);\n#include <opaque_fragment>'); };
    }
    m.userData.op = op; m.transparent = op < 1; m.opacity = op; m.depthWrite = op >= 1; m.forceSinglePass = true; return m;
  }
  function gjennomsiktig(m, op){                                            // op: gjennomsiktighet, eller null for det vanlige utseendet
    const o = op === null ? m.userData.op ?? 1 : Math.min(op, m.userData.op ?? 1), t = o < 1;
    if (m.transparent !== t){ m.transparent = t; m.needsUpdate = true; } m.opacity = o; m.depthWrite = !t;
  }
  function mesh(geo, mat, speil, gr){ const x = new THREE.Mesh(geo, mat); if (speil) x.scale.x = -1; x.castShadow = x.receiveShadow = (mat.userData.op ?? 1) >= 1; x.updateMatrixWorld(); gr.add(x); return x; }
  const json = u => fetch(u).then(r => { if (!r.ok) throw new Error(u + ': ' + r.status); return r.json(); });
  async function bygg(){
    const upd = (t, f) => { $('loadTxt').textContent = t; $('loadBar').style.width = Math.round(f*100) + '%'; };
    const P = json(`dybde/${S.data}.json?v=${DATA_V}`), B = S.bein ? Promise.all([json('bones.json?v=' + BEIN_V), hentPakke('modeller/skjelett-lett.bin?v=' + BEIN_V)]) : null;
    const buf = await hentPakke(`dybde/${S.data}.bin?v=${DATA_V}`, (g, t) => upd(`Laster 3D-modellen … ${(g/1048576).toFixed(1)} MB`, t ? Math.min(1, g/t)*.9 : .5)), data = await P;
    upd('Bygger modellen …', .95); GRUPPER = data.grupper || {};
    const N = data.fil.nett, geo = (k, kind) => { const g = pakkUt(buf, N[k]); return (S.kinds[kind] || S.pyntKinds?.[kind])?.flat ? g : finere(g); };
    if (S.med){ data.deler = data.deler.filter(S.med); data.pynt = data.pynt.filter(S.med); } ctx.data = data;
    for (const p of data.pynt){ const g = geo(p.m, p.kind), mat = materiale(p.kind, null, p.region); for (const sp of p.par && !S.bareSide ? [false, true] : [false]) DECOR.push({...p, side:p.par ? (sp ? 'h' : 'v') : null, mesh:mesh(g, mat, sp, pyntG), mat}); }
    for (const d of data.deler){
      DEF.set(d.id, d); const g = geo(d.m, d.kind), snitt = d.snitt && Object.fromEntries(Object.entries(d.snitt).map(([k, n]) => [k, pakkUt(buf, N[n])]));
      for (const s of d.par ? ['h', 'v'] : [null]){
        if (S.bareSide && s && s !== S.bareSide) continue;
        const id = s && !S.bareSide ? `${d.id}-${s}` : d.id, sd = S.bareSide ? null : s, x = mesh(g, materiale(d.kind, d.id, d.region), s === 'h', rot); x.userData.id = id;
        const bb = new THREE.Box3().copy(g.boundingBox).applyMatrix4(x.matrixWorld);
        const b = {id, def:d, base:d.id, side:sd, no:d.no, la:d.la, region:d.region, sub:d.sub, kind:d.kind, group:x, mat:x.material, hel:g, snitt, boks:bb, center:bb.getCenter(V()), size:Math.max(bb.getSize(V()).length(), S.minst || .012), name:nameOf(d, sd)};
        ORG.push(b); byId.set(id, b);
      }
    }
    fargelegg(); $('bKode').hidden = !VEVMAT.some(v => S.kinds[v.kind]); if (B) await byggBein(await B);
  }
  const svakBein = S.bein?.modus === 'svak';
  const svakMat = new THREE.MeshStandardMaterial({color:'#e7dcc2', roughness:.7, transparent:true, opacity:S.bein?.op ?? .15, depthWrite:false, stencilWrite:true, stencilRef:1, stencilFunc:THREE.NotEqualStencilFunc, stencilZPass:THREE.KeepStencilOp});
  async function byggBein([data, buf]){
    const nett = data.filer.lett.nett, med = S.bein.med || (() => true), pynt = S.bein.pynt || [];
    for (const b of data.bones) if (med(b)) BEIN.push({d:b, m:b.m, omr:b.region, sp:!!b.sp, mat:svakBein ? svakMat : beinMat(b.ax), navn:b.no, la:b.la});
    for (const d of data.decor) if (pynt.includes(d.kind) && med(d)) for (const sp of d.sp ? [false, true] : [false]) BEIN.push({d, m:d.m, omr:d.region, sp, mat:svakBein ? svakMat : PYNT[d.kind]()});
    if (svakBein && new Set(BEIN.map(b => avKnapp({bein:true, ...b}) + '')).size < 2 && !(S.knapper || []).some(k => k.gjelder && new Set(BEIN.map(b => !!k.gjelder({bein:true, ...b}))).size > 1)){
      const g = samle(BEIN.map(b => [pakkUt(buf, nett[b.m]), b.sp])), x = mesh(g, svakMat, false, beinG); x.renderOrder = 5; x.castShadow = x.receiveShadow = false; for (const b of BEIN) b.mesh = x; return; } // alltid like gjennomsiktig, så alt tegnes på én gang
    for (const b of BEIN){ b.mesh = mesh(pakkUt(buf, nett[b.m]), b.mat, b.sp, beinG); b.mesh.userData.bein = b; if (svakBein){ b.mesh.renderOrder = 5; b.mesh.castShadow = b.mesh.receiveShadow = false; } }
    if (!svakBein) S.fulleBein = async () => { for (const r of new Set(BEIN.map(b => b.omr))){ const f = data.filer[r], b2 = await hentPakke(f.fil + '?v=' + BEIN_V);
      for (const b of BEIN) if (b.omr === r && f.nett[b.m]){ b.mesh.geometry = pakkUt(b2, f.nett[b.m]); await new Promise(x => setTimeout(x, 4)); await ledig(); } shadowKey = ''; paint(); } };
  }

  /* ---------- Liste og info ---------- */
  let selected = null, focus = null, hovered = null, isolate = false, Q = null; const skjult = new Set(), flashes = new Map(), openRegions = new Set();
  const pa = id => $('k-' + id)?.getAttribute('aria-pressed') === 'true', toggle = (b, on) => b.setAttribute('aria-pressed', String(on));
  $('regions').innerHTML = `<button class="chip" data-r="" aria-pressed="true">${S.alt || 'Hele kroppen'}</button>` + REG.map(r => `<button class="chip" data-r="${r.id}" aria-pressed="false">${r.navn}</button>`).join('');
  $('regions').addEventListener('click', e => { const b = e.target.closest('button'); if (b) setRegion(b.dataset.r || null, true); });
  function renderList(){
    const q = $('q').value.trim().toLowerCase();
    $('list').innerHTML = REG.map(r => {
      const all = ORG.filter(b => b.region === r.id), it = all.filter(b => !q || `${b.name} ${b.la} ${b.sub} ${(b.def.alt || []).join(' ')} ${S.felt.map(f => b.def[f[1]] || '').join(' ')}`.toLowerCase().includes(q));
      if (!it.length) return ''; const open = q || openRegions.has(r.id) || selected?.region === r.id || REG.length === 1;
      return `<details data-r="${r.id}" ${open ? 'open' : ''}><summary>${r.navn}<span>${q ? it.length + ' treff' : new Set(all.map(b => b.base)).size + ' ' + flertall}</span></summary>` + [...new Set(it.map(b => b.sub))].map(s => `<h3>${esc(s)}</h3><ul>` + it.filter(b => b.sub === s).map(b =>
        `<li><button data-id="${b.id}" ${b === selected ? 'aria-current="true"' : ''}><i class="sw k-${b.kind}"></i><span>${esc(b.name)}</span><i>${esc(b.la)}</i></button></li>`).join('') + '</ul>').join('') + '</details>';
    }).join('') || '<p class="empty">Ingenting her passer søket.</p>';
  }
  $('q').addEventListener('input', renderList);
  $('list').addEventListener('click', e => { const b = e.target.closest('button[data-id]'); if (b) select(byId.get(b.dataset.id), true); });
  $('list').addEventListener('toggle', e => { const d = e.target; if (d.dataset?.r) d.open ? openRegions.add(d.dataset.r) : openRegions.delete(d.dataset.r); }, true);
  const rad = (t, v) => v ? `<dt>${esc(t)}</dt><dd>${esc(v)}</dd>` : '';
  /* Zoomen fra organet til mikroskopbildet: hvilke vev siden har, står i zoomer.js. Selve zoomen ligger i zoom.js og lastes når den trengs. */
  const ZOOM = zoomerFor(S.fil), zoomKort = (z, t) => `<button type="button" class="mikro" data-zoom="${z[0]}"><img src="bilder/mikroskop/${z[0]}-liten.webp" alt="" loading="lazy"><span>${t}</span></button>`;
  let zoom = null, zoomNr = 0;
  async function startZoom(id){
    const z = ZOOM.find(x => x[0] === id) || ZOOM[0]; if (!z || !window.__ready) return; const nr = ++zoomNr, m = await import('./zoom.js?v=8d74efb9').catch(e => { console.error(e); return null; }); if (nr !== zoomNr) return;
    if (!m) return void (location.href = 'mikroskop.html#' + z[0]);        // får vi ikke lastet zoomen, går vi rett til bildet
    zoom?.lukk(true); fly = null; isolate = false; toggle($('bIso'), false); toggle($('bSpin'), false); hovered = null; $('tip').style.display = 'none';
    zoom = m.startZoom(ctx, z, ZOOM, ny => { zoom = null; if (ny) startZoom(ny[0]); else { history.replaceState(null, '', location.pathname + location.search); setRegion(null, false); renderInfo(); resetView(); } });
    history.replaceState(null, '', '#zoom-' + z[0]); if (matchMedia('(max-width:860px)').matches) stage.scrollIntoView({block:'start'});
  }
  $('info').addEventListener('click', e => { const b = e.target.closest('[data-zoom]'); if (b) startZoom(b.dataset.zoom); });
  const brukteKinds = () => [...new Set([...DEF.values()].map(d => d.kind))];
  function renderInfo(){
    const b = selected;
    if (!b){ $('info').innerHTML = `<h1>${S.tittel}</h1><p class="latin">${S.latin}</p>${S.intro}${ZOOM.length ? zoomKort(ZOOM[0], `Zoom fra organet og inn til vevet${ZOOM.length > 1 ? ` (${ZOOM.length} vev)` : ''}`) : ''}<div class="meta">${(DEF.size ? brukteKinds() : []).filter(k => S.kinds[k]?.navn).map(k => `<span class="tag k k-${k}">${S.kinds[k].navn}</span>`).join('')}</div>
      <div class="stats">${[[DEF.size || '…', `${flertall} med navn`], ...(S.tall || [])].map(([n, t]) => `<div><b>${n}</b><span>${t}</span></div>`).join('')}</div>${lenker(S.lenker)}`; return; }
    const d = b.def, g = GRUPPER[b.sub], kn = S.kinds[b.kind]?.navn;
    $('info').innerHTML = `<h1>${esc(b.no)}</h1><p class="latin">${esc(b.la)}</p><div class="meta">${kn ? `<span class="tag k k-${b.kind}">${kn}</span>` : ''}<span class="tag">${esc(regNavn[b.region])}</span>${b.side ? `<span class="tag">${SIDE[b.side]} side</span>` : ''}</div>
      <p>${esc(d.f)}</p><dl class="facts">${S.felt.filter(f => f[1] !== 'f').map(([t, k]) => rad(t, d[k])).join('')}</dl>
      ${d.lag ? `<p class="under">${esc(d.lagNavn || 'Lagene, innenfra og ut')}</p><ol class="trinn">${d.lag.map(([t, x]) => `<li><span><b>${esc(t)}:</b> ${esc(x)}</span></li>`).join('')}</ol>` : ''}
      ${(d.mikro || []).map(([id, t]) => ZOOM.some(z => z[0] === id) ? zoomKort([id], `Zoom inn til vevet: ${esc(t)}`) : `<a class="mikro" href="mikroskop.html#${id}"><img src="bilder/mikroskop/${id}-liten.webp" alt="" loading="lazy"><span>I mikroskopet: ${esc(t)}</span></a>`).join('')}
      ${g ? `<div class="gruppe"><b>${esc(b.sub)}</b>${g.la ? `<p class="latin">${esc(g.la)}</p>` : ''}${g.om ? `<p>${esc(g.om)}</p>` : ''}${g.felt?.length ? `<dl class="facts">${g.felt.map(f => rad(...f)).join('')}</dl>` : ''}</div>` : ''}${lenker(d.lenker)}`;
  }
  const lenker = l => l?.length ? `<div class="lenker">${l.map(([t, h]) => `<a href="${h}">${esc(t)}</a>`).join('')}</div>` : '';

  /* ---------- Utseende ---------- */
  const glow = new THREE.Mesh(new THREE.BufferGeometry(), new THREE.MeshBasicMaterial({color:SEL, transparent:true, opacity:.34, depthTest:false, depthWrite:false, side:THREE.DoubleSide})); glow.renderOrder = 10; glow.visible = false; scene.add(glow);
  let shadowKey = ''; const styr = (S.knapper || []).filter(k => !k.gjor || k.snitt);
  const avKnapp = x => styr.some(k => !pa(k.id) && k.gjelder(x));            // delen hører til noe som er slått av
  const variant = () => (S.knapper || []).find(k => k.snitt && pa(k.id))?.snitt;
  /* Det som ligger mellom kameraet og den valgte delen, blir gjennomsiktig, så delen alltid kan ses. */
  let foran = new Set(); const sikt = new THREE.Raycaster(); sikt.firstHitOnly = true;
  function ryddSikt(pos){
    const b = selected || ctx.zoomMal || (isolerer(Q) ? Q.target : null), ny = new Set();
    if (b && !isolate && S.ryddSikt !== false){
      const p = b.group.geometry.attributes.position, n = 14, tell = new Map(), q = V(), d = V(), mal = [...ORG.filter(o => o !== b && !o.ghost).map(o => o.group), ...DECOR.filter(o => o.mesh.visible).map(o => o.mesh), ...(svakBein ? [] : BEIN.filter(o => o.mesh.visible).map(o => o.mesh))];
      for (let i = 0; i < n; i++){ q.fromBufferAttribute(p, Math.floor((i + .5)/n*p.count)).applyMatrix4(b.group.matrixWorld); d.copy(q).sub(pos); const L = d.length(); sikt.set(pos, d.normalize()); sikt.far = L - .0012*Math.min(1, R*2);
        for (const m of mal){ const h = sikt.intersectObject(m, false); if (h.length) tell.set(m, (tell.get(m) || 0) + 1); } }
      for (const [m, k] of tell) if (k >= n*.2) ny.add(m);
    }
    if (ny.size !== foran.size || [...ny].some(m => !foran.has(m))){ foran = ny; paint(); }
  }
  const demp = (m, op) => foran.has(m) ? Math.min(op ?? 1, .13) : op;
  /* Områder med «alene» er utsnitt på nært hold. De vises bare når området er valgt, og da skjules resten. */
  const ALENE = new Set(REG.filter(r => r.alene).map(r => r.id)), fok = () => isolerer(Q) ? Q.target?.region : focus;
  const avSides = x => ALENE.size > 0 && (ALENE.has(fok()) ? x.region !== fok() : ALENE.has(x.region));
  function skjules(b){ if (isolate && selected) return b !== selected; if (Q?.target === b || flashes.has(b.id)) return false; return avSides(b) || skjult.has(b.id) || avKnapp(b) || (!!variant() && !!b.def.bort?.includes(variant())); }
  function paint(){
    const solo = isolerer(Q), hov = kanPeke(Q) ? hovered : null, sn = variant(), sv = (!solo && REG.find(r => r.id === focus)?.svak) || .05; canvas.style.cursor = Q && hov ? 'pointer' : ''; let shown = null;
    for (const b of ORG){
      const hid = skjules(b), svak = !hid && (solo ? b !== Q.target && !flashes.has(b.id) : S.fokus !== 'fly' && focus && b.region !== focus), fl = flashes.get(b.id) || flashes.get(b.base), qt = Q?.target === b && Q.mode === 'write';
      b.group.visible = !hid; const ge = sn && b.snitt?.[sn] || b.hel; if (b.ge !== ge){ b.ge = b.group.geometry = ge; }
      const mark = !hid && (b === selected || qt || (solo ? b === Q.target : Q && b === hov)); if (mark) shown = b;
      gjennomsiktig(b.mat, demp(b.group, svak ? sv : null)); b.group.renderOrder = b.mat.transparent ? 3 : 0;
      const c = fl ? fl.c : b === hov ? HOV : mark ? SEL : null; b.mat.userData.amt.value = c ? .72 : 0; if (c) b.mat.userData.tint.value.copy(c);
      b.ghost = hid || svak;
    }
    for (const d of DECOR){ const hid = (isolate && selected) || avSides(d) || avKnapp(d) || (sn && d.bort?.includes(sn)); d.mesh.visible = !hid; if (!hid) gjennomsiktig(d.mat, solo || (S.fokus !== 'fly' && focus && d.region !== focus) ? .04 : demp(d.mesh, null)); }
    for (const b of BEIN){ b.mesh.visible = !(isolate && selected) && !avKnapp({bein:true, ...b}); if (!svakBein) gjennomsiktig(b.mat, solo ? .1 : demp(b.mesh, null)); } if (svakBein) svakMat.opacity = solo ? .05 : S.bein?.op ?? .15;
    glow.visible = !!shown; if (shown){ glow.geometry = shown.group.geometry; glow.scale.copy(shown.group.scale); glow.material.color.copy(flashes.get(shown.id)?.c || (shown === hov ? HOV : SEL)); }
    $('bUnhide').hidden = !skjult.size; $('bUnhide').textContent = `Vis skjulte (${skjult.size})`;
    const sk = [...rot.children, ...pyntG.children, ...beinG.children].map(m => m.visible ? (m.material.transparent ? 2 : 1) : 0).join('') + (sn || '');
    if (sk !== shadowKey){ shadowKey = sk; for (const m of [...rot.children, ...pyntG.children, ...(svakBein ? [] : beinG.children)]) m.castShadow = !m.material.transparent; renderer.shadowMap.needsUpdate = true; }
    S.hooks?.paint?.(ctx); invalidate();
  }
  function setRegion(r, frame){
    focus = r; $('regions').querySelectorAll('button').forEach(b => toggle(b, (b.dataset.r || null) === r));
    if (selected && r && selected.region !== r) select(null); S.hooks?.region?.(ctx, r); paint(); if (frame) r ? frameRegion(r) : resetView();
  }
  const avst = (bb, luft = 1.25) => { const s = bb.getSize(V()), f = Math.tan(THREE.MathUtils.degToRad(camera.fov/2)); return Math.max(s.y/2/f, Math.hypot(s.x, s.z*.5)/2/(f*camera.aspect))*luft + s.z/2; };
  function frameRegion(r){ const o = REG.find(x => x.id === r), bb = new THREE.Box3(); ORG.filter(b => b.region === r && !(S.utenforUtsnitt || []).includes(b.base) && (!o.ene || b.side !== 'h') && !skjules(b)).forEach(b => bb.union(b.boks));
    if (!bb.isEmpty()) flyTo(bb.getCenter(V()), Math.max(avst(bb), S.minUtsnitt || .05), o.fra); }
  const centerOf = b => b.center.clone(), fra = b => b.def.fra && (b.side === 'h' ? [-b.def.fra[0], b.def.fra[1], b.def.fra[2]] : b.def.fra), tett = S.minUtsnitt || .05;
  function select(b, frame){
    selected = b || null; if (b && ALENE.has(b.region) && focus !== b.region) setRegion(b.region, false); else if (b && focus && b.region !== focus) setRegion(null, false);
    if (b && skjules(b) && !isolate){ skjult.delete(b.id); styr.filter(k => !pa(k.id) && k.gjelder(b)).forEach(k => toggle($('k-' + k.id), true)); const sn = variant(); if (sn && b.def.bort?.includes(sn)) S.knapper.filter(k => k.snitt).forEach(k => toggle($('k-' + k.id), false)); }
    $('bIso').disabled = $('bHide').disabled = !b; if (!b && isolate){ isolate = false; toggle($('bIso'), false); }
    S.hooks?.velg?.(ctx, b); if (!b) foran.clear(); paint(); renderInfo(); renderList(); if (b && frame) flyTo(centerOf(b), Math.max(b.size*2.6, tett), fra(b));
    if (b) try { localStorage.setItem('kroppen-sist', JSON.stringify({id:b.id, name:b.name, page:S.fil})); } catch {}
    const h = b ? b.id : ''; if (location.hash.slice(1) !== h) history.replaceState(null, '', h ? '#' + h : location.pathname + location.search);
    if (b){ const el = $('list').querySelector(`[data-id="${b.id}"]`), L = document.querySelector('.list'); if (el && L.scrollHeight > L.clientHeight + 4) L.scrollTop = el.offsetTop - L.clientHeight/2; }
  }

  /* ---------- Kamera ---------- */
  let fly = null;
  function flyTo(t, dist, dir){ const d = dir ? V(...dir).normalize() : camera.position.clone().sub(controls.target).normalize(); fly = {t0:performance.now(), fromP:camera.position.clone(), fromT:controls.target.clone(), toT:t.clone(), toP:t.clone().add(d.multiplyScalar(dist))}; }
  function homePose(){ const f = Math.tan(THREE.MathUtils.degToRad(camera.fov/2)), t = V(...H.mot), d = Math.max(H.hoyde/2/f, H.bredde/2/(f*camera.aspect))*1.14; return {t, p:t.clone().add(V(...(H.fra || [.3, .08, 1])).normalize().multiplyScalar(d))}; }
  function resetView(){ const h = homePose(); fly = {t0:performance.now(), fromP:camera.position.clone(), fromT:controls.target.clone(), toT:h.t, toP:h.p}; }
  function focusClick(b){                                                   // først til gruppen, så til selve delen
    const bb = new THREE.Box3(); ORG.filter(o => o.region === b.region && o.sub === b.sub && o.side === b.side && !o.ghost).forEach(o => bb.union(o.boks)); const d = Math.max(bb.getSize(V()).length()*1.5, tett), c = bb.getCenter(V());
    if (camera.position.distanceTo(controls.target) > d*1.35 || controls.target.distanceTo(c) > d*.6) flyTo(c, d); else flyTo(centerOf(b), Math.max(b.size*2.6, tett), fra(b));
  }

  /* ---------- Peking og klikk ---------- */
  const ray = new THREE.Raycaster(), ptr = new THREE.Vector2(); ray.firstHitOnly = true; let down = null, lastMove = null, hoverT = 0, klar = false;
  const canvas = renderer.domElement, tip = $('tip');
  function pick(e){
    const r = canvas.getBoundingClientRect(); ptr.set(((e.clientX - r.left)/r.width)*2 - 1, -((e.clientY - r.top)/r.height)*2 + 1); ray.setFromCamera(ptr, camera);
    const mal = ORG.filter(b => !b.ghost).map(b => b.group); if (!svakBein) mal.push(...BEIN.filter(b => b.mesh.visible).map(b => b.mesh));
    for (const d of DECOR) if (d.mesh.visible && !d.mat.transparent) mal.push(d.mesh);
    const hits = ray.intersectObjects(mal, false); if (!hits.length) return null;
    // Gjennomsiktige deler (kapsler og hinner) slipper treffet videre til det som ligger like bak
    const tr = h => h.object.userData.id && byId.get(h.object.userData.id).mat.transparent, h0 = hits[0], h = tr(h0) ? hits.find(x => !tr(x) && x.object.userData.id && x.distance - h0.distance < (S.gjennom ?? .012)) || h0 : h0;
    return h.object.userData.id ? byId.get(h.object.userData.id) : h.object.userData.bein ? {bein:h.object.userData.bein} : null;
  }
  const del = b => b && !b.bein ? b : null;
  canvas.addEventListener('pointerdown', e => { down = e.isPrimary ? {x:e.clientX, y:e.clientY, touch:e.pointerType === 'touch'} : null; });
  canvas.addEventListener('pointercancel', () => { down = null; });
  canvas.addEventListener('pointerup', e => { if (down && Math.hypot(e.clientX - down.x, e.clientY - down.y) < (down.touch ? 12 : 6)){ const b = del(pick(e)); if (Q){ if (b) quiz.click(b); } else { select(b, false); if (b) focusClick(b); } } down = null; });
  canvas.addEventListener('pointermove', e => { lastMove = e; });
  canvas.addEventListener('pointerleave', () => { lastMove = null; if (hovered){ hovered = null; paint(); } tip.style.display = 'none'; });
  function hoverStep(now){
    if (!klar || !lastMove || lastMove.pointerType === 'touch' || down || now - hoverT < 50) return; hoverT = now; const e = lastMove; lastMove = null; const x = pick(e), b = del(x);
    if (b !== hovered){ hovered = b; paint(); } const t = b ? [b.name, b.la] : x?.bein?.navn ? [x.bein.navn, x.bein.la] : null;
    if (t && !Q){ const r = stage.getBoundingClientRect(); tip.style.display = 'block'; tip.style.left = (e.clientX - r.left) + 'px'; tip.style.top = (e.clientY - r.top) + 'px'; tip.innerHTML = `${esc(t[0])}<i>${esc(t[1])}</i>`; } else tip.style.display = 'none';
  }

  /* ---------- Oppgaver ---------- */
  const KORT = {ligamentum:'lig.', ligamenta:'ligg.', articulatio:'art.', nodi:'nodi', musculus:'m.', nervus:'n.'};
  const iOmr = (a, t) => d => (a === 'alle' || d.region === a) && !(t === 'click' && S.ikkeKlikk?.includes(d.id));   // ikkeKlikk: ligger så dypt at de bare er med i skriveoppgavene
  const quiz = new Quiz({
    el:$('quiz'), prefix:S.prefix, noun:S.ord, areas:[...REG, ...(REG.length > 1 ? [{id:'alle', navn:S.altOppgave || S.alt || 'Hele kroppen', big:true}] : [])],
    items:(a, t) => [...DEF.values()].filter(iOmr(a, t)).map(d => byId.get(d.par && !S.bareSide ? `${d.id}-${Math.random() < .5 ? 'h' : 'v'}` : d.id)), count:(a, t) => [...DEF.values()].filter(iOmr(a, t)).length,
    same:(a, b) => a.base === b.base, name:(b, l, s) => s ? nameOf(b.def, b.side, l) : l === 'la' ? b.la : b.no,
    answers:(b, l) => { const d = b.def, la = [d.la]; for (const [x, k] of Object.entries(KORT)) if (d.la.toLowerCase().startsWith(x + ' ')) la.push(k + d.la.slice(x.length), d.la.slice(x.length + 1)); const no = [d.no], alt = d.alt || [];
      const norsk = a => /[æøå]|bånd|ledd|knut|lapp|hinne|nerve|bark|skive|kjertel/i.test(a); la.push(...alt.filter(a => !norsk(a))); return l === 'la' ? la : [...no, ...alt, ...la]; },
    rivals:t => ORG.filter(b => b.base !== t.base), sideOf:b => b.side, sidedClick:false,
    menuNote:(t, l) => t === 'click' ? `Du får navnet${l === 'la' ? ' på latin' : ''} og skal klikke på riktig ${entall} i modellen. Svarer du feil, blir den riktige grønn.${S.bareSide ? '' : ' Begge sider godtas.'}` : `Én ${entall} vises i rosa. Du skriver navnet ${l === 'la' ? 'på latin' : 'på norsk. Det latinske navnet er også godkjent'}. Små skrivefeil er greit.`,
    onStart(a, t){ Q = quiz.state; select(null); skjult.clear(); isolate = false; setRegion(t === 'click' && a !== 'alle' ? a : null, false); if (t === 'click') a === 'alle' ? resetView() : frameRegion(a); },
    onShow(t, mode){ flashes.clear(); if (mode === 'click' && S.omradevis && Q.area === 'alle' && focus !== t.region) setRegion(t.region, true);   // dype deler: gå til området, så delen kan nås
      else if (mode === 'click' && ALENE.size && ALENE.has(t.region) !== ALENE.has(focus)){ const r = ALENE.has(t.region) ? t.region : null; setRegion(r, true); } paint(); if (mode === 'write') flyTo(centerOf(t), Math.max(t.size*2.6, tett*1.6), fra(t)); },
    onFlash(b, c, ms = 1100){ flashes.set(b.id, {c, until:performance.now() + ms}); paint(); }, colors:{OK, NO},
    onReveal(t, mode, feil){ if (mode === 'click') flyTo(...svarUtsnitt(t, feil, centerOf, Math.max(t.size*3, tett*2)), fra(t)); },
    onDone(){ flashes.clear(); paint(); }, onStop(){ Q = null; flashes.clear(); setRegion(null, false); paint(); resetView(); },
  });
  function setTab(q){
    if (q && zoom){ zoom.lukk(true); zoom = null; setRegion(null, false); history.replaceState(null, '', location.pathname); } zoomNr++;
    toggle2('tabExplore', !q); toggle2('tabQuiz', q); $('quiz').hidden = !q; $('info').hidden = $('explore').hidden = q; stage.classList.toggle('quizzing', q);
    if (q){ isolate = false; toggle($('bIso'), false); select(null); quiz.menu(); } else { if (Q) quiz.stop(true); $('quiz').innerHTML = ''; }
  }
  const toggle2 = (id, v) => $(id).setAttribute('aria-selected', String(v));
  $('tabExplore').addEventListener('click', () => setTab(false)); $('tabQuiz').addEventListener('click', () => setTab(true));

  /* ---------- Knapper ---------- */
  toggle($('bKode'), kodet); $('bKode').addEventListener('click', e => { kodet = !kodet; toggle(e.currentTarget, kodet); fargelegg(); invalidate(); });
  $('bSpin').addEventListener('click', e => { controls.autoRotate = !controls.autoRotate; toggle(e.currentTarget, controls.autoRotate); });
  $('bIso').addEventListener('click', e => { if (!selected) return; isolate = !isolate; toggle(e.currentTarget, isolate); paint(); flyTo(centerOf(selected), Math.max(selected.size*(isolate ? 2.1 : 2.6), tett)); });
  $('bHide').addEventListener('click', () => { const b = selected; if (!b) return; select(null); skjult.add(b.id); paint(); });
  $('bUnhide').addEventListener('click', () => { skjult.clear(); paint(); });
  $('bZoom')?.addEventListener('click', () => startZoom(selected?.def.mikro?.find(([id]) => ZOOM.some(z => z[0] === id))?.[0]));
  for (const k of S.knapper || []) $('k-' + k.id).addEventListener('click', () => { const n = !pa(k.id); toggle($('k-' + k.id), n); k.gjor?.(ctx, n); paint(); if (selected && skjules(selected)) select(null); });
  $('bReset').addEventListener('click', () => { select(null); skjult.clear(); (S.knapper || []).forEach(k => { toggle($('k-' + k.id), k.paa !== false); k.gjor?.(ctx, k.paa !== false); }); setRegion(null, false); resetView(); });
  addEventListener('keydown', e => { if (e.key === 'Escape' && !Q) select(null); });
  const fraAdresse = () => { const h = decodeURIComponent(location.hash.slice(1)); if (h === 'oppgaver') return setTab(true); if (h.startsWith('zoom-')) return startZoom(h.slice(5)); if (REG.some(r => r.id === h)) return setRegion(h, true); const b = byId.get(h) || byId.get(h + '-v'); if (b && b !== selected) select(b, true); };
  addEventListener('hashchange', fraAdresse);

  /* ---------- Størrelse og løkke ---------- */
  controls.addEventListener('end', () => { if (!fly && (selected || foran.size)) ryddSikt(camera.position); });
  let dirty = true; const invalidate = () => { dirty = true; };
  const mal = () => new THREE.WebGLRenderTarget(1, 1, {type:THREE.HalfFloatType, stencilBuffer:true, samples:4}), composer = new EffectComposer(renderer, mal()); composer.addPass(new RenderPass(scene, camera));
  const ao = new GTAOPass(scene, camera, 1, 1); ao.updateGtaoMaterial({radius:Math.min(.02, R*.06), distanceExponent:1.4, thickness:1, scale:1.1, samples:12}); ao.blendIntensity = .8;
  { const r0 = ao.render.bind(ao); ao.render = (...a) => { const av = []; scene.traverse(o => { if (o.isMesh && o.visible && o.material.transparent){ o.visible = false; av.push(o); } }); r0(...a); av.forEach(o => { o.visible = true; }); }; } // gjennomsiktige deler skal ikke gi skygge
  composer.addPass(ao); composer.addPass(new OutputPass()); const useAO = !matchMedia('(pointer: coarse)').matches;
  const alle = () => [...rot.children, ...pyntG.children, ...beinG.children], updateControls = dampedUpdate(controls, camera);
  const fastC = new EffectComposer(renderer, mal()); fastC.addPass(new RenderPass(scene, camera)); fastC.addPass(new OutputPass()); const fast = new MotionQuality(fastC, {meshes:alle, basePR:BASE_PR, key:'kvalitet-dybde'});
  function resize(){ invalidate(); const w = stage.clientWidth, h = stage.clientHeight; if (!w || !h) return; renderer.setSize(w, h, false); composer.setPixelRatio(BASE_PR); composer.setSize(w, h); fast.setSize(w, h); camera.aspect = w/h; camera.updateProjectionMatrix(); }
  new ResizeObserver(resize).observe(stage); resize(); { const h = homePose(); controls.target.copy(h.t); camera.position.copy(h.p); }
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches; let lastMotion = 0, aoDone = false;
  controls.addEventListener('change', () => { lastMotion = performance.now(); aoDone = false; });
  function loop(){
    const now = performance.now(); let moving = !!fly;
    if (fly){ const k = reduce ? 1 : Math.min((now - fly.t0)/700, 1), s = k < .5 ? 4*k*k*k : 1 - ((-2*k + 2)**3)/2; camera.position.lerpVectors(fly.fromP, fly.toP, s); controls.target.lerpVectors(fly.fromT, fly.toT, s); if (k >= 1){ fly = null; ryddSikt(camera.position); } }
    if (flashes.size){ let ch = false; for (const [k, f] of flashes) if (now > f.until){ flashes.delete(k); ch = true; } if (ch) paint(); }
    if (S.hooks?.bilde?.(ctx, now)) moving = true; if (zoom){ if (zoom.bilde(now)) moving = true; } else { hoverStep(now); if (updateControls(now)) moving = true; } if (moving){ lastMotion = now; aoDone = false; }
    const settle = !aoDone && !down && now - lastMotion > 300;
    if (moving || dirty || settle){ if (moving) fast.render(now); else { ao.enabled = useAO && !isolerer(Q); aoDone = fast.still(composer, ao, now); } dirty = false; }
    requestAnimationFrame(loop);
  }
  const ctx = {S, scene, camera, controls, renderer, THREE, ORG, DEF, byId, DECOR, BEIN, rot, pyntG, beinG, flyTo, select, setRegion, setTab, paint, invalidate, resetView, pa, toggle, materiale, gjennomsiktig, tegn(){ fast.end(); ao.enabled = true; ao.blendIntensity = ao.fullStyrke ?? ao.blendIntensity; composer.render(); }, ryddSikt, zoomMal:null, tegnNaa(now){ fast.render(now); }, startZoom, get zoom(){ return zoom; }, get valgt(){ return selected; }, get fokus(){ return focus; }, get Q(){ return Q; }, quiz, stage, avst};
  window.__side = ctx;
  renderInfo(); requestAnimationFrame(loop);
  ctx.klar = bygg().then(async () => {
    renderList(); await S.hooks?.klar?.(ctx); renderInfo(); paint(); $('loading').remove(); window.__ready = true; if ($('bZoom')) $('bZoom').disabled = false; fraAdresse();
    await new Promise(r => setTimeout(r, 300)); await S.fulleBein?.(); await fast.warm(renderer, scene, camera); await buildBvhs([...rot.children, ...(svakBein ? [] : beinG.children), ...pyntG.children]); klar = true; await buildLods(alle()); window.__fullt = true;
  }).catch(err => { console.error(err); const l = $('loadTxt'); if (l) l.textContent = 'Kunne ikke laste 3D-modellen. Last siden på nytt. (' + err.message + ')'; });
  return ctx;
}
