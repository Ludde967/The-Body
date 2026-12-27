/* Enkel, felles 3D-visning for fysiologileksjonene (lungene, nyrene og senere flere).
   Leser en liten pakke laget med tools/fys_pakk.py (organer fra Z-Anatomy, CC BY-SA 4.0).
   Bevegelse (som pusten) legges inn av leksjonen som en GLSL-funksjon organMove(p, kind),
   som får de samme felles tallene (uniforms) hver bilde. */
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { hentPakke, pakkUt } from './nett.js?v=dc5e512f';
import { studio, organMat } from './vev.js?v=8bd4dbed';
const LETT = {value: matchMedia('(pointer: coarse)').matches ? 1 : 0}; // bildet beveger seg hele tiden, så telefoner får et lettere mønster

export const KIND_ID = {lunge:1, luftror:2, diafragma:3, nyre:4, urinvei:5, blaere:6, bein:7, hjerte:8, arterie:9, vene:10, lungearterie:11};
/** Samme vev som på organsiden (vev.js), med bevegelsen fra leksjonen lagt inn. Skjelettet er bare en svak ramme rundt. */
function material(kind, shared, moveGLSL){
  const own = {uHi:{value:0}, uDim:{value:0}, uKind:{value:KIND_ID[kind] || 0}}, bone = kind === 'bein';
  const decl = Object.keys(shared).map(n => `uniform ${shared[n].value?.isVector3 ? 'vec3' : 'float'} ${n};`).join('\n');
  const m = organMat(bone ? 'brusk-elastisk' : kind, LETT, {side:bone ? THREE.FrontSide : THREE.DoubleSide, transparent:bone, opacity:bone ? .13 : 1, depthWrite:!bone}, {
    navn: 'organ3d-' + (bone ? 'b' : '') + moveGLSL.length, uniforms: Object.assign(own, shared),
    vert: `uniform float uKind;\n${decl}\n${moveGLSL || 'vec3 organMove(vec3 p, float k){ return p; }'}\n`, flytt: 'transformed = organMove(position, uKind);',
    frag: '\nuniform float uHi, uDim;\n',
    farge: `if (!gl_FrontFacing) tc *= .55;
        tc = mix(tc, vec3(dot(tc, vec3(.3,.59,.11))) * .6, uDim * .7); diffuseColor.a *= 1.0 - uDim * .55;`,
    lys: `{ float nv = clamp(dot(normal, normalize(vViewPosition)), 0.0, 1.0); totalEmissiveRadiance += uHi * (diffuseColor.rgb * .4 + vec3(1.0, .8, .35) * pow(1.0 - nv, 2.0) * .5); }`});
  m.userData.u = own; return m;
}

