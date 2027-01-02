/* Det regionsidene har i tillegg til resten av 3D-kroppen (kropp.js): kapping i kanten av regionen, navnelapper med strek, tekstene og oppgavene. */
import * as THREE from 'three';
import { Quiz, svarUtsnitt } from '../oppgaver.js?v=e0d63645';

/** Skjærer bort det som ligger utenfor boksen, med jevn kant. biter: [fra, til, nummer] i trekantlisten, og userData.antall sier hvor mye som er igjen av hver.
    Gir null når ingenting er igjen. */
export function klipp(geo, boks, biter){
  if (!biter && geo.boundingBox && boks.containsBox(geo.boundingBox)) return geo;
  const navn = Object.keys(geo.attributes), A = navn.map(k => geo.attributes[k]), P = geo.attributes.position.array, I = geo.index.array, nv = P.length/3, nye = A.map(() => []), ut = [], antall = {}; let n = nv;
  const pos = navn.indexOf('position'), les = (a, i, c) => { const s = A[a].itemSize; return i < nv ? A[a].array[i*s + c] : nye[a][(i - nv)*s + c]; };
  const plan = [0, 1, 2].flatMap(k => { const q = ['x', 'y', 'z'][k]; return [[k, 1, boks.min[q]], [k, -1, boks.max[q]]]; }), d = (i, [k, s, v]) => s*(les(pos, i, k) - v);
  const kode = new Uint8Array(nv); for (let i = 0; i < nv; i++){ let c = 0; for (let p = 0; p < 6; p++) if (d(i, plan[p]) < 0) c |= 1 << p; kode[i] = c; }
  const nytt = (i, j, t) => { A.forEach((x, a) => { for (let c = 0; c < x.itemSize; c++){ const u = les(a, i, c), v = les(a, j, c); nye[a].push(u + (v - u)*t); } }); return n++; };
  for (const [fra, til, nr] of biter || [[0, I.length, 0]]){
    const for_ = ut.length;
    for (let i = fra; i < til; i += 3){
      const a = I[i], b = I[i+1], c = I[i+2]; if (kode[a] & kode[b] & kode[c]) continue; if (!(kode[a] | kode[b] | kode[c])){ ut.push(a, b, c); continue; }
      let poly = [a, b, c];
      for (let p = 0; p < 6 && poly.length; p++){ if (!((kode[a] | kode[b] | kode[c]) >> p & 1)) continue; const q = []; poly.forEach((v, j) => { const w = poly[(j + 1)%poly.length], x = d(v, plan[p]), y = d(w, plan[p]); if (x >= 0) q.push(v); if (x >= 0 !== y >= 0) q.push(nytt(v, w, x/(x - y))); }); poly = q; }
      for (let j = 2; j < poly.length; j++) ut.push(poly[0], poly[j-1], poly[j]);
    }
    antall[nr] = ut.length - for_;
  }
  if (!ut.length) return null;
  const g = new THREE.BufferGeometry(); navn.forEach((k, a) => { const x = A[a], arr = new x.array.constructor(n*x.itemSize); arr.set(x.array); arr.set(nye[a], nv*x.itemSize); g.setAttribute(k, new THREE.BufferAttribute(arr, x.itemSize, x.normalized)); });
  g.setIndex(new THREE.BufferAttribute(n > 65535 ? new Uint32Array(ut) : new Uint16Array(ut), 1)); g.boundingBox = geo.boundingBox.clone().intersect(boks); g.boundingSphere = g.boundingBox.getBoundingSphere(new THREE.Sphere()); g.userData.antall = antall; return g;
}

