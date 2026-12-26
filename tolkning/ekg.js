/* EKG på millimeterpapir, tegnet fra ekte målinger. Hver fil har åtte avledninger (I, II, V1–V6) som int16 i µV, 250 per sekund i ti sekunder.
   III, aVR, aVL og aVF regnes ut fra I og II, slik EKG-apparatet også gjør. Dra på papiret for å måle. */
import { el, $ } from './kjerne.js?v=733d99b5';
const N = 2500, HZ = 250, REKKE = [['I', 'V1'], ['II', 'V2'], ['III', 'V3'], ['aVR', 'V4'], ['aVL', 'V5'], ['aVF', 'V6']];
const lager = new Map();
export const hent = f => { if (!lager.has(f)) lager.set(f, fetch(`tolkning/ekg/${f}.bin`).then(r => { if (!r.ok) throw new Error(f); return r.arrayBuffer(); }).then(b => {
  const a = new Int16Array(b), L = {}; ['I', 'II', 'V1', 'V2', 'V3', 'V4', 'V5', 'V6'].forEach((n, i) => L[n] = a.subarray(i * N, (i + 1) * N));
  const reg = f => Float32Array.from({length:N}, (_, i) => f(L.I[i], L.II[i]));
  return Object.assign(L, {III:reg((a, b) => b - a), aVR:reg((a, b) => -(a + b) / 2), aVL:reg((a, b) => a - b / 2), aVF:reg((a, b) => b - a / 2)}); })); return lager.get(f); };
const komma = (x, d) => x.toFixed(d).replace('.', ',');

