/* Felles utseende for 3D-modellene: lys, bein, brusk og tenner.
   Overflatene regnes ut i skyggeprogrammet fra punktets plass i kroppen, så de er skarpe helt inntil og trenger ingen bildefiler. */
import * as THREE from 'three';

/** Studiolys: store, myke lysflater mot mørk bakgrunn gir rolige gjenskinn i bein og vått vev. */
export function studio(renderer, scene, styrke = .55){
  const s = new THREE.Scene(), pm = new THREE.PMREMGenerator(renderer), geo = new THREE.PlaneGeometry(1, 1);
  s.background = new THREE.Color('#14161a');
  const flate = (farge, lys, x, y, z, b, h) => { const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({color: new THREE.Color(farge).multiplyScalar(lys), side: THREE.DoubleSide})); m.position.set(x, y, z); m.scale.set(b, h, 1); m.lookAt(0, 0, 0); s.add(m); };
  flate('#fff4e6', 9, -3, 4.5, 3.5, 4, 2.6); flate('#ffffff', 5, 4.5, 2, 2.5, 1.6, 4); flate('#cfdcff', 4, -3.5, 1.5, -4, 2, 4);
  flate('#ffe9d2', 1.6, 0, -4, 2, 6, 3); flate('#ffffff', 2.4, 0, 6, 0, 5, 5); flate('#59606c', 1, 0, 0, 7, 12, 6);
  scene.environment = pm.fromScene(s, .03).texture; scene.environmentIntensity = styrke;
  s.traverse(o => o.material?.dispose()); geo.dispose(); pm.dispose();
}

/* Støyen ligger ferdig regnet ut i to små 3D-teksturer. Det gir samme mønster som å regne ut tilfeldige tall for hver piksel,
   men er mange ganger raskere. uSt: de fire hjørnene (x, y) i hver rute, så to oppslag holder til alle åtte. uCe: plassen til hver celle, og et tall for den. uLi: fire uavhengige støymønstre som skjermkortet jevner ut selv,
   til farger og forskyvninger der det ikke trengs full presisjon. */
const N_ST = 32;
function stoytekstur(){
  let f = 1234567; const tall = () => { f = Math.imul(f ^ f >>> 15, f | 1); f ^= f + Math.imul(f ^ f >>> 7, f | 61); f = f + 0x6D2B79F5 | 0; return (f ^ f >>> 14) & 255; };
  const n = N_ST, L = Uint8Array.from({length: n*n*n}, tall), h = new Uint8Array(n*n*n*4), at = (x, y, z) => L[(z%n)*n*n + (y%n)*n + x%n];
  for (let z = 0, i = 0; z < n; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++, i += 4) h.set([at(x, y, z), at(x+1, y, z), at(x, y+1, z), at(x+1, y+1, z)], i);
  const lag = d => { const t = new THREE.Data3DTexture(d, n, n, n); t.format = THREE.RGBAFormat; t.type = THREE.UnsignedByteType; t.minFilter = t.magFilter = THREE.NearestFilter; t.wrapS = t.wrapT = t.wrapR = THREE.RepeatWrapping; t.unpackAlignment = 4; t.needsUpdate = true; return t; };
  const myk = d => { const t = lag(d); t.minFilter = t.magFilter = THREE.LinearFilter; return t; };
  return {uSt: {value: lag(h)}, uCe: {value: lag(Uint8Array.from({length: n*n*n*4}, tall))}, uLi: {value: myk(Uint8Array.from({length: n*n*n*4}, tall))}};
}
/** Må legges i sh.uniforms av alle skyggeprogrammer som bruker STOY. */
export const STOY_U = stoytekstur();
export const STOY = `
uniform lowp sampler3D uSt, uCe, uLi;
float h3(vec3 p){ p = fract(p*.3183099+.1); p *= 17.0; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
float vn(vec3 x){ vec3 g = floor(x), f = x - g; ivec3 i = ivec3(g); f = f*f*(3.0-2.0*f);
  vec4 c = mix(texelFetch(uSt, i & 31, 0), texelFetch(uSt, (i + ivec3(0,0,1)) & 31, 0), f.z); vec2 r = mix(c.xz, c.yw, f.x); return mix(r.x, r.y, f.y); }
vec3 vl3(vec3 x){ vec3 i = floor(x), f = x - i; return texture(uLi, (i + f*f*(3.0-2.0*f) + .5)*.03125).xyz; }
float vl(vec3 x){ return vl3(x).x; }
float fbm(vec3 p){ return vl(p)*.55 + vl(p*2.03+3.1)*.3 + vl(p*4.1+7.7)*.15; }
vec3 bumpN(vec3 pos, vec3 n, vec2 dH, float fd){
  vec3 sx = dFdx(pos), sy = dFdy(pos), r1 = cross(sy, n), r2 = cross(n, sx);
  float det = dot(sx, r1) * fd; vec3 g = sign(det) * (dH.x*r1 + dH.y*r2); return normalize(abs(det)*n - g); }`;

