/* Enkel, felles 3D-visning for fysiologileksjonene (lungene, nyrene og senere flere).
   Leser en liten pakke laget med tools/fys_pakk.py (organer fra Z-Anatomy, CC BY-SA 4.0).
   Bevegelse (som pusten) legges inn av leksjonen som en GLSL-funksjon organMove(p, kind),
   som får de samme felles tallene (uniforms) hver bilde. */
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

export const KIND_ID = {lunge:1, luftror:2, diafragma:3, nyre:4, urinvei:5, blaere:6, bein:7, hjerte:8, arterie:9, vene:10, lungearterie:11};
const KIND = {
  lunge:   {c1:'#c97570', c2:'#a35c63', c3:'#4e3a44', cav:'#7c4d52', fat:.5, rough:.5, spots:.55},
  luftror: {c1:'#ead9c6', c2:'#d8c3ac', c3:'#b48f80', cav:'#a07f6c', fat:.4, rough:.38, rings:1},
  diafragma:{c1:'#8a2e25', c2:'#9b3a2e', c3:'#5a1712', cav:'#5d211b', fat:.4, rough:.42},
  nyre:    {c1:'#8f3627', c2:'#76291d', c3:'#4e1710', cav:'#e0bf6a', fat:.25, rough:.26},
  urinvei: {c1:'#e6d3b4', c2:'#d4bc98', c3:'#b07f6a', cav:'#a68c6c', fat:.3, rough:.32},
  blaere:  {c1:'#dcaa98', c2:'#c99282', c3:'#8f2f3a', cav:'#9a6a5c', fat:.35, rough:.32},
  hjerte:  {c1:'#7a2620', c2:'#8f3228', c3:'#4e1410', cav:'#e0b95a', fat:.85, rough:.42},
  arterie: {c1:'#b8261f', c2:'#a01d18', c3:'#7a120f', cav:'#6d1410', fat:.2, rough:.3},
  vene:    {c1:'#3f52a0', c2:'#35468c', c3:'#26306a', cav:'#252f62', fat:.2, rough:.32},
  lungearterie:{c1:'#4664b2', c2:'#3a559e', c3:'#26306a', cav:'#2a3770', fat:.2, rough:.3},
  bein:    {c1:'#ece3cc', c2:'#ddd0b2', c3:'#b9a982', cav:'#a8946c', fat:.3, rough:.6},
};
const FRAG = `
varying float vCav; varying vec3 vObj;
uniform vec3 uC1, uC2, uC3, uCavC; uniform float uFat, uSpots, uRings, uHi, uDim;
float h3(vec3 p){ p = fract(p*.3183099+.1); p *= 17.0; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
float vn(vec3 x){ vec3 i = floor(x), f = fract(x); f = f*f*(3.0-2.0*f);
  return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x), mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),
             mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x), mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z); }
float fbm(vec3 p){ return vn(p)*.55 + vn(p*2.03+3.1)*.3 + vn(p*4.1+7.7)*.15; }
vec3 tissue(vec3 p){
  vec3 c = mix(uC1, uC2, smoothstep(.3,.85,fbm(p*55.0)) * .6);
  c *= mix(.92, 1.06, vn(p*420.0));
  if (uSpots > 0.0){ float s = smoothstep(.72, .86, vn(p*160.0 + fbm(p*40.0)*2.0));      // lungevevets små lapper og prikker
    c = mix(c, uC3, s * uSpots * .55); c *= mix(1.0, .9, smoothstep(.4,.6, vn(p*70.0)) * uSpots); }
  if (uRings > 0.0) c *= mix(.82, 1.05, smoothstep(-.3, .8, sin(p.y*1600.0)));          // bruskringer i luftrøret
  return c;
}`;
function material(kind, shared, moveGLSL){
  const k = KIND[kind] || KIND.hjerte, bone = kind === 'bein';
  const m = new THREE.MeshStandardMaterial({color:'#fff', roughness:k.rough, metalness:0, side:THREE.DoubleSide,
    transparent:bone, opacity:bone ? .13 : 1, depthWrite:!bone});
  const own = {uC1:{value:new THREE.Color(k.c1)}, uC2:{value:new THREE.Color(k.c2)}, uC3:{value:new THREE.Color(k.c3)}, uCavC:{value:new THREE.Color(k.cav)},
    uFat:{value:k.fat}, uSpots:{value:k.spots || 0}, uRings:{value:k.rings || 0}, uHi:{value:0}, uDim:{value:0}, uKind:{value:KIND_ID[kind] || 0}};
  m.userData.u = own;
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, shared, own);
    const decl = Object.keys(shared).map(n => `uniform ${shared[n].value?.isVector3 ? 'vec3' : 'float'} ${n};`).join('\n');
    sh.vertexShader = sh.vertexShader.replace('#include <common>', `#include <common>\nattribute float cav; varying float vCav; varying vec3 vObj; uniform float uKind;\n${decl}\n${moveGLSL || 'vec3 organMove(vec3 p, float k){ return p; }'}`)
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nvCav = cav; vObj = position; transformed = organMove(position, uKind);');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\n' + FRAG)
      .replace('#include <color_fragment>', `#include <color_fragment>
        vec3 tc = tissue(vObj); tc = mix(tc, uCavC, smoothstep(.15, .7, vCav) * uFat);
        if (!gl_FrontFacing) tc *= .55;
        diffuseColor.rgb *= tc; diffuseColor.rgb = mix(diffuseColor.rgb, vec3(dot(diffuseColor.rgb, vec3(.3,.59,.11))) * .6, uDim * .7);
        diffuseColor.a *= 1.0 - uDim * .55;`)
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
        { float ndv = clamp(dot(normal, normalize(vViewPosition)), 0.0, 1.0);
          totalEmissiveRadiance += uHi * (diffuseColor.rgb * .4 + vec3(1.0, .8, .35) * pow(1.0 - ndv, 2.0) * .5); }`);
  };
  m.customProgramCacheKey = () => 'organ3d-v1-' + kind;
  return m;
}
async function loadBin(url){
  const u8 = new Uint8Array(await (await fetch(url)).arrayBuffer());
  if (u8[0] !== 0x1f || u8[1] !== 0x8b) return u8.buffer;
  return new Response(new Blob([u8]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
}
function geometry(buf, g){
  const q = new Uint16Array(buf, g.p, g.v*3), pos = new Float32Array(g.v*3);
  for (let i = 0; i < g.v*3; i++){ const k = i % 3; pos[i] = g.mn[k] + q[i]/65535*(g.mx[k]-g.mn[k]); }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  geo.setIndex(new THREE.BufferAttribute((g.i32 ? new Uint32Array(buf, g.i, g.n) : new Uint16Array(buf, g.i, g.n)).slice(), 1));
  geo.setAttribute('cav', new THREE.BufferAttribute(new Int8Array(buf, g.c, g.v).slice(), 1, true));
  geo.computeVertexNormals(); geo.computeBoundingBox(); return geo;
}

export class Organ3D {
  constructor(host, {pack, moveGLSL = '', uniforms = {}, labels = {}, view = [0, .05, 1], dist = .5, onFrame} = {}){
    Object.assign(this, {host, labelsDef:labels, viewDir:new THREE.Vector3(...view).normalize(), dist, onFrame, hi:[], ready:false});
    const r = this.renderer = new THREE.WebGLRenderer({antialias:true});
    r.setPixelRatio(Math.min(devicePixelRatio, 2)); r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.1;
    host.prepend(r.domElement); r.domElement.style.cssText = 'position:absolute;inset:0;display:block;width:100%;height:100%;touch-action:none;cursor:grab';
    const s = this.scene = new THREE.Scene(); s.background = new THREE.Color('#10161f');
    s.environment = new THREE.PMREMGenerator(r).fromScene(new RoomEnvironment(), .04).texture; s.environmentIntensity = .55;
    s.add(new THREE.HemisphereLight('#fff4ea', '#2a2226', .9));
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
    const [data, buf] = await Promise.all([fetch(pack + '.json').then(r => r.json()), loadBin(pack + '.bin')]);
    this.L = data.land; this.center = new THREE.Vector3(...(data.land.center || [0, 1, 0]));
    this.parts = new Map();
    for (const p of data.parts){
      const mesh = new THREE.Mesh(geometry(buf, p.geo), material(p.kind, this.u, moveGLSL)); mesh.frustumCulled = false;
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
