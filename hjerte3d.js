/* Roterbart 3D-hjerte som slår, til fysiologisiden.
   Geometrien er hjertet fra Z-Anatomy (CC BY-SA 4.0), hentet ut av organmodellen med tools/hjerte_pakk.py.
   Alt som beveger seg, regnes ut i skyggeprogrammet fra noen få tall per bilde:
   - et felles bevegelsesfelt for hele hjertet (ventriklene trekker seg sammen mot lengdeaksen og basis senkes mot apex,
     forkamrene trekker seg sammen rundt sitt eget midtpunkt). Fordi feltet bare avhenger av posisjonen, sprekker ikke skjøtene.
   - klaffene: seilene vippes inn i strømretningen når klaffen åpner seg.
   - elektrisk aktivering: forkamrene og ventriklene lyser svakt gult når impulsen går gjennom dem. */
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const V3 = a => new THREE.Vector3(a[0], a[1], a[2]);

// Vevsfarger (samme stil som organsiden): grunnfarge, flekker, mørk, fure (fett i hjertets furer), ruhet
const KIND = {
  hjerte: {c1:'#7a2620', c2:'#8f3228', c3:'#4e1410', cav:'#e0b95a', fat:.85, rough:.42, veins:.25},
  klaff: {c1:'#efe0c4', c2:'#e0cba8', c3:'#c4a27c', cav:'#b89a74', fat:.3, rough:.38, veins:0},
  arterie: {c1:'#b8261f', c2:'#a01d18', c3:'#7a120f', cav:'#6d1410', fat:.2, rough:.3, veins:0},
  vene: {c1:'#3f52a0', c2:'#35468c', c3:'#26306a', cav:'#252f62', fat:.2, rough:.32, veins:0},
  lungearterie: {c1:'#4664b2', c2:'#3a559e', c3:'#26306a', cav:'#2a3770', fat:.2, rough:.3, veins:0},
  lungevene: {c1:'#c4322b', c2:'#a9271f', c3:'#7a120f', cav:'#701712', fat:.2, rough:.3, veins:0},
};
const GLSL_COMMON = `
uniform vec3 uBase, uAxis, uRA, uLA, uCenter; uniform float uLen, uVS, uAS, uElA, uElV, uCut, uXray;
uniform vec3 uVC, uVN; uniform float uVR, uOpen, uIsValve;
vec3 heartMove(vec3 p){
  // klaff: seilene vippes ut og inn i strømretningen
  if (uIsValve > .5){
    vec3 rel = p - uVC; float al = dot(rel, uVN); vec3 rad = rel - al*uVN; float rl = length(rad) + 1e-6;
    float rr = clamp(rl / uVR, 0.0, 1.0), k = uOpen * (1.0 - rr*rr);
    rad = rad / rl * (rl + k * uVR * .3); al += k * uVR * .5;
    p = uVC + rad + al*uVN;
  }
  vec3 rel = p - uBase; float h = dot(rel, uAxis), hn = h / uLen;
  float wv = smoothstep(-.12, .18, hn);
  float lon = uVS * .13 * uLen * (hn >= 0.0 ? max(0.0, 1.0 - hn) : clamp(1.0 + hn/.7, 0.0, 1.0));
  vec3 d = uAxis * lon;
  vec3 r = rel - h*uAxis; d -= r * uVS * .17 * wv * (1.0 - .35*clamp(hn, 0.0, 1.0));
  vec3 qa = p - uRA, ql = p - uLA; float s2 = .00075;
  d -= (qa * exp(-dot(qa,qa)/s2) + ql * exp(-dot(ql,ql)/s2)) * uAS * .2 * (1.0 - wv);
  float m = 1.0 - smoothstep(.05, .085, distance(p, uCenter));
  return p + d * m;
}`;
const GLSL_FRAG = `
varying float vCav; varying vec3 vObj; varying float vWv; varying float vOut;
uniform vec3 uC1, uC2, uC3, uCavC, uCutC; uniform float uFat, uVeins, uHi;
float h3(vec3 p){ p = fract(p*.3183099+.1); p *= 17.0; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
float vn(vec3 x){ vec3 i = floor(x), f = fract(x); f = f*f*(3.0-2.0*f);
  return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x), mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),
             mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x), mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z); }
float fbm(vec3 p){ return vn(p)*.55 + vn(p*2.03+3.1)*.3 + vn(p*4.1+7.7)*.15; }
vec3 tissue(vec3 p){
  vec3 c = mix(uC1, uC2, smoothstep(.3,.85,fbm(p*55.0)) * .5);
  c *= mix(.92, 1.06, vn(p*420.0));
  if (uVeins > 0.0){ vec3 q = p*120.0 + vec3(fbm(p*60.0))*1.3; float r1 = 1.0 - abs(2.0*vn(q) - 1.0);
    c = mix(c, uC3, smoothstep(.88, .98, r1) * smoothstep(.35,.6,vn(p*30.0+11.0)) * uVeins); }
  return c;
}`;

