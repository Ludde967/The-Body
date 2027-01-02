/* Matens reise: en styrt 3D-animasjon fra munnen til endetarmen. Modellen og veien kommer fra dybde/mage.json (ekstra.vei), visningen fra dybde/motor.js.
   Maten tegnes som mange små klumper som følger veien. Tarmen buler ut der maten er, og snører seg sammen bak den. */
import * as THREE from 'three';
import { side } from './motor.js?v=2dba5ec8';

const STEG = [
  {id:'munn', navn:'Munnen', la:'Cavitas oris', fra:'munn', til:.55, tid:'Under ett minutt', vis:['munn'], kam:{d:.3, v:[1, .18, .75], opp:0}, mat:'Brødskive med ost og en tomat',
    tekst:'Tennene knuser maten, og tungen blander den med spytt til en glatt klump, en bolus. Den skyves bakover mot svelget.',
    enzym:[['Amylase i spyttet', 'deler stivelse i kortere sukkerkjeder'], ['Lipase fra tungen', 'begynner så vidt på fettet']], opp:'Nesten ingenting. Noen medisiner, som nitroglyserin, tas opp under tungen.', mikro:['tunge', 'Tungen'], lenke:['Se munnen nøye', 'munnen.html']},
  {id:'svelg', navn:'Svelget', la:'Pharynx', fra:'svelg', til:.6, tid:'Omtrent ett sekund', vis:['svelget', 'munn'], kam:{d:.3, v:[1, .1, .5]}, mat:'En fuktig klump',
    tekst:'Den bløte ganen stenger mot nesen, strupehodet løftes, og strupelokket legger seg over luftveien. Du slutter å puste akkurat når du svelger.',
    enzym:[], opp:'Ingenting.', klinikk:'Etter et hjerneslag kan svelgerefleksen svikte. Da kan mat havne i lungene og gi lungebetennelse.', lenke:['Se strupelokket', 'munnen.html#strupelokket']},
  {id:'spiseror', navn:'Spiserøret', la:'Oesophagus', fra:'spiseror', til:.55, tid:'5 til 10 sekunder', vis:['spiseroret'], kam:{d:.42, v:[.75, .08, 1]}, mat:'En fuktig klump',
    tekst:'Ringmuskelen snører seg sammen bak maten og skyver den nedover. Bølgen heter peristaltikk og virker selv om du står på hodet.',
    enzym:[], opp:'Ingenting.', mikro:['spiseror', 'Spiserøret'], klinikk:'Lukkemuskelen nederst hindrer syre i å gå opp. Er den slapp, får du halsbrann.'},
  {id:'magesekk', kort:'Mage', navn:'Magesekken', la:'Gaster', fra:'magesekk', til:.5, tid:'2 til 5 timer', vis:['cardia', 'fundus', 'corpus', 'antrum', 'pylorus'], kam:{d:.33, v:[.15, .08, 1]}, mat:'En sur grøt, chymus',
    tekst:'Syren dreper mikrober og folder ut proteinene. Musklene elter maten til grøt, og portneren slipper ut en liten slump om gangen.',
    enzym:[['Saltsyre', 'pH 1,5 til 3,5, slår på pepsin'], ['Pepsin', 'deler protein i kortere biter'], ['Intrinsic factor', 'trengs for å ta opp B12 senere']], opp:'Litt alkohol og noen medisiner, for eksempel acetylsalisylsyre.', mikro:['magesekk', 'Magesekken'], lenke:['Se mageveggen nært', 'fordoyelsen.html#vegg'], strom:{farge:'#f4e9a0', til:'mat', fra:'vegg'}},
  {id:'duodenum', kort:'Duodenum', navn:'Tolvfingertarmen', la:'Duodenum', fra:'duodenum', til:.45, tid:'Under en time', vis:['duodenum', 'gallegangen', 'galleblaeren', 'bukspyttgangen', 'pancreas-hode', 'pancreas-kropp', 'pancreas-hale'], kam:{d:.3, v:[.1, .05, 1]}, mat:'Grøt blandet med galle og bukspytt',
    tekst:'Fett i grøten får galleblæren til å klemme ut galle, som deler fettet i små dråper. Bukspyttet nøytraliserer syren og kommer med de sterkeste enzymene.',
    enzym:[['Bukspyttlipase', 'deler fett i fettsyrer og monoglyserider'], ['Bukspyttamylase', 'deler stivelse i små sukkerarter'], ['Trypsin og kymotrypsin', 'deler protein i korte biter'], ['Galle', 'ikke et enzym, men gjør fettet til små dråper']], opp:'Jern og kalsium.', mikro:['duodenum', 'Tolvfingertarmen'], klinikk:'Hormonene sekretin og CCK styrer bukspyttet og gallen.', strom:{farge:'#8fb84f', til:'mat', fra:'ganger'}},
  {id:'jejunum', kort:'Jejunum', navn:'Øvre del av tynntarmen', la:'Jejunum', fra:'jejunum', til:.5, tid:'1 til 2 timer', vis:['jejunum'], kam:{d:.34, v:[.08, .05, 1]}, mat:'Tynn suppe av sukker, aminosyrer og fettsyrer',
    tekst:'Enzymer på tottene gjør de siste kuttene, og næringen går rett gjennom veggen. Sukker og aminosyrer går med blodet til leveren. Fettet går med lymfen.',
    enzym:[['Maltase, sukrase og laktase', 'deler sukker i enkle sukkerarter'], ['Peptidaser', 'deler de siste bitene protein i aminosyrer']], opp:'Det meste av sukker, protein, fett og vitaminer, og omtrent 80 prosent av vannet i hele tynntarmen.', mikro:['tynntarm', 'Tynntarmen'], klinikk:'Mangler du laktase, blir melkesukkeret liggende og gir luft og løs mage (laktoseintoleranse).', lenke:['Se tarmtottene nært', 'fordoyelsen.html#totter'], strom:{farger:['#f6c04a', '#e8705a', '#f4ecc8'], til:'ut'}},
  {id:'ileum', kort:'Ileum', navn:'Nedre del av tynntarmen', la:'Ileum', fra:'ileum', til:.55, tid:'2 til 3 timer', vis:['ileum'], kam:{d:.34, v:[.05, .05, 1]}, mat:'Mest vann, fiber og rester',
    tekst:'Det som er igjen av næring, tas opp her. Gallesaltene hentes tilbake til leveren og brukes om igjen flere ganger hver dag.',
    enzym:[], opp:'Vitamin B12 (sammen med intrinsic factor) og gallesalter.', klinikk:'Er den siste delen av ileum syk eller fjernet, kan man få B12-mangel og diaré.', strom:{farger:['#e86a9a', '#8fb84f'], til:'ut'}},
  {id:'caecum', kort:'Blindtarm', navn:'Blindtarmen og oppadstigende tykktarm', la:'Caecum et colon ascendens', fra:'caecum', til:.5, tid:'Flere timer', vis:['caecum', 'colon-ascendens', 'appendix'], kam:{d:.34, v:[-.25, .05, 1]}, mat:'Flytende rester med fiber',
    tekst:'En klaff slipper restene inn i tykktarmen. Her bor billioner av bakterier. De bryter ned fiber og lager vitamin K, korte fettsyrer og gass.',
    enzym:[['Bakterienes enzymer', 'bryter ned fiber som vi ikke klarer selv']], opp:'Vann, salter, korte fettsyrer og vitamin K.', mikro:['tykktarm', 'Tykktarmen'], strom:{farger:['#6fc0ee'], til:'ut'}},
  {id:'colon', kort:'Tykktarm', navn:'Tykktarmen', la:'Colon', fra:'colon', til:1.1, tid:'12 til 48 timer', vis:['colon-transversum', 'colon-descendens'], kam:{d:.5, v:[.12, .05, 1]}, mat:'En stadig fastere masse',
    tekst:'Tykktarmen suger opp vann, og innholdet blir fastere. Et par ganger i døgnet skyver store bølger det videre, ofte rett etter et måltid.',
    enzym:[], opp:'Vann og salter, omtrent én liter i døgnet.', klinikk:'Går det for fort, får du diaré. Går det for sakte, får du forstoppelse.', strom:{farger:['#6fc0ee'], til:'ut'}},
  {id:'sigmoideum', kort:'S-tarm', navn:'S-tarmen', la:'Colon sigmoideum', fra:'sigmoideum', til:.5, tid:'Lagres i timer til dager', vis:['sigmoideum', 'colon-descendens'], kam:{d:.3, v:[.35, .1, 1]}, mat:'Ferdig formet avføring',
    tekst:'Her venter avføringen. Den er tre firedeler vann. Resten er mest bakterier, fiber og døde celler. Brunfargen kommer fra nedbrutt gallefarge.',
    enzym:[], opp:'Litt vann.', klinikk:'Lys avføring betyr at gallen ikke kommer fram. Svart, tjæreaktig avføring kan bety blødning høyt oppe.'},
  {id:'rectum', kort:'Endetarm', navn:'Endetarmen og ut', la:'Rectum et canalis analis', fra:'rectum', til:.95, tid:'24 til 72 timer etter måltidet', vis:['rectum', 'analkanalen'], kam:{d:.27, v:[.9, .08, .6]}, mat:'Avføring',
    tekst:'Når endetarmen fylles, strekkes veggen, og du kjenner trang. Den indre lukkemuskelen slapper av av seg selv. Den ytre bestemmer du over.',
    enzym:[], opp:'Ingenting, men medisiner som stikkpiller tas opp her.', klinikk:'Nervene er S2 til S4: «S2, 3 og 4 holder det fra gulvet».'},
];
const UTSEENDE = {                                                          // farger på klumpene, hvor mange som synes, størrelse og hvor langt de spres (meter)
  munn:{f:['#d9a24f', '#f0c65a', '#cf4a34', '#f1deb4', '#8fa548'], n:110, s:.0042, l:.03, r:.011}, svelg:{f:['#cf9a5a', '#e0b070', '#c0604a'], n:90, s:.0036, l:.02, r:.008}, spiseror:{f:['#cf9a5a', '#e0b070', '#c0604a'], n:90, s:.0036, l:.028, r:.0055},
  magesekk:{f:['#d8b878', '#caa060', '#e2c890'], n:150, s:.0048, l:.075, r:.03}, duodenum:{f:['#c8b060', '#a8a850', '#d8c078'], n:140, s:.0031, l:.07, r:.009}, jejunum:{f:['#dcc27a', '#c8a85a', '#e6d49a'], n:150, s:.0026, l:.26, r:.0068}, ileum:{f:['#c0a060', '#a88848'], n:120, s:.0026, l:.22, r:.0066},
  caecum:{f:['#a8844a', '#8f6c3a'], n:130, s:.0052, l:.1, r:.018}, colon:{f:['#7a5228', '#68431f'], n:130, s:.0056, l:.14, r:.0145}, sigmoideum:{f:['#4f2e14', '#452810'], n:120, s:.0062, l:.075, r:.0115}, rectum:{f:['#6a4220', '#5f3c1d'], n:110, s:.0062, l:.055, r:.011}};