const BEIN = `
varying vec3 vObj; varying float vAo, vCav; uniform vec4 uAkse; uniform vec3 uMidt; uniform float uSk; float hB = 0.0, rM = 0.0;
// små hull der blodårene går inn i beinet: tettest mot endene, nesten ingen på skaftet
float hull(vec3 p, float f, float tett){ vec3 q = p*f, i = floor(q), r = fract(q) - .5; float a = h3(i+3.7);
  vec3 o = (vec3(h3(i), h3(i+11.3), h3(i+23.9)) - .5)*.5; float s = mix(.10, .27, h3(i+41.7)); return a < tett*smoothstep(.35,.75,vn(p*60.0)+.12) ? 1.0 - smoothstep(s*.3, s, length((r-o)*vec3(1.0,mix(.55,1.0,h3(i+5.1)),1.0))) : 0.0; }
vec3 bein(vec3 p0){
  vec3 p = p0*uSk; float px = length(fwidth(p));
  float t = uAkse.w > 0.0 ? dot(p0-uMidt, uAkse.xyz)/uAkse.w : 0.0, lang = step(1e-6, uAkse.w);
  float ende = mix(.22, smoothstep(.52, .92, abs(t)), lang);
  float stor = fbm(p*28.0), mid = fbm(p*130.0+4.0);
  vec3 c = mix(vec3(.70,.585,.405), vec3(.83,.745,.59), smoothstep(.28,.72,stor));      // elfenben med varme, gule partier
  c = mix(c, vec3(.60,.44,.27), smoothstep(.54,.84,mid)*(.26+.24*ende));               // brunere flekker, mest mot endene
  c = mix(c, vec3(.88,.82,.70), smoothstep(.58,.8,vn(p*46.0+9.0))*.35);
  // fine striper langs skaftet i lange bein, ellers uregelmessig korn
  vec3 q = p - uAkse.xyz*dot(p, uAkse.xyz)*.94*lang; float fs = 1.0 - smoothstep(.25,.9,px*950.0);
  float s = vn(q*950.0)*.6 + vn(q*2100.0)*.4; c *= mix(1.0, mix(.90,1.05,s), fs*mix(.55,1.0,lang)); hB += (s-.5)*.045*fs;
  float f1 = 1.0 - smoothstep(.2,.7,px*620.0), h = 0.0;
  if (f1 > 0.0) h = hull(p, 620.0, .05+.30*ende)*f1;
  float f2 = 1.0 - smoothstep(.2,.7,px*230.0); if (f2 > 0.0) h = max(h, hull(p+7.1, 230.0, .012+.09*ende)*f2);
  c = mix(c, vec3(.30,.18,.10), h*.72); hB -= h*.16;
  float f3 = 1.0 - smoothstep(.3,1.0,px*260.0); hB += (fbm(p*260.0)-.5)*.28*f3*(.5+.7*ende);
  float cv = vCav*2.0-1.0;
  c = mix(c, c*vec3(.70,.55,.40), smoothstep(.10,.85,cv)*.75);                          // skitt og skygge i furer
  c = mix(c, vec3(.95,.91,.82), smoothstep(.25,.95,-cv)*.35);                           // blanke, slitte kanter
  rM = (stor-.5)*.18 + smoothstep(.3,.9,cv)*.12 - smoothstep(.3,.9,-cv)*.10;
  return c;
}`;
const SKYGGE = `
  float ao = clamp(vAo*1.02, 0.0, 1.0); vec3 aoF = pow(vec3(ao), vec3(1.05,1.35,1.75));`;

/** Beinmateriale. akse: {ax, c, h} for lange bein. skala: over 1 for svært små bein (øreknoklene). */
export function beinMat(akse, skala = 1){
  const m = new THREE.MeshStandardMaterial({color: '#fff', roughness: .56});
  const u = {uAkse: {value: new THREE.Vector4(...(akse ? [...akse.ax, akse.h] : [0,0,0,0]))}, uMidt: {value: new THREE.Vector3(...(akse?.c || [0,0,0]))}, uSk: {value: skala}};
  m.userData = {tint: {value: new THREE.Color(0)}, amt: {value: 0}};
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, STOY_U, u, {uTint: m.userData.tint, uAmt: m.userData.amt});
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute float ao, cav; varying vec3 vObj; varying float vAo, vCav;')
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nvObj = position; vAo = ao; vCav = cav;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec3 uTint; uniform float uAmt;' + STOY + BEIN)
      .replace('#include <color_fragment>', `#include <color_fragment>\n${SKYGGE}
        diffuseColor.rgb = mix(bein(vObj)*mix(vec3(.10,.06,.035), vec3(1.0), aoF), uTint*mix(.35,1.0,ao), uAmt);`)
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor = clamp(roughnessFactor + rM, .25, .95);')
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
        { float hh = hB*.0011/uSk; normal = bumpN(-vViewPosition, normal, vec2(dFdx(hh), dFdy(hh)), faceDirection); }`)
      .replace('#include <aomap_fragment>', '#include <aomap_fragment>\nreflectedLight.indirectDiffuse *= mix(.35,1.0,ao); reflectedLight.indirectSpecular *= ao*ao; reflectedLight.directSpecular *= mix(.3,1.0,ao);');
  };
  m.customProgramCacheKey = () => 'bein-v3';
  return m;
}

/** Enkle flater med innebygd skygge: brusk, tenner, skiver og delene i øret. */
export function flateMat(o){
  const m = new THREE.MeshPhysicalMaterial({roughness: .4, ...o});
  m.userData = {tint: {value: new THREE.Color(0)}, amt: {value: 0}};
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, STOY_U, {uTint: m.userData.tint, uAmt: m.userData.amt});
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute float ao; varying vec3 vObj; varying float vAo;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvObj = position; vAo = ao;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vObj; varying float vAo; uniform vec3 uTint; uniform float uAmt;' + STOY)
      .replace('#include <color_fragment>', `#include <color_fragment>\n${SKYGGE}
        diffuseColor.rgb *= mix(.86,1.05,fbm(vObj*90.0)) * mix(vec3(.22,.13,.09), vec3(1.0), aoF); diffuseColor.rgb = mix(diffuseColor.rgb, uTint, uAmt);`)
      .replace('#include <aomap_fragment>', '#include <aomap_fragment>\nreflectedLight.indirectDiffuse *= mix(.4,1.0,ao); reflectedLight.indirectSpecular *= ao;');
  };
  m.customProgramCacheKey = () => 'flate-v1';
  return m;
}
export const PYNT = {
  bone: () => beinMat(), cart: () => flateMat({color: '#cfd3c6', roughness: .34, clearcoat: .35, clearcoatRoughness: .4}),
  disc: () => flateMat({color: '#cdbfa6', roughness: .5}), tooth: () => flateMat({color: '#efe7d3', roughness: .22, clearcoat: .7, clearcoatRoughness: .15}),
};

/* ---------- Organer ----------
   Hver vevstype har fire farger (grunn, flekker, årer, furer) og verdier for lapper, årer, striper og hvor vått det er.
   Mål er i meter, så en åre på 0,4 mm er like tykk på leveren som på hjernen. */
const TELEFON = matchMedia('(pointer: coarse)').matches;
const ORGAN = `
varying vec3 vObj; varying float vAo, vCav, vSec; uniform vec3 uC1, uC2, uC3, uCav; uniform vec4 uP, uQ, uR; uniform float uLite;
float hB = 0.0, rM = 0.0;
vec3 celler(vec3 p){                                                    // avstand til nærmeste og nest nærmeste celle, og et tilfeldig tall for cella
  vec3 i = floor(p), f = fract(p), o = step(.5, f) - 1.0; float d1 = 9.0, d2 = 9.0, id = 0.0;
  for (int z=0; z<2; z++) for (int y=0; y<2; y++) for (int x=0; x<2; x++){
    vec3 g = o + vec3(float(x),float(y),float(z)); vec4 t = texelFetch(uCe, ivec3(i+g) & 31, 0); vec3 r = g + (t.xyz*.72 + .14) - f; float d = dot(r,r);
    if (d < d1){ d2 = d1; d1 = d; id = t.w; } else if (d < d2) d2 = d; }
  return vec3(sqrt(d1), sqrt(d2), id); }
