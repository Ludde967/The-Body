/* Bildet til leksjonen om hjertesyklusen: 3D-hjertet (hjerte3d.js) og Wiggers-diagrammet, styrt av samme klokke. */
import { Heart3D } from './hjerte3d.js?v=9921fa7c';
export async function create(ctx){
  /* ---------- Modellen: én hjertesyklus på 0,8 s (puls 75) ---------- */
  const T = 0.8;
  const EV = {MC:0.16, AO:0.21, AC:0.45, MO:0.53};                // mitral lukkes, aorta åpnes, aorta lukkes, mitral åpnes
  const PHASES = [
    {a:0, b:.16, n:'Atriesystole', d:'Forkamrene trekker seg sammen'},
    {a:.16, b:.21, n:'Isovolumetrisk kontraksjon', d:'Alle klaffer lukket, trykket stiger'},
    {a:.21, b:.45, n:'Utdrivning', d:'Blodet pumpes ut'},
    {a:.45, b:.53, n:'Isovolumetrisk relaksasjon', d:'Alle klaffer lukket, trykket faller'},
    {a:.53, b:.65, n:'Rask fylling', d:'Ventriklene fylles'},
    {a:.65, b:.8, n:'Diastase', d:'Langsom fylling'},
  ];
  // Monoton kubisk interpolasjon (Fritsch–Carlson): glatte kurver uten oversving
  function curve(pts){
    const x = pts.map(p => p[0]), y = pts.map(p => p[1]), n = x.length, d = [], m = new Array(n);
    for (let i = 0; i < n-1; i++) d[i] = (y[i+1]-y[i]) / (x[i+1]-x[i]);
    m[0] = d[0]; m[n-1] = d[n-2];
    for (let i = 1; i < n-1; i++) m[i] = d[i-1]*d[i] <= 0 ? 0 : (d[i-1]+d[i]) / 2;
    for (let i = 0; i < n-1; i++){
      if (d[i] === 0){ m[i] = m[i+1] = 0; continue; }
      const a = m[i]/d[i], b = m[i+1]/d[i], s = a*a + b*b;
      if (s > 9){ const t = 3/Math.sqrt(s); m[i] = t*a*d[i]; m[i+1] = t*b*d[i]; }
    }
    return t => {
      t = ((t % T) + T) % T;
      let i = 0; while (i < n-2 && t > x[i+1]) i++;
      const h = x[i+1]-x[i], s = (t-x[i]) / h, s2 = s*s, s3 = s2*s;
      return (2*s3-3*s2+1)*y[i] + (s3-2*s2+s)*h*m[i] + (-2*s3+3*s2)*y[i+1] + (s3-s2)*h*m[i+1];
    };
  }
  const LVP = curve([[0,4],[.06,5],[.11,8.5],[.145,6.5],[.16,8],[.185,38],[.21,80],[.24,104],[.29,119],[.35,118],[.41,108],[.45,99],[.48,62],[.51,24],[.53,10],[.55,4],[.59,2.5],[.67,3.5],[.8,4]]);
  const LAP = curve([[0,5],[.06,6.5],[.11,10],[.145,7],[.16,7.8],[.18,9],[.21,4],[.27,4],[.35,7],[.45,11],[.53,13],[.56,9],[.61,5],[.68,4.5],[.8,5]]);
  const AOP = curve([[0,86],[.12,82],[.21,80],[.24,102],[.29,116],[.35,116],[.41,107],[.45,99],[.465,94],[.485,99],[.53,97],[.63,93],[.72,89.5],[.8,86]]);
  const LVV = curve([[0,108],[.05,109],[.14,122],[.16,122],[.21,122],[.25,100],[.31,72],[.38,57],[.45,52],[.53,52],[.58,78],[.66,100],[.74,106],[.8,108]]);
  const ECG = curve([[0,0],[.03,.15],[.06,0],[.13,0],[.137,-.12],[.15,1.15],[.163,-.3],[.175,0],[.3,.04],[.38,.32],[.44,0],[.8,0]]);
  const ATV = curve([[0,.55],[.05,.55],[.14,.12],[.16,.18],[.45,1],[.53,1.02],[.62,.6],[.8,.55]]);   // forkammervolum, relativt
  const dV = t => (LVV(t + .002) - LVV(t - .002)) / .004;                                                // ml/s
  const phaseAt = t => PHASES.find(p => t >= p.a && t < p.b) || PHASES[5];
  const avOpen = t => t < EV.MC || t >= EV.MO ? 1 : 0;
  const slOpen = t => t >= EV.AO && t < EV.AC ? 1 : 0;
  const ease = (v, k) => v + (k - v) * .35;

  let flowMax = {av:1, ej:1};
  { let a = 0, e = 0; for (let t = 0; t < T; t += .002){ const v = dV(t); if (avOpen(t)) a = Math.max(a, v); if (slOpen(t)) e = Math.max(e, -v); } flowMax = {av:a, ej:e}; }

  /* ---------- Wiggers-diagrammet ---------- */
  const G = ctx.chart;
  const X0 = 42, X1 = 410, xs = t => X0 + t / T * (X1 - X0);
  const P = {y0:34, y1:190, max:130}, Vb = {y0:210, y1:282, min:40, max:130}, E = {y0:300, y1:350}, S = {y:368};
  const yP = v => P.y1 - v / P.max * (P.y1 - P.y0), yV = v => Vb.y1 - (v - Vb.min) / (Vb.max - Vb.min) * (Vb.y1 - Vb.y0), yE = v => E.y1 - 12 - v * 28;
  const pathOf = (fn, y) => { let d = ''; for (let i = 0; i <= 320; i++){ const t = i / 320 * T; d += (i ? 'L' : 'M') + xs(t).toFixed(1) + ',' + y(fn(Math.min(t, T - 1e-4))).toFixed(1); } return d; };
  const PH_COL = ['#2b3c55','#5a3a64','#6a2f39','#5a3a64','#284d47','#22323f'];
  G.innerHTML = `<g font-family="Inter Tight,system-ui,sans-serif" font-size="10.5" fill="#9fb0c2">
    <rect id="focusBand" x="0" y="${P.y0 - 22}" width="0" height="${S.y + 12 - P.y0 + 22}" fill="#3b82d6" opacity=".14" rx="4"/>
    ${PHASES.map((p, i) => `<rect x="${xs(p.a)}" y="6" width="${xs(p.b) - xs(p.a)}" height="16" fill="${PH_COL[i]}"/><text x="${(xs(p.a) + xs(p.b)) / 2}" y="18" text-anchor="middle" fill="#e6edf5" font-weight="600">${i + 1}</text>`).join('')}
    <rect x="${xs(EV.MC)}" y="22" width="${xs(EV.AC) - xs(EV.MC)}" height="3" fill="#ff8a7a"/>
    <text x="${(xs(EV.MC) + xs(EV.AC)) / 2}" y="34" text-anchor="middle" fill="#ffb3a8" font-size="10">systole</text>
    ${[0, 40, 80, 120].map(v => `<line x1="${X0}" x2="${X1}" y1="${yP(v)}" y2="${yP(v)}" stroke="#223040"/><text x="${X0 - 6}" y="${yP(v) + 3.5}" text-anchor="end">${v}</text>`).join('')}
    <text x="4" y="${(P.y0 + P.y1) / 2}" transform="rotate(-90 10 ${(P.y0 + P.y1) / 2})" text-anchor="middle" fill="#7f90a3">mmHg</text>
    ${[50, 120].map(v => `<line x1="${X0}" x2="${X1}" y1="${yV(v)}" y2="${yV(v)}" stroke="#223040"/><text x="${X0 - 6}" y="${yV(v) + 3.5}" text-anchor="end">${v}</text>`).join('')}
    <text x="4" y="${(Vb.y0 + Vb.y1) / 2}" transform="rotate(-90 10 ${(Vb.y0 + Vb.y1) / 2})" text-anchor="middle" fill="#7f90a3">ml</text>
    <text x="4" y="${yE(0)}" transform="rotate(-90 10 ${yE(0)})" text-anchor="middle" fill="#7f90a3">EKG</text>
    ${[[EV.MC, 'MC'], [EV.AO, 'AÅ'], [EV.AC, 'AL'], [EV.MO, 'MÅ']].map(([t]) => `<line x1="${xs(t)}" x2="${xs(t)}" y1="${P.y0 - 6}" y2="${S.y + 8}" stroke="#4b5b6e" stroke-dasharray="2 3"/>`).join('')}
    <path d="${pathOf(AOP, yP)}" fill="none" stroke="#ff6b6b" stroke-width="2.2"/>
    <path d="${pathOf(LVP, yP)}" fill="none" stroke="#e9eef5" stroke-width="2.4"/>
    <path d="${pathOf(LAP, yP)}" fill="none" stroke="#c49bff" stroke-width="2"/>
    <path d="${pathOf(LVV, yV)}" fill="none" stroke="#5ec8ff" stroke-width="2.4"/>
    <path d="${pathOf(ECG, yE)}" fill="none" stroke="#7ee08a" stroke-width="1.8"/>
    <text x="${xs(.6)}" y="${yP(101)}" fill="#ff8f8f">Aorta</text>
    <text x="${xs(.545)}" y="${yP(30)}" fill="#ffffff">Venstre ventrikkel</text>
    <text x="${xs(.62)}" y="${yP(13)}" fill="#cfb0ff">Venstre forkammer</text>
    <text x="${X1}" y="${yV(118) - 4}" fill="#8fdcff" text-anchor="end">Volum, venstre ventrikkel</text>
    <text x="${xs(.035)}" y="${yE(.3)}" fill="#9fe7a7" text-anchor="middle">P</text><text x="${xs(.15)}" y="${yE(1.15) - 3}" fill="#9fe7a7" text-anchor="middle">QRS</text><text x="${xs(.38)}" y="${yE(.4)}" fill="#9fe7a7" text-anchor="middle">T</text>
    <text x="${xs(EV.AC) + 4}" y="${yP(90)}" fill="#ff8f8f" font-size="9.5" id="lIncis" opacity="0">incisur</text>
    <text x="${xs(.11)}" y="${yP(22)}" fill="#cfb0ff" font-size="9.5" text-anchor="middle" class="awave" opacity="0">a</text>
    <text x="${xs(.18)}" y="${yP(22)}" fill="#cfb0ff" font-size="9.5" text-anchor="middle" class="awave" opacity="0">c</text>
    <text x="${xs(.5)}" y="${yP(25)}" fill="#cfb0ff" font-size="9.5" text-anchor="middle" class="awave" opacity="0">v</text>
    <g id="svLab" opacity="0"><line x1="${xs(.47)}" x2="${xs(.47)}" y1="${yV(122)}" y2="${yV(52)}" stroke="#8fdcff" stroke-width="1.2"/><line x1="${xs(.17)}" x2="${xs(.49)}" y1="${yV(122)}" y2="${yV(122)}" stroke="#8fdcff" stroke-dasharray="2 2"/>
      <text x="${xs(.478)}" y="${yV(90)}" fill="#8fdcff" font-size="9.5">slagvolum 70 ml</text><text x="${xs(.2)}" y="${yV(126)}" fill="#8fdcff" font-size="9.5">EDV 120</text><text x="${xs(.38)}" y="${yV(46)}" fill="#8fdcff" font-size="9.5">ESV 50</text></g>
    <text x="${X0}" y="${S.y + 4}" fill="#7f90a3">Toner</text>
    <rect x="${xs(EV.MC)}" y="${S.y - 6}" width="${xs(.19) - xs(EV.MC)}" height="12" rx="3" fill="#e9eef5" id="s1"/><text x="${xs(.175)}" y="${S.y + 20}" text-anchor="middle" fill="#cfd8e3">1. tone</text>
    <rect x="${xs(EV.AC)}" y="${S.y - 5}" width="${xs(.47) - xs(EV.AC)}" height="10" rx="3" fill="#e9eef5" id="s2"/><text x="${xs(.46)}" y="${S.y + 20}" text-anchor="middle" fill="#cfd8e3">2. tone</text>
    <line id="cur" x1="0" x2="0" y1="6" y2="${S.y + 10}" stroke="#ffd23f" stroke-width="1.6"/>
    <circle id="dLV" r="4" fill="#fff"/><circle id="dAO" r="4" fill="#ff6b6b"/><circle id="dLA" r="3.5" fill="#c49bff"/><circle id="dV" r="4" fill="#5ec8ff"/><circle id="dE" r="3.5" fill="#7ee08a"/>
  </g>`;
  const cur = G.querySelector('#cur'), dots = {dLV:[LVP, yP], dAO:[AOP, yP], dLA:[LAP, yP], dV:[LVV, yV], dE:[ECG, yE]};
  function drawChart(t, focus, range){
    const x = xs(t); cur.setAttribute('x1', x); cur.setAttribute('x2', x);
    for (const id in dots){ const [fn, y] = dots[id], e = G.querySelector('#' + id); e.setAttribute('cx', x); e.setAttribute('cy', y(fn(t))); }
    const fb = G.querySelector('#focusBand');
    if (range && (range[1] - range[0]) < T - .01){ fb.setAttribute('x', xs(range[0])); fb.setAttribute('width', xs(range[1]) - xs(range[0])); } else fb.setAttribute('width', 0);
    G.querySelector('#s1').setAttribute('opacity', t >= EV.MC && t < .2 ? 1 : .35); G.querySelector('#s2').setAttribute('opacity', t >= EV.AC && t < .48 ? 1 : .35);
    G.querySelector('#lIncis').setAttribute('opacity', focus.includes('incisur') ? 1 : 0);
    G.querySelector('#svLab').setAttribute('opacity', focus.includes('sv') ? 1 : 0);
    G.querySelectorAll('.awave').forEach(e => e.setAttribute('opacity', focus.includes('acv') ? 1 : 0));
  }

  /* ---------- 3D-hjertet ---------- */
  G.setAttribute('aria-label', 'Wiggers-diagram: trykk i aorta, venstre ventrikkel og venstre forkammer, volum i venstre ventrikkel, EKG og hjertetoner gjennom én hjertesyklus');
  ctx.host.setAttribute('aria-label', 'Roterbart 3D-hjerte som slår');
  ctx.chartTitle.hidden = true;
  ctx.loadTxt.textContent = 'Laster 3D-hjertet …';
  const heart = new Heart3D(ctx.host);
  let lastCh = null, lastMode = null;
  const api = {
    modes:[{m:'hel', label:'Hele hjertet'}, {m:'delt', label:'Delt i to'}, {m:'xray', label:'Gjennomsiktig'}],
    sound:'Hjertelyd', dragText:'Dra den gule streken for å se hver fase. Hjertet følger med.',
    credit:'3D-hjertet er fra Z-Anatomy (CC BY-SA 4.0), som bygger på BodyParts3D. Bevegelsene, tekstene og diagrammene er laget for denne nettsiden. Puls rundt 75.',
    period:() => T,
    applyView(c, m, now, force){ lastCh = c; lastMode = m; if (!heart.ready) return;
      const changed = heart.mode !== m; heart.setMode(m); heart.highlight(c.view?.hi || []); if (changed || force || now) heart.home(now); },
    home(){ if (heart.ready) heart.home(); },
    timeAt(e){ const r = G.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * 420; return Math.max(0, Math.min(T - 1e-4, (x - X0) / (X1 - X0) * T)); },
    frame({t, prev, dt, ch, range}){
      if (dt > 0){ if (prev < EV.MC && t >= EV.MC) ctx.thump(48, .16, .9); if (prev < EV.AC && t >= EV.AC) ctx.thump(70, .11, .7); }
      if (heart.ready) heart.setState(heartState(t, dt, ch.focus || []));
      drawChart(t, ch.focus || [], range); drawPin(ch); drawHud(t);
    },
  };
  { const wait = setInterval(() => { if (heart.ready){ clearInterval(wait); ctx.loading.hidden = true; if (lastCh) api.applyView(lastCh, lastMode, true); } }, 100);
    setTimeout(() => { if (!heart.ready) ctx.loadTxt.textContent = 'Laster 3D-hjertet … (det tar litt tid på tregt nett)'; }, 5000); }
  function heartState(t, dt, focus){
    const V = LVV(t), f = Math.max(0, Math.min(1, (V - 52) / 70)), pulse = (a, b) => t >= a && t < b ? Math.sin((t - a) / (b - a) * Math.PI) : 0;
    const av = avEase.v += ((avOpen(t) * (t >= .62 || t < .02 ? .75 : 1)) - avEase.v) * (dt > .1 ? 1 : .3);
    const sl = slEase.v += (slOpen(t) - slEase.v) * (dt > .1 ? 1 : .3);
    return {vs:1 - f, as:t < .2 ? Math.max(0, Math.min(1, (.55 - ATV(t)) / .4)) : 0, elA:pulse(0, .09), elV:pulse(.14, .2) * .8,
      open:{tri:av, mit:av, pul:sl, aor:sl}, dt,
      flow:{vein:.35, av:Math.max(0, dV(t)) / flowMax.av * avOpen(t), ej:Math.max(0, -dV(t)) / flowMax.ej * slOpen(t)},
      el:{show:focus.includes('electric'), sa:pulse(0, .05), av:pulse(.05, .135), his:t >= .13 && t < .18 ? (t - .13) / .045 : -1}};
  }
  const avEase = {v:1}, slEase = {v:0};
  let lastHud = '';
  function drawHud(t){
    const ph = phaseAt(t), i = PHASES.indexOf(ph), sys = t >= EV.MC && t < EV.AC, key = i + '' + sys;
    if (key !== lastHud){ lastHud = key; ctx.hud.textContent = `${i + 1}. ${ph.n} · ${sys ? 'systole' : 'diastole'}`; }
  }
  // Punktet som forklares, merket i diagrammet
  const pinG = document.createElementNS('http://www.w3.org/2000/svg', 'g'); pinG.setAttribute('font-family', 'Inter Tight,system-ui,sans-serif'); G.querySelector('g').appendChild(pinG);
  let pinFor = null;
  function drawPin(c){
    if (pinFor === c) return; pinFor = c;
    if (c.pin === undefined){ pinG.innerHTML = ''; return; }
    const x = xs(c.pin), left = c.pin > .5, w = c.title.length * 5.4;
    pinG.innerHTML = `<line x1="${x}" x2="${x}" y1="${P.y0 - 8}" y2="${S.y + 8}" stroke="#ffffff" stroke-width="1.2" stroke-dasharray="3 3" opacity=".8"/>
      <rect x="${left ? x - 18 - w : x + 6}" y="${P.y0 + 2}" width="${w + 12}" height="17" rx="8" fill="#ffffff"/>
      <text x="${left ? x - 12 : x + 12}" y="${P.y0 + 14}" font-size="10.5" font-weight="600" fill="#10161f" text-anchor="${left ? 'end' : 'start'}">${c.title}</text>`;
  }
  return api;
}
