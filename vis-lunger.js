/* Bildet til leksjonen om lungene: 3D-lunger som puster (mellomgulvet senkes, brystkassen utvides),
   et tegnet nærbilde av alveolen med gassutveksling, og fire diagrammer som styres av samme klokke:
   pust (én pust på 5 s), volum (spirogram), gass (blodet gjennom kapillæren) og o2 (dissosiasjonskurven). */
import { Organ3D } from './organ3d.js?v=a728a24a';
import { makeChart, sm, lerp, fmt, svgEl, scene2d } from './vis-felles.js?v=0b3d4fed';

/* ---------- Modellen ---------- */
const FRC = 2300, TV = 500, TLC = 5800, RV = 1200;
const breath = t => t < 2 ? TV * (1 - Math.cos(Math.PI * t / 2)) / 2 : TV * (1 + Math.cos(Math.PI * (t - 2) / 3)) / 2;   // ml over FRC, 2 s inn, 3 s ut
const flow = t => (breath(Math.min(5, t + .005)) - breath(Math.max(0, t - .005))) / .01;                                   // ml/s, inn er positiv
const PALV = t => -flow(t) / 393 * .1;                                                                                     // kPa i forhold til lufttrykket
const PPL = t => -.5 - .3 * breath(t) / TV + PALV(t);
function spiro(t){                                                                                                          // 24 s: to vanlige pust, maks inn, maks ut, tilbake
  if (t < 10) return FRC + breath(t % 5);
  if (t < 14) return lerp(FRC, TLC, sm(10, 13.6, t));
  if (t < 19) return lerp(TLC, RV, sm(14, 18.6, t));
  if (t < 21.5) return lerp(RV, FRC, sm(19, 21.4, t));
  return FRC + breath((t - 21.5) * 2);
}
const PO2c = (t, tau = .06) => 13.3 - 8 * Math.exp(-t / tau);   // kPa langs kapillæren
const PCO2c = t => 5.3 + .8 * Math.exp(-t / .05);
const hill = (P, p50 = 3.5) => 100 * P ** 2.7 / (P ** 2.7 + p50 ** 2.7);
const o2u = t => t < 2 ? 13.3 - 5.65 * t : 2 + 5.65 * (t - 2);  // PO₂ på reisen lunge → muskel → lunge
const PERIOD = {pust:5, volum:24, gass:.75, o2:4};

