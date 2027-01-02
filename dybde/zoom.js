/* Zoomen fra organet og helt ned til mikroskopbildet. Lastes av motor.js først når noen starter den.
   Hele reisen er ett tall, p. Kameraet går gjennom delene i 3D fra p = 0 til n (ett steg per hele tall), vevet fyller ruten ved n, og strukturen
   i vevet er framme ved n + 1. Rull, klyp, piltaster og knapper flytter bare p, så alt kan kjøres begge veier og stoppes hvor som helst.
   Vevet ligger fast på organet: det vokser i nøyaktig samme takt som kameraet nærmer seg. Hvilke vev hver side har, står i zoomer.js. */
import * as THREE from 'three';
import { MAAL, MIDT } from './zoomer.js?v=4086a51e';

const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), klem = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), myk = (a, b, x) => { const t = klem((x - a)/(b - a)); return t*t*(3 - 2*t); };
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const BYTTE = .3;                                                          // så stor del av et steg som går med til å tone over til neste nærbilde
const ROLIG = matchMedia('(prefers-reduced-motion: reduce)').matches;
let snittP; const hentSnitt = () => snittP ||= fetch('mikroskop.json?v=1').then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }).then(d => Object.fromEntries(d.snitt.map(s => [s.id, s]))).catch(e => { snittP = null; throw e; });

const stil = document.createElement('style'); stil.textContent = `
.stage.zoomer>:not(canvas):not(.zoomlag){display:none!important}
.zoomlag{position:absolute;inset:0;z-index:6;touch-action:none;cursor:zoom-in;color:#f4efe2;user-select:none;-webkit-user-select:none;overflow:hidden}
.zoomlag.vev{cursor:grab}.zoomlag.drar{cursor:grabbing}
.stage .zoomlag canvas{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;cursor:inherit}
.zoom-topp{position:absolute;left:14px;right:14px;top:14px;display:flex;align-items:flex-start;gap:10px;pointer-events:none}
.zoom-tekst{background:rgba(13,17,20,.84);border-radius:14px;padding:12px 16px 13px;max-width:400px}
.zoom-tekst b{display:block;font-size:20px;line-height:1.2;letter-spacing:-.01em}
.zoom-tekst span{display:block;margin-top:4px;font-size:15px;line-height:1.4;color:#d9d6cc}
.zoom-topp .zk{margin-left:auto}
.zk{pointer-events:auto;flex:none;min-height:44px;min-width:44px;padding:0 16px;border:0;border-radius:12px;background:rgba(13,17,20,.84);color:#f4efe2;font:inherit;font-size:15px;font-weight:600;cursor:pointer}
.zk:hover{background:#000}.zk:disabled{opacity:.4;cursor:default}
.zk.hoved{background:var(--bone,#ebe3cd);color:#16181b}.zk.hoved:hover{background:#fff}.zk.hoved:disabled{opacity:.55}
.zoom-bunn{position:absolute;left:14px;right:14px;bottom:14px;display:flex;align-items:stretch;gap:8px;pointer-events:none}
.zoom-vei{position:relative;flex:1;display:flex;background:rgba(13,17,20,.84);border-radius:12px;padding:0 6px;pointer-events:auto;cursor:default}
.zoom-vei button{position:relative;flex:1 1 0;min-width:0;border:0;background:none;color:#b9bdbf;font:inherit;font-size:13px;line-height:1.2;padding:20px 4px 8px;min-height:54px;cursor:pointer;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.zoom-vei button:hover,.zoom-vei button[aria-current]{color:#fff}.zoom-vei button[aria-current]{font-weight:650}
.zoom-vei button::before{content:"";position:absolute;left:50%;top:7px;width:9px;height:9px;margin-left:-4.5px;border-radius:50%;background:#6d767a;z-index:1}
.zoom-vei button.nadd::before{background:#ffd84a}
.zoom-vei .spor{position:absolute;top:10.5px;height:2px;background:#4a5357}.zoom-vei .spor i{display:block;height:100%;background:#ffd84a;transform-origin:0 0}
.zoom-ring{position:absolute;left:0;top:0;border:2px solid #fff;border-radius:50%;box-shadow:0 0 0 1.5px rgba(13,17,20,.6),inset 0 0 0 1.5px rgba(13,17,20,.35);pointer-events:none}
.zoomlag .zm{position:absolute;left:0;top:0;width:30px;height:30px;margin:-15px 0 0 -15px;padding:0;border-radius:50%;border:2px solid #fff;background:#0f2126;color:#fff;font:650 14px/26px "Inter Tight",system-ui,sans-serif;text-align:center;cursor:pointer;box-shadow:0 1px 6px rgba(0,0,0,.45)}
.zm::before{content:"";position:absolute;inset:-7px;border-radius:50%}
.zoomlag .zm[aria-pressed=true]{width:46px;height:46px;margin:-23px 0 0 -23px;background:none;color:transparent;border:3px solid #ffd84a;box-shadow:0 0 0 2px #0f2126,inset 0 0 0 2px #0f2126}
.zm-navn{position:absolute;left:0;top:0;padding:5px 11px;border-radius:8px;background:#ffd84a;color:#0f2126;font-weight:650;font-size:15px;line-height:1.25;pointer-events:none;white-space:nowrap}
.zm-navn i{font:italic 400 14px "Source Serif 4",Georgia,serif;margin-left:6px}
.zoom-info ol{list-style:none;margin:12px 0 0;padding:0;border-top:1px solid var(--line)}
.zoom-info li{border-bottom:1px solid var(--line)}
.zoom-info li button{display:grid;grid-template-columns:26px minmax(0,1fr);gap:12px;width:100%;min-height:44px;text-align:left;border:0;background:none;padding:10px 4px;cursor:pointer}
.zoom-info li button:hover{background:var(--hover)}
.zoom-info .nr{width:26px;height:26px;border-radius:50%;background:var(--ink);color:#fff;font-size:13px;font-weight:650;line-height:26px;text-align:center}
.zoom-info [aria-pressed=true] .nr{background:#ffd84a;color:#0f2126}
.zoom-info small{display:block;font-size:15px;color:var(--mute);line-height:1.45}
.zoom-info .kilde{margin-top:16px;font-size:13px;color:var(--mute);overflow-wrap:anywhere}
.zoom-info .velg{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 16px}
.zoom-info .velg button{border:1px solid var(--line);background:var(--card);border-radius:10px;padding:0 14px;min-height:44px;font-size:14px;font-weight:600;cursor:pointer}
.zoom-info .velg button[aria-pressed=true]{background:var(--ink);border-color:var(--ink);color:var(--bg)}
@media(max-width:860px){.zoom-topp{left:10px;right:10px;top:10px}.zoom-bunn{left:10px;right:10px;bottom:10px;flex-wrap:wrap}.zoom-vei{flex:1 1 100%;order:-1}.zoom-bunn .zk{flex:1}.zoom-tekst{padding:9px 13px 10px}.zoom-tekst b{font-size:17px}.zoom-tekst span{font-size:14px}.zoom-vei button{font-size:12px}}
@media(max-height:500px){.zoom-tekst span{display:none}.zoom-bunn{flex-wrap:nowrap}.zoom-vei{flex:1;order:0}.zoom-bunn .zk{flex:none}}`;
document.head.append(stil);