const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;', "'":'&#39;'}[c]));
/** Navnene på stedet, i en spalte på hver side av modellen, med strek til delen. De følger med når modellen snus. */
export class Navnelapper {
  constructor(stage, kamera, lerret){
    Object.assign(this, {stage, kamera, l:[], p:new THREE.Vector3()}); this.el = document.createElement('div'); this.el.className = 'lapper'; lerret.after(this.el);
  }
  sett(l){
    const k = l.map(x => x.id + x.tekst + x.p.toArray().map(v => v.toFixed(3))).join(); if (k === this.k) return; this.k = k; this.l = l;
    this.el.innerHTML = '<svg aria-hidden="true">' + l.map(x => `<line style="stroke:${x.farge}"/><circle r="3.5" style="fill:${x.farge}"/>`).join('') + '</svg>' + l.map(x => `<button type="button" data-navn="${x.id}"${x.inne ? '' : ' class="kant"'} style="--f:${x.farge}">${esc(x.tekst)}</button>`).join('');
    const b = [...this.el.querySelectorAll('button')], li = [...this.el.querySelectorAll('line')], ci = [...this.el.querySelectorAll('circle')]; l.forEach((x, i) => Object.assign(x, {b:b[i], li:li[i], ci:ci[i], hd:0})); this.ny = true;
  }
  oppdater(skjul, rorer){
    this.el.hidden = skjul || !this.l.length; if (this.el.hidden) return; const W = this.stage.clientWidth, H = this.stage.clientHeight, nokkel = W + 'x' + H;
    if (!rorer && !this.ny && nokkel === this.maal) return; const smal = W < 700, {l, p} = this; if (this.ny || nokkel !== this.maal) for (const x of l) x.hd = x.b.offsetHeight; this.ny = false; this.maal = nokkel;
    for (const x of l){ p.copy(x.p).project(this.kamera); x.x = (p.x + 1)/2*W; x.y = (1 - p.y)/2*H; }
    const s = [...l].sort((a, b) => a.x - b.x), halv = Math.ceil(s.length/2), xs = s.map(x => x.x), V = smal ? 6 : Math.max(14, Math.min(W*.3, Math.min(...xs) - 70)), Ho = smal ? 6 : Math.max(14, Math.min(W*.3, W - Math.max(...xs) - 70)), topp = smal ? 62 : 70, bunn = H - (smal ? 78 : 84);
    for (const [spalte, venstre] of [[s.slice(0, halv), true], [s.slice(halv), false]]){
      spalte.sort((a, b) => a.y - b.y); let y = topp; for (const x of spalte){ x.ly = Math.max(y, x.y - x.hd/2); y = x.ly + x.hd + 5; }
      let maks = bunn; for (const x of [...spalte].reverse()){ x.ly = Math.min(x.ly, maks - x.hd); maks = x.ly - 5; }
      for (const x of spalte){
        // spaltene ligger like utenfor modellen: høyre kant av venstre spalte, og venstre kant av høyre spalte
        const bredde = x.b.offsetWidth, kant = smal ? (venstre ? V + bredde : W - Ho - bredde) : venstre ? Math.max(V + 0, bredde + 14) : Math.min(W - Ho, W - bredde - 14);
        x.b.style.transform = `translate(${Math.round(venstre ? kant - bredde : kant)}px,${Math.round(x.ly)}px)`; const a = x.li; a.setAttribute('x1', kant); a.setAttribute('y1', x.ly + x.hd/2); a.setAttribute('x2', x.x); a.setAttribute('y2', x.y); x.ci.setAttribute('cx', x.x); x.ci.setAttribute('cy', x.y);
      }
    }
  }
}

/** Teksten når ingenting er valgt. */
export function oversikt(R, {antall, LAG}){
  return `<h1>${R.navn}</h1><p class="latin">${R.la}</p><p>${R.om}</p>
    <p class="hva"><b>Hva er en region?</b> Ett område av kroppen, med alt som ligger der. Bein, muskler, årer og nerver vises på samme sted, slik de ligger hos en pasient. Dra i faderen for å gå fra huden og innover.</p>
    <h2 class="lmh">Steder du bør kunne</h2><div class="steder">${R.steder.map(s => `<button data-sted="${s.id}"><b>${esc(s.navn)}</b> <i lang="la">${esc(s.la)}</i><span>${esc(s.kort)}</span></button>`).join('')}</div>
    <div class="stats">${LAG.filter(l => l.id !== 'hud').map(l => `<div><b>${antall(l.id) || '–'}</b><span>${l.en}</span></div>`).join('')}</div>
    <h2 class="lmh">Spørsmål å øve på</h2><div class="sporsmal">${R.sporsmal.map(([q, a]) => `<details><summary>${esc(q)}</summary><p>${esc(a)}</p></details>`).join('')}</div>`;
}
export function stedInfo(R, s){
  const unike = l => [...new Map(l.map(b => [b.lag + b.base, b])).values()], prikk = b => b.lag === 'aarer' ? (b.d.kind === 'vene' ? '#4a6fd6' : '#c8352c') : {skjelett:'#cdbb8c', muskler:'#b5433a', nerver:'#e0ac1c', organer:'#d98a7c'}[b.lag];
  const br = (t, l) => l.length ? `<h2 class="lmh">${t}</h2><div class="brikker">${unike(l).map(b => `<button data-id="${b.id}"><i class="prikk" style="--f:${prikk(b)}"></i>${esc(b.d.no)}</button>`).join('')}</div>` : '';
  return `<h1>${esc(s.navn)}</h1><p class="latin">${esc(s.la)}</p><p>${esc(s.om)}</p>
    <dl class="facts">${s.fakta.map(([t, x]) => `<dt>${esc(t)}</dt><dd>${esc(x)}</dd>`).join('')}</dl>
    <div class="klinikk"><b>Hos pasienten</b><p>${esc(s.klinikk)}</p></div>
    ${br('Ligger her', s.alleInnhold)}${br('Rundt', s.alleGrense)}
    <div class="row"><button class="btn ghost" data-sted="">← ${R.hele_navn}</button>${(s.lenker || []).map(([t, h]) => `<a class="btn ghost" href="${h}">${esc(t)}</a>`).join('')}</div>`;
}