export async function create(ctx){
  const panelOf = c => c.panel || 'pust';
  /* ---------- Diagrammene ---------- */
  const charts = {
    pust:{title:'Én rolig pust', drag:'Dra den gule streken gjennom pusten. Lungene og mellomgulvet følger med.', c:() => makeChart(ctx.chart, {period:5, domain:[0, 5], top:40,
      aria:'Én rolig pust: volum, luftstrøm, trykket i alveolene og trykket i pleura gjennom innånding og utånding',
      bands:[{a:0, b:2, n:'Innånding', c:'#284d47'}, {a:2, b:5, n:'Utånding', c:'#2b3c55'}],
      panels:[
        {y0:44, y1:120, min:0, max:600, ticks:[0, 250, 500], unit:'ml', name:'Volum over FRC', curves:[{fn:breath, c:'#5ec8ff', w:2.6, label:'tidalvolum 500 ml', lx:2.25, ly:540}]},
        {y0:146, y1:212, min:-450, max:450, ticks:[-400, 0, 400], zero:0, unit:'ml/s', name:'Luftstrøm', curves:[{fn:flow, c:'#e9eef5', label:'inn', lx:.85, ly:200}, {fn:() => null, c:'#e9eef5', dot:false, label:'ut', lx:3.2, ly:-330}]},
        {y0:238, y1:296, min:-.15, max:.15, ticks:[-.1, .1], zero:0, unit:'kPa', name:'Trykk i alveolene', curves:[{fn:PALV, c:'#ffb55e'}]},
        {y0:322, y1:372, min:-.9, max:-.4, ticks:[-.8, -.5], unit:'kPa', name:'Trykk i pleura', curves:[{fn:PPL, c:'#c49bff'}]},
      ],
      xticks:[0, 1, 2, 3, 4, 5].map(v => [v, v + ' s'])})},
    volum:{title:'Lungevolumer (spirogram)', drag:'Dra streken langs spirogrammet. Lungene i 3D blir like store som volumet.', c:() => makeChart(ctx.chart, {period:24, domain:[0, 24], top:30,
      aria:'Spirogram: rolig pust, maksimal innånding og maksimal utånding, med lungevolumer og kapasiteter',
      panels:[{y0:30, y1:360, min:0, max:6200, ticks:[0, 1000, 2000, 3000, 4000, 5000, 6000], unit:'ml', curves:[{fn:spiro, c:'#5ec8ff', w:2.6}]}],
      xticks:[0, 5, 10, 15, 20].map(v => [v, v + ' s']),
      extra:({xs, P}) => { const y = P[0].y, br = (u, a, b, n, f, c = '#e9eef5', left) => `<g data-f="${f} alle"><line x1="${xs(u)}" x2="${xs(u)}" y1="${y(a)}" y2="${y(b)}" stroke="${c}" stroke-width="1.6"/>
          <line x1="${xs(u) - 4}" x2="${xs(u) + 4}" y1="${y(a)}" y2="${y(a)}" stroke="${c}" stroke-width="1.6"/><line x1="${xs(u) - 4}" x2="${xs(u) + 4}" y1="${y(b)}" y2="${y(b)}" stroke="${c}" stroke-width="1.6"/>
          <text x="${xs(u) + (left ? -6 : 6)}" y="${(y(a) + y(b)) / 2 + 4}" fill="${c}" font-weight="600" text-anchor="${left ? 'end' : 'start'}">${n}</text></g>`;
        return [[RV, '#4b5b6e'], [FRC, '#4b5b6e'], [FRC + TV, '#4b5b6e'], [TLC, '#4b5b6e']].map(([v, c]) => `<line x1="${xs(0)}" x2="${xs(24)}" y1="${y(v)}" y2="${y(v)}" stroke="${c}" stroke-dasharray="2 3"/>`).join('')
          + br(5.6, FRC, FRC + TV, 'TV 500', 'tv', '#8fdcff') + br(10.6, FRC + TV, TLC, 'IRV 3000', 'irv', '#9fe7a7') + br(8.6, FRC, TLC, 'IC 3500', 'ic', '#cfe8a0', true)
          + br(15.2, RV, FRC, 'ERV 1100', 'erv', '#ffb55e', true) + br(19.6, 0, RV, 'RV 1200', 'rv', '#ff8f8f') + br(22.2, RV, TLC, 'VC 4600', 'vc', '#c49bff')
          + br(23.6, 0, TLC, 'TLC 5800', 'tlc', '#ffffff', true) + br(1.2, 0, FRC, 'FRC 2300', 'frc', '#ffd28a');
      }})},
    gass:{title:'Blodet gjennom en lungekapillær', drag:'Dra streken for å følge en rød blodcelle gjennom kapillæren.', c:() => makeChart(ctx.chart, {period:.75, domain:[0, .75], top:40,
      aria:'Partialtrykket av oksygen og karbondioksid i blodet mens det passerer en lungekapillær på 0,75 sekunder',
      panels:[
        {y0:44, y1:206, min:4, max:14.2, ticks:[5.3, 8, 13.3], unit:'kPa', name:'PO₂ i blodet', curves:[
          {fn:t => PO2c(t), c:'#ff6b6b', w:2.6, label:'frisk lunge', lx:.42, ly:12.4},
          {fn:t => PO2c(t, .3), c:'#ffb55e', dash:'5 4', f:'tykk', label:'tykk membran (fibrose)', lx:.3, ly:9.4}]},
        {y0:240, y1:340, min:5, max:6.4, ticks:[5.3, 6.1], unit:'kPa', name:'PCO₂ i blodet', curves:[{fn:PCO2c, c:'#8fb4ff', w:2.6, label:'karbondioksid ut', lx:.3, ly:5.55}]},
      ],
      xticks:[[0, '0'], [.25, '0,25'], [.5, '0,5'], [.75, '0,75 s']], xlabel:'Tid i kapillæren',
      extra:({xs, P}) => `<line x1="${xs(0)}" x2="${xs(.75)}" y1="${P[0].y(13.3)}" y2="${P[0].y(13.3)}" stroke="#ff8f8f" stroke-dasharray="2 3"/>
        <text x="${xs(.74)}" y="${P[0].y(13.3) - 5}" text-anchor="end" fill="#ff8f8f">alveoleluft 13,3</text>
        <g data-f="likevekt trening"><line x1="${xs(.25)}" x2="${xs(.25)}" y1="${P[0].y0}" y2="${P[1].y1}" stroke="#9fe7a7" stroke-dasharray="4 3"/>
        <text x="${xs(.26)}" y="${P[0].y(7)}" fill="#9fe7a7">likevekt etter ~0,25 s</text></g>
        <g data-f="trening"><rect x="${xs(0)}" y="${P[1].y1 + 2}" width="${xs(.25) - xs(0)}" height="5" fill="#9fe7a7"/><text x="${xs(.27)}" y="${P[1].y1 + 8}" fill="#9fe7a7" font-size="9.5">under hard trening</text></g>`})},
    o2:{title:'Oksygen-dissosiasjonskurven', drag:'Dra streken langs PO₂. Metningen og blodcellen i alveolen følger med.', c:() => makeChart(ctx.chart, {period:4, domain:[0, 14], top:30, u:o2u, tOf:x => Math.max(0, Math.min(2, (13.3 - x) / 5.65)),
      aria:'Oksygen-dissosiasjonskurven: hemoglobinets metning mot partialtrykket av oksygen, med arterielt og venøst blod og høyre- og venstreforskyvning',
      panels:[{y0:30, y1:350, min:0, max:100, ticks:[0, 25, 50, 75, 100], unit:'% metning', curves:[
        {fn:P => hill(P), c:'#ff6b6b', w:2.8},
        {fn:P => hill(P, 4.6), c:'#ffb55e', dash:'5 4', f:'hoyre', label:'høyreforskjøvet', lx:6.2, ly:62, dot:false},
        {fn:P => hill(P, 2.6), c:'#8fdcff', dash:'5 4', f:'venstre', label:'venstreforskjøvet', lx:.4, ly:86, dot:false}]}],
      xticks:[0, 2, 4, 6, 8, 10, 12, 14].map(v => [v, String(v)]), xlabel:'PO₂ (kPa)',
      extra:({xs, P}) => { const y = P[0].y;
        return `<g data-f="punkter p50 hoyre venstre alle"><circle cx="${xs(13.3)}" cy="${y(hill(13.3))}" r="5" fill="none" stroke="#fff" stroke-width="1.6"/><text x="${xs(13.2)}" y="${y(hill(13.3)) + 18}" text-anchor="end" fill="#fff">arterielt 13,3 kPa · 97 %</text>
          <circle cx="${xs(5.3)}" cy="${y(hill(5.3))}" r="5" fill="none" stroke="#c9b0ff" stroke-width="1.6"/><text x="${xs(5.5)}" y="${y(hill(5.3)) + 18}" fill="#c9b0ff">venøst 5,3 kPa · 75 %</text></g>
        <g data-f="p50"><line x1="${xs(0)}" x2="${xs(3.5)}" y1="${y(50)}" y2="${y(50)}" stroke="#9fe7a7" stroke-dasharray="3 3"/><line x1="${xs(3.5)}" x2="${xs(3.5)}" y1="${y(50)}" y2="${y(0)}" stroke="#9fe7a7" stroke-dasharray="3 3"/>
          <text x="${xs(3.7)}" y="${y(44)}" fill="#9fe7a7">P50 ≈ 3,5 kPa</text></g>
        <g data-f="reserve"><path d="M${xs(13.3)},${y(hill(13.3))} L${xs(13.3)},${y(hill(5.3))} L${xs(5.3)},${y(hill(5.3))}" fill="none" stroke="#ffd28a" stroke-dasharray="3 3"/><text x="${xs(13.4)}" y="${y(86)}" text-anchor="end" fill="#ffd28a">avgitt i vevet ≈ 25 %</text></g>`; }})},
  };
  let chart = null, chartKey = null;
  function useChart(k){ if (chartKey === k) return; chartKey = k; chart = charts[k].c(); ctx.chartTitle.textContent = charts[k].title; ctx.chartTitle.hidden = false; api.dragText = charts[k].drag; }

  /* ---------- 3D-lungene ---------- */
  ctx.loadTxt.textContent = 'Laster 3D-lungene …';
  const L = await fetch('lunger.json').then(r => r.json()).then(d => d.land).catch(() => ({center:[0, 1.29, 0], top:[0, 1.43, 0], bottom:[0, 1.17, 0]}));
  const U = {uDrop:{value:0}, uB:{value:0}, uTop:{value:L.top[1]}, uBot:{value:L.bottom[1]}};
  U.uC = {value:{isVector3:true, x:L.center[0], y:L.center[1], z:L.center[2]}};
  const MOVE = `
    vec3 organMove(vec3 p, float k){
      vec3 r = p - uC; float span = uTop - uBot;
      if (k < 1.5){                                           // lungene: lengre nedover, litt bredere og dypere
        float down = clamp((uTop - p.y) / span, 0.0, 1.0);
        p.x += r.x * .07 * uB; p.z += r.z * .09 * uB + .004 * uB; p.y -= uDrop * down * down;
      } else if (k < 2.5){ p.y -= uDrop * .15; }             // luftveiene følger litt med
      else if (k < 3.5){ float edge = smoothstep(.04, .14, abs(r.x)); p.y -= uDrop * (1.0 - .5 * edge); }   // mellomgulvet: kuppelen flates ut og senkes
      else if (k > 6.5 && k < 7.5){ float lo = clamp((uC.y + .1 - p.y) / .3, 0.0, 1.0); p.x += r.x * .045 * uB * (.4 + lo); p.z += r.z * .07 * uB * (.4 + lo); p.y += .006 * uB; }
      else { p.y -= uDrop * .35; }                           // hjertet og karene følger mellomgulvet litt
      return p;
    }`;
  // Pakken har vanlige navn; Organ3D trenger uC som en ekte vektor
  const THREE = await import('three'); U.uC.value = new THREE.Vector3(...L.center);
  const LABELS = {'luftroret':'Luftrøret', 'bronkiene':'Bronkiene', 'hoyre-overlapp':'Øvre lungelapp', 'midtlappen':'Midtre lungelapp', 'hoyre-underlapp':'Nedre lungelapp',
    'venstre-overlapp':'Øvre lungelapp', 'venstre-underlapp':'Nedre lungelapp', 'mellomgulvet':'Mellomgulvet', 'skjelett':'Brystkassen'};
  const o3 = new Organ3D(ctx.host, {pack:'lunger', moveGLSL:MOVE, uniforms:U, labels:LABELS, view:[.12, .08, 1], dist:1.05});

  /* ---------- Alveolen (tegning) ---------- */
  const sc = scene2d(ctx.host, '0 0 600 420', 'Tegning av en alveole med en kapillær under: oksygen går fra lufta inn i blodet, karbondioksid går motsatt vei'), S = sc.querySelector('svg');
  S.innerHTML = `<defs><linearGradient id="capG" x1="0" x2="1"><stop offset="0" stop-color="#5a5fb4"/><stop offset=".45" stop-color="#b8304a"/><stop offset="1" stop-color="#d42b2b"/></linearGradient>
      <radialGradient id="alvG" cx=".5" cy=".4" r=".7"><stop offset="0" stop-color="#3b2a33"/><stop offset="1" stop-color="#26191f"/></radialGradient></defs>
    <g font-family="Inter Tight,system-ui,sans-serif">
    <rect width="600" height="420" fill="#140e12"/>
    <circle cx="70" cy="120" r="92" fill="url(#alvG)" stroke="#c98a95" stroke-width="2.5" opacity=".7"/><circle cx="535" cy="110" r="96" fill="url(#alvG)" stroke="#c98a95" stroke-width="2.5" opacity=".7"/>
    <circle cx="300" cy="160" r="128" fill="url(#alvG)" stroke="#e7a3ae" stroke-width="3"/>
    <text x="300" y="96" text-anchor="middle" fill="#f3e6ea" font-size="22" font-weight="700">Alveole</text>
    <text x="300" y="118" text-anchor="middle" fill="#cfb3bb" font-size="15" font-style="italic" font-family="Source Serif 4,Georgia,serif">alveolus pulmonis</text>
    <text x="300" y="146" text-anchor="middle" fill="#ffb0a6" font-size="15" font-weight="600">PO₂ 13,3 kPa</text><text x="300" y="166" text-anchor="middle" fill="#a8c2ff" font-size="15" font-weight="600">PCO₂ 5,3 kPa</text>
    <g id="aType2"><ellipse cx="190" cy="66" rx="22" ry="14" fill="#c77c8c" stroke="#f0b8c4"/><circle cx="184" cy="64" r="2.5" fill="#fff3c4"/><circle cx="194" cy="69" r="2.5" fill="#fff3c4"/><circle cx="198" cy="61" r="2" fill="#fff3c4"/>
      <text x="166" y="40" fill="#f6d7de" font-size="13" text-anchor="end" data-f="surfaktant type2">Type II-celle lager surfaktant</text></g>
    <path id="capP" d="M -10 352 C 120 352, 170 296, 300 296 C 430 296, 480 352, 610 352" fill="none" stroke="url(#capG)" stroke-width="54" stroke-linecap="round"/>
    <path d="M -10 352 C 120 352, 170 296, 300 296 C 430 296, 480 352, 610 352" fill="none" stroke="rgba(0,0,0,.18)" stroke-width="40"/>
    <g id="rbcs"></g><g id="gas"></g>
    <g id="mem" data-f="membran diffusjon"><line x1="300" y1="288" x2="300" y2="268" stroke="#fff" stroke-width="1.2"/><circle cx="300" cy="278" r="16" fill="none" stroke="#ffd23f" stroke-width="2"/>
      <path d="M318 270 L408 230" stroke="#ffd23f" stroke-width="1.5"/><text x="412" y="226" fill="#ffd23f" font-size="13.5" font-weight="600">Respirasjonsmembranen</text><text x="412" y="243" fill="#e8d9a0" font-size="12.5">bare ~0,5 µm tykk</text></g>
    <text x="14" y="404" fill="#aab4ff" font-size="13">← Fra lungearterien: oksygenfattig blod</text>
    <text x="586" y="404" fill="#ff9b8f" font-size="13" text-anchor="end">Til lungevenene: oksygenrikt blod →</text>
    <g transform="translate(16,22)" font-size="13"><circle r="5" cx="5" cy="-4" fill="#ff7b6b"/><text x="16" y="0" fill="#e6edf5">O₂</text><circle r="5" cx="55" cy="-4" fill="#8fb4ff"/><text x="66" y="0" fill="#e6edf5">CO₂</text></g>
    <g id="hb" data-f="hb transport hoyre venstre" transform="translate(500,250)"><rect x="-62" y="-50" width="124" height="96" rx="12" fill="rgba(10,14,20,.8)" stroke="#3a4554"/>
      <text x="0" y="-31" text-anchor="middle" fill="#e6edf5" font-size="12.5" font-weight="600">Hemoglobin</text><g id="hbS"></g><text id="hbT" x="0" y="38" text-anchor="middle" fill="#ffb0a6" font-size="12.5"></text></g>
    </g>`;
  const capP = S.querySelector('#capP'), capLen = capP.getTotalLength(), rbcG = S.querySelector('#rbcs'), gasG = S.querySelector('#gas');
  const hbS = S.querySelector('#hbS'); [[-20, -10], [20, -10], [-20, 18], [20, 18]].forEach(([x, y]) => svgEl('circle', {cx:x, cy:y - 2, r:11, fill:'#3a2030', stroke:'#c98a95'}, hbS));
  const hbDots = [...hbS.children];
  const NR = 9, rbcs = Array.from({length:NR}, (_, i) => ({s:i / NR, e:svgEl('ellipse', {rx:15, ry:9, stroke:'rgba(0,0,0,.35)', 'stroke-width':1.5}, rbcG)}));
  const watch = svgEl('circle', {r:20, fill:'none', stroke:'#ffd23f', 'stroke-width':2.5}, rbcG);
  const gas = Array.from({length:22}, (_, i) => ({o2:i % 3 !== 2, ph:Math.random(), x:200 + Math.random() * 200, e:svgEl('circle', {r:4.5}, gasG)}));
  const rbcCol = sat => { const k = Math.max(0, Math.min(1, (sat - 70) / 28)); return `rgb(${Math.round(lerp(120, 222, k))},${Math.round(lerp(50, 40, k))},${Math.round(lerp(118, 44, k))})`; };
  const capSat = s => { const tt = Math.max(0, (s - .18) / .64) * .75; return s < .18 ? 75 : hill(PO2c(tt)); };   // posisjon langs kapillæren → metning
  let fEls = [...S.querySelectorAll('[data-f]')], lastF = null;

  /* ---------- Samspillet ---------- */
  let mode = 'lunger', breathClock = 0;
  const hudCache = {v:''};
  const hud = s => { if (s !== hudCache.v){ hudCache.v = s; ctx.hud.textContent = s; } };
  const api = {
    modes:[{m:'lunger', label:'Lungene i 3D'}, {m:'alveole', label:'Alveolen'}],
    sound:'Pustelyd', dragText:'',
    credit:'3D-lungene, mellomgulvet og brystkassen er fra Z-Anatomy (CC BY-SA 4.0), som bygger på BodyParts3D. Bevegelsene, tegningene og diagrammene er laget for denne nettsiden.',
    period:c => PERIOD[panelOf(c)],
    applyView(c, m, now, force){ mode = m; useChart(panelOf(c));
      sc.hidden = m !== 'alveole'; ctx.hint.style.visibility = m === 'alveole' ? 'hidden' : '';
      if (o3.ready){ o3.highlight(c.view?.hi || [], c.view?.dim || []); if (force || now) o3.home(now); } },
    home(){ o3.ready && o3.home(); },
    timeAt(e){ return chart ? chart.timeAt(e) : null; },
    frame({t, prev, dt, real, ch, range, focus}){
      const k = panelOf(ch); if (k !== chartKey) useChart(k);
      chart.draw(t, focus, range, ch);
      // Lungevolumet som 3D-lungene viser
      let V;
      if (k === 'pust'){ V = FRC + breath(t); if (dt > 0 && prev < .05 && t >= .05) ctx.noise(1.8, .5, 700); if (dt > 0 && prev < 2.05 && t >= 2.05) ctx.noise(2.4, .35, 500); }
      else if (k === 'volum') V = spiro(t);
      else { if (!ctx.st.frozen) breathClock = (breathClock + real) % 5; V = FRC + breath(breathClock); }
      const b = (V - FRC) / (TLC - FRC); U.uB.value = b; U.uDrop.value = .1 * b;
      if (o3.ready && !ctx.loading.hidden){ ctx.loading.hidden = true; o3.highlight(ch.view?.hi || [], ch.view?.dim || []); }
      // Teksten øverst
      if (k === 'pust') hud(`${t < 2 ? 'Innånding' : 'Utånding'} · ${fmt(t, 1)} s · ${Math.round(breath(t))} ml`);
      else if (k === 'volum') hud(`${t < 10 || t >= 21.5 ? 'Rolig pust' : t < 14 ? 'Maksimal innånding' : t < 19 ? 'Maksimal utånding' : 'Tilbake til FRC'} · ${Math.round(spiro(t))} ml i lungene`);
      else if (k === 'gass') hud(`${fmt(t, 2)} s i kapillæren · PO₂ ${fmt(PO2c(t))} kPa · PCO₂ ${fmt(PCO2c(t))} kPa`);
      else { const P = o2u(t), r = focus.includes('hoyre') ? 4.6 : focus.includes('venstre') ? 2.6 : 3.5; hud(`PO₂ ${fmt(P)} kPa · metning ${Math.round(hill(P, r))} %`); }
      if (mode !== 'alveole') return;
      // Alveolen: røde blodceller som skifter farge, og gassmolekyler som går hver sin vei
      const fk = focus.join(' ');
      if (fk !== lastF){ lastF = fk; fEls.forEach(e => e.style.display = e.dataset.f.split(' ').some(f => focus.includes(f)) ? '' : 'none'); }
      const still = ctx.st.frozen || ctx.st.scrub, sp = still ? 0 : real * .07;
      for (const r of rbcs){ r.s = (r.s + sp) % 1; const p = capP.getPointAtLength(r.s * capLen); r.e.setAttribute('cx', p.x); r.e.setAttribute('cy', p.y); r.e.setAttribute('fill', rbcCol(capSat(r.s))); }
      let ws = null;
      if (k === 'gass') ws = .18 + t / .75 * .64;
      watch.style.display = ws == null ? 'none' : '';
      if (ws != null){ const p = capP.getPointAtLength(ws * capLen); watch.setAttribute('cx', p.x); watch.setAttribute('cy', p.y); }
      for (const g of gas){ if (!still) g.ph = (g.ph + real * .35) % 1;
        const a = g.o2 ? g.ph : 1 - g.ph, y = lerp(205, 300, a), x = g.x + Math.sin(g.ph * 6 + g.x) * 6;
        g.e.setAttribute('cx', x); g.e.setAttribute('cy', y); g.e.setAttribute('fill', g.o2 ? '#ff7b6b' : '#8fb4ff'); g.e.setAttribute('opacity', Math.sin(Math.PI * g.ph).toFixed(2)); }
      const sat = k === 'o2' ? hill(o2u(t), focus.includes('hoyre') ? 4.6 : focus.includes('venstre') ? 2.6 : 3.5) : k === 'gass' ? hill(PO2c(t)) : 97;
      hbDots.forEach((d, i) => d.setAttribute('fill', sat / 25 > i + .5 ? '#e0302a' : '#3a2030'));
      S.querySelector('#hbT').textContent = `${Math.round(sat)} % mettet`;
    },
  };
  useChart('pust');
  return api;
}