const $ = id => document.getElementById(id), V = (...a) => new THREE.Vector3(...a), glatt = x => x*x*(3 - 2*x);

const panel = {html(i){ const s = STEG[i], r = (t, v) => v ? `<dt>${t}</dt><dd>${v}</dd>` : '';
  return `<p class="nr">Stopp ${i + 1} av ${STEG.length}</p><h1>${s.navn}</h1><p class="latin">${s.la}</p><p class="stor">${s.tekst}</p>
    <dl class="facts">${r('Tid', s.tid)}${r('Slik ser maten ut', s.mat)}${r('Tas opp her', s.opp)}</dl>
    ${s.enzym.length ? `<p class="under">Det som bryter ned maten</p><ol class="trinn">${s.enzym.map(([a, b]) => `<li><span><b>${a}:</b> ${b}</span></li>`).join('')}</ol>` : ''}
    ${s.klinikk ? `<div class="gruppe"><b>Verdt å vite</b><p>${s.klinikk}</p></div>` : ''}
    ${s.mikro ? `<a class="mikro" href="mikroskop.html#${s.mikro[0]}"><img src="bilder/mikroskop/${s.mikro[0]}-liten.webp" alt="" loading="lazy"><span>I mikroskopet: ${s.mikro[1]}</span></a>` : ''}
    ${s.lenke ? `<div class="lenker"><a href="${s.lenke[1]}">${s.lenke[0]}</a></div>` : ''}`; }};

