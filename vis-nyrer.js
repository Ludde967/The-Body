/* Bildet til leksjonen om nyrene: nyrene og urinveiene i 3D, en tegnet nyre i snitt, et nefron der du kan følge
   en dråpe filtrat, og tre diagrammer: nefron (osmolalitet og volum langs nefronet, kan dras), filtrasjon (kreftene
   i glomerulus) og raas (renin–angiotensin–aldosteron trinn for trinn). */
import * as THREE from 'three';
import { Organ3D } from './organ3d.js?v=a728a24a';
import { makeChart, sm, lerp, fmt, svgEl, scene2d } from './vis-felles.js?v=0b3d4fed';

/* ---------- Modellen: en dråpe filtrat gjennom nefronet på 10 tidsenheter ---------- */
const SEG = [
  {id:'glom', a:0, b:.8, n:'Glomerulus og Bowmans kapsel', short:'G'},
  {id:'pt', a:.8, b:3.2, n:'Proksimale tubulus', short:'Proksimal'},
  {id:'dl', a:3.2, b:4.6, n:'Henles sløyfe, nedadgående del', short:'Henle ↓'},
  {id:'atl', a:4.6, b:5.3, n:'Henles sløyfe, tynn oppadgående del'},
  {id:'tal', a:5.3, b:6.3, n:'Henles sløyfe, tykk oppadgående del'},
  {id:'dt', a:6.3, b:7.4, n:'Distale tubulus', short:'Distal'},
  {id:'cd', a:7.4, b:10, n:'Samlerøret', short:'Samlerør'},
];
const segAt = t => SEG.find(s => t >= s.a && t < s.b) || SEG[6];
const fr = (s, t) => Math.max(0, Math.min(1, (t - s.a) / (s.b - s.a)));
const IDX = Object.fromEntries(SEG.map(s => [s.id, s]));
function inter(t){                       // osmolaliteten i vevet rundt (mOsm/kg)
  if (t < 3.2) return 300;
  if (t < 4.6) return lerp(300, 1200, fr(IDX.dl, t));
  if (t < 5.3) return lerp(1200, 760, fr(IDX.atl, t));
  if (t < 6.3) return lerp(760, 300, sm(0, .7, fr(IDX.tal, t)));
  if (t < 7.4) return 300;
  return lerp(300, 1200, fr(IDX.cd, t));
}
function osm(t, adh = true){             // osmolaliteten inne i tubulus
  if (t < 3.2) return 300;
  if (t < 4.6) return inter(t);
  if (t < 5.3) return lerp(1200, 640, fr(IDX.atl, t));
  if (t < 6.3) return lerp(640, 110, fr(IDX.tal, t));
  if (t < 7.4) return adh ? lerp(110, 290, sm(.5, 1, fr(IDX.dt, t))) : lerp(110, 90, fr(IDX.dt, t));
  return adh ? inter(t) - 20 * (1 - fr(IDX.cd, t)) : lerp(90, 60, fr(IDX.cd, t));
}
function vol(t, adh = true){             // prosent av filtratet som er igjen
  if (t < .8) return 100;
  if (t < 3.2) return lerp(100, 35, sm(0, 1, fr(IDX.pt, t)));
  if (t < 4.6) return lerp(35, 20, fr(IDX.dl, t));
  if (t < 6.3) return 20;
  if (t < 7.4) return lerp(20, 15, fr(IDX.dt, t));
  return adh ? lerp(15, .8, sm(0, 1, fr(IDX.cd, t))) : lerp(15, 10, fr(IDX.cd, t));
}
const lg = v => Math.log10(Math.max(.5, v));
const PERIOD = {nefron:10, filtrasjon:1, raas:1};