function heartMaterial(kind, shared, valve){
  const k = KIND[kind] || KIND.hjerte;
  const m = new THREE.MeshStandardMaterial({color:'#fff', roughness:k.rough, metalness:0, side:THREE.DoubleSide, transparent:false});
  const own = {uC1:{value:new THREE.Color(k.c1)}, uC2:{value:new THREE.Color(k.c2)}, uC3:{value:new THREE.Color(k.c3)}, uCavC:{value:new THREE.Color(k.cav)},
    uFat:{value:k.fat}, uVeins:{value:k.veins}, uCutC:{value:new THREE.Color(kind === 'hjerte' ? '#6e1a1a' : kind === 'klaff' ? k.c2 : k.c3)}, uHi:{value:0},
    uVC:{value:new THREE.Vector3()}, uVN:{value:new THREE.Vector3(0,1,0)}, uVR:{value:.01}, uOpen:{value:0}, uIsValve:{value:valve ? 1 : 0}};
  if (valve){ own.uVC.value.copy(V3(valve.c)); own.uVN.value.copy(V3(valve.n)); own.uVR.value = valve.r; }
  m.userData.u = own;
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, shared, own);
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute float cav; varying float vCav; varying vec3 vObj; varying float vWv; varying float vOut;\n' + GLSL_COMMON)
      .replace('#include <begin_vertex>', `#include <begin_vertex>
        vCav = cav; vObj = position; vOut = dot(normal, normalize(position - uCenter));
        vWv = smoothstep(-.1, .1, dot(position - uBase, uAxis) / uLen);
        transformed = heartMove(position);`);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uElA, uElV, uXray;\n' + GLSL_FRAG)
      .replace('#include <color_fragment>', `#include <color_fragment>
        vec3 tc = tissue(vObj);
        tc = mix(tc, uCavC, smoothstep(.15, .7, vCav) * uFat * smoothstep(.0, .35, vOut));
        if (!gl_FrontFacing) tc = uCutC * mix(.85, 1.1, vn(vObj*300.0));
        diffuseColor.rgb *= tc;
        diffuseColor.a *= mix(1.0, .22, uXray);`)
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
        { float el = uElA * (1.0 - vWv) + uElV * vWv;
          totalEmissiveRadiance += vec3(1.0, .82, .25) * el * .55 * (gl_FrontFacing ? 1.0 : .6);
          totalEmissiveRadiance += vec3(1.0, .85, .4) * uHi * .35; }`);
  };
  m.customProgramCacheKey = () => 'hjerte-v1-' + (valve ? 'v' : 'n');
  return m;
}

async function loadBin(url){
  const res = await fetch(url); if (!res.ok) throw new Error(url + ': ' + res.status);
  const u8 = new Uint8Array(await res.arrayBuffer());
  if (u8[0] !== 0x1f || u8[1] !== 0x8b) return u8.buffer;
  return new Response(new Blob([u8]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
}
function geometry(buf, g){
  const q = new Uint16Array(buf, g.p, g.v*3), pos = new Float32Array(g.v*3);
  for (let i = 0; i < g.v*3; i++){ const k = i % 3; pos[i] = g.mn[k] + q[i]/65535*(g.mx[k]-g.mn[k]); }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  geo.setIndex(new THREE.BufferAttribute(new Uint16Array(buf, g.i, g.n).slice(), 1));
  geo.setAttribute('cav', new THREE.BufferAttribute(new Int8Array(buf, g.c, g.v).slice(), 1, true));
  geo.computeVertexNormals(); geo.computeBoundingSphere(); geo.boundingSphere.radius *= 1.3;
  return geo;
}
// Punkt på en flate nærmest et gitt punkt (brukes for sinusknuten og AV-knuten)
function nearest(geo, p){ const a = geo.attributes.position, v = new THREE.Vector3(); let best = null, bd = 1e9;
  for (let i = 0; i < a.count; i++){ v.fromBufferAttribute(a, i); const d = v.distanceToSquared(p); if (d < bd){ bd = d; best = v.clone(); } } return best; }

const VALVES = {trikuspidalklaffen:'tri', mitralklaffen:'mit', pulmonalklaffen:'pul', aortaklaffen:'aor'};
export const LABELS = {
  'hoyre-forkammer':'Høyre forkammer', 'venstre-forkammer':'Venstre forkammer', 'hoyre-hjertekammer':'Høyre ventrikkel', 'venstre-hjertekammer':'Venstre ventrikkel',
  aorta:'Aorta', lungearterien:'Lungearterien', 'ovre-hulvene':'Øvre hulvene', 'nedre-hulvene':'Nedre hulvene', lungevenene:'Lungevenene',
  trikuspidalklaffen:'Trikuspidalklaffen', mitralklaffen:'Mitralklaffen', pulmonalklaffen:'Pulmonalklaffen', aortaklaffen:'Aortaklaffen',
};

export class Heart3D {
  constructor(host, {onProgress} = {}){
    this.host = host; this.ready = false; this.mode = 'ute'; this.labelsOn = true;
    const r = this.renderer = new THREE.WebGLRenderer({antialias:true, alpha:false});
    r.setPixelRatio(Math.min(devicePixelRatio, 2)); r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.1;
    r.localClippingEnabled = true;
    host.prepend(r.domElement); r.domElement.style.cssText = 'display:block;width:100%;height:100%;touch-action:none;cursor:grab';
    const s = this.scene = new THREE.Scene(); s.background = new THREE.Color('#10161f');
    const pm = new THREE.PMREMGenerator(r); s.environment = pm.fromScene(new RoomEnvironment(), .04).texture; s.environmentIntensity = .55;
    s.add(new THREE.HemisphereLight('#fff4ea', '#2a2226', .9));
    const key = new THREE.DirectionalLight('#fff4ea', 2.3); key.position.set(.6, 2.2, 1.6); s.add(key);
    const rim = new THREE.DirectionalLight('#9fb6ff', 1.1); rim.position.set(-1.2, 1.2, -1.8); s.add(rim);
    this.camLight = new THREE.DirectionalLight('#ffffff', .6); s.add(this.camLight);
    this.camera = new THREE.PerspectiveCamera(30, 1, .005, 5);
    const c = this.controls = new OrbitControls(this.camera, r.domElement);
    c.enableDamping = true; c.minDistance = .09; c.maxDistance = .6; c.autoRotateSpeed = 1.6; c.enablePan = false;
    c.addEventListener('start', () => { this.userMoved = true; this.fly = null; });
    this.root = new THREE.Group(); s.add(this.root);
    this.clip = new THREE.Plane(new THREE.Vector3(0, 0, -1), 0);
    this.labelBox = document.createElement('div'); this.labelBox.className = 'h3labels'; host.appendChild(this.labelBox);
    new ResizeObserver(() => this.resize()).observe(host); this.resize();
    this.load(onProgress);
  }
  resize(){ const w = this.host.clientWidth, h = this.host.clientHeight; if (!w || !h) return; this.renderer.setSize(w, h, false); this.camera.aspect = w/h; this.camera.updateProjectionMatrix(); }
  async load(onProgress){
    const [data, buf] = await Promise.all([fetch('hjerte.json').then(r => r.json()), loadBin('hjerte.bin')]);
    const L = this.L = data.land;
    const shared = this.u = {uBase:{value:V3(L.base)}, uAxis:{value:V3(L.axis)}, uRA:{value:V3(L.ra)}, uLA:{value:V3(L.la)}, uCenter:{value:V3(L.center)},
      uLen:{value:L.len}, uVS:{value:0}, uAS:{value:0}, uElA:{value:0}, uElV:{value:0}, uCut:{value:0}, uXray:{value:0}};
    this.parts = new Map();
    for (const p of data.parts){
      const valve = VALVES[p.id] ? L[VALVES[p.id]] : null;
      const mat = heartMaterial(p.kind, shared, valve);
      const mesh = new THREE.Mesh(geometry(buf, p.geo), mat); mesh.userData.id = p.id; mesh.frustumCulled = false;
      this.root.add(mesh); this.parts.set(p.id, mesh);
    }
    this.center = V3(L.center);
    // Ledningssystemet: sinusknuten, AV-knuten, His-bunten ned skilleveggen mot apex
    const ra = this.parts.get('hoyre-forkammer').geometry;
    const sa = nearest(ra, V3(L.svc).lerp(V3(L.ra), .55)), avn = nearest(ra, V3(L.tri.c).lerp(V3(L.mit.c), .45));
    const sept = V3(L.lv).lerp(V3(L.rv), .5), apex = V3(L.apex), base = V3(L.base), ax = V3(L.axis);
    const s1 = base.clone().addScaledVector(ax, L.len*.3).lerp(sept, .5), s2 = base.clone().addScaledVector(ax, L.len*.7).lerp(sept, .3);
    this.his = new THREE.CatmullRomCurve3([avn, s1, s2, apex.clone().lerp(this.center, .15)]);
    const glowTex = (() => { const cv = document.createElement('canvas'); cv.width = cv.height = 64; const g = cv.getContext('2d');
      const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,240,170,1)'); gr.addColorStop(.25, 'rgba(255,210,63,.9)'); gr.addColorStop(1, 'rgba(255,200,40,0)');
      g.fillStyle = gr; g.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(cv); })();
    const spr = (p, sz) => { const sm = new THREE.Sprite(new THREE.SpriteMaterial({map:glowTex, depthTest:false, transparent:true, blending:THREE.AdditiveBlending}));
      sm.position.copy(p); sm.scale.setScalar(sz); sm.renderOrder = 20; this.scene.add(sm); return sm; };
    this.saS = spr(sa, .012); this.avS = spr(avn, .01); this.hisS = spr(avn, .012);
    const tube = new THREE.Mesh(new THREE.TubeGeometry(this.his, 40, .0011, 6), new THREE.MeshBasicMaterial({color:'#ffd23f', transparent:true, opacity:.0, depthTest:false}));
    tube.renderOrder = 19; this.scene.add(tube); this.hisTube = tube;
    this.elPts = {sa, avn};
    // Blodstrøm: punkter langs baner gjennom kamrene og klaffene
    const P = k => V3(L[k]), VC = k => V3(L[k].c);
    const up = (p, d) => p.clone().add(new THREE.Vector3(0, d, 0));
    const FL = [
      {pts:[up(P('svc'), .02), P('svc'), P('ra')], c:'#7fa6ff', q:'vein'},
      {pts:[P('ivc'), P('ra').lerp(P('ivc'), .4), P('ra')], c:'#7fa6ff', q:'vein'},
      {pts:[P('ra'), VC('tri'), P('rv').lerp(V3(L.apex), .2)], c:'#7fa6ff', q:'av'},
      {pts:[P('rv').lerp(V3(L.apex), .25), P('rv'), VC('pul'), P('paTop')], c:'#7fa6ff', q:'ej'},
      {pts:[P('pv'), P('la')], c:'#ff9c94', q:'vein'},
      {pts:[P('la'), VC('mit'), P('lv').lerp(V3(L.apex), .3)], c:'#ff9c94', q:'av'},
      {pts:[P('lv').lerp(V3(L.apex), .35), P('lv'), VC('aor'), P('aoTop')], c:'#ff9c94', q:'ej'},
    ];
    this.flows = FL.map(f => { const curve = new THREE.CatmullRomCurve3(f.pts), len = curve.getLength(), n = Math.max(10, Math.round(len / .0022));
      const geo = new THREE.BufferGeometry(), pos = new Float32Array(n*3), a = new Float32Array(n); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('alpha', new THREE.BufferAttribute(a, 1));
      const mat = new THREE.ShaderMaterial({transparent:true, depthTest:true, depthWrite:false, uniforms:{uC:{value:new THREE.Color(f.c)}, uS:{value:9}, uVis:{value:0}},
        vertexShader:'attribute float alpha; varying float va; uniform float uS; void main(){ va = alpha; vec4 mv = modelViewMatrix*vec4(position,1.0); gl_Position = projectionMatrix*mv; gl_PointSize = uS * (.25 / -mv.z); }',
        fragmentShader:'uniform vec3 uC; uniform float uVis; varying float va; void main(){ vec2 d = gl_PointCoord-.5; float r = dot(d,d); if (r > .25) discard; gl_FragColor = vec4(uC*(1.15-r*1.6), va*uVis*(1.0-r*2.5)); }'});
      const pts = new THREE.Points(geo, mat); pts.renderOrder = 10; pts.frustumCulled = false; this.scene.add(pts);
      return {...f, curve, len, n, u:Array.from({length:n}, (_, i) => (i + Math.random()*.7)/n), geo, mat, pts}; });
    // Merkelapper
    this.labels = [...this.parts.keys()].filter(id => LABELS[id]).map(id => {
      const geo = this.parts.get(id).geometry; geo.computeBoundingBox();
      let p = ['aorta'].includes(id) ? V3(L.aoTop) : id === 'lungearterien' ? V3(L.paTop) : VALVES[id] ? V3(L[VALVES[id]].c) : geo.boundingBox.getCenter(new THREE.Vector3());
      if (id === 'hoyre-hjertekammer') p = V3(L.rv).lerp(V3(L.apex), .2); if (id === 'venstre-hjertekammer') p = V3(L.lv).lerp(V3(L.apex), .35);
      if (id === 'ovre-hulvene') p = V3(L.svc); if (id === 'nedre-hulvene') p = V3(L.ivc); if (id === 'lungevenene') p = V3(L.pv);
      const e = document.createElement('span'); e.textContent = LABELS[id]; e.className = VALVES[id] ? 'v' : ''; this.labelBox.appendChild(e);
      return {id, p, e, valve:!!VALVES[id]}; });
    this.home(true);
    this.ready = true;
    onProgress && onProgress(1);
    this.renderer.setAnimationLoop(() => this.frame());
  }
  home(now){
    const c = this.center.clone().add(new THREE.Vector3(0, .008, 0)), d = .4 / Math.min(1, this.camera.aspect * 1.05);   // smale skjermer: litt lenger unna
    const pose = {t:c.clone(), p:c.clone().add(new THREE.Vector3(.05, .04, 1).normalize().multiplyScalar(d))};
    if (this.mode === 'snitt') pose.p = c.clone().add(new THREE.Vector3(0, .05, 1).normalize().multiplyScalar(d * .95));
    this.flyTo(pose, now);
  }
  flyTo(pose, now){ if (now){ this.camera.position.copy(pose.p); this.controls.target.copy(pose.t); this.fly = null; return; }
    this.fly = {t0:performance.now(), fp:this.camera.position.clone(), ft:this.controls.target.clone(), tp:pose.p, tt:pose.t}; }
  setMode(mode){
    this.mode = mode;
    for (const [id, m] of this.parts){
      const mat = m.material, x = mode === 'xray';
      mat.transparent = x; mat.depthWrite = !x || VALVES[id]; mat.userData.u && (mat.userData.u.uHi.value = 0);
      mat.clippingPlanes = mode === 'snitt' && id !== 'papillemusklene' && id !== 'trikuspidalklaffen' && id !== 'mitralklaffen' ? [this.clip] : null;
      mat.needsUpdate = true;
    }
    this.u.uXray.value = mode === 'xray' ? 1 : 0;
    // ventiler og papillemuskler tegnes oppå i gjennomsiktig modus
    for (const id of Object.keys(VALVES)){ const m = this.parts.get(id); if (m){ m.material.transparent = false; m.renderOrder = mode === 'xray' ? 5 : 0; } }
  }
  setAutoRotate(on){ this.controls.autoRotate = on; }
  setLabels(on){ this.labelsOn = on; this.labelBox.hidden = !on; }
  highlight(ids){ for (const [id, m] of this.parts) m.material.userData.u.uHi.value = ids && ids.includes(id) ? 1 : 0; this.hi = ids || []; }
  /* Tilstanden fra fysiologimodellen: t i syklusen og ferdige verdier for sammentrekning, klaffer, strøm og elektrisk aktivitet */
  setState(s){ this.state = s; }
  frame(){
    const now = performance.now(), dt = Math.min(.05, (now - (this.last || now)) / 1000); this.last = now;
    if (this.fly){ const k = Math.min(1, (now - this.fly.t0) / 900), e = k < .5 ? 4*k*k*k : 1 - ((-2*k+2)**3)/2;
      this.camera.position.lerpVectors(this.fly.fp, this.fly.tp, e); this.controls.target.lerpVectors(this.fly.ft, this.fly.tt, e); if (k >= 1) this.fly = null; }
    this.controls.update();
    this.camLight.position.copy(this.camera.position).sub(this.controls.target).normalize();
    // snittet følger kameraet: alt mellom kameraet og et plan gjennom midten fjernes, så du alltid ser inn i kamrene
    const view = this.camera.position.clone().sub(this.center).normalize();
    this.clip.normal.copy(view).negate(); this.clip.constant = view.dot(this.center) + .004;
    const s = this.state;
    if (s){
      const u = this.u; u.uVS.value = s.vs; u.uAS.value = s.as; u.uElA.value = s.elA; u.uElV.value = s.elV;
      for (const [id, k] of Object.entries(VALVES)){ const m = this.parts.get(id); if (m) m.material.userData.u.uOpen.value = s.open[k]; }
      const show = this.mode !== 'ute' ? 1 : 0;
      for (const f of this.flows){
        const q = s.flow[f.q] ?? 0, v = (f.q === 'vein' ? .02 : f.q === 'av' ? .09 : .14) * q / f.len * s.dt;
        const pos = f.geo.attributes.position.array, al = f.geo.attributes.alpha.array, tmp = new THREE.Vector3();
        for (let i = 0; i < f.n; i++){ let uu = f.u[i] + v; if (uu > 1) uu -= 1; f.u[i] = uu; f.curve.getPointAt(uu, tmp); pos[i*3] = tmp.x; pos[i*3+1] = tmp.y; pos[i*3+2] = tmp.z; al[i] = Math.min(1, uu*6, (1-uu)*6) * .95; }
        f.geo.attributes.position.needsUpdate = true; f.geo.attributes.alpha.needsUpdate = true;
        f.mat.uniforms.uVis.value += (show - f.mat.uniforms.uVis.value) * .15;
        f.mat.depthTest = this.mode !== 'xray';
      }
      const el = s.el || {};
      this.saS.material.opacity = .35 + .65 * (el.sa || 0); this.saS.scale.setScalar(.008 + .01 * (el.sa || 0));
      this.avS.material.opacity = .35 + .65 * (el.av || 0); this.avS.scale.setScalar(.007 + .008 * (el.av || 0));
      const hk = el.his ?? -1; this.hisS.visible = hk >= 0 && hk <= 1; if (this.hisS.visible) this.hisS.position.copy(this.his.getPointAt(Math.min(1, Math.max(0, hk))));
      this.hisTube.material.opacity = (el.show ? .55 : 0) + (hk >= 0 && hk <= 1 ? .4 : 0);
      for (const sp of [this.saS, this.avS]) sp.visible = !!el.show || (el.sa > .05) || (el.av > .05);
    }
    this.renderer.render(this.scene, this.camera);
    if (this.labelsOn) this.placeLabels();
  }
  placeLabels(){
    const w = this.host.clientWidth, h = this.host.clientHeight, v = new THREE.Vector3(), camDir = this.camera.position.clone().sub(this.center).normalize();
    for (const l of this.labels){
      const show = l.valve ? (this.mode !== 'ute' && this.hi && this.hi.includes(l.id)) : !this.hi?.length || this.hi.includes(l.id);
      v.copy(l.p); const facing = v.clone().sub(this.center).normalize().dot(camDir);
      v.project(this.camera);
      const vis = show && v.z < 1 && (this.mode !== 'ute' || facing > -.35 || ['aorta', 'lungearterien', 'ovre-hulvene'].includes(l.id));
      l.e.style.display = vis ? '' : 'none';
      if (vis) l.e.style.transform = `translate(${(v.x*.5+.5)*w}px, ${(-v.y*.5+.5)*h}px) translate(-50%, -50%)`;
    }
  }
}