/** Starter zoomen. z er linjen fra zoomer.js, alle er alle linjene for siden. Gir tilbake {bilde, lukk, id}. */
export function startZoom(ctx, z, alle, ferdig){
  const {S, camera, controls, stage, byId} = ctx, [id, delIder, celle, naerhet = 2.1] = z, info = document.getElementById('info'), REG = Object.fromEntries(S.regions.map(r => [r.id, r]));
  const deler = delIder.map(d => byId.get(d) || byId.get(d + '-v')), n = deler.length, fov = Math.tan(THREE.MathUtils.degToRad(camera.fov/2)), naer0 = camera.near, tilbake = document.activeElement;
  let s = null, bilder = null, feil = false, aktiv = -1, p = 0, mal = null, anim = null, W = 0, H = 0, slutt = false, valgt = -1, steg = -1, inn = null, yaw = 0, sist = 0, skittent = true, retning = 1, rort = 0;
  const pose = [], kopi = [], c0 = {x:.5, y:.5}, m0 = {x:.5, y:.5};        // c0: midten av ruten når vevet fyller den, m0: når vi er helt inne
  const stopp = [0]; for (let i = 1; i < n; i++) stopp.push(i + BYTTE); stopp.push(n, n + 1);

  /* ---------- Rammen ---------- */
  const lag = document.createElement('div'); lag.className = 'zoomlag'; lag.tabIndex = -1; lag.setAttribute('role', 'group'); lag.setAttribute('aria-label', 'Zoom fra organet til mikroskopbildet');
  lag.innerHTML = `<canvas></canvas><div class="zoom-ring"></div><div class="zoom-merker"></div><div class="zm-navn" hidden></div>
    <div class="zoom-topp"><div class="zoom-tekst" aria-live="polite"><b></b><span></span></div><button type="button" class="zk" data-z="lukk">Lukk</button></div>
    <div class="zoom-bunn"><button type="button" class="zk" data-z="ut">Lenger ut</button><div class="zoom-vei"><div class="spor"><i></i></div>${stopp.map((_, i) => `<button type="button" data-s="${i}"></button>`).join('')}</div><button type="button" class="zk hoved" data-z="inn">Nærmere</button></div>`;
  stage.append(lag); stage.classList.add('zoomer');
  const q = x => lag.querySelector(x), lerret = q('canvas'), g = lerret.getContext('2d'), ring = q('.zoom-ring'), merkelag = q('.zoom-merker'), navn = q('.zm-navn'), vei = [...lag.querySelectorAll('.zoom-vei button')], spor = q('.spor'), fyll = q('.spor i');
  const regLabel = i => REG[deler[i].region]?.alene && i ? REG[deler[i].region].navn.replace(/ nært$/, '') : deler[i].no;
  const etiketter = () => vei.forEach((b, i) => { b.textContent = b.title = i < n ? regLabel(i) : i === n ? (s && !deler.some((_, j) => regLabel(j) === s.no) ? s.no : 'Vevet') : s?.merker[valgt]?.no || celle; });
  etiketter(); spor.style.left = spor.style.right = `calc(6px + (100% - 12px)/${vei.length*2})`;

  /* ---------- Bildet ---------- */
  hentSnitt().then(async d => {
    s = d[id]; Object.assign(c0, MIDT[id] ? {x:MIDT[id][0], y:MIDT[id][1]} : {}); valgt = s.merker.findIndex(m => m.no === celle); m0.x = s.merker[valgt].x; m0.y = s.merker[valgt].y;
    const im = new Image(); im.src = `bilder/mikroskop/${id}.webp`; await im.decode(); if (slutt) return;
    const b = [im]; for (let w = s.w, h = s.h; w > 260;){ w = Math.round(w/2); h = Math.round(h/2); const k = document.createElement('canvas'); k.width = w; k.height = h; const kg = k.getContext('2d'); kg.imageSmoothingQuality = 'high'; kg.drawImage(b[b.length - 1], 0, 0, w, h); b.push(k); } // halve størrelser, så vevet ikke flimrer mens det er lite
    bilder = b; merkelag.innerHTML = s.merker.map((m, i) => `<button type="button" class="zm" data-m="${i}" aria-label="${esc(m.no)}">${i + 1}</button>`).join(''); etiketter(); grenser(); steg = -1; skittent = true;
  }).catch(e => { console.error(e); feil = true; steg = -1; skittent = true; });

  /* ---------- Kameraet ---------- */
  const strale = new THREE.Raycaster(); strale.firstHitOnly = true;
  /** Et punkt på overflaten av delen som kameraet ser rett på: helst midt i et bredt felt av den. Er delen for tynn for rutenettet, brukes punktet nærmest midten. */
  function treffpunkt(b, dir, langt){
    const pos = b.group.geometry.attributes.position, nor = b.group.geometry.attributes.normal, M = b.group.matrixWorld, sp = b.group.scale.x < 0 ? -1 : 1, N = pos.count, hopp = Math.max(1, Math.floor(N/1500)), v = V(), nn = V(), f = V(), kand = [], c = b.center;
    for (let i = 0; i < N; i += hopp){ nn.fromBufferAttribute(nor, i); nn.x *= sp; const k = nn.dot(dir); if (k < .55) continue; v.fromBufferAttribute(pos, i).applyMatrix4(M); f.copy(v).sub(c); const ned = f.dot(dir); f.addScaledVector(dir, -ned); kand.push([f.length() + (1 - k)*b.size*.2, v.clone()]); }
    kand.sort((a, x) => a[0] - x[0]);
    { const G = 15, hx = V(dir.z, 0, -dir.x), L = b.boks.getSize(V()); if (hx.lengthSq() < 1e-6) hx.set(1, 0, 0); hx.normalize(); const hy = dir.clone().cross(hx).normalize(), bx = (Math.abs(hx.x)*L.x + Math.abs(hx.y)*L.y + Math.abs(hx.z)*L.z)/2, by = (Math.abs(hy.x)*L.x + Math.abs(hy.y)*L.y + Math.abs(hy.z)*L.z)/2, tr = [], midt = b.boks.getCenter(V());
      for (let i = 0; i < G*G; i++){ const u = ((i % G + .5)/G*2 - 1)*bx, w = ((Math.floor(i/G) + .5)/G*2 - 1)*by; strale.set(v.copy(midt).addScaledVector(hx, u).addScaledVector(hy, w).addScaledVector(dir, langt + b.size), nn.copy(dir).negate()); strale.far = Infinity; const h = strale.intersectObject(b.group, false)[0]; tr.push([u, w, h?.point]); }
      const tomt = tr.filter(t => !t[2]), rang = tr.filter(t => t[2]).map(t => { const k = Math.min(bx - Math.abs(t[0]), by - Math.abs(t[1]), ...tomt.map(o => Math.hypot(o[0] - t[0], o[1] - t[1]))); return [-k + .25*Math.hypot(t[0], t[1]), t[2]]; }).sort((a, x) => a[0] - x[0]);
      kand.unshift(...rang.slice(0, 40)); }
    if (!kand.length) return c.clone();
    const mot = [...ctx.ORG.filter(o => o.group.visible && !o.mat.transparent).map(o => o.group), ...ctx.DECOR.filter(o => o.mesh.visible && !o.mat.transparent).map(o => o.mesh)];
    for (let i = 0; i < Math.min(kand.length, 400); i += i < 52 ? 1 : 20){ const a = kand[i][1]; strale.set(v.copy(a).addScaledVector(dir, langt), nn.copy(dir).negate()); strale.far = langt*1.02; const h = strale.intersectObjects(mot, false)[0]; if (!h || h.object === b.group || h.distance > langt*.995) return a; }
    return kand[0][1];
  }
  function gjorKlar(i){                                                    // viser riktig nærbilde og regner ut veien kameraet skal gå
    const b = deler[i], r = REG[b.region]; aktiv = i; yaw = 0; ctx.setRegion(r?.alene ? r.id : null, false); ctx.select(b, false); ctx.select(null); ctx.zoomMal = b; steg = -1; history.replaceState(null, '', '#zoom-' + id);
    if (!pose[i]){
      const fra = b.def.fra && !r?.alene ? [b.side === 'h' ? -b.def.fra[0] : b.def.fra[0], b.def.fra[1], b.def.fra[2]] : r?.fra || S.hjem.fra || [.3, .08, 1], dir = V(...fra).normalize(), tett = S.minUtsnitt || .05; let c = b.center.clone(), d0 = Math.max(b.size*2.9, tett);
      if (i){ const bb = new THREE.Box3(); ctx.ORG.filter(o => o.region === b.region && o.group.visible && (!r?.ene || o.side !== 'h')).forEach(o => bb.union(o.boks)); if (!bb.isEmpty() && r?.alene){ c = bb.getCenter(V()); d0 = Math.max(ctx.avst(bb), tett); } }
      const d1 = Math.min(d0/6, Math.max(d0/16, b.size*.7)), a = treffpunkt(b, dir, d0);
      pose[i] = {dir, c, a, d0, d1};
    }
    camera.near = Math.min(naer0, pose[i].d1*.15); camera.updateProjectionMatrix(); ctx.ryddSikt(pose[i].a.clone().addScaledVector(pose[i].dir, pose[i].d0)); skittent = true;
  }
  const avstand = (i, f) => { const P = pose[i]; return i && f < BYTTE ? P.d0*(1 + .5*(1 - f/BYTTE)) : P.d0*(P.d1/P.d0)**klem(i ? (f - BYTTE)/(1 - BYTTE) : f); };
  const tmp = V(), opp = V(0, 1, 0);
  function stillKamera(i, f){
    const P = pose[i], d = avstand(i, f), k = Math.min(1, Math.max(0, (d - P.d1)/(P.d0 - P.d1))), dir = tmp.copy(P.dir).applyAxisAngle(opp, yaw*k);
    const t = P.c.clone().sub(P.a).multiplyScalar(k).add(P.a); return {t, p:t.clone().addScaledVector(dir, d)};
  }
  function settKamera(u){ camera.position.copy(u.p); controls.target.copy(u.t); camera.lookAt(u.t); camera.updateMatrixWorld(); }

  /* ---------- Vevet ---------- */
  const dekk = () => Math.max(W/s.w, H/s.h), helt = () => { const c = dekk(); return c*naerhet*Math.min(1, Math.max(.75, 2.2/(c*naerhet))); };
  function grenser(){ if (!s || !W) return; for (const [o, k] of [[c0, dekk()], [m0, helt()]]){ const x = Math.min(.5, W/2/(s.w*k)), y = Math.min(.5, H/2/(s.h*k)); o.x = klem(o.x, x, 1 - x); o.y = klem(o.y, y, 1 - y); } }
  /** Målestokken og midtpunktet i bildet for en p fra n til n + 1. Regnet som et kamera som går rett inn, så det fortsetter der 3D slapp. */
  function utsnitt(f){ const a = dekk(), b = helt(), k = a*(b/a)**f, w = (1/k - 1/b)/(1/a - 1/b); return {k, x:m0.x + (c0.x - m0.x)*w, y:m0.y + (c0.y - m0.y)*w}; }
  /** Med rund (radius) fylles sirkelen også utenfor kanten av bildet, med bildet speilvendt, så vevet aldri får en rett kant mens det vokser. */
  function tegnBilde(k, mx, my, px, py, rund = 0){
    const r = Math.min(2, devicePixelRatio || 1), w = s.w*k, h = s.h*k, x0 = px - mx*w, y0 = py - my*h; let i = 0; while (i < bilder.length - 1 && k*r*2**(i + 1) <= 1.01) i++; g.imageSmoothingQuality = 'high';
    if (rund){ g.save(); g.beginPath(); g.arc(px, py, rund, 0, 7); g.clip(); }
    for (let a = rund ? Math.floor((px - rund - x0)/w) : 0; a <= (rund ? Math.floor((px + rund - x0)/w) : 0); a++) for (let b = rund ? Math.floor((py - rund - y0)/h) : 0; b <= (rund ? Math.floor((py + rund - y0)/h) : 0); b++){
      if (!a && !b){ g.drawImage(bilder[i], x0, y0, w, h); continue; } g.save(); g.translate(x0 + (a + .5)*w, y0 + (b + .5)*h); g.scale(a % 2 ? -1 : 1, b % 2 ? -1 : 1); g.drawImage(bilder[i], -w/2 - .5, -h/2 - .5, w + 1, h + 1); g.restore(); }
    if (rund) g.restore();
  }
  function tegn(){
    const r = Math.min(2, devicePixelRatio || 1); g.setTransform(r, 0, 0, r, 0, 0); g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; g.clearRect(0, 0, W, H); ring.style.opacity = 0;
    const i = Math.min(n - 1, Math.floor(p)), f = p - i; let u = null;
    if (p < n && i === n - 1 && pose[i] && !inn){                          // vevet ligger på organet og vokser sammen med det
      const d = avstand(i, f), forhold = pose[i].d1/d, e = i ? klem((f - BYTTE)/(1 - BYTTE)) : f, a = pose[i].a.clone().project(camera), px = (a.x + 1)/2*W, py = (1 - a.y)/2*H, full = s ? dekk()*Math.min(s.w, s.h) : Math.max(W, H)*.8, R = Math.max(15, .46*full*forhold), synlig = bilder ? myk(.3, .66, e) : 0, apne = myk(.62, 1, e);
      if (synlig > 0){
        const Rm = R*(1 + apne*(Math.hypot(W, H)*.62/(.46*full) - 1)), rg = g.createRadialGradient(px, py, Rm*.8, px, py, Rm); tegnBilde(dekk()*forhold, c0.x, c0.y, px, py, Rm);
        g.globalCompositeOperation = 'destination-in'; rg.addColorStop(0, `rgba(0,0,0,${synlig})`); rg.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = rg; g.fillRect(0, 0, W, H);
        g.globalCompositeOperation = 'source-over';
      }
      const o = (i ? myk(.1, BYTTE, f) : 1)*(1 - myk(.45, .75, e)); ring.style.opacity = o; ring.style.width = ring.style.height = 2*R + 'px'; ring.style.transform = `translate(${px - R}px,${py - R}px)`;
    } else if (p >= n && bilder){ u = utsnitt(p - n); tegnBilde(u.k, u.x, u.y, W/2, H/2); }
    if (i && f < BYTTE && kopi[i - 1]){                                    // forrige nærbilde vokser videre mens det nye toner fram
      const t = f/BYTTE, P = pose[i - 1], v = P ? (P.d0/P.d1)**(t*.35) : 1, kk = kopi[i - 1]; g.globalAlpha = 1 - myk(0, 1, t); g.drawImage(kk, W/2 - W*v/2, H/2 - H*v/2, W*v, H*v); g.globalAlpha = 1;
    }
    // Tallene på vevet
    const vis = !!u && !anim?.skjul; merkelag.hidden = !vis; navn.hidden = !vis || valgt < 0 || p < n + .5; lag.classList.toggle('vev', !!u);
    if (vis){ s.merker.forEach((m, j) => { const b = merkelag.children[j], x = W/2 + (m.x - u.x)*s.w*u.k, y = H/2 + (m.y - u.y)*s.h*u.k; b.style.transform = `translate(${x}px,${y}px)`; b.hidden = x < 0 || y < 0 || x > W || y > H; b.setAttribute('aria-pressed', String(j === valgt && p >= n + .5));
        if (j === valgt && !navn.hidden){ if (navn.dataset.j !== String(j)){ navn.dataset.j = j; navn.innerHTML = `${esc(m.no)}<i>${esc(m.la)}</i>`; } const bw = navn.offsetWidth; navn.style.transform = `translate(${klem(x - bw/2, 8, Math.max(8, W - bw - 8))}px,${y + 32}px)`; } }); }
    const plass = stopp.findIndex(x => p < x - 1e-4), j = plass < 0 ? stopp.length - 1 : Math.max(0, plass - 1), frak = plass < 0 ? 0 : (p - stopp[j])/(stopp[plass] - stopp[j]); fyll.style.transform = `scaleX(${(j + frak)/(stopp.length - 1)})`;
    const na = frak > .5 ? j + 1 : j; if (na !== steg) tekster(na);
  }

  /* ---------- Tekstene ---------- */
  const setning = t => { const m = /^.*?[.!?](?=\s+[A-ZÆØÅ«]|$)/s.exec(t || ''); return m ? m[0] : t || ''; };
  function tekster(i){
    steg = i; vei.forEach((b, j) => { b.classList.toggle('nadd', j <= i); j === i ? b.setAttribute('aria-current', 'step') : b.removeAttribute('aria-current'); });
    q('[data-z=ut]').disabled = i === 0; q('[data-z=inn]').disabled = i === stopp.length - 1;
    const m = s?.merker[valgt], d = deler[i], [t, x] = i < n ? [regLabel(i), setning(d.def.f)] : !s ? ['Vevet', feil ? 'Mikroskopbildet kunne ikke lastes. Lukk og prøv igjen.' : 'Laster mikroskopbildet …'] : i === n || !m ? [s.no, s.kort] : [m.no, m.t];
    q('.zoom-tekst b').textContent = t; q('.zoom-tekst span').textContent = feil && i >= n - 1 ? 'Mikroskopbildet kunne ikke lastes. Lukk og prøv igjen.' : x;
    const velg = alle.length > 1 ? `<div class="velg" role="group" aria-label="Velg vev">${alle.map(a => `<button type="button" data-v="${a[0]}" aria-pressed="${a[0] === id}">${esc(alleNavn[a[0]] || a[2])}</button>`).join('')}</div>` : '', mm = MAAL[id] ? `<dl class="facts"><dt>Størrelse</dt><dd>${esc(MAAL[id])}</dd></dl>` : '';
    if (i < n) info.innerHTML = `<div class="zoom-info">${velg}<h1>${esc(d.no)}</h1><p class="latin">${esc(d.la)}</p><p>${esc(d.def.f)}</p>${d.def.x ? `<dl class="facts"><dt>Verdt å vite</dt><dd>${esc(d.def.x)}</dd></dl>` : ''}</div>`;
    else if (s){ const k = s.kilde; info.innerHTML = `<div class="zoom-info">${velg}<h1>${esc(s.no)}</h1><p class="latin">${esc(s.la)}</p><p>${esc(s.f)}</p><p><b>Kjennes igjen på:</b> ${esc(s.kjenn)}</p>${mm}
      <ol>${s.merker.map((m, j) => `<li><button type="button" data-m="${j}" aria-pressed="${j === valgt && i > n}"><span class="nr">${j + 1}</span><span><b>${esc(m.no)}</b> <span class="la">${esc(m.la)}</span><small>${esc(m.t)}</small></span></button></li>`).join('')}</ol>
      <div class="lenker"><a href="mikroskop.html#${id}">Åpne i mikroskopet og test deg selv</a></div>
      <p class="kilde">${esc(s.farging)} Bilde: <a href="${esc(k.url)}">${esc(k.tittel)}</a> av ${esc(k.av)}, <a href="${esc(k.lisensurl)}">${esc(k.lisens)}</a>. Bildet er ${k.utsnitt ? 'beskåret og ' : ''}skalert, og navnene er lagt til her.</p></div>`; }
  }
  const alleNavn = {}; if (alle.length > 1) hentSnitt().then(d => { for (const a of alle) alleNavn[a[0]] = d[a[0]].no; steg = -1; skittent = true; }).catch(() => {});

  /* ---------- Flytting ---------- */
  function til(m, {ms, skjul} = {}){ mal = null; const a = Math.abs(m - p); retning = Math.sign(m - p) || retning; if (ROLIG || a < 1e-4){ p = m; anim = null; skittent = true; return; } anim = {fra:p, til:m, t0:performance.now(), ms:ms || klem(a*2100, 700, 4200), skjul}; }
  const neste = r => { const nu = anim ? anim.til : mal ?? p, x = r > 0 ? stopp.find(x => x > nu + .02) : stopp.findLast(x => x < nu - .02); if (x !== undefined) til(x); };
  const dytt = dp => { retning = Math.sign(dp) || retning; mal = klem((anim ? p : mal ?? p) + dp, 0, n + 1); anim = null; rort = performance.now(); };
  function tilMerke(j){ valgt = j; etiketter(); const m = s.merker[j], f0 = {...m0}, t0 = performance.now(); steg = -1; skittent = true;
    if (p < n + .05){ m0.x = m.x; m0.y = m.y; grenser(); til(n + 1); return; }
    const goal = {x:m.x, y:m.y}; { const g0 = {...m0}; Object.assign(m0, goal); grenser(); Object.assign(goal, m0); Object.assign(m0, g0); } glid = {f0, goal, t0}; til(n + 1); }
  let glid = null;

  /** Kalles for hvert bilde fra løkken i motor.js. Sier fra om 3D-modellen må tegnes på nytt. */
  function bilde(now){
    const dt = sist ? Math.min(64, now - sist) : 16; sist = now; if (slutt) return false;
    if (W !== stage.clientWidth || H !== stage.clientHeight){ W = stage.clientWidth; H = stage.clientHeight; const r = Math.min(2, devicePixelRatio || 1); lerret.width = W*r; lerret.height = H*r; grenser(); skittent = true; }
    if (inn){                                                              // fra der du var, til organet
      const k = ROLIG ? 1 : klem((now - inn.t0)/900), e = k*k*(3 - 2*k), u = stillKamera(0, 0); camera.position.lerpVectors(inn.p, u.p, e); controls.target.lerpVectors(inn.t, u.t, e); camera.lookAt(controls.target); if (k >= 1){ inn = null; til(n, {ms:n*2300 + 500}); } tegn(); return true;
    }
    const for_ = p;
    if (anim){ const k = klem((now - anim.t0)/anim.ms); p = anim.fra + (anim.til - anim.fra)*(k < .5 ? 2*k*k : 1 - (2 - 2*k)**2/2); if (k >= 1){ p = anim.til; anim = null; } }
    else if (mal !== null){ p += (mal - p)*(1 - Math.exp(-dt/90)); if (Math.abs(mal - p) < 5e-4){ p = mal; mal = null; } }
    else if (rort && now - rort > 650){ rort = 0; if (p < n && !stopp.some(x => Math.abs(x - p) < .02)){ const x = stopp.find(x => Math.abs(x - p) < .2) ?? (retning > 0 ? stopp.find(x => x > p) : stopp.findLast(x => x < p)); if (x !== undefined) til(x); } } // stopper ikke midt i en overgang
    if (!bilder && p > n - .5){ p = n - .5; if (feil){ mal = anim = null; rort = 0; } else if (anim){ anim.fra = p; anim.t0 = now; anim.ms = 1200; } }   // venter på bildet
    if (glid){ const k = ROLIG ? 1 : klem((now - glid.t0)/650), e = k*k*(3 - 2*k); m0.x = glid.f0.x + (glid.goal.x - glid.f0.x)*e; m0.y = glid.f0.y + (glid.goal.y - glid.f0.y)*e; skittent = true; if (k >= 1) glid = null; }
    if (p === for_ && !skittent) return false; skittent = false;
    const i = Math.min(n - 1, Math.floor(p));
    while (aktiv < i){ settKamera(stillKamera(aktiv, 1)); ctx.tegnNaa(now); const k = kopi[aktiv] = document.createElement('canvas'), d = ctx.renderer.domElement; k.width = d.width; k.height = d.height; k.getContext('2d').drawImage(d, 0, 0); gjorKlar(aktiv + 1); }
    if (aktiv > i) gjorKlar(i);
    if (p < n || for_ < n) settKamera(stillKamera(i, klem(p - i))); tegn(); return p < n || for_ < n;
  }

  /* ---------- Hendelser ---------- */
  lag.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; e.stopPropagation(); if (b.dataset.z === 'lukk') lukk(); else if (b.dataset.z) neste(b.dataset.z === 'inn' ? 1 : -1); else if (b.dataset.s) til(stopp[+b.dataset.s]); else if (b.dataset.m && !dratt) tilMerke(+b.dataset.m); });
  const iInfo = e => { const b = e.target.closest('.zoom-info button'); if (!b) return; if (b.dataset.m){ const j = b.dataset.m; tilMerke(+j); if (innerWidth <= 860) stage.scrollIntoView({block:'start', behavior:ROLIG ? 'auto' : 'smooth'}); } else if (b.dataset.v && b.dataset.v !== id){ const ny = alle.find(a => a[0] === b.dataset.v); lukk(true); ferdig(ny); } };
  info.addEventListener('click', iInfo);
  lag.addEventListener('wheel', e => { e.preventDefault(); if (inn) return; dytt(klem(-e.deltaY*(e.deltaMode === 1 ? 20 : 1)*(e.ctrlKey ? .009 : .0016), -.25, .25)); }, {passive:false});
  const F = new Map(); let start = null, dratt = false;
  lag.addEventListener('pointerdown', e => { if (e.target.closest('.zk,.zoom-vei')) return; if (!F.size){ start = [e.clientX, e.clientY]; dratt = false; } else dratt = true; F.set(e.pointerId, [e.clientX, e.clientY]); if (!e.target.closest('.zm')) lag.setPointerCapture(e.pointerId); });
  lag.addEventListener('pointermove', e => {
    const a = F.get(e.pointerId); if (!a || inn || (!dratt && Math.hypot(e.clientX - start[0], e.clientY - start[1]) < 6)) return; dratt = true; lag.classList.add('drar');
    const pa = [...F.values()].map(x => [...x]), av = x => Math.hypot(x[0][0] - x[1][0], x[0][1] - x[1][1]) || 1; F.set(e.pointerId, [e.clientX, e.clientY]);
    if (F.size === 2) return dytt(Math.log(av([...F.values()])/av(pa))*.55);
    const dx = e.clientX - a[0], dy = e.clientY - a[1];
    if (p >= n && bilder){ const u = utsnitt(p - n); glid = null; for (const o of [c0, m0]){ o.x -= dx/(s.w*u.k); o.y -= dy/(s.h*u.k); } grenser(); } else if (p < n) yaw = klem(yaw - dx*.005, -.7, .7); skittent = true;
  });
  const slipp = e => { F.delete(e.pointerId); if (!F.size) lag.classList.remove('drar'); }; for (const h of ['pointerup', 'pointercancel']) lag.addEventListener(h, slipp);
  const tast = e => { if (e.target.closest?.('input,textarea,dialog')) return; if (e.key === 'Escape') lukk(); else if (['ArrowRight', '+', '='].includes(e.key)) neste(1); else if (['ArrowLeft', '-'].includes(e.key)) neste(-1); else return; e.preventDefault(); e.stopImmediatePropagation(); };
  addEventListener('keydown', tast, true);

  /** stille: uten å flytte kameraet tilbake, når en annen zoom eller oppgavene tar over. */
  function lukk(stille){
    if (slutt) return; slutt = true; removeEventListener('keydown', tast, true); info.removeEventListener('click', iInfo); lag.remove(); stage.classList.remove('zoomer'); camera.near = naer0; camera.updateProjectionMatrix(); controls.enabled = true; ctx.zoomMal = null;
    if (pose[0]){ if (aktiv) gjorKlar(0); ctx.zoomMal = null; settKamera(stillKamera(0, stille ? 0 : .25)); }
    camera.near = naer0; camera.updateProjectionMatrix(); ctx.ryddSikt(camera.position); if (!stille){ ferdig(null); if (tilbake?.isConnected) tilbake.focus({preventScroll:true}); }
  }
  const fraP = camera.position.clone(), fraT = controls.target.clone(); controls.enabled = false; controls.autoRotate = false; gjorKlar(0); inn = {p:fraP, t:fraT, t0:performance.now()}; tekster(0); q('[data-z=inn]').focus({preventScroll:true});
  return {bilde, lukk, id, til, hopp(v){ inn = anim = mal = null; rort = 0; p = Math.min(v, bilder ? v : n - .5); skittent = true; }, get p(){ return p; }, get rolig(){ return !anim && !inn && mal === null && !glid && !rort; }, stopp, pose};
}