document.body.classList.add('reise');
let i = 0, u = 0, uMal = 0, uFra = 0, t0 = 0, varig = 1, auto = false, autoT = 0, les = false, iGang = false, vei, lengde, N, ferdig = false;
const ctx = side({fil:'matens-reise.html', data:'mage', prefix:'kroppen-reise', farge:'#a5622c', ord:['del', 'deler', 'delen'], fokus:'fly', tittel:'Matens reise', latin:'Fra munn til endetarm', intro:'', felt:[], med:d => ['vei', 'kjertler', 'munn'].includes(d.region) && d.id !== 'magefolder', ryddSikt:false,
  kinds:{svelg:{farge:'#d08478'}, spiseror:{farge:'#c9746a'}, mage1:{farge:'#e39a86'}, mage2:{farge:'#e39a86'}, mage3:{farge:'#e39a86'}, mage4:{farge:'#e39a86'}, mage5:{farge:'#d07a68'}, folder:{farge:'#c9605c'}, tynn1:{farge:'#e8b07a'}, tynn2:{farge:'#e59d8f'}, tynn3:{farge:'#d9808a'}, tykk1:{farge:'#b8966a'}, tykk2:{farge:'#c9a04f'}, tykk3:{farge:'#c29a70'}, tykk4:{farge:'#d4ae84'}, tykk5:{farge:'#b07f5f'},
    ...Object.fromEntries([1, 2, 3, 4, 5, 6, 7, 8].map(n => ['lever' + n, {farge:'#a04a3a'}])), galle:{farge:'#6f9a44'}, galle2:{farge:'#8fb84f'}, pank1:{farge:'#e6c06a'}, pank2:{farge:'#e6c06a'}, pank3:{farge:'#e6c06a'}, gang:{farge:'#f4ecd0'}},
  pyntKinds:{taenia:{farge:'#eadbc8'}, tann:{farge:'#f4efe0', ru:.25, blank:.6}, tunge:{farge:'#d0746c'}, hud:{farge:'#d9a98c', ru:.7, op:.34, rand:true}, sub:{farge:'#ecd0bf'}},
  regions:[{id:'vei', navn:'Veien'}, {id:'kjertler', navn:'Kjertler'}], knapper:[], alt:'Hele kroppen', lys:[.3, 1.3, 1.6], hjem:{mot:[0, 1.17, .02], hoyde:.84, bredde:.3, fra:[.3, .05, 1]},
  hooks:{klar:start, paint:mal, bilde:ramme, velg(c, b){ if (b && ferdig) setTimeout(() => { const n = STEG.findIndex(s => s.vis.includes(b.base)); c.select(null); if (n >= 0) gaa(n); }, 0); }}});