// årer med jevn tykkelse: avstand til en linje i støyen, målt i meter
float aare(vec3 q, float f, float bredde, float px){
  float n = vn(q) - .5, g = max(length(vec2(dFdx(n), dFdy(n)))/max(px, 1e-7), f*.35), d = abs(n)/g, w = bredde;
  return (1.0 - smoothstep(w*.55, w + px, d)) * min(1.0, w/(px*.5)); }
vec3 vev(vec3 p){
  float px = length(vec3(length(dFdx(p)), length(dFdy(p)), 0.0))*.75;
  float stor = fbm(p*38.0), mid = fbm(p*120.0+4.0);
  vec3 c = mix(uC1, uC2, smoothstep(.3,.75,stor*.65+mid*.35)*uP.z);
  c *= mix(1.0, mix(.86,1.1,vl(p*21.0+8.0)), uP.z);
  float ff = 1.0 - smoothstep(.25,.9,px*900.0), fin = vl(p*900.0)*.6 + vl(p*2100.0)*.4;
  c *= mix(1.0, mix(.86,1.1,fin), uR.z*ff); hB += (fin-.5)*.00005*uR.z*ff;
  if (uP.y > 0.0){                                                      // lunge: uregelmessige småfelt med tynne, brutte, grå skiller
    vec3 v = p + (vl3(p*90.0)-.5)*.011 + (vl3(p*330.0)-.5)*.0035;
    vec3 w = celler(v*uP.x); float gap = w.y - w.x, fd = 1.0 - smoothstep(.12,.5,px*uP.x);
    float kant = (1.0 - smoothstep(.0,.085,gap))*smoothstep(.38,.66,vl(p*70.0+3.0)*.7+vl(p*310.0)*.3);
    c *= mix(1.0, mix(.88,1.09,w.z), uP.y*fd);
    c = mix(c, uC3, kant*uP.y*fd*.62);
    c = mix(c, uC3*.55, smoothstep(.70,.80,vl(p*520.0))*smoothstep(.52,.75,vl(p*62.0+17.0))*uP.y*.6*ff);
    hB += (smoothstep(0.0,.35,gap)*.00016 - kant*.00006)*uP.y*fd;
  } else if (uP.y < 0.0){                                               // fett og kjertler: runde klumper i to størrelser
    float k = -uP.y; vec3 v = p + (vl3(p*uP.x*.6)-.5)*(1.9/uP.x);
    vec3 w = celler(v*uP.x); float fd = 1.0 - smoothstep(.15,.6,px*uP.x), hv = smoothstep(0.0,.55,w.y-w.x);
    c = mix(c, uCav, (1.0-smoothstep(0.0,.28,w.y-w.x))*.55*k*fd); c *= mix(1.0, mix(.88,1.08,w.z), k*fd);
    hB += hv*.42/uP.x*k*fd*.5;
    float f2 = 1.0 - smoothstep(.15,.6,px*uP.x*2.7);
    if (f2 > 0.0 && uLite < .5){ vec3 z = celler(v*uP.x*2.7+9.0); float g2 = z.y-z.x; hB += smoothstep(0.0,.5,g2)*.10/uP.x*k*f2; c = mix(c, uCav, (1.0-smoothstep(0.0,.25,g2))*.22*k*f2); }
  }
  if (uP.w > 0.0){                                                      // årer: noen få tydelige, mange tynne
    float f = uR.y; vec3 q = p + (vl3(p*f*1.6)-.5)*(.75/f);
    float a = aare(q*f, f, .00055*mix(.35,1.0,vl(p*f*.8+2.0)), px)*smoothstep(.40,.56,vl(p*f*.55+11.0));
    float b = aare(q*f*2.6+5.0, f*2.6, .00024, px)*smoothstep(.42,.62,vl(p*f*.9+23.0));
    float d = uLite < .5 ? aare(q*f*6.5+9.0, f*6.5, .00011, px)*smoothstep(.40,.65,vl(p*f*1.7+3.0)) : 0.0;
    c = mix(c, uC3, clamp(a*.85 + b*.6 + d*.42, 0.0, .9)*uP.w); hB += (a*.00016 + b*.00006)*uP.w;
  }
  if (uR.x > 0.0){                                                      // striper: lillehjernens folder, luftrørets ringer, muskelbunter
    float f = uQ.w, fd = 1.0 - smoothstep(.15,.5,px*f/6.28), s = smoothstep(-.35,.8,sin(p.y*f + fbm(p*44.0)*3.2 + p.x*f*.15));
    c = mix(c, uCav, (1.0-s)*.55*uR.x*fd); hB += s*1.5/f*uR.x*fd;
  } else if (uR.x < 0.0){                                               // muskel: tynne fibre som følger en bølget retning
    vec3 r = normalize(vec3(.45,.75,.35) + (vl3(p*16.0)-.5)*1.5), t = p - r*dot(p,r)*.92;
    float f1 = 1.0 - smoothstep(.2,.8,px*650.0), s = vl(t*650.0)*.6 + vl(t*1500.0)*.4;
    c *= mix(1.0, mix(.74,1.2,s), -uR.x*f1); hB += (s-.5)*.00009*-uR.x*f1;
  }
  if (uQ.x > 0.0) hB += (fbm(p*170.0)-.5)*.0007*uQ.x*(1.0 - smoothstep(.2,.8,px*170.0));
  float cv = vCav*2.0-1.0;
  #ifdef DOUBLE_SIDED
  if (!gl_FrontFacing) cv = -.2;                                        // innsiden har ikke fett i furene
  #endif
  if (uQ.z > .9 && cv > -.19) cv += (stor-.42)*.95;                                  // hjertet: fettet brer seg ujevnt ut fra furene
  c = mix(c, uCav*mix(.85,1.12,mid), smoothstep(.10,.72,cv)*min(uQ.z, .92));
  c = mix(c, c*1.16+.012, smoothstep(.2,.9,-cv)*.35);
  c = mix(c, vec3(.80,.76,.67), smoothstep(.3,.7,vSec)*.85);
  rM = (fbm(p*85.0)-.5)*.22*uR.w + smoothstep(.2,.8,cv)*.10;
  return c;
}`;
const VEV = {
  //            grunn      flekker    årer       furer      [cellefrekv, lunge + / klumper -, flekker, årer] [ujevnt, ruhet, furer, stripefrekv] [striper + / fibre -, årefrekv, korn, vått]
  hjerne:      ['#cfa595', '#bd8f80', '#7c1418', '#59282a', [0,0,.6,.85],    [.10,.40,.88,0],   [0,34,.35,.8]],
  lillehjerne: ['#c79a89', '#b38473', '#7c1418', '#4f2422', [0,0,.5,.35],    [.05,.42,.7,2300], [.85,38,.3,.7]],
  hjernestamme:['#e0c8b2', '#d0b29b', '#8a1f1c', '#8a5f4e', [0,0,.5,.45],    [.10,.38,.6,0],    [0,48,.3,.8]],
  hvit:        ['#eadfca', '#dccbb0', '#a8604f', '#a98d74', [0,0,.5,.12],    [.08,.42,.5,0],    [-.25,60,.3,.6]],
  kjerne:      ['#b08a7c', '#9c7467', '#7c2a24', '#694339', [0,0,.6,.2],     [.12,.44,.5,0],    [0,70,.5,.6]],
  csf:         ['#93b9d6', '#7fa8c8', '#5c8ab5', '#567d9e', [0,0,.4,0],      [.03,.16,.4,0],    [0,0,.1,1]],
  'kjertel-rod':['#a45a45','#8a4334', '#5f1a16', '#5e2a22', [520,-.5,.5,.2], [.15,.36,.5,0],    [0,110,.5,.8]],
  kjertel:     ['#d9ab7c', '#c9905f', '#93392c', '#8f5a38', [330,-.8,.5,.3], [.15,.36,.6,0],    [0,75,.35,.8]],
  skjoldkjertel:['#92382a','#76261d', '#4e0f0e', '#4a1712', [560,-.35,.5,.5],[.10,.27,.5,0],    [0,75,.4,.9]],
  binyre:      ['#d49a45', '#bd7f33', '#8c3a22', '#8a5526', [380,-.5,.5,.3], [.15,.36,.5,0],    [0,80,.5,.8]],
  brusk:       ['#ccd4d2', '#b9c4c4', '#8c6a66', '#8a969c', [0,0,.5,.08],    [.06,.26,.4,0],    [0,60,.25,.9]],
  'brusk-elastisk':['#dfcba8','#cdb48c','#a05a48','#9a8060',[0,0,.5,.15],    [.08,.28,.4,0],    [0,60,.25,.9]],
  tunge:       ['#b9655c', '#c98d80', '#7c2422', '#6e2c29', [1150,-.65,.6,0],[.10,.40,.5,0],    [0,0,.4,.8]],
  slimhinne:   ['#bf6c62', '#a95249', '#7a1c1f', '#6e2f2c', [0,0,.55,.45],   [.12,.27,.5,0],    [0,62,.3,1]],
  hjerte:      ['#7b2a20', '#8f3a2b', '#5a1414', '#d3a95c', [0,0,.6,.3],     [.10,.33,.95,0],   [-.6,46,.35,.95]],
  klaff:       ['#e6d5b8', '#d8c09c', '#b88a6c', '#ab8a64', [0,0,.5,0],      [.05,.30,.4,0],    [-.2,0,.2,.8]],
  arterie:     ['#b03a2c', '#982a20', '#d3b089', '#5e1711', [0,0,.6,.12],    [.05,.28,.4,0],    [0,75,.3,.9]],
  vene:        ['#465089', '#38406f', '#232a52', '#252a4c', [0,0,.6,.05],    [.05,.28,.4,0],    [0,75,.3,.9]],
  lungearterie:['#4c62a0', '#3d5088', '#28315f', '#2a3560', [0,0,.6,.05],    [.05,.28,.4,0],    [0,75,.3,.9]],
  lungevene:   ['#b5443a', '#9c342b', '#6d1713', '#641a14', [0,0,.6,.05],    [.05,.28,.4,0],    [0,75,.3,.9]],
  luftror:     ['#dfccb4', '#cdb396', '#a2493f', '#a56f5e', [0,0,.5,.35],    [.06,.32,.4,1500], [.7,70,.25,.9]],
  lunge:       ['#cf938b', '#a9757a', '#3f3439', '#7c4b50', [92,.85,.75,.10],[.12,.34,.55,0],   [0,46,.7,.85]],
  diafragma:   ['#84322a', '#973f33', '#5a1512', '#571e18', [0,0,.5,.2],     [.10,.36,.5,0],    [-.9,46,.3,.8]],
  spiseror:    ['#bd7565', '#a86153', '#7a2222', '#743a31', [0,0,.5,.35],    [.12,.33,.5,0],    [-.55,60,.3,.85]],
  tymus:       ['#d9ac80', '#c78f68', '#98412f', '#97633f', [240,-.7,.5,.3], [.12,.36,.5,0],    [0,60,.3,.8]],
  mage:        ['#cf9a86', '#bb7f70', '#8a2b2c', '#87503f', [0,0,.6,.55],    [.10,.25,.5,0],    [-.3,30,.3,1]],
  tarm:        ['#d29a85', '#c07c6c', '#8e2c2c', '#93503f', [0,0,.6,.50],    [.10,.23,.6,0],    [-.15,44,.3,1]],
  kolon:       ['#c9a088', '#b18370', '#87302e', '#7a4c39', [0,0,.6,.42],    [.12,.27,.8,0],    [-.2,38,.3,.95]],
  nett:        ['#dcb468', '#c99650', '#8f2a20', '#b5813f', [88,-.55,.8,.95],[.10,.24,.55,0],   [0,24,.15,1]],
  hinne:       ['#dcb98f', '#cda074', '#98382c', '#a3774e', [230,-.45,.5,.6],[.08,.26,.4,0],    [0,34,.2,.95]],
  lever:       ['#6a2d22', '#5a2119', '#3c0f0c', '#3f150f', [0,0,.55,0],      [.05,.20,.5,0],    [0,0,.55,1]],
  galle:       ['#5f7040', '#4b5a2f', '#6a2a20', '#35401f', [0,0,.6,.4],     [.05,.19,.4,0],    [0,48,.25,1]],
  milt:        ['#63283a', '#4e1c2c', '#33101b', '#35131e', [0,0,.7,0],      [.10,.24,.5,0],    [0,0,.6,.95]],
  nyre:        ['#7f3125', '#69241b', '#46110f', '#4a1a14', [0,0,.7,.18],    [.06,.21,.5,0],    [0,75,.5,1]],
  urinvei:     ['#dcc5a4', '#cbae8a', '#9a4238', '#9c7c5a', [0,0,.5,.35],    [.06,.30,.4,0],    [-.2,75,.25,.9]],
  blaere:      ['#cc9b86', '#b67f6e', '#87302e', '#865043', [0,0,.6,.45],    [.10,.27,.5,0],    [-.35,42,.3,.95]],
  prostata:    ['#bd8468', '#a86c53', '#7e2c26', '#7a4a37', [0,0,.6,.3],     [.18,.34,.5,0],    [0,62,.4,.85]],
  testis:      ['#ddd6d2', '#c9bdbd', '#8e3b46', '#9a8a90', [0,0,.5,.4],     [.03,.22,.4,0],    [0,55,.2,1]],
  penis:       ['#c08474', '#aa6e60', '#6e3440', '#7a4a3f', [0,0,.5,.3],     [.10,.38,.5,0],    [0,50,.4,.6]],
  sulcus:      ['#5a2e2a', '#4a2422', '#3a1416', '#36171a', [0,0,.4,0],      [.05,.45,0,0],     [0,0,.2,.4]],
  taenia:      ['#dcc6a8', '#cbb08e', '#a08468', '#977c5e', [0,0,.4,0],      [.05,.30,.3,0],    [-.4,0,.2,.9]],
  livmor:      ['#cb8f82', '#b7776b', '#8c2c32', '#8a5044', [0,0,.6,.45],    [.08,.26,.5,0],    [-.2,42,.3,.95]],
  livmorhals:  ['#d3a092', '#c0877a', '#8c3436', '#945c50', [0,0,.5,.3],     [.06,.27,.5,0],    [0,55,.25,.95]],
  eggstokk:    ['#dbc6b8', '#c8ab9c', '#a05a5c', '#957a70', [420,-.3,.6,.25],[.35,.34,.6,0],    [0,60,.4,.8]],
  eggleder:    ['#cb877a', '#b57064', '#8a2830', '#8a4a40', [0,0,.5,.5],     [.10,.26,.5,0],    [-.3,70,.3,.95]],
  skjede:      ['#c07b74', '#aa645e', '#802c34', '#7c4039', [0,0,.5,.35],    [.15,.32,.6,1500], [.22,60,.3,.9]],
  baand:       ['#d2b195', '#bf9a7c', '#96503f', '#93705a', [0,0,.5,.2],     [.06,.32,.3,0],    [-.6,60,.25,.85]],
  hud:         ['#cc9c82', '#ba876c', '#96584e', '#895c48', [0,0,.4,.05],    [.12,.52,.5,0],    [0,40,.6,.2]],
  lymfeknute:  ['#b98a6a', '#a37052', '#8c3a2c', '#7d5038', [620,-.45,.5,.45],[.14,.28,.5,0],   [0,90,.35,.95]],
  lymfekar:    ['#dccfa6', '#cdbb88', '#b08a5a', '#a08a5c', [0,0,.5,.1],     [.05,.24,.4,0],    [-.25,60,.2,1]],
  muskel:      ['#8a2c24', '#9d3c30', '#5a1512', '#5a1a16', [0,0,.5,.12],    [.08,.38,.5,0],    [-1,40,.3,.85]],
  nerve:       ['#e2cf9e', '#d3bb82', '#a8604f', '#a3885a', [0,0,.5,.12],    [.06,.34,.5,0],    [-.55,60,.3,.8]],
  fett:        ['#e3bd66', '#d39f48', '#9a3a26', '#b5813f', [150,-.8,.6,.35],[.10,.26,.5,0],    [0,46,.15,1]],
  sene:        ['#ddd3bd', '#cdbf9f', '#a8806a', '#9f8e70', [0,0,.5,.06],    [.05,.28,.4,0],    [-.75,60,.25,.9]],
  labia:       ['#bd7c76', '#a8655f', '#80343c', '#7a4540', [0,0,.4,.2],     [.10,.40,.5,0],    [0,55,.4,.5]],
};
const VAATT = new Set(['csf','lunge','mage','tarm','kolon','nett','hinne','lever','galle','milt','nyre','hjerte','hjerne','livmor','blaere','slimhinne','skjoldkjertel','lymfeknute','lymfekar','muskel','fett','sene']);

/** Farger vevet om. farge: fargekode for delen, eller null for den naturlige fargen. Flekker, furer og årer følger med, så overflaten ser like ekte ut. */
function palett(u, k, farge, andel){
  const nat = k.slice(0, 4).map(c => new THREE.Color(c)), ut = [u.uC1.value, u.uC2.value, u.uC3.value, u.uCav.value];
  if (!farge) return ut.forEach((c, i) => c.copy(nat[i]));
  const f = new THREE.Color(farge).lerp(nat[0], 1 - andel);
  ut.forEach((c, i) => { for (const q of ['r', 'g', 'b']) c[q] = f[q]*Math.min(1.3, Math.max(.12, nat[i][q]/Math.max(nat[0][q], .02))); if (i === 2) c.lerp(nat[2], .45); });
}
/** Organmateriale. lite: uniform som er 1 mens bildet beveger seg (LITE i rask.js). ekstra: valg til three-materialet.
    krok: GLSL fra sider som flytter eller skjærer i organene: {navn, uniforms, vert, flytt, frag, kast, farge, lys, innsideFarge}. */
export function organMat(vev, lite = {value: 0}, ekstra = {}, krok = {}){
  const k = VEV[vev] || VEV.hinne, blank = VAATT.has(vev) && !TELEFON; // en tynn væskefilm gir skarpe gjenskinn over det ujevne vevet
  const m = new THREE[blank ? 'MeshPhysicalMaterial' : 'MeshStandardMaterial']({color: '#fff', roughness: blank ? k[5][1]+.16 : k[5][1], ...(blank ? {clearcoat: .55*k[6][3], clearcoatRoughness: .16} : {}), ...ekstra});
  const kr = k => krok[k] || '', u = {uC1: {value: new THREE.Color(k[0])}, uC2: {value: new THREE.Color(k[1])}, uC3: {value: new THREE.Color(k[2])}, uCav: {value: new THREE.Color(k[3])},
    uP: {value: new THREE.Vector4(...k[4])}, uQ: {value: new THREE.Vector4(...k[5])}, uR: {value: new THREE.Vector4(...k[6])}};
  if (krok.utenFett) u.uQ.value.z = 0;
  Object.assign(m.userData, {tint: {value: new THREE.Color(0)}, amt: {value: 0}, palett: (farge, andel = .85) => palett(u, k, farge, andel)});
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, STOY_U, u, {uTint: m.userData.tint, uAmt: m.userData.amt, uLite: lite}, krok.uniforms);
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute float ao, cav, sec; varying vec3 vObj; varying float vAo, vCav, vSec;\n' + kr('vert'))
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nvObj = position; vAo = ao; vCav = cav; vSec = sec;\n' + kr('flytt'));
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec3 uTint; uniform float uAmt;' + STOY + ORGAN + kr('frag'))
      .replace('#include <clipping_planes_fragment>', '#include <clipping_planes_fragment>\n' + kr('kast'))
      .replace('#include <color_fragment>', `#include <color_fragment>
        float ao = clamp(vAo*1.02, 0.0, 1.0); vec3 aoF = pow(vec3(ao), vec3(.85,1.35,1.45)); // rødt lys går lengst i vev, så skyggene blir varme
        vec3 tc = vev(vObj)*mix(vec3(.17,.05,.045), vec3(1.0), aoF);
        ${kr('farge')}
        diffuseColor.rgb = mix(tc, uTint*mix(.35,1.0,ao), uAmt);`)
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor = clamp(roughnessFactor + rM, .14, .95);')
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
        normal = bumpN(-vViewPosition, normal, vec2(dFdx(hB), dFdy(hB)), faceDirection);`)
      .replace('#include <clearcoat_normal_fragment_maps>', `#include <clearcoat_normal_fragment_maps>
        #ifdef USE_CLEARCOAT
          clearcoatNormal = normalize(mix(clearcoatNormal, normal, .28));
        #endif`)
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
        { float ndv = clamp(dot(normal, normalize(vViewPosition)), 0.0, 1.0); totalEmissiveRadiance += diffuseColor.rgb*vec3(1.0,.55,.45)*pow(1.0-ndv, 2.5)*.16*ao*(1.0-uAmt); }
        ${kr('lys')}`)
      .replace('#include <aomap_fragment>', `#include <aomap_fragment>
        reflectedLight.indirectDiffuse *= mix(.35,1.0,ao); reflectedLight.indirectSpecular *= ao*ao; reflectedLight.directSpecular *= mix(.25,1.0,ao);
        #ifdef USE_CLEARCOAT
          clearcoatSpecularIndirect *= ao*ao; clearcoatSpecularDirect *= mix(.25,1.0,ao);
        #endif`);
  };
  m.customProgramCacheKey = () => 'organ-v6' + (blank ? 'b' : '') + kr('navn');
  return m;
}

