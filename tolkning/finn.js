/* Utforsk for CT og MR: bla fritt med navneliste, og øvelsen «Finn organet» på CT */
import { el, $, lager } from './kjerne.js?v=733d99b5';
import { snittviser } from './snitt.js?v=b2079d87';
import { PUNKTER, SAG } from './data-mr.js?v=da79e8c0';

const TEKST = {buk:['Buken', 'Tatt med kontrast, fra mellomgulvet til under nyrene.'], bryst:['Brystet', 'Tatt uten kontrast, fra halsen til øverst i buken.']};
// Tydelige organer som det er rimelig å lete etter
const FINN = {buk:['Leveren', 'Milten', 'Høyre nyre', 'Venstre nyre', 'Magesekken', 'Bukspyttkjertelen', 'Hovedpulsåren', 'Nedre hulvene', 'Tykktarmen', 'Dype ryggmuskler', 'Hofteleddsbøyeren', 'Tolvfingertarmen'],
  bryst:['Hjertet', 'Hovedpulsåren', 'Luftrøret', 'Spiserøret', 'Høyre lunge, overlapp', 'Høyre lunge, midtlapp', 'Høyre lunge, underlapp', 'Venstre lunge, overlapp', 'Venstre lunge, underlapp', 'Øvre hulvene', 'Brystbeinet', 'Skulderbladet']};

export function utforskCT(rot){
  const p = el(`<div><div class="rad" style="margin:0 0 16px">${Object.keys(TEKST).map(k => `<button type="button" class="valgt" data-k="${k}">${TEKST[k][0]}</button>`).join('')}</div><div class="tosp"><div class="fast"><div class="scene" style="aspect-ratio:1.3"></div></div><div class="panel"></div></div></div>`); rot.append(p);
  const panel = $('.panel', p); let na;
  async function vis(k){
    na = k; p.querySelectorAll('[data-k]').forEach(b => b.setAttribute('aria-pressed', b.dataset.k === k)); panel.innerHTML = '';
    const v = await snittviser(k); if (na !== k) return; $('.fast', p).replaceChildren(v); await v.ferdig; if (na === k) fritt(v, k);
  }
  function fritt(v, k){
    v.skjul = false; v.klikk = null; v.sett({uthev:null});
    const navn = [...new Map(Object.entries(v.M.navn).map(([id, n]) => [n[0], id])).entries()].sort((a, b) => a[0].localeCompare(b[0], 'nb'));
    panel.replaceChildren(el(`<div><h2>${TEKST[k][0]}</h2><p>${TEKST[k][1]} Rull eller dra for å bla. Pek på et organ, eller velg det i listen.</p><div class="rad" style="margin:0 0 14px"><button type="button" class="knapp">Øv: finn organet</button></div><ul class="navneliste">${navn.map(([n]) => `<li><button type="button">${n}</button></li>`).join('')}</ul></div>`));
    $('.knapp', panel).onclick = () => ov(v, k);
    const kn = [...panel.querySelectorAll('.navneliste button')];
    kn.forEach((b, i) => b.onclick = () => { const ids = v.like(navn[i][1]), pa = b.classList.contains('pa'); kn.forEach(x => x.classList.remove('pa')); if (pa) return v.sett({uthev:null}); b.classList.add('pa'); v.sett({uthev:[{id:ids, farge:[255, 211, 77, 115]}], snitt:v.storst(ids)}); if (matchMedia('(max-width:900px)').matches) v.scrollIntoView({block:'start', behavior:'smooth'}); });
  }
  function ov(v, k){
    const ko = FINN[k].filter(n => Object.values(v.M.navn).some(x => x[0] === n)).sort(() => Math.random() - .5).slice(0, 8); let i = 0, rett = 0;
    const ids = n => Object.keys(v.M.navn).filter(q => v.M.navn[q][0] === n).map(Number);
    const neste = () => {
      if (i >= ko.length){ v.skjul = false; v.klikk = null; const b = 'finn-' + k, best = Math.max(rett, lager.les()[b] || 0); lager.sett(b, best);
        panel.replaceChildren(el(`<div><h2>${rett} av ${ko.length} riktige</h2><p>Beste resultat: ${best} av ${ko.length}.</p><div class="rad"><button type="button" class="knapp">Prøv igjen</button><button type="button" class="knapp lys">Bla fritt</button></div></div>`)); const [a, c] = panel.querySelectorAll('button'); a.onclick = () => ov(v, k); c.onclick = () => fritt(v, k); return v.sett({uthev:null}); }
      const n = ko[i], mine = ids(n), la = v.M.navn[mine[0]][1]; v.skjul = true;
      v.sett({uthev:null, snitt:v.storst(mine), lag:/lunge|Luftrøret/.test(n) ? 'lunge' : 'bloddeler'});
      panel.replaceChildren(el(`<div><p class="teller">${i + 1} av ${ko.length}</p><h2>Trykk på: ${n[0].toLowerCase() + n.slice(1)}</h2><p class="la">${la}</p><div class="fasit" aria-live="polite"><p>Du kan bla mellom snittene før du svarer.</p></div><div class="rad"><button type="button" class="knapp lys">Avslutt</button></div></div>`));
      $('.knapp', panel).onclick = () => fritt(v, k);
      v.klikk = pk => {
        const ok = mine.includes(pk); if (ok) rett++; v.klikk = () => {};
        const andre = !ok && v.M.navn[pk]; v.sett({uthev:[{id:mine, farge:[255, 211, 77, 120]}]});
        if (!ok && !v.harSnitt(mine)) v.sett({snitt:v.storst(mine)});
        $('.fasit', panel).innerHTML = `<p class="dom ${ok ? 'ok' : 'feil'}">${ok ? 'Riktig' : 'Ikke helt'}</p><p>${ok ? '' : andre ? `Du trykket på ${andre[0][0].toLowerCase() + andre[0].slice(1)}. ` : 'Der er det ikke merket noe organ. '}Det gule feltet er svaret.</p><div class="rad"><button type="button" class="knapp">${i < ko.length - 1 ? 'Neste' : 'Se resultatet'}</button></div>`;
        $('.fasit .knapp', panel).onclick = () => { i++; neste(); }; $('.fasit .knapp', panel).focus({preventScroll:true});
      };
    };
    neste(); if (matchMedia('(max-width:900px)').matches) v.scrollIntoView({block:'start'});
  }
  p.querySelectorAll('[data-k]').forEach(b => b.onclick = () => vis(b.dataset.k));
  vis('buk');
  return () => { na = null; };
}