const LANG = {'m.':'musculus', 'mm.':'musculi', 'a.':'arteria', 'aa.':'arteriae', 'v.':'vena', 'vv.':'venae', 'n.':'nervus', 'nn.':'nervi'};
/** Oppgavene for regionen: klikk eller skriv, per lag eller alt blandet. S: det siden skal gjøre (se kropp.js). */
export function lagOppgaver(S){
  const {R, DEL, LAG} = S, NAVN = {skjelett:'Bein'}, lag = LAG.filter(l => l.id !== 'hud'); let Q = null;
  const liste = a => { const m = new Map(); for (const b of DEL) if (b.lag !== 'hud' && !b.ekstra && (a === 'alle' || b.lag === a) && S.kropp(b)){ const k = b.lag + b.base; m.has(k) ? m.get(k).push(b) : m.set(k, [b]); } return [...m.values()]; };
  for (const b of DEL) b.size = b.str;
  const quiz = new Quiz({
    el:S.el, prefix:`kroppen-r-${R.id}-best`, noun:['del', 'deler', 'delen'], areas:[...lag.map(l => ({id:l.id, navn:NAVN[l.id] || l.navn})), {id:'alle', navn:`Alt i ${R.navn.toLowerCase()}`, big:true}],
    items:a => liste(a).map(l => l[Math.floor(Math.random()*l.length)]), count:a => liste(a).length,
    same:(a, b) => a.lag === b.lag && a.base === b.base, name:(b, l, s) => l === 'la' ? b.la : s && !R.side ? b.navn : b.d.no,
    answers:(b, l) => { const la = [b.la], m = /^(\S+\.) (.+)$/.exec(b.la); if (m && LANG[m[1].toLowerCase()]) la.push(m[2], LANG[m[1].toLowerCase()] + ' ' + m[2]); const alt = b.d.alt || []; la.push(...alt.filter(a => !/[æøå]|nerve|muskel|bein|åre|aren$/i.test(a))); return l === 'la' ? la : [b.d.no, ...alt, ...la]; },
    rivals:t => DEL.filter(b => b.lag !== 'hud' && b.d.no !== t.d.no && S.kropp(b)), sideOf:b => R.side ? null : b.side, sidedClick:false,
    menuNote:(t, l) => t === 'click' ? `Du får navnet${l === 'la' ? ' på latin' : ''} og skal klikke på riktig del i modellen. Svarer du feil, blir den riktige grønn.` : `Én del vises i rosa. Du skriver navnet ${l === 'la' ? 'på latin' : 'på norsk. Det latinske navnet er også godkjent'}. Små skrivefeil er greit.`,
    onStart(){ Q = quiz.state; S.start(Q); }, onShow(t, mode){ S.vis(t, mode === 'write'); }, onFlash(b, c){ S.flash.set(b, c); S.farg(); }, colors:{OK:'riktig', NO:'feil'},
    onReveal(t, mode, feil){ if (mode === 'click') S.utsnitt(...svarUtsnitt(t, feil, b => b.midte.clone(), Math.max(t.str*3, .12)), t); }, onDone(){ S.flash.clear(); S.farg(); }, onStop(){ S.stopp(); },
  });
  return quiz;
}