/** Muskler med fibre i den retningen de går i kroppen (fx, fy, fz) og hvite sener (sec). Brukes av den samlede kroppen. */
export function muskelMat(lite = {value: 0}){
  const m = new THREE.MeshStandardMaterial({color: '#fff', roughness: .46});
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, STOY_U); sh.uniforms.uLite = lite;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute float ao, sec, fx, fy, fz, tverr; varying vec3 vObj, vFib; varying float vAo, vSec, vTv;')
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nvObj = position; vAo = ao; vSec = sec; vTv = tverr; vFib = (vec3(fx, fy, fz)*255.0 - 127.0)/127.0;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vObj, vFib; varying float vAo, vSec, vTv; uniform float uLite; float hB = 0.0, senev = 0.0;' + STOY)
      .replace('#include <color_fragment>', `#include <color_fragment>
        float ao = clamp(vAo*1.02, 0.0, 1.0), px = max(length(fwidth(vObj))*.5, fwidth(vTv)); float langs = dot(vObj, normalize(vFib + vec3(1e-4))); senev = smoothstep(.25, .75, vSec);
        float s = 0.0, w = 0.0;
        for (int k = 0; k < 4; k++){ float f = k == 0 ? 150.0 : k == 1 ? 480.0 : k == 2 ? 1050.0 : 2300.0; if (k == 3 && uLite > .5) break;
          float g = (1.0 - smoothstep(.3, 1.1, px*f))*(k == 0 ? .3 : 1.0); s += g*(vn(vec3((vTv + (vn(vObj*70.0) - .5)*.0005)*f, langs*f*.03, float(k)*7.0)) - .5); w += g; }
        s = s/pow(max(w, .8), .7); hB = s*.00022;
        vec3 kj = mix(vec3(.17,.016,.015), vec3(.43,.075,.06), clamp(.5 + s*1.9, 0.0, 1.0))*mix(.84, 1.12, fbm(vObj*32.0));
        kj = mix(kj, vec3(.72,.46,.41), smoothstep(.06, .3, vSec)*(1.0 - senev)*.5);
        diffuseColor.rgb = mix(kj, vec3(.80,.76,.67)*(.95 + s*.3), senev)*mix(vec3(.16,.06,.05), vec3(1.0), pow(vec3(ao), vec3(.9,1.3,1.4)));`)
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor = mix(.5, .34, senev);')
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\nnormal = bumpN(-vViewPosition, normal, vec2(dFdx(hB), dFdy(hB)), faceDirection);')
      .replace('#include <aomap_fragment>', '#include <aomap_fragment>\nreflectedLight.indirectDiffuse *= mix(.4,1.0,ao); reflectedLight.indirectSpecular *= ao*ao; reflectedLight.directSpecular *= mix(.3,1.0,ao);');
  };
  m.customProgramCacheKey = () => 'muskel-v4';
  return m;
}