export function utforskMR(rot){
  const p = el('<div class="tosp"><div class="fast"><div class="scene" style="aspect-ratio:1"></div></div><div class="panel"></div></div>'); rot.append(p); const panel = $('.panel', p); let v, side = 'aks', lag = 'T1', na = null;
  const navn = [...new Map(PUNKTER.map(q => [q.n, q])).values()].sort((a, b) => a.n.localeCompare(b.n, 'nb'));
  async function aks(){
    v ||= await snittviser('hode', {snitt:24, punkter:PUNKTER}); if (!p.isConnected || side !== 'aks') return; $('.fast', p).replaceChildren(v);
    meny(navn.map(q => q.n), n => { const q = PUNKTER.find(x => x.n === n); v.sett({snitt:q.s, punkter:PUNKTER.filter(x => x.n === n)}); }, () => v.sett({punkter:PUNKTER}));
  }
  function sag(){
    const s = el(`<div class="scene bilde"><div class="flate"><span class="ark"><img src="tolkning/snitt/hode-sag-${lag.toLowerCase()}.webp" alt="Hjernen fra siden, midt i hodet"></span></div><div class="verktoy"><span class="bildeval">${['T1', 'T2', 'FLAIR'].map(l => `<button type="button" class="mork" aria-pressed="${l === lag}">${l}</button>`).join('')}</span></div></div>`), ark = $('.ark', s);
    const pkt = l => { ark.querySelectorAll('.punkt').forEach(x => x.remove()); l.forEach(q => ark.append(el(`<span class="punkt${q.side ? ' ' + q.side : q.p[0] > 62 ? ' v' : ''}" style="left:${q.p[0]}%;top:${q.p[1]}%"><span>${q.n}</span></span>`))); }; pkt(SAG);
    s.querySelectorAll('.mork').forEach(b => b.onclick = () => { lag = b.textContent; $('img', s).src = `tolkning/snitt/hode-sag-${lag.toLowerCase()}.webp`; s.querySelectorAll('.mork').forEach(x => x.setAttribute('aria-pressed', x === b)); });
    $('.fast', p).replaceChildren(s); meny(SAG.map(q => q.n), n => pkt(SAG.filter(q => q.n === n)), () => pkt(SAG));
  }
  function meny(l, velg, alle){
    na = null; panel.replaceChildren(el(`<div><h2>En frisk hjerne</h2><p>Mann, 22 år. Bytt serie under bildet, og se hvordan det samme snittet endrer seg.</p><div class="rad" style="margin:0 0 14px"><button type="button" class="valgt" aria-pressed="${side === 'aks'}">Ovenfra og ned</button><button type="button" class="valgt" aria-pressed="${side === 'sag'}">Fra siden</button></div><ul class="navneliste">${l.map(n => `<li><button type="button">${n}</button></li>`).join('')}</ul></div>`));
    const [a, b] = panel.querySelectorAll('.valgt'); a.onclick = () => { side = 'aks'; aks(); }; b.onclick = () => { side = 'sag'; sag(); };
    const kn = [...panel.querySelectorAll('.navneliste button')]; kn.forEach(k => k.onclick = () => { const pa = na === k; kn.forEach(x => x.classList.remove('pa')); na = pa ? null : k; if (pa) return alle(); k.classList.add('pa'); velg(k.textContent); });
  }
  aks();
}