/* kun: vis bare én avledning, fra–til i sekunder, forstørret (brukes i Lær). omr: [{fra, til, t}] merkede tidsrom. lys: avledninger som skal framheves */
export async function ekg(fil, {kun = null, fra = 0, til = 10, omr = [], lys = [], maal = true} = {}){
  const L = await hent(fil);
  const v = el(`<div class="ekg"><div class="rull"><canvas></canvas></div><div class="under">${kun ? '' : '<button type="button" class="valgt" data-f="25">25 mm/s</button><button type="button" class="valgt" data-f="50">50 mm/s</button>'}${maal ? `<button type="button" class="valgt" data-m aria-pressed="false">Mål</button>` : ''}<span class="tips"></span><output aria-live="polite"></output></div></div>`);
  const c = $('canvas', v), g = c.getContext('2d'), rull = $('.rull', v), ut = $('output', v), tips = $('.tips', v); let fart = 25, mm = 4, boks = null, maler = false;
  const RAD = 21, RYTME = 24;
  function tegn(){
    const br = rull.clientWidth || 800, W = kun ? (til - fra) * 25 : 250 * fart / 25; mm = kun ? br / W : Math.max(3.4, br / 250);
    const H = kun ? Math.min(46, 420 / mm) : RAD * 6 + RYTME, dpr = Math.min(2, devicePixelRatio || 1), w = W * mm, h = H * mm;
    c.width = w * dpr; c.height = h * dpr; c.style.width = w + 'px'; c.style.height = h + 'px'; g.setTransform(dpr, 0, 0, dpr, 0, 0);
    g.fillStyle = '#fffafa'; g.fillRect(0, 0, w, h);
    for (const [st, f] of [[1, '#fae3e3'], [5, '#eeb9b9']]){ if (st === 1 && mm < 3) continue; g.strokeStyle = f; g.lineWidth = 1; g.beginPath(); for (let x = 0; x <= W; x += st){ const X = Math.round(x * mm) + .5; g.moveTo(X, 0); g.lineTo(X, h); } for (let y = 0; y <= H; y += st){ const Y = Math.round(y * mm) + .5; g.moveTo(0, Y); g.lineTo(w, Y); } g.stroke(); }
    const F = kun ? 25 : fart;
    const kurve = (n, x0, y0, a, b, skala = 10) => { const d = L[n]; g.strokeStyle = '#111'; g.lineWidth = kun ? 2.4 : 1.3; g.lineJoin = 'round'; g.beginPath(); for (let i = Math.round(a * HZ); i < Math.min(N, b * HZ); i++){ const X = (x0 + (i / HZ - a) * F) * mm, Y = (y0 - d[i] / 1000 * skala) * mm; i === Math.round(a * HZ) ? g.moveTo(X, Y) : g.lineTo(X, Y); } g.stroke(); };
    const tekst = (t, x, y, s = 15) => { g.font = `650 ${s}px "Inter Tight",system-ui,sans-serif`; g.lineWidth = 4; g.strokeStyle = '#fffafa'; g.strokeText(t, x, y); g.fillStyle = '#0f2126'; g.fillText(t, x, y); };
    if (kun){
      omr.forEach(o => { g.fillStyle = 'rgba(255,196,0,.32)'; g.fillRect((o.fra - fra) * F * mm, 0, (o.til - o.fra) * F * mm, h); });
      kurve(kun, 0, H * .62, fra, til); omr.forEach((o, i) => tekst(o.t, (o.fra - fra) * F * mm + 2, h - 12 - (i % 2) * 20)); tekst('Avledning ' + kun, 8, 20);
    } else {
      const S = W / 2 / F;                       // sekunder per kolonne
      REKKE.forEach((r, i) => r.forEach((n, k) => { if (lys.includes(n)){ g.fillStyle = 'rgba(255,196,0,.26)'; g.fillRect(k * W / 2 * mm, i * RAD * mm, W / 2 * mm, RAD * mm); } }));
      g.save(); REKKE.forEach((r, i) => r.forEach((n, k) => { g.save(); g.beginPath(); g.rect(k * W / 2 * mm, 0, W / 2 * mm, RAD * 6 * mm); g.clip(); kurve(n, k * W / 2, i * RAD + 12, 0, S); g.restore(); })); g.restore();
      omr.forEach(o => { g.fillStyle = 'rgba(255,196,0,.4)'; g.fillRect(o.fra * F * mm, RAD * 6 * mm, Math.max(6, (o.til - o.fra) * F * mm), RYTME * mm); });
      kurve('II', 0, RAD * 6 + 14, 0, 10);
      REKKE.forEach((r, i) => r.forEach((n, k) => tekst(n, k * W / 2 * mm + 5, i * RAD * mm + 17))); tekst('II, hele opptaket', 5, RAD * 6 * mm + 17);
    }
    if (boks){ const [x1, y1, x2, y2] = boks; g.fillStyle = 'rgba(12,100,112,.14)'; g.strokeStyle = '#0c6470'; g.lineWidth = 1.5; g.fillRect(x1, y1, x2 - x1, y2 - y1); g.strokeRect(x1, y1, x2 - x1, y2 - y1); }
    v.querySelectorAll('[data-f]').forEach(k => k.setAttribute('aria-pressed', +k.dataset.f === fart));
  }
  const m = $('[data-m]', v); if (m) m.onclick = () => { maler = !maler; m.setAttribute('aria-pressed', maler); c.classList.toggle('maal', maler); tips.textContent = maler ? 'Dra over det du vil måle.' : ''; if (!maler){ boks = null; ut.textContent = ''; tegn(); } };
  const pos = e => { const r = c.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  c.addEventListener('pointerdown', e => { if (!maler) return; c.setPointerCapture(e.pointerId); boks = [...pos(e), ...pos(e)]; });
  c.addEventListener('pointermove', e => { if (!maler || !c.hasPointerCapture(e.pointerId)) return; [boks[2], boks[3]] = pos(e); const s = Math.abs(boks[2] - boks[0]) / mm / (kun ? 25 : fart), mv = Math.abs(boks[3] - boks[1]) / mm / 10; tips.textContent = ''; ut.textContent = `${komma(s, 2)} s · ${komma(mv, 1)} mV${s > .25 ? ` · puls ${Math.round(60 / s)}` : ''}`; tegn(); });
  v.querySelectorAll('[data-f]').forEach(k => k.onclick = () => { fart = +k.dataset.f; boks = null; tegn(); });
  const ro = new ResizeObserver(() => tegn()); ro.observe(rull);
  v.lys = (l, o = []) => { lys = l; omr = o; tegn(); };
  v.lukk = () => ro.disconnect();
  return v;
}