/* ---------- Hud ---------- */
/** Hud med porer, rødme og leppefarge. uValgt og uPek er nummeret på området som er valgt eller pekes på (-1 = ingen). */
export function hudMat(lite = {value: 0}){
  const m = new THREE.MeshPhysicalMaterial({color: '#fff', roughness: .52, specularIntensity: .75, sheen: .35, sheenRoughness: .5, sheenColor: new THREE.Color('#d98a70'), side: THREE.DoubleSide});
  const u = m.userData = {uValgt: {value: -1}, uPek: {value: -1}, uVorte: {value: new THREE.Vector4(.1026, 1.2775, .122, .0125)}, uMann: {value: 1}};
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, STOY_U, u, {uLite: lite});
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute float ao, cav, sec, reg; uniform float uValgt, uPek; varying vec3 vObj; varying vec3 vS; varying vec2 vM;')
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nvObj = position; vS = vec3(ao, cav, sec); float rg = floor(reg*255.0 + .5); vM = vec2(rg == uValgt ? 1.0 : 0.0, rg == uPek ? 1.0 : 0.0);');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vObj, vS; varying vec2 vM; uniform vec4 uVorte; uniform float uLite, uMann; float hB = 0.0, rM = 0.0;' + STOY + `
vec3 hud(vec3 p){
  float px = length(fwidth(p))*.6, flekk = fbm(p*17.0), fin = fbm(p*95.0 + 3.0), rod = vS.z;
  vec3 c = mix(vec3(.640,.392,.277), vec3(.560,.318,.215), smoothstep(.3, .75, flekk));                            // grunnfarge med rolige flekker
  c = mix(c, vec3(.66,.43,.27), smoothstep(.45,.8,vl(p*9.0+31.0))*.35);
  c = mix(c, vec3(.600,.235,.170), clamp(rod*.62 + (fin-.5)*.30, 0.0, .8));                                        // blodet skinner gjennom
  c = mix(c, vec3(.40,.34,.33), (1.0 - smoothstep(.0,.05,abs(vl(p*vec3(26.0,11.0,26.0)+5.0)-.5)))*.07*(1.0-rod));  // svake blodårer
  float f0 = 1.0 - smoothstep(.2,.8,px*900.0);
  { vec3 i = floor(p*52.0); vec4 t = texelFetch(uCe, ivec3(i) & 31, 0); float d = length(p*52.0 - i - (.3 + .4*t.xyz)), w = .012 + .05*fract(t.w*7.3);  // noen få føflekker
    c = mix(c, vec3(.27,.13,.08), (1.0 - smoothstep(w*.6, w*1.25 + px*52.0, d))*step(.72, t.w)*step(.5, vl(p*7.0+71.0))*.6); }
  float ax = abs(p.x);
  if (p.z > .05 && abs(p.y - 1.531) < .03 && ax < .034){                                                             // lepper
    float s = ax/.0262, hel = sqrt(max(1.0 - s*s, 0.0)), dy = p.y - 1.5315 + (vl(p*300.0)-.5)*.0012;
    float topp = hel*(.0062 + .0030*exp(-pow((ax-.0065)/.006, 2.0))), bunn = hel*.0118, w = .0011;
    float l = smoothstep(-bunn-w, -bunn+w, dy)*(1.0 - smoothstep(topp-w, topp+w, dy))*step(s, 1.0);
    float r = sin(p.x*2600.0 + vl(p*420.0)*5.0)*.5 + .5, fl = 1.0 - smoothstep(.2,.8,px*420.0);
    c = mix(c, mix(vec3(.47,.160,.135), vec3(.55,.215,.18), r*fl*.6+.2), l*mix(.72,.86,1.0-uMann)); hB -= (1.0-r)*.00010*l*fl; rM -= .14*l; }
  { float d = length(vec3(ax, p.yz) - uVorte.xyz)/uVorte.w + (vl(p*260.0)-.5)*.22;                                   // brystvorter
    c = mix(c, vec3(.36,.145,.105), (1.0 - smoothstep(.82, 1.12, d))*.62); }
  if (uMann > .5 && p.y > 1.45 && p.z > -.02){                                                                       // svak skjeggskygge
    float kj = smoothstep(1.472, 1.496, p.y)*(1.0 - smoothstep(1.528, 1.553, p.y + ax*-.35))*smoothstep(.0,.035,p.z);
    c *= mix(vec3(1.0), vec3(.84,.87,.91), kj*.55); }
  // porer og fine linjer
  if (f0 > 0.0){ float a = vl(p*900.0), b = vl(p*1900.0+7.0), t = vn(vec3(p.x*700.0+p.y*260.0, p.y*700.0-p.x*260.0, p.z*700.0)); hB += ((a-.5)*.6 + (b-.5)*.35 + (t-.5)*.5)*.000075*f0; c *= mix(1.0, .94 + .12*a, f0); }
  float f1 = 1.0 - smoothstep(.25,.9,px*260.0); hB += (vl(p*260.0)-.5)*.00016*f1;
  float cv = vS.y*2.0 - 1.0; c *= mix(vec3(1.0), vec3(.80,.60,.54), smoothstep(.05,.9,cv)*.8);
  rM += (fin-.5)*.14 - rod*.03; return c;
}`)
      .replace('#include <color_fragment>', `#include <color_fragment>
        float ao = clamp(vS.x*1.02, 0.0, 1.0); vec3 aoF = pow(vec3(ao), vec3(.62,1.05,1.2));
        diffuseColor.rgb = gl_FrontFacing ? hud(vObj)*mix(vec3(.28,.10,.08), vec3(1.0), aoF) : vec3(.10,.025,.02);
        { vec2 me = smoothstep(.42, .58, vM), kant = vec2(1.0) - smoothstep(.0, .5, abs(vM - .5)*2.0);
          diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.0,.34,.62), me.y*(1.0-me.x)*.42); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.95,.52,.03), me.x*.5); }`)
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor = clamp(roughnessFactor + rM, .3, .9);')
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\nnormal = bumpN(-vViewPosition, normal, vec2(dFdx(hB), dFdy(hB)), faceDirection);')
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
        { float ndv = clamp(dot(normal, normalize(vViewPosition)), 0.0, 1.0); totalEmissiveRadiance += diffuseColor.rgb*vec3(1.0,.42,.30)*(pow(1.0-ndv, 3.0)*.16 + vS.z*.035)*ao; }`) // lyset som går inn i huden og kommer rødere ut
      .replace('#include <aomap_fragment>', '#include <aomap_fragment>\nreflectedLight.indirectDiffuse *= mix(vec3(.50,.36,.33), vec3(1.0), ao); reflectedLight.indirectSpecular *= ao*ao; reflectedLight.directSpecular *= mix(.25,1.0,ao);');
  };
  m.customProgramCacheKey = () => 'hud-v1';
  return m;
}
/** Øyne, hår og negler til huden. */
export const HUDPYNT = {
  hvit: () => new THREE.MeshPhysicalMaterial({color: '#e9e0d8', roughness: .28, clearcoat: .8, clearcoatRoughness: .06}),
  linse: () => new THREE.MeshBasicMaterial({color: '#050404'}),
  hornhinne: () => new THREE.MeshPhysicalMaterial({color: '#ffffff', roughness: .03, transparent: true, opacity: .12, depthWrite: false, specularIntensity: 1, envMapIntensity: 1.6}),
  negler: () => new THREE.MeshPhysicalMaterial({color: '#d9a392', roughness: .3, clearcoat: .5, clearcoatRoughness: .2}),
  vipper: () => new THREE.MeshStandardMaterial({color: '#1c130e', roughness: .6}),
  haar: () => haarMat('#2e1d13'), bryn: () => haarMat('#35231a'),
  iris: () => { const m = new THREE.MeshStandardMaterial({color: '#fff', roughness: .5}); m.onBeforeCompile = sh => { Object.assign(sh.uniforms, STOY_U);
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vObj;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvObj = position;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vObj;' + STOY).replace('#include <color_fragment>', `#include <color_fragment>
      { vec2 q = vec2(abs(vObj.x) - .03115, vObj.y - 1.59115); float r = length(q)/.0064, a = atan(q.y, q.x), s = vn(vec3(a*14.0, r*2.2, 1.0))*.6 + vn(vec3(a*34.0, r*3.0, 5.0))*.4;
        diffuseColor.rgb = mix(vec3(.05,.10,.15), vec3(.20,.30,.35), s); diffuseColor.rgb = mix(vec3(.34,.22,.09), diffuseColor.rgb, smoothstep(.38,.62,r + (s-.5)*.2)); diffuseColor.rgb *= 1.0 - smoothstep(.82,1.0,r)*.8; }`); };
    m.customProgramCacheKey = () => 'iris-v1'; return m; },
};
function haarMat(farge){
  const m = new THREE.MeshStandardMaterial({color: farge, roughness: .5, side: THREE.DoubleSide});
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, STOY_U);
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute float ao; varying vec3 vObj; varying float vAo;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvObj = position; vAo = ao;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vObj; varying float vAo;' + STOY).replace('#include <color_fragment>', '#include <color_fragment>\ndiffuseColor.rgb *= mix(.55, 1.6, vl(vObj*vec3(420.0,90.0,420.0)))*mix(.25, 1.0, vAo);'); };
  m.customProgramCacheKey = () => 'haar-v1'; return m;
}
