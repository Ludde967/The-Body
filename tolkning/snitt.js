/* Snittviseren for CT og MR: bla gjennom ekte snitt med musehjul, dra, piltaster eller stripen til høyre.
   Bildene ligger tolv og tolv i ark (tolkning/snitt/*.webp) og hentes når du nærmer deg dem.
   CT har en maske med tallet til organet i hvert punkt, så navnet vises der du peker. MR har faste punkter. */
import { el, $ } from './kjerne.js?v=733d99b5';
let info = null;
export const hentInfo = () => info ||= fetch('tolkning/snitt/snitt.json').then(r => r.json());
const ark = new Map();
const hentArk = f => { if (!ark.has(f)) ark.set(f, new Promise((ok, nei) => { const i = new Image(); i.onload = () => ok(i); i.onerror = nei; i.src = 'tolkning/snitt/' + f; })); return ark.get(f); };
const LAG = {bloddeler:'Bløtdeler', lunge:'Lunge', bein:'Bein', T1:'T1', T2:'T2', FLAIR:'FLAIR', DWI:'Diffusjon'};

export async function snittviser(navn, {lag, snitt, uthev = null, punkter = null, knapper = true} = {}){
  const M = (await hentInfo())[navn], lagN = Object.keys(M.lag);
  const v = el(`<div class="scene snitt" tabindex="0" role="group" aria-label="Snittviser. Bruk piltastene for å bla."><div class="midt"><div class="lerret"><canvas width="${M.w * 2}" height="${M.h * 2}"></canvas><div class="navn" aria-live="polite"></div><span class="hs" style="left:10px">Høyre side</span><span class="hs" style="right:10px">Venstre side</span></div>
    <div class="overs" aria-hidden="true"><img src="tolkning/snitt/${M.over}" alt=""><s></s></div></div>
    <div class="verktoy">${knapper ? `<span class="bildeval">${lagN.map(l => `<button type="button" class="mork" data-l="${l}">${LAG[l]}</button>`).join('')}</span>` : ''}
    <label class="bla"><span>Snitt</span><input type="range" min="0" max="${M.n - 1}" aria-label="Snitt, ovenfra og ned"></label></div></div>`);
  const c = $('canvas', v), g = c.getContext('2d'), rng = $('input', v), strek = $('.overs s', v), merkelapp = $('.navn', v), lerret = $('.lerret', v);
  let na = snitt ?? Math.floor(M.n / 2), l = lag || lagN[0], pek = 0, maske = null, tegnet = 0;
  const mw = M.w >> 1, mh = M.h >> 1;
  if (M.maske) hentArk(M.maske).then(i => { const k = document.createElement('canvas'); k.width = i.width; k.height = i.height; const q = k.getContext('2d', {willReadFrequently:true, colorSpace:'srgb'}); q.drawImage(i, 0, 0); const d = q.getImageData(0, 0, i.width, i.height).data; maske = new Uint8Array(d.length / 4); for (let j = 0; j < maske.length; j++) maske[j] = d[j * 4]; maske.b = i.width; tegn(); v.klar?.(); });
  const rute = s => [(s % M.mkol) * mw, Math.floor(s / M.mkol) * mh];
  const verdi = (s, x, y) => { if (!maske || x < 0 || y < 0 || x >= mw || y >= mh) return 0; const [a, b] = rute(s); return maske[(b + y) * maske.b + a + x]; };
  // Samme navn kan ha flere tall (ribbein, høyre og venstre muskel), og skal lyse sammen
  const like = id => { const n = M.navn?.[id]?.[0]; return n ? Object.keys(M.navn).filter(k => M.navn[k][0] === n).map(Number) : []; };
  const over = document.createElement('canvas'); over.width = mw; over.height = mh; const og = over.getContext('2d');
  function glod(ids, farge){
    if (!maske || !ids.length) return; const d = og.createImageData(mw, mh), s = new Set(ids), [a, b] = rute(na); let noe = false;
    for (let y = 0; y < mh; y++) for (let x = 0; x < mw; x++) if (s.has(maske[(b + y) * maske.b + a + x])) { d.data.set(farge, (y * mw + x) * 4); noe = true; }
    if (noe) { og.putImageData(d, 0, 0); g.imageSmoothingEnabled = true; g.drawImage(over, 0, 0, c.width, c.height); }
  }
  async function tegn(){
    const min = ++tegnet, a = Math.floor(na / M.per), i = await hentArk(M.lag[l][a]); if (min !== tegnet) return;
    const j = na - a * M.per; g.imageSmoothingQuality = 'high'; g.drawImage(i, (j % M.kol) * M.w, Math.floor(j / M.kol) * M.h, M.w, M.h, 0, 0, c.width, c.height);
    if (uthev) for (const u of uthev) glod(u.id, u.farge);
    if (pek) glod(like(pek), [255, 211, 77, 105]);
    rng.value = na; strek.style.top = M.z[na] * 100 + '%';
    v.querySelectorAll('[data-l]').forEach(k => k.setAttribute('aria-pressed', k.dataset.l === l));
    lerret.querySelectorAll('.punkt').forEach(p => p.remove());
    for (const p of punkter || []) if (Math.abs(p.s - na) <= (p.r ?? 1)) lerret.append(el(`<span class="punkt${p.side ? ' ' + p.side : p.x > 65 ? ' v' : ''}" style="left:${p.x}%;top:${p.y}%"><span>${p.n}</span></span>`));
    [a - 1, a + 1].forEach(q => M.lag[l][q] && hentArk(M.lag[l][q]));
  }
  const til = s => { s = Math.max(0, Math.min(M.n - 1, Math.round(s))); if (s !== na) { na = s; pek = 0; merk(); tegn(); v.dispatchEvent(new Event('snitt')); } };
  const merk = () => { const n = pek && M.navn[pek]; merkelapp.innerHTML = n && !v.skjul ? `${n[0]}${n[1] !== n[0] ? `<i class="la">${n[1]}</i>` : ''}` : ''; };
  const punkt = e => { const r = c.getBoundingClientRect(); return verdi(na, Math.floor((e.clientX - r.left) / r.width * mw), Math.floor((e.clientY - r.top) / r.height * mh)); };
  c.addEventListener('pointermove', e => { if (v.skjul || e.pointerType === 'touch') return; const p = punkt(e); if (p !== pek) { pek = p; merk(); tegn(); } });
  c.addEventListener('pointerleave', e => { if (e.pointerType !== 'touch' && pek) { pek = 0; merk(); tegn(); } });
  c.addEventListener('click', e => { const p = punkt(e); if (v.klikk) return v.klikk(p); pek = p; merk(); tegn(); });
  let rull = 0;
  lerret.addEventListener('wheel', e => { e.preventDefault(); rull += e.deltaMode ? e.deltaY * 30 : e.deltaY; if (Math.abs(rull) >= 30) { til(na + Math.sign(rull) * Math.min(4, Math.floor(Math.abs(rull) / 30))); rull = 0; } }, {passive:false});
  rng.oninput = () => til(+rng.value);
  const o = $('.overs', v), dra = e => { const r = $('img', o).getBoundingClientRect(), f = (e.clientY - r.top) / r.height; let b = 0; M.z.forEach((z, i) => { if (Math.abs(z - f) < Math.abs(M.z[b] - f)) b = i; }); til(b); };
  o.addEventListener('pointerdown', e => { o.setPointerCapture(e.pointerId); dra(e); }); o.addEventListener('pointermove', e => { if (o.hasPointerCapture(e.pointerId)) dra(e); });
  v.addEventListener('keydown', e => { if (e.target === rng) return; const d = {ArrowUp:-1, ArrowLeft:-1, ArrowDown:1, ArrowRight:1, PageUp:-10, PageDown:10}[e.key]; if (d) { e.preventDefault(); til(na + d); } });
  v.querySelectorAll('[data-l]').forEach(k => k.onclick = () => { l = k.dataset.l; tegn(); });
  Object.assign(v, {M, til, tegn, like, get na(){ return na; }, sett(o){ if (o.lag) l = o.lag; if (o.snitt !== undefined) na = o.snitt; if ('uthev' in o) uthev = o.uthev; if ('punkter' in o) punkter = o.punkter; pek = 0; merk(); tegn(); },
    harSnitt(ids){ const s = new Set(ids), [a, d] = rute(na); for (let y = 0; y < mh; y++) for (let x = 0; x < mw; x++) if (s.has(maske[(d + y) * maske.b + a + x])) return true; return false; },
    // Snittet der et organ er størst
    storst(ids){ let b = 0, best = -1; const s = new Set(ids); for (let q = 0; q < M.n; q++){ const [a, d] = rute(q); let t = 0; for (let y = 0; y < mh; y++) for (let x = 0; x < mw; x++) if (s.has(maske[(d + y) * maske.b + a + x])) t++; if (t > best){ best = t; b = q; } } return b; },
    ferdig:new Promise(ok => { if (!M.maske) ok(); else v.klar = ok; })});
  await tegn(); return v;
}