export async function create(ctx){
  const panelOf = c => c.panel || 'nefron';
  const focusOf = (c, sent) => [...(c.focus || []), ...(c.fs?.[sent] || [])];
  /* ---------- Diagrammene ---------- */
  let chart = null, chartKey = null, staticEls = null;
  const charts = {
    nefron:{title:'En dråpe filtrat gjennom nefronet', drag:'Dra streken for å flytte dråpen gjennom nefronet.', c:() => makeChart(ctx.chart, {period:10, domain:[0, 10], top:40,
      aria:'Osmolaliteten i tubulus og i vevet rundt, og hvor mye av filtratet som er igjen, langs hele nefronet',
      bands:[{a:0, b:.8, n:'G', c:'#5a3a64'}, {a:.8, b:3.2, n:'Proksimal', c:'#284d47'}, {a:3.2, b:4.6, n:'Henle ↓', c:'#2b3c55'}, {a:4.6, b:6.3, n:'Henle ↑', c:'#3a3f6a'}, {a:6.3, b:7.4, n:'Distal', c:'#4d4428'}, {a:7.4, b:10, n:'Samlerør', c:'#5a3a2a'}],
      panels:[
        {y0:44, y1:206, min:0, max:1300, ticks:[100, 300, 600, 900, 1200], unit:'mOsm/kg', name:'Osmolalitet', curves:[
          {fn:inter, c:'#8e9aa8', dash:'4 4', w:1.8, dot:false, label:'vevet rundt', lx:4.7, ly:1235, lc:'#aab4c0'},
          {fn:t => osm(t), c:'#ffd23f', w:2.6, nf:'utenADH', label:'i tubulus', lx:.9, ly:370},
          {fn:t => osm(t, false), c:'#8fdcff', w:2.6, f:'utenADH begge', label:'uten ADH', lx:7.6, ly:170},
          {fn:t => osm(t), c:'#ffd23f', w:2.2, f:'begge', dash:'1 0', dot:false, label:'med ADH', lx:8.4, ly:1030}]},
        {y0:240, y1:352, min:lg(.5), max:2.05, ticks:[], unit:'% igjen', name:'Filtrat som er igjen', curves:[
          {fn:t => lg(vol(t)), c:'#5ec8ff', w:2.6, nf:'utenADH'}, {fn:t => lg(vol(t, false)), c:'#8fdcff', w:2.2, f:'utenADH begge', dash:'5 4'}]},
      ],
      xticks:[], extra:({xs, P}) => [1, 10, 100].map(v => `<line x1="${xs(0)}" x2="${xs(10)}" y1="${P[1].y(lg(v))}" y2="${P[1].y(lg(v))}" stroke="#223040"/><text x="${xs(0) - 6}" y="${P[1].y(lg(v)) + 3.5}" text-anchor="end">${v} %</text>`).join('')
        + `<text x="${xs(3.1)}" y="${P[1].y(lg(35)) - 6}" text-anchor="end" fill="#8fdcff" font-size="9.5">35 % igjen</text>`
        + `<text x="${xs(9.9)}" y="${P[1].y(lg(.8)) - 6}" text-anchor="end" fill="#8fdcff" font-size="9.5" data-nf="utenADH">under 1 % blir urin</text>`
        + `<text x="${xs(0.1)}" y="372" fill="#7f90a3">Fra glomerulus</text><text x="${xs(10)}" y="372" text-anchor="end" fill="#7f90a3">til nyrebekkenet</text>`})},
    filtrasjon:{title:'Kreftene som driver filtrasjonen', drag:null, c:() => staticChart(`
      <text x="20" y="34" fill="#c9d3de" font-weight="600" font-size="13">Trykk over filtrasjonsbarrieren (mmHg)</text>
      <g data-s="0"><rect x="20" y="54" width="380" height="64" rx="10" fill="#1a2230"/>
        <text x="32" y="76" fill="#ff8f8f" font-weight="600" font-size="13">Blodtrykket i glomerulus</text><text x="390" y="76" text-anchor="end" fill="#ff8f8f" font-weight="700" font-size="15">55</text>
        <rect x="32" y="88" width="${55 * 6}" height="16" rx="4" fill="#e5484d"/><path d="M${32 + 55 * 6},84 l14,12 l-14,12z" fill="#e5484d"/><text x="40" y="100" fill="#fff" font-size="11">presser væske ut</text></g>
      <g data-s="1"><rect x="20" y="128" width="380" height="64" rx="10" fill="#1a2230"/>
        <text x="32" y="150" fill="#8fb4ff" font-weight="600" font-size="13">Trykket i Bowmans rom</text><text x="390" y="150" text-anchor="end" fill="#8fb4ff" font-weight="700" font-size="15">15</text>
        <rect x="${32 + 40 * 6}" y="162" width="${15 * 6}" height="16" rx="4" fill="#3b82d6"/><path d="M${32 + 40 * 6},158 l-14,12 l14,12z" fill="#3b82d6"/></g>
      <g data-s="1"><rect x="20" y="202" width="380" height="64" rx="10" fill="#1a2230"/>
        <text x="32" y="224" fill="#cfb0ff" font-weight="600" font-size="13">Onkotisk trykk (proteinene i blodet)</text><text x="390" y="224" text-anchor="end" fill="#cfb0ff" font-weight="700" font-size="15">30</text>
        <rect x="${32 + 25 * 6}" y="236" width="${30 * 6}" height="16" rx="4" fill="#a77be0"/><path d="M${32 + 25 * 6},232 l-14,12 l14,12z" fill="#a77be0"/><text x="${40 + 25 * 6}" y="248" fill="#fff" font-size="11">holder væske tilbake</text></g>
      <g data-s="2"><rect x="20" y="276" width="380" height="54" rx="10" fill="#17302a" stroke="#3fa86b"/>
        <text x="32" y="298" fill="#9fe7a7" font-weight="700" font-size="14">Netto filtrasjonstrykk</text><text x="390" y="298" text-anchor="end" fill="#9fe7a7" font-weight="700" font-size="15">55 − 15 − 30 = 10</text>
        <rect x="32" y="308" width="${10 * 6}" height="12" rx="4" fill="#3fa86b"/><path d="M92,304 l12,10 l-12,10z" fill="#3fa86b"/></g>
      <g data-s="3"><text x="20" y="356" fill="#e6edf5" font-weight="700" font-size="15">GFR ≈ 125 ml/min ≈ 180 liter per døgn</text>
        <text x="20" y="376" fill="#9fb0c2" font-size="12">Hele plasmaet filtreres rundt 60 ganger i døgnet.</text></g>`, 'Søylediagram over trykkene i glomerulus: blodtrykk 55 mmHg ut, trykket i Bowmans rom 15 og onkotisk trykk 30 inn, netto 10 mmHg')},
    raas:{title:'Renin–angiotensin–aldosteron-systemet', drag:null, c:() => staticChart(`
      <defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#9fb0c2"/></marker></defs>
      ${box(0, 110, 8, 200, 'Lavt blodtrykk · lite NaCl ved', 'macula densa · sympatikus', '#2b3c55')}
      ${box(0, 110, 64, 200, 'Renin fra nyrene', 'juxtaglomerulære celler', '#5a3a2a')}
      ${box(1, 20, 128, 380, 'Angiotensinogen (fra leveren)  →  Angiotensin I', 'renin klipper', '#3a3f6a')}
      ${box(1, 20, 184, 380, 'Angiotensin I  →  Angiotensin II', 'ACE, mest i lungene', '#3a3f6a')}
      ${box(2, 4, 252, 128, 'Karene', 'trekker seg sammen', '#6a2f39')}${box(2, 146, 252, 128, 'Aldosteron', 'mer Na⁺ og vann tilbake', '#6a2f39')}${box(2, 288, 252, 128, 'ADH og tørste', 'mer vann tilbake', '#6a2f39')}
      ${box(3, 80, 326, 260, 'Blodtrykket og blodvolumet stiger', 'og reninutskillelsen dempes', '#17302a')}
      <g fill="none" stroke="#9fb0c2" stroke-width="1.5" marker-end="url(#ar)"><path d="M210,52 v10"/><path d="M210,108 v18"/><path d="M210,172 v10"/><path d="M210,228 L68,250"/><path d="M210,228 v22"/><path d="M210,228 L352,250"/><path d="M68,296 L170,324"/><path d="M210,296 v28"/><path d="M352,296 L250,324"/></g>
      <g data-f="anp"><rect x="300" y="8" width="116" height="46" rx="8" fill="#17302a" stroke="#3fa86b"/><text x="358" y="27" text-anchor="middle" fill="#9fe7a7" font-weight="700" font-size="12">ANP fra forkamrene</text><text x="358" y="43" text-anchor="middle" fill="#bfe8c6" font-size="10.5">virker motsatt vei</text></g>
      <g data-f="ace"><rect x="4" y="8" width="96" height="46" rx="8" fill="#3a2a10" stroke="#d9a23a"/><text x="52" y="27" text-anchor="middle" fill="#ffd28a" font-weight="700" font-size="11.5">ACE-hemmere</text><text x="52" y="43" text-anchor="middle" fill="#f3dfb6" font-size="10.5">stopper trinn 4</text></g>`, 'Flytskjema over renin–angiotensin–aldosteron-systemet')},
  };
  function box(s, x, y, w, a, b, c){ return `<g data-s="${s}"><rect x="${x}" y="${y}" width="${w}" height="44" rx="9" fill="${c}" stroke="rgba(255,255,255,.18)"/>
    <text x="${x + w / 2}" y="${y + 19}" text-anchor="middle" fill="#fff" font-weight="700" font-size="12.5">${a}</text><text x="${x + w / 2}" y="${y + 35}" text-anchor="middle" fill="#cfd8e3" font-size="10.5">${b}</text></g>`; }
  function staticChart(inner, aria){
    ctx.chart.innerHTML = `<g font-family="Inter Tight,system-ui,sans-serif">${inner}</g>`; ctx.chart.setAttribute('aria-label', aria);
    const steps = [...ctx.chart.querySelectorAll('[data-s]')], fEls = [...ctx.chart.querySelectorAll('[data-f]')]; let last = '';
    return {draw(t, focus, range, ch, sent){ const st = ch.steps ? ch.steps[Math.min(sent, ch.steps.length - 1)] : 9, key = st + focus.join(' ');
      if (key === last) return; last = key;
      steps.forEach(e => { const s = +e.dataset.s; e.style.opacity = s <= st ? 1 : .22; e.style.filter = s === st ? 'drop-shadow(0 0 6px rgba(255,210,63,.55))' : ''; e.style.transition = 'opacity .4s'; });
      fEls.forEach(e => e.style.display = e.dataset.f.split(' ').some(f => focus.includes(f)) ? '' : 'none'); }, timeAt:() => null};
  }
  function useChart(k){ if (chartKey === k) return; chartKey = k; chart = charts[k].c(); ctx.chartTitle.textContent = charts[k].title; ctx.chartTitle.hidden = false; api.dragText = charts[k].drag; }

  /* ---------- 3D: nyrene og urinveiene ---------- */
  ctx.loadTxt.textContent = 'Laster 3D-nyrene …';
  const LABELS = {'nyren-h':'Høyre nyre', 'nyren-v':'Venstre nyre', 'nyrebekkenet-h':'Nyrebekkenet', 'urinlederen-v':'Urinlederen', 'urinblaeren':'Urinblæren', 'aorta':'Aorta', 'nedre-hulvene':'Nedre hulvene'};
  const o3 = new Organ3D(ctx.host, {pack:'nyrer', labels:LABELS, view:[0, .04, 1], dist:.95, uniforms:{}});

  /* ---------- Nyren i snitt ---------- */
  const sn = scene2d(ctx.host, '0 0 600 420', 'Tegning av en nyre i snitt med bark, marg med pyramider, nyrebegre, nyrebekken, urinleder og blodårer'), SN = sn.querySelector('svg');
  { const C = [330, 205], RX = 145, RY = 178, P = (a, k) => [C[0] + Math.cos(a) * RX * k, C[1] + Math.sin(a) * RY * k];
    const pyr = [-1.5, -1, -.5, 0, .5, 1, 1.5].map(a => { const [ax, ay] = P(a, .36), [b1x, b1y] = P(a - .22, .84), [b2x, b2y] = P(a + .22, .84), [mx, my] = P(a, .9);
      return `<path d="M${ax},${ay} L${b1x},${b1y} Q${mx},${my} ${b2x},${b2y} Z" fill="url(#pyrG)" stroke="#5a1a12" stroke-width="1.2"/>
        ${[-.1, -.03, .04, .1].map(o => { const [x1, y1] = P(a + o * .7, .4), [x2, y2] = P(a + o * 1.7, .82); return `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="rgba(255,210,180,.18)"/>`; }).join('')}
        <path d="M${P(a - .1, .33).join(',')} Q${P(a, .4).join(' ')} ${P(a + .1, .33).join(',')} Z" fill="#e6d3b4" stroke="#b9a07c"/>
        <path d="M${P(a, .32).join(',')} Q${lerp(P(a, .32)[0], 232, .5)},${lerp(P(a, .32)[1], 210, .6)} 232,${210 + Math.sin(a) * 26}" fill="none" stroke="#e6d3b4" stroke-width="9" stroke-linecap="round"/>`; }).join('');
    SN.innerHTML = `<defs><radialGradient id="pyrG" cx=".2" cy=".5" r=".9"><stop offset="0" stop-color="#6e2318"/><stop offset="1" stop-color="#a14632"/></radialGradient>
      <radialGradient id="ctxG" cx=".6" cy=".5" r=".6"><stop offset=".6" stop-color="#9a3c2b"/><stop offset="1" stop-color="#b65340"/></radialGradient></defs>
      <g font-family="Inter Tight,system-ui,sans-serif">
      <path d="M90,192 C150,190 190,196 230,200" stroke="#c8302c" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M90,232 C150,232 190,226 230,222" stroke="#3f52a0" stroke-width="18" fill="none" stroke-linecap="round"/>
      <ellipse cx="${C[0]}" cy="${C[1]}" rx="${RX + 4}" ry="${RY + 4}" fill="#e7cfc0"/>
      <ellipse cx="${C[0]}" cy="${C[1]}" rx="${RX}" ry="${RY}" fill="url(#ctxG)"/>
      <path d="M200,140 C240,150 250,175 250,210 C250,245 240,270 200,280 Z" fill="#e2c9a0"/>
      ${pyr}
      <path d="M232,184 C214,190 204,200 200,214 C196,232 206,246 224,240 C238,236 240,224 236,212 Z" fill="#e6d3b4" stroke="#b9a07c"/>
      <path id="ureP" d="M205,236 C190,270 186,330 192,420" stroke="#e6d3b4" stroke-width="13" fill="none" stroke-linecap="round"/>
      <g id="drops"></g>
      <g font-size="13" fill="#f3e6ea">
        <line x1="420" y1="70" x2="470" y2="44" stroke="#fff"/><text x="474" y="38">Nyrebark</text><text x="474" y="53" class="la" fill="#cfb3bb" font-size="12" font-style="italic" font-family="Source Serif 4,Georgia,serif">cortex renalis</text>
        <line x1="420" y1="205" x2="488" y2="205" stroke="#fff"/><text x="492" y="201">Pyramide</text><text x="492" y="216" fill="#cfb3bb" font-size="12" font-style="italic" font-family="Source Serif 4,Georgia,serif">pyramis renalis</text>
        <line x1="440" y1="320" x2="470" y2="344" stroke="#fff"/><text x="474" y="352">Nyrekapsel</text><text x="474" y="367" fill="#cfb3bb" font-size="12" font-style="italic" font-family="Source Serif 4,Georgia,serif">capsula fibrosa</text>
        <line x1="290" y1="128" x2="250" y2="60" stroke="#fff"/><text x="150" y="40">Lite nyrebeger</text><text x="150" y="55" fill="#cfb3bb" font-size="12" font-style="italic" font-family="Source Serif 4,Georgia,serif">calyx renalis minor</text>
        <line x1="210" y1="215" x2="150" y2="292" stroke="#fff"/><text x="40" y="300">Nyrebekkenet</text><text x="40" y="315" fill="#cfb3bb" font-size="12" font-style="italic" font-family="Source Serif 4,Georgia,serif">pelvis renalis</text>
        <text x="40" y="186" fill="#ff9b8f">Nyrearterien</text><text x="40" y="256" fill="#aab4ff">Nyrevenen</text>
        <text x="206" y="400">Urinlederen</text><text x="206" y="415" fill="#cfb3bb" font-size="12" font-style="italic" font-family="Source Serif 4,Georgia,serif">ureter</text>
      </g>
      <g data-f="nefron"><circle cx="${P(-.5, .8)[0]}" cy="${P(-.5, .8)[1]}" r="10" fill="none" stroke="#ffd23f" stroke-width="2"/><line x1="${P(-.5, .8)[0]}" y1="${P(-.5, .8)[1] - 10}" x2="470" y2="110" stroke="#ffd23f"/><text x="474" y="104" fill="#ffd23f" font-size="12.5" font-weight="600">ett av rundt</text><text x="474" y="119" fill="#ffd23f" font-size="12.5" font-weight="600">1 million nefroner</text></g>
      </g>`; }
  const ureP = SN.querySelector('#ureP'), ureL = ureP.getTotalLength(), drops = Array.from({length:6}, (_, i) => ({p:i / 6, e:svgEl('circle', {r:3.5, fill:'#fff3c4'}, SN.querySelector('#drops'))}));
  const snF = [...SN.querySelectorAll('[data-f]')];

  /* ---------- Nefronet ---------- */
  const nf = scene2d(ctx.host, '0 0 600 420', 'Tegning av et nefron i barken og margen, der du kan følge en dråpe filtrat'), NF = nf.querySelector('svg');
  const D = {glom:'M168,72 L198,54', pt:'M198,54 C236,22 258,82 286,52 S338,22 346,62 S302,96 300,118 L300,160', dl:'M300,160 L300,392 Q300,404 312,404',
    atl:'M312,404 Q324,404 324,392 L324,272', tal:'M324,272 L324,146 C324,118 236,128 204,98', dt:'M204,98 C230,160 380,176 410,128 S446,52 470,64', cd:'M470,64 L470,412'};
  NF.innerHTML = `<defs><linearGradient id="medG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1d14"/><stop offset=".33" stop-color="#2a1d14"/><stop offset=".34" stop-color="#3a2614"/><stop offset="1" stop-color="#6a4212"/></linearGradient></defs>
    <g font-family="Inter Tight,system-ui,sans-serif">
    <rect width="600" height="420" fill="url(#medG)"/>
    <line x1="0" x2="600" y1="140" y2="140" stroke="#8a6a3a" stroke-dasharray="4 4"/>
    <text x="14" y="22" fill="#e8d2b0" font-size="13" font-weight="600">Bark <tspan font-style="italic" font-family="Source Serif 4,Georgia,serif" font-weight="400">cortex</tspan> · 300 mOsm</text>
    <text x="14" y="162" fill="#e8d2b0" font-size="13" font-weight="600">Marg <tspan font-style="italic" font-family="Source Serif 4,Georgia,serif" font-weight="400">medulla</tspan></text>
    <text x="14" y="262" fill="#e8c890" font-size="12">600</text><text x="14" y="332" fill="#f0c070" font-size="12">900</text><text x="14" y="404" fill="#ffc060" font-size="12" font-weight="600">1200 mOsm</text>
    <path d="M60,58 L140,70" stroke="#d42b2b" stroke-width="9" stroke-linecap="round"/><path d="M146,92 L70,112" stroke="#b8304a" stroke-width="7" stroke-linecap="round"/>
    <text x="40" y="44" fill="#ff9b8f" font-size="11">tilførende arteriole</text><text x="40" y="130" fill="#e08a9a" font-size="11">fraførende arteriole</text>
    <g id="glow"></g>
    ${Object.entries(D).map(([id, d]) => `<path data-seg="${id}" d="${d}" fill="none" stroke="#e8d6b8" stroke-width="${id === 'tal' || id === 'pt' ? 15 : id === 'cd' ? 17 : 9}" stroke-linecap="round"/>`).join('')}
    ${Object.entries(D).map(([id, d]) => `<path d="${d}" fill="none" stroke="#b39469" stroke-width="${id === 'tal' || id === 'pt' ? 8 : id === 'cd' ? 10 : 4}" stroke-linecap="round" opacity=".8"/>`).join('')}
    <circle cx="168" cy="72" r="36" fill="#d9c4a2" stroke="#e8d6b8" stroke-width="3"/><circle cx="168" cy="72" r="25" fill="#b83a3a"/>
    <path d="M150,62 q8,-10 16,0 t16,0 M148,76 q8,10 16,0 t18,0 M156,88 q6,-8 14,0" stroke="#f08080" stroke-width="3" fill="none"/>
    <g id="moves"></g><g id="parts"></g>
    <circle id="drop" r="9" stroke="#fff" stroke-width="2.5"/>
    <g font-size="12.5" fill="#f5ead8">
      <text x="14" y="84" data-lab="glom">Glomerulus</text><text x="14" y="98" fill="#d8c3a2" font-size="11.5" font-style="italic" font-family="Source Serif 4,Georgia,serif">glomerulus</text>
      <text x="354" y="34" data-lab="pt">Proksimale tubulus</text><text x="354" y="48" fill="#d8c3a2" font-size="11.5" font-style="italic" font-family="Source Serif 4,Georgia,serif">tubulus contortus proximalis</text>
      <text x="290" y="300" text-anchor="end" data-lab="dl">Henles sløyfe</text><text x="290" y="314" text-anchor="end" fill="#d8c3a2" font-size="11.5" font-style="italic" font-family="Source Serif 4,Georgia,serif">ansa nephroni</text>
      <text x="334" y="246" data-lab="tal">tykk oppadgående del</text>
      <text x="290" y="196" text-anchor="end" data-lab="dt">Distale tubulus</text><text x="290" y="210" text-anchor="end" fill="#d8c3a2" font-size="11.5" font-style="italic" font-family="Source Serif 4,Georgia,serif">tubulus contortus distalis</text>
      <text x="482" y="300" data-lab="cd">Samlerøret</text><text x="482" y="314" fill="#d8c3a2" font-size="11.5" font-style="italic" font-family="Source Serif 4,Georgia,serif">tubulus colligens</text>
    </g>
    <g data-f="jga"><circle cx="200" cy="100" r="14" fill="none" stroke="#ffd23f" stroke-width="2.5"/><text x="100" y="206" fill="#ffd23f" font-size="12.5" font-weight="600">Macula densa og</text><text x="100" y="221" fill="#ffd23f" font-size="12.5" font-weight="600">juxtaglomerulære celler</text><path d="M160,196 L196,112" stroke="#ffd23f"/></g>
    <g transform="translate(476,388)" font-size="11.5"><circle r="4.5" fill="#6fb8ff"/><text x="8" y="4" fill="#e6edf5">vann</text><circle cx="54" r="4.5" fill="#ffd23f"/><text x="62" y="4" fill="#e6edf5">NaCl</text></g>
    <g transform="translate(476,370)" font-size="11.5" data-f="glukose"><circle r="4.5" fill="#7ee08a"/><text x="8" y="4" fill="#e6edf5">glukose</text></g>
    </g>`;
  const segEl = Object.fromEntries([...NF.querySelectorAll('[data-seg]')].map(e => [e.dataset.seg, {e, L:e.getTotalLength()}]));
  const ptAt = t => { const s = segAt(t), g = segEl[s.id]; return g.e.getPointAtLength(fr(s, t) * g.L); };
  const glowG = NF.querySelector('#glow'), dropEl = NF.querySelector('#drop'), partsG = NF.querySelector('#parts'), movesG = NF.querySelector('#moves');
  const NP = 34, parts = Array.from({length:NP}, (_, i) => ({p:i / NP * 10, k:(i * 7919 % NP) / NP, e:svgEl('circle', {r:3, fill:'#fff3c4'}, partsG)}));
  // Stoffer som går ut av tubulus: [segment, retning i x, type]
  const EMIT = [['pt', 0, 'nacl'], ['pt', 0, 'vann'], ['pt', 0, 'glukose'], ['dl', -1, 'vann'], ['dl', -1, 'vann'], ['tal', 1, 'nacl'], ['tal', 1, 'nacl'], ['dt', 0, 'nacl'], ['cd', -1, 'vann'], ['cd', -1, 'vann'], ['cd', 1, 'vann']];
  const moves = EMIT.flatMap(([s, dir, kind], i) => [0, .5].map(o => ({s, dir, kind, ph:(i * .37 + o) % 1, at:.15 + ((i * 53) % 70) / 100, e:svgEl('circle', {r:4, fill:kind === 'vann' ? '#6fb8ff' : kind === 'nacl' ? '#ffd23f' : '#7ee08a'}, movesG)})));
  const labEls = [...NF.querySelectorAll('[data-lab]')], nfF = [...NF.querySelectorAll('[data-f]')];
  const osmCol = v => { const k = Math.max(0, Math.min(1, (v - 60) / 1140)); return `rgb(${Math.round(lerp(120, 255, k))},${Math.round(lerp(190, 190, k))},${Math.round(lerp(255, 40, k))})`; };

  /* ---------- Samspillet ---------- */
  let mode = 'nyrer', lastF = null, lastHi = null;
  const hudV = {v:''}, hud = s => { if (s !== hudV.v){ hudV.v = s; ctx.hud.textContent = s; } };
  const api = {
    modes:[{m:'nyrer', label:'Nyrene i 3D'}, {m:'snitt', label:'Nyren i snitt'}, {m:'nefron', label:'Nefronet'}],
    sound:null, dragText:'',
    credit:'3D-nyrene, urinveiene og skjelettet er fra Z-Anatomy (CC BY-SA 4.0), som bygger på BodyParts3D. Tegningene og diagrammene er laget for denne nettsiden. Verdiene er typiske for en frisk voksen.',
    period:c => PERIOD[panelOf(c)],
    applyView(c, m, now, force){ mode = m; useChart(panelOf(c)); lastF = null;
      sn.hidden = m !== 'snitt'; nf.hidden = m !== 'nefron'; ctx.hint.style.visibility = m === 'nyrer' ? '' : 'hidden';
      if (o3.ready){ o3.highlight(c.view?.hi3d || [], []); if (force || now) o3.home(now); } },
    home(){ o3.ready && o3.home(); },
    timeAt(e){ return chart ? chart.timeAt(e) : null; },
    frame({t, real, ch, sent, range}){
      const k = panelOf(ch), focus = focusOf(ch, sent); if (k !== chartKey) useChart(k);
      chart.draw(t, focus, range, ch, sent);
      if (o3.ready && !ctx.loading.hidden){ ctx.loading.hidden = true; o3.highlight(ch.view?.hi3d || [], []); }
      const adh = !focus.includes('utenADH');
      if (k === 'nefron'){ const s = segAt(t); hud(`${s.n} · ${Math.round(osm(t, adh))} mOsm/kg · ${vol(t, adh) < 3 ? fmt(vol(t, adh)) : Math.round(vol(t, adh))} % igjen`); }
      else if (k === 'filtrasjon') hud('Netto filtrasjonstrykk ≈ 10 mmHg · GFR ≈ 125 ml/min');
      else hud(['Utløser: lavt trykk eller lite salt', 'Renin → angiotensin I → angiotensin II', 'Angiotensin II virker', 'Blodtrykket stiger'][Math.min(3, ch.steps ? ch.steps[Math.min(sent, ch.steps.length - 1)] : 3)]);
      const still = ctx.st.frozen || ctx.st.scrub;
      if (mode === 'snitt'){
        const fk = focus.join(' '); if (fk !== lastF){ lastF = fk; snF.forEach(e => e.style.display = e.dataset.f.split(' ').some(f => focus.includes(f)) ? '' : 'none'); }
        for (const d of drops){ if (!still) d.p = (d.p + real * .12) % 1; const p = ureP.getPointAtLength(d.p * ureL); d.e.setAttribute('cx', p.x); d.e.setAttribute('cy', p.y); }
      }
      if (mode !== 'nefron') return;
      const fk = focus.join(' ') + '|' + (ch.view?.hi || []).join(' ');
      if (fk !== lastF){ lastF = fk; nfF.forEach(e => e.style.display = e.dataset.f.split(' ').some(f => focus.includes(f)) ? '' : 'none'); }
      // Fremhevet del: den som kapitlet handler om, ellers delen dråpen er i
      const hi = (ch.view?.hi?.length ? ch.view.hi : [segAt(t).id]).join(' ');
      if (hi !== lastHi){ lastHi = hi; glowG.innerHTML = hi.split(' ').filter(id => D[id]).map(id => `<path d="${D[id]}" fill="none" stroke="#ffd23f" stroke-width="${id === 'cd' ? 28 : 24}" stroke-linecap="round" opacity=".35"/>`).join('');
        labEls.forEach(e => e.setAttribute('fill', hi.includes(e.dataset.lab) || (e.dataset.lab === 'dl' && hi.includes('atl')) ? '#ffd23f' : '#f5ead8')); }
      const p = ptAt(t); dropEl.setAttribute('cx', p.x); dropEl.setAttribute('cy', p.y); dropEl.setAttribute('fill', osmCol(osm(t, adh)));
      for (const q of parts){ if (!still) q.p = (q.p + real * .9) % 10; const v = Math.sqrt(vol(q.p, adh) / 100), pp = ptAt(q.p);
        q.e.setAttribute('cx', pp.x); q.e.setAttribute('cy', pp.y); q.e.setAttribute('opacity', q.k < Math.max(.08, v) ? .9 : 0); q.e.setAttribute('fill', osmCol(osm(q.p, adh))); }
      for (const m of moves){ if (!still) m.ph = (m.ph + real * .45) % 1;
        const on = (m.kind !== 'glukose' || focus.includes('glukose')) && !(m.s === 'cd' && !adh) && (ch.view?.hi?.length ? ch.view.hi.includes(m.s) || focus.includes('alle') : true);
        if (!on){ m.e.setAttribute('opacity', 0); continue; }
        const g = segEl[m.s], b = g.e.getPointAtLength(m.at * g.L), dx = (m.dir || (m.at > .5 ? 1 : -1)) * 34 * m.ph, dy = m.dir ? 0 : 26 * m.ph;
        m.e.setAttribute('cx', b.x + dx); m.e.setAttribute('cy', b.y + dy); m.e.setAttribute('opacity', (Math.sin(Math.PI * m.ph) * .95).toFixed(2)); }
    },
  };
  useChart('nefron');
  return api;
}