window.__reise = {gaa:n => gaa(n), get u(){ return u; }, get i(){ return i; }, STEG, hopp(n){ gaa(n); uFra = uMal; varig = 1; t0 -= 2; ctx.paint(); }};

/* ---------- Veien og maten ---------- */
const felles = {uMat:{value:V()}, uBak:{value:V()}, uBul:{value:0}, uRad:{value:.014}};
let klump, stromM, K = [], strom = [];
function start(c){
  const p = c.data.ekstra.vei.map((a, k) => V(...a).multiplyScalar(.001).add(V(0, 0, k > 3 && k < 8 ? .009 : 0))); vei = new THREE.CatmullRomCurve3(p, false, 'centripetal'); vei.arcLengthDivisions = 3000; lengde = vei.getLength(); N = p.length;
  const L = vei.getLengths(3000), ved = k => L[Math.round(k/(N - 1)*3000)]/lengde; const st = c.data.ekstra.stopp;
  STEG.forEach((s, n) => { const a = ved(st[s.fra]), neste = STEG[n + 1], b = neste ? ved(st[neste.fra]) : 1; s.u0 = a; s.u1 = b; s.u = s.fra === 'colon' ? (a + b)/2 : a + (b - a)*Math.min(s.til, 1); if (s.fra === 'caecum') s.u = a + (b - a)*.35; });
  // Maten: små, ujevne klumper
  const g = new THREE.SphereGeometry(1, 14, 10), q = g.attributes.position; for (let k = 0; k < q.count; k++){ const v = V().fromBufferAttribute(q, k), h = 1 + .16*Math.sin(v.x*4 + v.y*3) + .12*Math.sin(v.z*5 - v.x*2); q.setXYZ(k, v.x*h, v.y*h*.86, v.z*h); } g.computeVertexNormals();
  klump = new THREE.InstancedMesh(g, new THREE.MeshStandardMaterial({roughness:.5}), 150); klump.frustumCulled = false; klump.renderOrder = 1; c.scene.add(klump);
  for (let k = 0; k < 150; k++){ const a = Math.random()*6.283, r = Math.sqrt(Math.random()); K.push({s:Math.random()*2 - 1, x:r*Math.cos(a), y:r*Math.sin(a), st:.65 + Math.random()*.7, f:Math.random(), w:Math.random()*6.28}); klump.setColorAt(k, new THREE.Color('#d9a24f')); }
  stromM = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 10, 8), new THREE.MeshStandardMaterial({roughness:.3, emissiveIntensity:.25}), 90); stromM.frustumCulled = false; c.scene.add(stromM); for (let k = 0; k < 90; k++){ strom.push({t:Math.random(), a:Math.random()*6.283, d:Math.random(), g:Math.floor(Math.random()*99)}); stromM.setColorAt(k, new THREE.Color('#ffffff')); }
  // Tarmveggen buler ut der maten er, og snører seg sammen bak den
  for (const b of c.ORG){ const m = b.mat, f0 = m.onBeforeCompile; m.onBeforeCompile = sh => { f0(sh); Object.assign(sh.uniforms, felles); sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nuniform vec3 uMat, uBak; uniform float uBul, uRad;').replace('#include <begin_vertex>', '#include <begin_vertex>\nfloat bA = distance(position, uMat), bB = distance(position, uBak); transformed += normal*uBul*(exp(-bA*bA/(uRad*uRad*3.0)) - .9*exp(-bB*bB/(uRad*uRad*2.0)));'); }; const nk = m.customProgramCacheKey; m.customProgramCacheKey = () => 'reise' + (nk ? nk.call(m) : ''); m.needsUpdate = true; }
  bygg(); ferdig = true; const h = +new URLSearchParams(location.search).get('steg'); gaa(h >= 1 && h <= STEG.length ? h - 1 : 0, true);
}
function mal(c){                                                            // dagens stopp er halvt gjennomsiktig, så maten synes, og resten er svakt
  const s = STEG[i], sett = (m, o) => { const t = o < 1; if (m.transparent !== t){ m.transparent = t; m.needsUpdate = true; } m.opacity = o; m.depthWrite = !t; };
  for (const b of c.ORG){ const paa = s.vis.includes(b.base), kj = b.region === 'kjertler'; sett(b.mat, paa ? (kj ? .55 : i > 7 ? .13 : i > 6 ? .2 : .28) : kj ? .035 : .1); b.group.renderOrder = paa ? 4 : 3; b.group.castShadow = false; }
  for (const d of c.DECOR){ const m = d.kind === 'hud' || d.region === 'munn'; d.mesh.visible = m ? i < 3 : false; if (d.kind === 'tann' || d.kind === 'tunge') sett(d.mat, i === 0 ? (d.kind === 'tann' ? .26 : .7) : .15); }
}
const f1 = new THREE.Color(), f2 = new THREE.Color(), M4 = new THREE.Matrix4(), Q4 = new THREE.Quaternion(), E3 = new THREE.Euler(), P3 = V(), T3 = V(), A3 = V(), B3 = V(), S3 = V();
function bland(){                                                          // utseendet glir over fra forrige stopp til neste
  let n = 0; while (n < STEG.length - 1 && u > STEG[n].u) n++; const b = UTSEENDE[STEG[n].id], a = UTSEENDE[STEG[Math.max(0, n - 1)].id], k = n ? glatt(Math.min(1, Math.max(0, (u - STEG[n - 1].u)/(STEG[n].u - STEG[n - 1].u)))) : 1, x = (p, q) => p + (q - p)*k;
  return {a, b, k, n:x(a.n, b.n), s:x(a.s, b.s), l:x(a.l, b.l), r:x(a.r, b.r)};
}
function punkt(w){ w = Math.min(.9999, Math.max(.0001, w)); vei.getPointAt(w, P3); vei.getTangentAt(w, T3); A3.set(0, 0, 1).addScaledVector(T3, -T3.z); if (A3.lengthSq() < .02) A3.set(1, 0, 0).addScaledVector(T3, -T3.x); A3.normalize(); B3.crossVectors(T3, A3); return P3; }
function ramme(c, now){
  if (!klump) return false; const s = STEG[i], gaar = now - t0 < varig; if (t0){ const k = Math.min(1, (now - t0)/varig); u = uFra + (uMal - uFra)*(k < .5 ? 2*k*k : 1 - (-2*k + 2)**2/2); }
  const B = bland(), t = now/1000, elt = s.id === 'magesekk' ? 1 : .35;
  for (let k = 0; k < 150; k++){ const o = K[k], syn = k < B.n ? 1 : 0; punkt(u + o.s*B.l/2/lengde + Math.sin(t*.5*elt + o.w)*.0012*elt*(B.l/.05)/lengde*.4);
    const a = Math.sin(t*elt + o.w)*.35, x = o.x*Math.cos(a) - o.y*Math.sin(a), y = o.x*Math.sin(a) + o.y*Math.cos(a), e = Math.sqrt(Math.max(.05, 1 - o.s*o.s)); P3.addScaledVector(A3, x*B.r*e).addScaledVector(B3, y*B.r*e);
    S3.setScalar(Math.max(1e-6, B.s*o.st*syn)); Q4.setFromEuler(E3.set(o.w + t*.3*elt, o.w*2, t*.2*elt)); klump.setMatrixAt(k, M4.compose(P3, Q4, S3));
    f1.set(B.a.f[Math.floor(o.f*B.a.f.length)]); f2.set(B.b.f[Math.floor(o.f*B.b.f.length)]); klump.setColorAt(k, f1.lerp(f2, B.k).multiplyScalar(.62)); }
  klump.instanceMatrix.needsUpdate = klump.instanceColor.needsUpdate = true;
  const sm = gaar ? null : s.strom; for (let k = 0; k < 90; k++){ const o = strom[k]; o.t += .0035 + o.d*.003; if (o.t > 1){ o.t = 0; o.a = Math.random()*6.283; o.d = Math.random(); } let st = 0;
    if (sm){ st = .0021*Math.sin(Math.PI*o.t);
      if (sm.til === 'ut'){ punkt(u + (o.d - .5)*B.l/lengde); const r = B.r*.6 + .03*o.t; P3.addScaledVector(A3, Math.cos(o.a)*r).addScaledVector(B3, Math.sin(o.a)*r); P3.y += .025*o.t*o.t; f1.set(sm.farger[o.g % sm.farger.length]); }
      else if (sm.fra === 'ganger'){ const g = o.g % 2 ? c.data.ekstra.pankreas : c.data.ekstra.galle, w = Math.min(.999, o.t)*(g.length - 1), j = Math.floor(w), fr = w - j; P3.set(...g[j]).lerp(T3.set(...g[j + 1]), fr).multiplyScalar(.001); f1.set(o.g % 2 ? '#f4ecd0' : '#a6d050'); st = .0024; }
      else { punkt(u + (o.d - .5)*B.l/lengde); const r = .036*(1 - o.t*.8); P3.addScaledVector(A3, Math.cos(o.a)*r).addScaledVector(B3, Math.sin(o.a)*r); f1.set(sm.farge); st *= .8; } stromM.setColorAt(k, f1); }
    S3.setScalar(Math.max(1e-6, st)); Q4.identity(); stromM.setMatrixAt(k, M4.compose(P3, Q4, S3)); }
  stromM.instanceMatrix.needsUpdate = true; if (stromM.instanceColor) stromM.instanceColor.needsUpdate = true;
  punkt(u); felles.uMat.value.copy(P3); punkt(u - (B.l*.5 + .012)/lengde); felles.uBak.value.copy(P3); const smal = u > STEG[2].u0 - .002 && s.id !== 'magesekk'; felles.uRad.value = Math.max(.011, B.r*1.3); felles.uBul.value = (smal ? .0032 : .0012)*(gaar ? 1 : .6 + .4*Math.sin(t*1.6));
  if (gaar || iGang){ foelg(c, now); iGang = gaar; } else if (auto && ferdig && !les && now > autoT) { i < STEG.length - 1 ? gaa(i + 1) : stopp(); }
  return !matchMedia('(prefers-reduced-motion: reduce)').matches || gaar;
}
const malK = V(), forrige = V();
function foelg(c, now){                                                    // kameraet følger maten og svinger inn til neste utsnitt
  const k = glatt(Math.min(1, (now - t0)/varig)), s = STEG[i], kam = s.kam, d = kam.d*Math.max(1, 1.05/c.camera.aspect), fm = ramme.fra; if (!fm) return;
  punkt(u); malK.copy(P3); const sentrum = s.sent ||= (() => { const bb = new THREE.Box3(); c.ORG.filter(b => s.vis.includes(b.base) && b.region === 'vei').forEach(b => bb.union(b.boks)); const m = V(); return bb.isEmpty() ? P3.clone() : bb.getCenter(m); })(), nær = ['munn', 'svelg', 'spiseror', 'caecum', 'sigmoideum', 'rectum'].includes(s.id) ? .25 : .8;
  const e = V().lerpVectors(punkt(uMal), sentrum, nær); malK.lerp(e, k*k); forrige.lerpVectors(fm.t, malK, Math.min(1, k*3)); c.controls.target.copy(forrige);
  const r = V(...kam.v).normalize().lerp(fm.r, 1 - k).normalize(); c.camera.position.copy(forrige).addScaledVector(r, fm.d + (d - fm.d)*k);
}

/* ---------- Stoppene og knappene ---------- */
function bygg(){
  const a = document.querySelector('aside'), d = document.createElement('div'); d.id = 'reise'; d.innerHTML = '<div id="stopp" aria-live="polite"></div><div class="styr"><button class="pil" id="rForrige" aria-label="Forrige stopp">‹</button><button class="hoved" id="rNeste">Neste stopp</button><button class="pil" id="rSpill" aria-pressed="false" aria-label="Spill av hele reisen">▶</button><button class="pil" id="rLes" aria-pressed="false" aria-label="Les opp teksten">Les opp</button></div>'; a.append(d);
  const l = document.createElement('div'); l.className = 'linje'; l.setAttribute('role', 'group'); l.setAttribute('aria-label', 'Velg stopp'); l.innerHTML = STEG.map((s, n) => `<button data-n="${n}" title="${s.navn}" aria-label="${s.navn}"><i></i><span>${s.kort || s.navn.split(' ')[0]}</span></button>`).join(''); $('stage').append(l);
  l.addEventListener('click', e => { const b = e.target.closest('button'); if (b){ stopp(); gaa(+b.dataset.n); } });
  $('rForrige').onclick = () => { stopp(); gaa(Math.max(0, i - 1)); }; $('rNeste').onclick = () => { const a = auto; stopp(); gaa(i < STEG.length - 1 ? i + 1 : 0); if (a) spill(); };
  $('rSpill').onclick = () => auto ? stopp() : spill(); $('rLes').onclick = () => { const p = $('rLes').getAttribute('aria-pressed') !== 'true'; $('rLes').setAttribute('aria-pressed', p); p ? les_() : tie(); };
  addEventListener('keydown', e => { if (e.target.closest?.('input, textarea')) return; if (e.key === 'ArrowRight'){ stopp(); gaa(Math.min(STEG.length - 1, i + 1)); } if (e.key === 'ArrowLeft'){ stopp(); gaa(Math.max(0, i - 1)); } });
}
function spill(){ auto = true; $('rSpill').setAttribute('aria-pressed', 'true'); $('rSpill').textContent = '❚❚'; if (i === STEG.length - 1) gaa(0); else autoT = performance.now() + 2500; }
function stopp(){ auto = false; const b = $('rSpill'); if (b){ b.setAttribute('aria-pressed', 'false'); b.textContent = '▶'; } }
function tie(){ les = false; try { speechSynthesis.cancel(); } catch {} }
function les_(){                                                            // nettleserens norske stemme
  tie(); if (!('speechSynthesis' in window) || $('rLes').getAttribute('aria-pressed') !== 'true') return; const s = STEG[i], y = new SpeechSynthesisUtterance(`${s.navn}. ${s.tekst}`), v = speechSynthesis.getVoices().filter(v => /^(nb|no|nn)/i.test(v.lang)); y.lang = 'nb-NO'; if (v.length) y.voice = v.find(x => /natural|premium|enhanced|google/i.test(x.name)) || v[0];
  les = true; y.onend = y.onerror = () => { les = false; autoT = Math.max(autoT, performance.now() + 900); }; speechSynthesis.speak(y);
}
function gaa(n, forste){
  i = n; const s = STEG[n]; ramme.fra = {t:ctx.controls.target.clone(), r:ctx.camera.position.clone().sub(ctx.controls.target).normalize(), d:ctx.camera.position.distanceTo(ctx.controls.target)};
  uFra = forste ? Math.max(.0005, s.u0) : u; uMal = s.u; u = uFra; varig = forste ? 2600 : Math.min(8000, 2600 + Math.abs(uMal - uFra)*lengde*1500); t0 = performance.now(); iGang = true; autoT = t0 + varig + 3000 + s.tekst.length*55;
  $('stopp').innerHTML = panel.html(n); document.querySelector('aside').scrollTop = 0; $('reise').scrollTop = 0; $('rForrige').disabled = !n; $('rNeste').textContent = n < STEG.length - 1 ? 'Neste stopp' : 'Start på nytt';
  document.querySelectorAll('.linje button').forEach((b, k) => { b.toggleAttribute('aria-current', k === n); b.classList.toggle('gjort', k < n); }); ctx.paint(); les_(); history.replaceState(null, '', '?steg=' + (n + 1));
}
addEventListener('pagehide', tie);