export class Organ3D {
  constructor(host, {pack, moveGLSL = '', uniforms = {}, labels = {}, view = [0, .05, 1], dist = .5, onFrame} = {}){
    Object.assign(this, {host, labelsDef:labels, viewDir:new THREE.Vector3(...view).normalize(), dist, onFrame, hi:[], ready:false});
    const r = this.renderer = new THREE.WebGLRenderer({antialias:true});
    r.setPixelRatio(Math.min(devicePixelRatio, 2)); r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.1;
    host.prepend(r.domElement); r.domElement.style.cssText = 'position:absolute;inset:0;display:block;width:100%;height:100%;touch-action:none;cursor:grab';
    const s = this.scene = new THREE.Scene(); s.background = new THREE.Color('#10161f');
    studio(r, s, .6);
    s.add(new THREE.HemisphereLight('#fff4ea', '#2a2226', .5));
    const key = new THREE.DirectionalLight('#fff4ea', 2.2); key.position.set(.6, 2.2, 1.6); s.add(key);
    const rim = new THREE.DirectionalLight('#9fb6ff', 1); rim.position.set(-1.2, 1.2, -1.8); s.add(rim);
    this.camLight = new THREE.DirectionalLight('#fff', .6); s.add(this.camLight);
    this.camera = new THREE.PerspectiveCamera(30, 1, .005, 10);
    const c = this.controls = new OrbitControls(this.camera, r.domElement);
    c.enableDamping = true; c.enablePan = false; c.minDistance = .08; c.maxDistance = 2; c.addEventListener('start', () => { this.fly = null; });
    this.u = {...uniforms};
    this.labelBox = document.createElement('div'); this.labelBox.className = 'h3labels'; host.appendChild(this.labelBox);
    new ResizeObserver(() => this.resize()).observe(host); this.resize();
    this.load(pack, moveGLSL).catch(e => console.error(e));
  }
  resize(){ const w = this.host.clientWidth, h = this.host.clientHeight; if (!w || !h) return; this.renderer.setSize(w, h, false); this.camera.aspect = w/h; this.camera.updateProjectionMatrix(); }
  async load(pack, moveGLSL){
    const [data, buf] = await Promise.all([fetch(pack + '.json?v=3').then(r => r.json()), hentPakke(pack + '.bin?v=3')]);
    this.L = data.land; this.center = new THREE.Vector3(...(data.land.center || [0, 1, 0]));
    this.parts = new Map();
    for (const p of data.parts){
      const mesh = new THREE.Mesh(pakkUt(buf, p.geo), material(p.kind, this.u, moveGLSL)); mesh.frustumCulled = false;
      mesh.userData = {id:p.id, kind:p.kind}; if (p.kind === 'bein') mesh.renderOrder = 10;
      this.scene.add(mesh); this.parts.set(p.id, mesh);
    }
    this.labels = Object.entries(this.labelsDef).map(([id, d]) => [id, typeof d === 'string' ? {text:d} : d]).filter(([id, d]) => this.parts.has(id) || d.at).map(([id, d]) => {
      const e = document.createElement('span'); e.textContent = d.text; this.labelBox.appendChild(e);
      const p = d.at ? new THREE.Vector3(...d.at) : this.parts.get(id).geometry.boundingBox.getCenter(new THREE.Vector3());
      return {id, e, p, always:!!d.always};
    });
    this.home(true); this.ready = true;
    this.renderer.setAnimationLoop(() => this.frame());
  }
  home(now){
    const d = this.dist / Math.min(1, this.camera.aspect * 1.05), t = this.center.clone();
    const pose = {t, p:t.clone().addScaledVector(this.viewDir, d)};
    if (now){ this.camera.position.copy(pose.p); this.controls.target.copy(pose.t); return; }
    this.fly = {t0:performance.now(), fp:this.camera.position.clone(), ft:this.controls.target.clone(), tp:pose.p, tt:pose.t};
  }
  highlight(ids = [], dim = []){ this.hi = ids; for (const [id, m] of this.parts){ const u = m.material.userData.u; u.uHi.value = ids.includes(id) ? 1 : 0;
    const dd = dim.includes(id) || dim.includes(m.userData.kind) ? 1 : 0; u.uDim.value = dd; const tr = m.userData.kind === 'bein' || !!dd;
    if (m.material.transparent !== tr){ m.material.transparent = tr; m.material.needsUpdate = true; } m.material.depthWrite = !tr; } }
  show(id, on){ const m = this.parts.get(id); if (m) m.visible = on; }
  frame(){
    const now = performance.now();
    if (this.fly){ const k = Math.min(1, (now - this.fly.t0) / 900), e = k < .5 ? 4*k*k*k : 1 - ((-2*k+2)**3)/2;
      this.camera.position.lerpVectors(this.fly.fp, this.fly.tp, e); this.controls.target.lerpVectors(this.fly.ft, this.fly.tt, e); if (k >= 1) this.fly = null; }
    this.controls.update(); this.camLight.position.copy(this.camera.position).sub(this.controls.target).normalize();
    this.onFrame && this.onFrame();
    this.renderer.render(this.scene, this.camera);
    const w = this.host.clientWidth, h = this.host.clientHeight, v = new THREE.Vector3();
    for (const l of this.labels){
      const show = l.always || (this.hi.length ? this.hi.includes(l.id) : false);
      v.copy(l.p).project(this.camera); const vis = show && v.z < 1;
      l.e.style.display = vis ? '' : 'none'; if (vis) l.e.style.transform = `translate(${(v.x*.5+.5)*w}px, ${(-v.y*.5+.5)*h}px) translate(-50%, -50%)`;
    }
  }
}
