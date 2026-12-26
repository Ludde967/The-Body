/* Oppgavedelen: flashkort, flervalg, kasuistikker, rekkefølge, skriveoppgaver, navn på modellen, pek på modellen,
   repetisjon, eksamensmodus og fremgang. Fagstoffet ligger i fag/<tema>.json, modellene i modeller/. */
import { lager, status, sett, beregn, omTid, tell } from './lagring.js?v=9b0167ba';
import { sjekkNavn } from './navn.js?v=6db1aba3';

const MODULES = [
  {navn:'Skjelett', href:'skjelett.html'}, {navn:'Muskler', href:'muskler.html'}, {navn:'Organer', href:'organer.html'}, {navn:'Blodårer', href:'blodarer.html'}, {navn:'Nerver', href:'nerver.html'},
  {navn:'Fysiologi', href:'fysiologi.html'}, {navn:'Oppgaver', href:'oppgaver.html', her:true}, {navn:'Flashkort', href:'flashkort.html'},
  {navn:'Farmakologi'}, {navn:'Sykdomslære'},
];
document.getElementById('mods').innerHTML = MODULES.map(m => m.href ? `<a href="${m.href}" ${m.her ? 'aria-current="page"' : ''}>${m.navn}</a>` : `<span>${m.navn}<small>kommer</small></span>`).join('');

// Rekkefølgen her er rekkefølgen på siden. Nytt tema: legg til en linje og en fil i fag/
const TEMAER = [['hjerte', '#e5484d'], ['lunger', '#3b82d6'], ['nyrer', '#d9a23a'], ['fordoyelse', '#4fb37c'], ['nerve', '#a77be0'], ['hormoner', '#c2559b'], ['blod', '#5f7bd1'], ['bevegelse', '#1d9a8c'], ['kjonn', '#ef7d57']];
const TYPER = {
  kort: ['Flashkort', 'Se navnet, si hva det er, og snu kortet.', 'kort'],
  flervalg: ['Flervalg', 'Fire svar, ett er riktig. Du får forklaringen etterpå.', 'spørsmål'],
  kasus: ['Kasuistikk', 'En pasienthistorie med spørsmål, slik som på eksamen.', 'historier'],
  rekke: ['Sett i rekkefølge', 'Dra trinnene i riktig rekkefølge.', 'oppgaver'],
  skriv: ['Skriveoppgaver', 'Forklar med egne ord. Så ser du riktig svar og bestemmer om du besto.', 'oppgaver'],
  bygg: ['Pek på modellen', 'Du får et navn og skal trykke på riktig sted i 3D.', 'strukturer'],
};
const app = document.getElementById('app');
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const stokk = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--){ const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const hash = s => { let h = 5381; for (const c of s) h = (h * 33 ^ c.codePointAt(0)) >>> 0; return h.toString(36); };
const stor = s => s[0].toUpperCase() + s.slice(1);
const prosent = (a, b) => b ? Math.round(a / b * 100) : 0;

let SPRAK = lager.get('kroppen-sprak') === 'la' ? 'la' : 'no';
let RETNING = lager.get('kroppen-ov-retning') === 'fakta' ? 'fakta' : 'navn';
const FAG = new Map(); let MODELLER = {}, ALLE = [];
const navnPa = (s, l = SPRAK) => l === 'la' ? s.la : s.no;
const begge = s => `<b>${esc(s.no)}</b> <span class="la" lang="la">${esc(s.la)}</span>`;

/* ---------- Fagstoffet ---------- */
function byggOppgaver(){
  ALLE = [];
  for (const [id, c] of TEMAER){
    const f = FAG.get(id); f.c = c; const ny = (type, nokkel, data) => ALLE.push({key:`${id}:${type}:${nokkel}`, tema:id, type, ...data});
    for (const [no, la, tekst] of f.kort) ny('kort', hash(la || no), {no, la, tekst});
    for (const [q, a] of f.sporsmal) ny('kort', hash(q), {q, tekst:a});
    for (const [q, alt, hvorfor] of f.flervalg) ny('flervalg', hash(q), {q, alt, hvorfor});
    for (const k of f.kasus) ny('kasus', k.id, {k});
    for (const [q, steg, hvorfor] of f.rekke) ny('rekke', hash(q), {q, steg, hvorfor});
    for (const s of f.skriv) ny('skriv', s.id, {s});
    for (const [mid, m] of Object.entries(MODELLER)) if (m.tema === id) m.spor.forEach((s, k) => ny('bygg', mid + '.' + s.id, {mid, k, s}));
  }
}
const finn = (tema, type) => ALLE.filter(o => (!tema || o.tema === tema) && (!type || o.type === type));

/* ---------- 3D-modellen: én visning som flyttes dit den trengs ---------- */
let visning = null, laster = null;
const vert = document.createElement('div'); vert.className = 'm3d';
async function modell(plass, mid, hendelser){
  plass.replaceWith(vert); vert.querySelector('.laster')?.remove();
  const nr = laster = {}; const beskjed = document.createElement('div'); beskjed.className = 'laster'; beskjed.textContent = 'Laster modellen …';
  try {
    if (!visning || visning.id !== mid) vert.append(beskjed);
    const { Modell } = await import('./modell.js?v=f19cb412');
    if (nr !== laster) return null;
    if (!visning){ visning = new Modell(vert, {onPek:k => visning.hend.pek?.(k), onNal:k => visning.hend.nal?.(k)});
      const b = document.createElement('button'); b.type = 'button'; b.className = 'nullstill'; b.textContent = 'Rett opp'; b.onclick = () => visning.hjem(); vert.append(b); }
    visning.hend = {};
    if (visning.id !== mid) await visning.last(mid); else visning.hjem();
    if (nr !== laster) return null;
    beskjed.remove(); visning.hend = hendelser || {}; visning.visNaler([]); visning.kanPeke = !!visning.hend.pek; visning.farg(); return visning;
  } catch (e){ console.error(e); if (nr === laster) beskjed.textContent = 'Modellen kunne ikke lastes. Sjekk nettforbindelsen, eller gå videre til neste oppgave.'; vert.append(beskjed); return null; }
}

/* ---------- Hovedsiden ---------- */
const strek = (t, c) => `<span class="strek" style="--c:${c}" role="img" aria-label="${t.kan} av ${t.totalt} kan du, ${t.laerer} holder du på å lære"><i style="width:${prosent(t.kan, t.totalt)}%"></i><i style="width:${prosent(t.laerer, t.totalt)}%"></i></span>`;
function ramme(html, smal){ rydd(); app.className = smal ? 'smal' : ''; app.innerHTML = html; scrollTo({top:0}); }
let ryddes = [];
function rydd(){ laster = null; vert.remove(); ryddes.forEach(f => f()); ryddes = []; }
const seg = (navn, data, verdi, valg) => `<div><p class="etikett">${navn}</p><div class="seg" role="group" aria-label="${navn}">${valg.map(([v, t]) => `<button data-${data}="${v}" aria-pressed="${String(verdi) === String(v)}">${t}</button>`).join('')}</div></div>`;

function hjem(){
  const t = tell(ALLE), anatomi = Object.values(lager.json('kroppen-kort', {})).filter(v => Array.isArray(v) && v[1] <= Date.now()).length;
  ramme(`<h1>Oppgaver</h1><p class="lead">Øv på hvordan kroppen virker, ett tema om gangen eller alt blandet. Det du bommer på, kommer igjen til du kan det.</p>
    <div class="topp">
      <section class="stor rep"><h2>Repetisjon</h2><p>${t.klar ? `${t.klar} ${t.klar === 1 ? 'oppgave er klar' : 'oppgaver er klare'} til å tas igjen nå.` : t.ganger ? 'Du er à jour. Kom tilbake i morgen, eller lær noe nytt.' : 'Oppgavene du gjør, dukker opp her når det er på tide å ta dem igjen.'}${anatomi ? ` I tillegg venter ${anatomi} <a href="flashkort.html">anatomikort</a>.` : ''}</p>
        <button class="btn main" data-start="${t.klar ? 'rep' : 'nytt'}">${t.klar ? `Repeter ${Math.min(t.klar, 20)} nå` : 'Lær 15 nye'}</button></section>
      <section class="stor"><h2>Eksamensmodus</h2><p>Blandede oppgaver på tid. Du får poengsum og fasit til slutt.</p><a class="btn" href="#eksamen">Sett opp eksamen</a></section>
    </div>
    <h2>Temaer</h2><div class="temaer">${TEMAER.map(([id, c]) => { const l = finn(id), k = tell(l); return `<a class="tema" style="--c:${c}" href="#${id}"><b>${esc(FAG.get(id).navn)}</b><small>${k.totalt} oppgaver · ${k.kan} kan du${k.klar ? ` · ${k.klar} å repetere` : ''}</small>${strek(k, c)}</a>`; }).join('')}</div>
    <h2>Øv på én oppgavetype fra alle temaene</h2><div class="typer">${typeknapper()}</div>
    <div class="rad"><a class="btn ghost" href="#fremgang">Se fremgangen din</a><a class="btn ghost" href="flashkort.html">Flashkort i anatomi</a></div>`);
}
const typeknapper = tema => Object.entries(TYPER).map(([type, [navn, tekst, enhet]]) => { const l = finn(tema, type); if (!l.length) return ''; const k = tell(l);
  return `<button class="type" data-ov="${type}" data-tema="${tema || ''}"><b>${navn}</b><span>${tekst}</span><small>${l.length} ${enhet} · ${k.kan} kan du</small></button>`; }).join('');

function temaside(id){
  const f = FAG.get(id), l = finn(id), k = tell(l), mod = Object.entries(MODELLER).filter(([, m]) => m.tema === id);
  ramme(`<a class="tilbake" href="#">← Alle temaer</a><h1>${esc(f.navn)}</h1>
    <p class="lead">${k.totalt} oppgaver. Du kan ${k.kan} og holder på å lære ${k.laerer}.${k.klar ? ` ${k.klar} er klare til repetisjon.` : ''}</p>
    <div class="valg">${seg('Språk på navnene', 'sprak', SPRAK, [['no', 'Norsk'], ['la', 'Latin']])}${seg('Flashkortet viser først', 'retning', RETNING, [['navn', 'Navnet'], ['fakta', 'Forklaringen']])}</div>
    <div class="typer" style="--c:${f.c}"><button class="type" data-start="bland" data-tema="${id}"><b>Bland alt</b><span>15 oppgaver av alle typer. Det du skal repetere, kommer først.</span><small>anbefalt</small></button>${typeknapper(id)}</div>
    ${mod.length ? `<h2>Sett navn på delene</h2><div class="modeller">${mod.map(([mid, m]) => { const t = tell(l.filter(o => o.mid === mid)); return `<div class="mrad"><div><b>${esc(m.navn)}</b><small>${m.spor.length} navn · ${t.kan} kan du</small></div><button class="btn ghost" data-navn="dra" data-mid="${mid}">Dra navnene</button><button class="btn ghost" data-navn="skriv" data-mid="${mid}">Skriv navnene</button></div>`; }).join('')}</div>` : ''}`);
}

/* ---------- Økt: en kø med oppgaver ---------- */
let okt = null;
const forst = (l, n) => { // forfalte først (de du bommer mest på øverst), så nye, så resten
  const na = Date.now(), klar = [], ny = [], rest = [];
  for (const o of stokk(l)){ const s = status(o.key); !s ? ny.push(o) : s.forfall <= na ? klar.push(o) : rest.push(o); }
  klar.sort((a, b) => status(b.key).bom - status(a.key).bom); return [...klar, ...ny, ...rest].slice(0, n);
};
// Oppgaver på samme modell tas etter hverandre, så modellen ikke må lastes på nytt hele tiden
const samle = l => { const ut = [], brukt = new Set(); for (const o of l){ if (brukt.has(o)) continue; ut.push(o); brukt.add(o); if (o.mid) for (const p of l) if (p.mid === o.mid && !brukt.has(p)){ ut.push(p); brukt.add(p); } } return ut; };
// Bland typene, så ikke flashkortene (som det er flest av) tar hele økten
function blanding(l, n){
  const grupper = Object.keys(TYPER).map(t => forst(l.filter(o => o.type === t), n)).filter(g => g.length), ut = [];
  while (ut.length < n && grupper.some(g => g.length)) for (const g of grupper) if (g.length && ut.length < n) ut.push(g.shift());
  return samle(stokk(ut));
}
function start(liste, navn, tilbake){
  if (!liste.length) return;
  okt = {ko:liste.slice(), i:0, antall:liste.length, res:new Map(), navn, tilbake}; vis();
}
function vis(){
  const Q = okt; if (Q.i >= Q.ko.length) return oppsummering();
  const o = Q.ko[Q.i], f = FAG.get(o.tema);
  ramme(`<div class="ohode"><span><b>${esc(Q.navn)}</b></span><span>${Math.min(Q.i + 1, Q.ko.length)} av ${Q.ko.length}</span></div><div class="fremd"><i style="width:${prosent(Q.i, Q.ko.length)}%"></i></div>
    <div id="oppg" style="--c:${f.c}"></div><div class="rad" id="handling"></div><div class="rad"><button class="btn ghost" data-slutt>Avslutt økten</button></div>`, o.type !== 'bygg');
  VIS[o.type](document.getElementById('oppg'), o, document.getElementById('handling'));
}
function svar(o, r){ // r: 1 feil, 2 delvis, 3 riktig
  sett(o.key, r); if (!okt.res.has(o.key)) okt.res.set(o.key, {o, r});
  if (r === 1 && o.type === 'kort') okt.ko.splice(Math.min(okt.i + 5, okt.ko.length), 0, o);
}
function neste(){ if (!okt) return; okt.i++; vis(); }
function nesteknapp(h, tekst = 'Neste'){ h.innerHTML = `<button class="btn main" data-neste>${tekst}</button>`; h.firstChild.focus({preventScroll:true}); }
function oppsummering(){
  const Q = okt, v = [...Q.res.values()], n = r => v.filter(x => x.r === r).length, feil = v.filter(x => x.r === 1).map(x => x.o); okt = null;
  if (!v.length) return location.hash === Q.tilbake ? rute() : (location.hash = Q.tilbake);
  ramme(`<h1>Økten er ferdig</h1><p class="lead">Du gjorde ${v.length} oppgaver. De kommer igjen når det er på tide å repetere dem.</p>
    <div class="tabell">${[['Riktig med en gang', 3, '--ok'], ['Delvis riktig', 2, '--delvis'], ['Må øves mer', 1, '--feil']].map(([t, r, c]) => `<div class="trad"><span>${t}</span><span class="strek" style="--c:var(${c})"><i style="width:${prosent(n(r), v.length)}%"></i></span><span>${n(r)}</span></div>`).join('')}</div>
    ${feil.length ? `<h2>Disse bommet du på</h2><div class="gjennom">${feil.map(o => `<details class="p0"><summary><i>Feil</i><span>${esc(tittel(o))}</span></summary><div>${fasit(o)}</div></details>`).join('')}</div>` : ''}
    <div class="rad">${feil.length ? '<button class="btn main" id="igjen">Øv på disse igjen</button>' : ''}<a class="btn ${feil.length ? 'ghost' : 'main'}" href="${Q.tilbake}">Tilbake til oppgavene</a></div>`, true);
  document.getElementById('igjen')?.addEventListener('click', () => start(samle(feil), Q.navn, Q.tilbake));
}
const tittel = o => o.q || (o.type === 'kort' ? o.no : o.type === 'kasus' ? o.k.tittel : o.type === 'skriv' ? o.s.q : `${o.s.no} (${MODELLER[o.mid].navn.toLowerCase()})`);
const fasit = o => o.type === 'flervalg' ? `<b>${esc(o.alt[0])}</b><br>${esc(o.hvorfor)}` : o.type === 'kort' ? esc(o.tekst) : o.type === 'rekke' ? esc(o.steg.join(' → ')) + '<br>' + esc(o.hvorfor)
  : o.type === 'kasus' ? esc(o.k.lering) : o.type === 'skriv' ? esc(o.s.fasit) : begge(o.s);
const melding = (ok, tit, tekst) => `<div class="svar ${ok ? 'ok' : 'feil'}" role="status"><b class="tit">${tit}</b><p>${tekst}</p></div>`;

/* ---------- Oppgavetypene ---------- */
const VIS = {
  kort(el, o, h){
    const la = SPRAK === 'la' && o.la, navn = la ? o.la : o.no, andre = la ? o.no : o.la, tema = esc(FAG.get(o.tema).navn);
    const ord = o.no?.toLowerCase().slice(0, 6), snudd = !o.q && RETNING === 'fakta' && !o.tekst.toLowerCase().includes(ord);
    const foran = o.q ? `<p class="stort q">${esc(o.q)}</p>` : snudd ? `<p class="over">Hva heter dette på ${la ? 'latin' : 'norsk'}?</p><p class="stort q">${esc(o.tekst)}</p>` : `<p class="over">Hva er dette, og hva gjør det?</p><p class="stort ${la ? 'la' : ''}">${esc(navn)}</p>`;
    const bak = o.q ? `<p class="over">${esc(o.q)}</p><p class="svartekst">${esc(o.tekst)}</p>` : `<p class="stort ${la ? 'la' : ''}">${esc(navn)}</p><p class="andre ${la ? '' : 'la'}">${esc(andre)}</p><p>${esc(o.tekst)}</p>`;
    el.innerHTML = `<div class="fc" id="fc" role="button" tabindex="0" aria-label="Snu kortet"><span class="merke">${tema}</span><div class="midt">${foran}</div><p class="hint">Trykk på kortet for å snu det</p></div><div id="vurder"></div><p class="tast">Tastatur: mellomrom snur kortet, og 1, 2 og 3 gir svar.</p>`;
    h.innerHTML = ''; let snu = false; const fc = el.querySelector('#fc');
    const vend = () => { if (snu) return; snu = true; fc.innerHTML = `<span class="merke">${tema}</span><div class="midt" aria-live="polite">${bak}</div>`; const na = Date.now();
      el.querySelector('#vurder').innerHTML = `<div class="vurder">${[[1, 'Igjen'], [2, 'Vanskelig'], [3, 'Kunne']].map(([r, t]) => `<button class="r${r}" data-r="${r}"><b>${t}</b><small>${omTid(beregn(o.key, r, na).forfall - na)}</small></button>`).join('')}</div>`; };
    const gi = r => { if (!snu) return; snu = false; svar(o, r); neste(); };
    fc.onclick = vend; el.querySelector('#vurder').onclick = e => { const b = e.target.closest('[data-r]'); if (b) gi(+b.dataset.r); };
    tast(e => { if ((e.key === ' ' || e.key === 'Enter') && !snu && !e.target.closest?.('.btn')){ e.preventDefault(); vend(); } else if ('123'.includes(e.key)) gi(+e.key); });
  },
  flervalg(el, o, h){ el.innerHTML = '<div></div><p class="tast">Tastatur: 1 til 4 velger svar, og Enter går videre.</p>'; h.innerHTML = '';
    valg(el.firstChild, [o.q, o.alt, o.hvorfor], rett => { svar(o, rett ? 3 : 1); nesteknapp(h); }); },
  kasus(el, o, h){
    let i = 0, rette = 0; const k = o.k; h.innerHTML = '';
    el.innerHTML = `<div class="historie"><h2>${esc(k.tittel)}</h2><p>${esc(k.historie)}</p></div><div id="ks"></div>`;
    const ks = el.querySelector('#ks'), ett = () => { ks.innerHTML = `<p class="over">Spørsmål ${i + 1} av ${k.spm.length}</p><div></div>`; h.innerHTML = '';
      valg(ks.lastChild, k.spm[i], rett => { rette += rett; i++;
        if (i < k.spm.length){ h.innerHTML = '<button class="btn main">Neste spørsmål</button>'; h.firstChild.onclick = ett; h.firstChild.focus({preventScroll:true}); return; }
        svar(o, rette === k.spm.length ? 3 : rette * 2 >= k.spm.length ? 2 : 1);
        ks.insertAdjacentHTML('beforeend', `<div class="svar"><b class="tit">Du fikk ${rette} av ${k.spm.length}. Husk dette:</b><p>${esc(k.lering)}</p></div>`); nesteknapp(h); }); };
    ett();
  },
  rekke(el, o, h){
    el.innerHTML = `<p class="over">Sett i riktig rekkefølge. Dra, eller bruk pilene.</p><p class="spm">${esc(o.q)}</p><div></div>`;
    const R = rekkeliste(el.lastChild, blandet(o.steg)); h.innerHTML = '<button class="btn main">Sjekk rekkefølgen</button>';
    h.firstChild.onclick = () => { const n = R.las(o.steg), alle = n === o.steg.length; svar(o, alle ? 3 : n * 2 >= o.steg.length ? 2 : 1);
      el.insertAdjacentHTML('beforeend', melding(alle, alle ? 'Riktig rekkefølge!' : `${n} av ${o.steg.length} står på riktig plass`, (alle ? '' : `<ol>${o.steg.map(s => `<li>${esc(s)}</li>`).join('')}</ol>`) + esc(o.hvorfor))); nesteknapp(h); };
  },
  skriv(el, o, h){
    const s = o.s, kl = 'kroppen-ov-utkast-' + o.key;
    el.innerHTML = `<p class="over">Skriv det du kan, som på en eksamen.</p><p class="spm">${esc(s.q)}</p><textarea id="txt" aria-label="Svaret ditt" placeholder="Skriv svaret ditt her"></textarea>`;
    const t = el.querySelector('#txt'); t.value = lager.get(kl) || ''; h.innerHTML = '<button class="btn main">Vis riktig svar</button><span class="note"></span>';
    const kn = h.firstChild, nok = () => { const ok = t.value.trim().length >= 15; kn.disabled = !ok; h.lastChild.textContent = ok ? '' : 'Skriv et svar først, så ser du det riktige.'; };
    t.oninput = () => { lager.set(kl, t.value); nok(); }; nok();
    kn.onclick = () => {
      h.innerHTML = '';
      el.innerHTML = `<p class="spm">${esc(s.q)}</p><div class="to"><section class="ark"><h2>Svaret ditt</h2><p>${esc(t.value.trim())}</p></section><section class="ark fasit"><h2>Riktig svar</h2><p>${esc(s.fasit)}</p></section></div>
        <section class="ark" style="margin-top:14px"><h2>Kryss av det du fikk med</h2><ul class="punkter">${s.punkter.map(p => `<li><label><input type="checkbox"><span>${esc(p)}</span></label></li>`).join('')}</ul></section>
        <section class="dom"><h2>Besto du?</h2><p id="ant">Sammenlign svarene og bestem selv.</p><div class="rad par"><button class="btn ok" data-r="3">Bestått</button><button class="btn feil" data-r="1">Ikke bestått</button></div></section>`;
      scrollTo({top:0});
      el.onchange = () => { const n = el.querySelectorAll('.punkter input:checked').length; el.querySelector('#ant').textContent = `Du fikk med ${n} av ${s.punkter.length} punkter. Du bestemmer selv om det holder.`; };
      el.onclick = e => { const b = e.target.closest('[data-r]'); if (!b) return; el.onclick = null; svar(o, +b.dataset.r); lager.set(kl, ''); neste(); };
    };
  },
  async bygg(el, o, h){
    const la = SPRAK === 'la'; let ferdig = false, M = null;
    el.innerHTML = `<div class="arbeid"><div id="plass" class="m3d"></div><div><p class="over">${esc(MODELLER[o.mid].navn)}. Trykk på</p><p class="spm ${la ? 'la' : ''}" lang="${la ? 'la' : 'nb'}">${esc(navnPa(o.s))}</p><div id="fb" aria-live="polite"></div></div></div>`;
    h.innerHTML = '<button class="btn ghost">Vis svaret</button>'; const fb = el.querySelector('#fb');
    // Feil svar: det du trykket på blir rødt, det riktige grønt, og resten gjennomsiktig så begge synes
    const slutt = (r, k) => { ferdig = true; svar(o, r); if (M) M.kanPeke = false;
      fb.innerHTML = (k === undefined ? '' : melding(false, 'Feil', `Du trykket på ${begge(M.spor[k])} (rød).`)) + melding(true, r > 1 ? 'Riktig!' : 'Riktig svar er grønt', begge(o.s));
      M?.farg(k === undefined ? {[o.k]:'ok'} : {[k]:'feil', [o.k]:'ok'}, r === 1); nesteknapp(h); };
    h.firstChild.onclick = () => slutt(1);
    M = await modell(el.querySelector('#plass'), o.mid, {pek(k){
      if (ferdig || k === null) return; k === o.k ? slutt(3) : slutt(1, k); }});
    if (M && ferdig){ M.kanPeke = false; M.farg({[o.k]:'ok'}, true); } // «Vis svaret» før modellen var lastet
    if (!M && h.isConnected && !ferdig && okt?.ko[okt.i] === o && laster) nesteknapp(h, 'Gå videre');
  },
};
const blandet = steg => { let r; do r = stokk(steg); while (r.every((s, i) => s === steg[i])); return r; };
function tast(f){ const g = e => { if (!e.ctrlKey && !e.metaKey && !e.altKey && !/input|textarea/i.test(e.target.tagName)) f(e); }; addEventListener('keydown', g); ryddes.push(() => removeEventListener('keydown', g)); }

// Flervalg: første alternativ i dataene er det riktige, og rekkefølgen stokkes
function valg(el, [q, alt, hvorfor], ferdig){
  const r = stokk(alt.map((t, i) => i)); let gjort = false;
  el.innerHTML = `<p class="spm">${esc(q)}</p><div class="alts">${r.map((i, n) => `<button class="alt" data-i="${i}"><i>${n + 1}</i><span>${esc(alt[i])}</span></button>`).join('')}</div>`;
  const velg = i => { if (gjort || !el.isConnected) return; gjort = true;
    el.querySelectorAll('.alt').forEach(b => { b.disabled = true; if (+b.dataset.i === 0) b.classList.add('rett'); else if (+b.dataset.i === i) b.classList.add('galt'); });
    el.insertAdjacentHTML('beforeend', melding(i === 0, i === 0 ? 'Riktig!' : `Riktig svar er: ${esc(alt[0])}`, esc(hvorfor))); ferdig(i === 0); };
  el.onclick = e => { const b = e.target.closest('.alt'); if (b) velg(+b.dataset.i); };
  tast(e => { const n = '1234'.indexOf(e.key); if (n >= 0 && e.key) velg(r[n]); });
}
// Liste som kan sorteres med dra, piler eller tastatur
function rekkeliste(el, steg, endret){
  const ol = document.createElement('ol'); ol.className = 'rekke'; el.append(ol); let last = false;
  ol.innerHTML = steg.map(s => `<li><i></i><span>${esc(s)}</span><button type="button" data-d="-1" aria-label="Flytt opp">↑</button><button type="button" data-d="1" aria-label="Flytt ned">↓</button></li>`).join('');
  const nr = () => [...ol.children].forEach((li, i) => li.firstChild.textContent = i + 1), verdi = () => [...ol.children].map(li => li.children[1].textContent); nr();
  ol.onclick = e => { const b = e.target.closest('button'); if (!b || last) return; const li = b.parentNode, x = b.dataset.d < 0 ? li.previousElementSibling : li.nextElementSibling; if (!x) return; b.dataset.d < 0 ? x.before(li) : x.after(li); nr(); b.focus(); endret?.(verdi()); };
  ol.onpointerdown = e => { const li = e.target.closest('li'); if (!li || last || e.target.closest('button') || e.button) return; e.preventDefault(); let y0 = e.clientY; li.classList.add('dras'); li.setPointerCapture(e.pointerId);
    li.onpointermove = m => { let dy = m.clientY - y0; const p = li.previousElementSibling, n = li.nextElementSibling;
      if (p && dy < -(p.offsetHeight + 6) / 2){ y0 -= p.offsetHeight + 6; p.before(li); } else if (n && dy > (n.offsetHeight + 6) / 2){ y0 += n.offsetHeight + 6; n.after(li); }
      dy = m.clientY - y0; li.style.transform = `translateY(${dy}px)`; nr();
      if (m.clientY < 70) scrollBy(0, -8); else if (m.clientY > innerHeight - 70) scrollBy(0, 8); };
    li.onpointerup = li.onpointercancel = () => { li.onpointermove = li.onpointerup = li.onpointercancel = null; li.classList.remove('dras'); li.style.transform = ''; endret?.(verdi()); }; };
  return {verdi, las(f){ last = true; ol.classList.add('ferdig'); let n = 0; [...ol.children].forEach((li, i) => { const ok = li.children[1].textContent === f[i]; n += ok; li.classList.add(ok ? 'rett' : 'galt'); li.querySelectorAll('button').forEach(b => b.remove()); if (!ok) li.insertAdjacentHTML('beforeend', `<small>skal være ${f.indexOf(li.children[1].textContent) + 1}</small>`); }); return n; }};
}

/* ---------- Sett navn på delene: dra eller skriv ---------- */
async function settNavn(mid, mate){
  okt = null; const m = MODELLER[mid], la = SPRAK === 'la', tema = m.tema;
  ramme(`<a class="tilbake" href="#${tema}">← ${esc(FAG.get(tema).navn)}</a><h1>${esc(m.navn)}</h1>
    <p class="lead">${mate === 'dra' ? 'Dra navnet til riktig nummer. Du kan også trykke på et navn og så på nummeret.' : `Skriv navnet på ${la ? 'latin' : 'norsk'}. Trykk på et nummer i modellen for å hoppe til det.`} Modellen kan snus og zoomes.</p>
    <div class="valg">${seg('Språk', 'nsprak', SPRAK, [['no', 'Norsk'], ['la', 'Latin']])}</div>
    <div class="arbeid"><div id="plass" class="m3d"></div><div>${mate === 'dra' ? '<div class="brett" id="brett" aria-label="Navn"></div>' : ''}<ol class="ruter" id="ruter"></ol><div class="rad" id="handling"></div></div></div>`);
  app.querySelectorAll('[data-nsprak]').forEach(b => b.onclick = () => { SPRAK = b.dataset.nsprak; lager.set('kroppen-sprak', SPRAK); settNavn(mid, mate); });
  const ruter = document.getElementById('ruter'), brett = document.getElementById('brett'), h = document.getElementById('handling');
  const M = await modell(document.getElementById('plass'), mid, {nal:k => trykk(k)}); if (!M) return;
  if (matchMedia('(max-width:820px)').matches) vert.scrollIntoView({behavior:'smooth'}); // modellen og navnene skal synes samtidig
  // Nummerer ovenfra og ned, slik en figur på eksamen gjør
  const rek = M.synlige().sort((a, b) => M.naler[b].p.y - M.naler[a].p.y), nr = new Map(rek.map((k, i) => [k, i + 1])), svarK = new Map();
  let valgt = null, aktiv = null, ferdig = false;
  const lapper = stokk(rek);
  const naler = () => M.visNaler(rek.map(k => ({k, tekst:nr.get(k), klasse:ferdig ? (ferdig.get(k) ? 'rett' : 'galt') : k === aktiv ? 'aktiv' : svarK.has(k) ? 'fylt' : ''})));
  function tegn(){
    if (mate === 'dra'){
      const brukt = new Set(svarK.values());
      brett.innerHTML = lapper.map(k => brukt.has(k) ? '' : `<button class="lapp ${la ? 'la' : ''}" data-l="${k}" aria-pressed="${valgt === k}">${esc(navnPa(m.spor[k]))}</button>`).join('') || '<span class="note">Alle navnene er plassert. Trykk på et navn under for å flytte det.</span>';
      ruter.innerHTML = rek.map(k => `<li class="nr"><i>${nr.get(k)}</i><button data-rute="${k}" class="${svarK.has(k) ? 'fylt' : ''} ${la && svarK.has(k) ? 'la' : ''}">${svarK.has(k) ? esc(navnPa(m.spor[svarK.get(k)])) : '<span class="note">Slipp navnet her</span>'}</button></li>`).join('');
      h.querySelector('.btn')?.toggleAttribute('disabled', !svarK.size);
    }
    naler();
  }
  const plasser = (l, k) => { for (const [r, x] of svarK) if (x === l) svarK.delete(r); svarK.set(k, l); valgt = null; tegn(); };
  function trykk(k){ if (ferdig) return;
    if (mate === 'skriv') return ruter.querySelector(`[data-inn="${k}"]`).focus();
    if (valgt !== null) return plasser(valgt, k); if (svarK.has(k)){ valgt = svarK.get(k); svarK.delete(k); tegn(); } }
  h.innerHTML = `<button class="btn main" ${mate === 'dra' ? 'disabled' : ''}>Sjekk svarene</button>`; h.firstChild.onclick = sjekk;
  if (mate === 'dra'){
    ruter.onclick = e => { const b = e.target.closest('[data-rute]'); if (b) trykk(+b.dataset.rute); };
    brett.onclick = e => { const b = e.target.closest('[data-l]'); if (!b || e.detail) return; valgt = valgt === +b.dataset.l ? null : +b.dataset.l; tegn(); }; // tastatur
    brett.onpointerdown = e => { const b = e.target.closest('[data-l]'); if (!b || e.button) return; e.preventDefault();
      const l = +b.dataset.l, x0 = e.clientX, y0 = e.clientY, r = b.getBoundingClientRect(); let kopi = null, over = null; b.setPointerCapture(e.pointerId);
      const mal = v => { const el = document.elementFromPoint(v.clientX, v.clientY)?.closest('[data-rute]'); if (el) return +el.dataset.rute; return vert.contains(document.elementFromPoint(v.clientX, v.clientY)) ? M.nalVed(v.clientX, v.clientY) : null; };
      b.onpointermove = v => { if (!kopi && Math.hypot(v.clientX - x0, v.clientY - y0) < 6) return;
        if (!kopi){ kopi = b.cloneNode(true); kopi.classList.add('dras'); kopi.style.width = r.width + 'px'; document.body.append(kopi); b.classList.add('borte'); }
        kopi.style.left = r.left + v.clientX - x0 + 'px'; kopi.style.top = r.top + v.clientY - y0 - (v.pointerType === 'touch' ? 34 : 0) + 'px'; // over fingeren
        const n = mal(v); if (n !== over){ over = n; aktiv = n; naler(); ruter.querySelectorAll('.over').forEach(x => x.classList.remove('over')); ruter.querySelector(`[data-rute="${n}"]`)?.classList.add('over'); } };
      b.onpointerup = b.onpointercancel = v => { b.onpointermove = b.onpointerup = b.onpointercancel = null; aktiv = null; const dro = !!kopi; kopi?.remove();
        if (!dro){ valgt = valgt === l ? null : l; return tegn(); }
        const n = v.type === 'pointerup' ? mal(v) : null; n === null ? tegn() : plasser(l, n); }; };
  } else {
    ruter.innerHTML = rek.map(k => `<li class="nr"><i>${nr.get(k)}</i><input data-inn="${k}" autocomplete="off" autocapitalize="off" spellcheck="false" lang="${la ? 'la' : 'nb'}" aria-label="Navn på nummer ${nr.get(k)}"></li>`).join('');
    const merk = k => { aktiv = k; ruter.querySelectorAll('.nr').forEach(li => li.classList.toggle('aktiv', li.querySelector('input')?.dataset.inn === String(k))); M.farg(k === null ? {} : {[k]:'valgt'}, k !== null); naler(); };
    ruter.addEventListener('focusin', e => { if (!ferdig && e.target.dataset.inn) merk(+e.target.dataset.inn); });
    ruter.addEventListener('input', e => { const k = +e.target.dataset.inn; e.target.value.trim() ? svarK.set(k, e.target.value) : svarK.delete(k); });
    ruter.addEventListener('keydown', e => { if (e.key !== 'Enter') return; const n = e.target.closest('li').nextElementSibling?.querySelector('input'); n ? n.focus() : h.firstChild.focus(); });
  }
  tegn();
  function sjekk(){
    if (ferdig) return; ferdig = new Map(); const farger = {}, notat = new Map();
    for (const k of rek){ const s = m.spor[k], v = svarK.get(k); let ok;
      if (mate === 'dra') ok = v === k; else { const r = sjekkNavn(v || '', s, m.spor.filter(x => x !== s), la); ok = r === 'ok'; if (r === 'sprak') notat.set(k, `Du skrev «${v}», som er riktig på ${la ? 'norsk' : 'latin'}. Her skulle det være ${la ? 'latin' : 'norsk'}.`); else if (!ok && v) notat.set(k, `Du skrev «${v}».`); }
      if (mate === 'dra' && !ok && v !== undefined) notat.set(k, `Du satte «${navnPa(m.spor[v])}» her.`);
      ferdig.set(k, ok); farger[k] = ok ? 'ok' : 'feil'; sett(`${tema}:bygg:${mid}.${s.id}`, ok ? 3 : 1); }
    const n = [...ferdig.values()].filter(Boolean).length; brett?.remove();
    ruter.innerHTML = rek.map(k => `<li class="nr ${ferdig.get(k) ? 'rett' : 'galt'}"><i>${nr.get(k)}</i><div class="fas">${begge(m.spor[k])}${notat.has(k) ? `<small>${esc(notat.get(k))}</small>` : ferdig.get(k) ? '' : '<small>Ikke besvart.</small>'}</div></li>`).join('');
    M.farg(farger); naler();
    const andre = Object.keys(MODELLER).filter(x => MODELLER[x].tema === tema), ne = andre[(andre.indexOf(mid) + 1) % andre.length];
    ruter.insertAdjacentHTML('beforebegin', `<div class="svar ${n === rek.length ? 'ok' : ''}" role="status" style="margin:0 0 12px"><b class="tit">${n} av ${rek.length} riktige</b></div>`);
    h.innerHTML = `<button class="btn main" data-navn="${mate}" data-mid="${mid}">Prøv igjen</button>${ne !== mid ? `<button class="btn ghost" data-navn="${mate}" data-mid="${ne}">Neste: ${esc(MODELLER[ne].navn)}</button>` : ''}<button class="btn ghost" data-navn="${mate === 'dra' ? 'skriv' : 'dra'}" data-mid="${mid}">${mate === 'dra' ? 'Skriv navnene i stedet' : 'Dra navnene i stedet'}</button>`;
    if (matchMedia('(max-width:820px)').matches) scrollTo({top:0}); // modellen med fasiten først
  }
}

/* ---------- Eksamensmodus ---------- */
const EKS = Object.assign({temaer:TEMAER.map(t => t[0]), n:20}, lager.json('kroppen-ov-eksvalg', {}));
EKS.temaer = EKS.temaer.filter(id => TEMAER.some(t => t[0] === id));
let eks = null;
function eksamenOppsett(){
  const hist = lager.json('kroppen-eksamen', []);
  ramme(`<a class="tilbake" href="#">← Oppgaver</a><h1>Eksamensmodus</h1><p class="lead">Flervalg, kasuistikk, rekkefølge og 3D-modeller blandet. Du kan hoppe mellom spørsmålene, og fasiten kommer når du leverer.</p>
    <div class="valg"><div><p class="etikett">Temaer</p><div class="seg farger">${TEMAER.map(([id, c]) => `<button data-etema="${id}" style="--c:${c}" aria-pressed="${EKS.temaer.includes(id)}">${esc(FAG.get(id).navn)}</button>`).join('')}</div></div>
    ${seg('Lengde', 'en', EKS.n, [[10, '10 oppgaver, 10 min'], [20, '20 oppgaver, 20 min'], [40, '40 oppgaver, 40 min']])}</div>
    <div class="rad"><button class="btn main" id="ekstart" ${EKS.temaer.length ? '' : 'disabled'}>Start eksamen</button></div>
    ${hist.length ? `<h2>Tidligere eksamener</h2><div class="tabell">${hist.slice(-8).reverse().map(histrad).join('')}</div>` : ''}`, true);
  const lagre = () => { lager.set('kroppen-ov-eksvalg', JSON.stringify(EKS)); const y = scrollY; eksamenOppsett(); scrollTo(0, y); };
  app.querySelectorAll('[data-etema]').forEach(b => b.onclick = () => { const id = b.dataset.etema; EKS.temaer = EKS.temaer.includes(id) ? EKS.temaer.filter(x => x !== id) : [...EKS.temaer, id]; lagre(); });
  app.querySelectorAll('[data-en]').forEach(b => b.onclick = () => { EKS.n = +b.dataset.en; lagre(); });
  document.getElementById('ekstart').onclick = eksamenStart;
}
const histrad = x => `<div class="trad"><span>${new Date(x.t).toLocaleDateString('nb-NO', {day:'numeric', month:'long', year:'numeric'})}</span><span class="strek" style="--c:${x.p >= 65 ? 'var(--ok)' : 'var(--delvis)'}"><i style="width:${x.p}%"></i></span><span>${x.p} % av ${x.n}</span></div>`;
function eksamenStart(){
  const l = ALLE.filter(o => EKS.temaer.includes(o.tema)), n = EKS.n;
  const pr = t => stokk(l.filter(o => o.type === t)), kasus = pr('kasus').flatMap(o => stokk(o.k.spm).slice(0, 2).map(s => ({o, type:'valg', q:s[0], alt:s[1], hvorfor:s[2], historie:o.k})));
  const flervalg = pr('flervalg').map(o => ({o, type:'valg', q:o.q, alt:o.alt, hvorfor:o.hvorfor}));
  const rekke = pr('rekke').map(o => ({o, type:'rekke'})), bygg = pr('bygg').map((o, i) => ({o, type:i % 2 ? 'skrivnavn' : 'pek'}));
  // Omtrent halvparten flervalg, en fjerdedel kasuistikk, resten rekkefølge og modell. Mangler det av en type, fylles det opp med de andre
  const ut = [...kasus.splice(0, Math.round(n * .25)), ...rekke.splice(0, Math.round(n * .1)), ...bygg.splice(0, Math.round(n * .15))];
  ut.push(...flervalg.splice(0, n - ut.length)); for (const g of [kasus, bygg, rekke]) ut.push(...g.splice(0, n - ut.length));
  const rad = stokk(ut).sort((a, b) => (a.historie ? a.historie.id : '').localeCompare(b.historie ? b.historie.id : '')); // spørsmål til samme historie følger hverandre
  rad.forEach(s => { s.svar = null; if (s.alt) s.rekkef = stokk(s.alt.map((_, i) => i)); if (s.type === 'rekke') s.start = blandet(s.o.steg); });
  eks = {rad, i:0, slutt:Date.now() + rad.length * 6e4, start:Date.now()}; okt = null; eksamenVis();
}
function eksamenVis(){
  const E = eks, s = E.rad[E.i], o = s.o; rydd(); app.className = s.o.mid ? '' : 'smal';
  app.innerHTML = `<div class="ekshode"><div><span class="klokke" id="klokke" role="timer"></span><button class="btn" id="lever">Lever</button></div><div class="numre" aria-label="Spørsmål">${E.rad.map((x, i) => `<button data-nr="${i}" class="${x.svar !== null ? 'besvart' : ''}" aria-current="${i === E.i}" aria-label="Spørsmål ${i + 1}${x.svar !== null ? ', besvart' : ''}">${i + 1}</button>`).join('')}</div></div>
    <div id="oppg"></div><div class="rad par"><button class="btn ghost" id="forrige" ${E.i ? '' : 'disabled'}>Forrige</button><button class="btn main" id="nesteE">${E.i === E.rad.length - 1 ? 'Lever eksamen' : 'Neste'}</button></div>`;
  scrollTo({top:0}); app.querySelector('[aria-current=true]').scrollIntoView({block:'nearest', inline:'center'});
  const ur = () => { const ms = E.slutt - Date.now(), k = document.getElementById('klokke'); if (ms <= 0) return eksamenLever(true); if (k){ const sek = Math.ceil(ms / 1000); k.textContent = `${Math.floor(sek / 60)}:${String(sek % 60).padStart(2, '0')}`; k.classList.toggle('lite', sek <= 60); } };
  const iv = setInterval(ur, 500); ryddes.push(() => clearInterval(iv)); ur(); if (eks !== E) return;
  const gaTil = i => { E.i = i; eksamenVis(); }, el = document.getElementById('oppg');
  const satt = v => { s.svar = v; app.querySelector(`[data-nr="${E.i}"]`).classList.toggle('besvart', v !== null); };
  app.querySelector('.numre').onclick = e => { const b = e.target.closest('[data-nr]'); if (b) gaTil(+b.dataset.nr); };
  document.getElementById('forrige').onclick = () => gaTil(E.i - 1); document.getElementById('lever').onclick = () => eksamenBekreft();
  document.getElementById('nesteE').onclick = () => E.i === E.rad.length - 1 ? eksamenBekreft() : gaTil(E.i + 1);
  if (s.type === 'valg'){
    el.innerHTML = `${s.historie ? `<div class="historie"><h2>${esc(s.historie.tittel)}</h2><p>${esc(s.historie.historie)}</p></div>` : ''}<p class="spm">${esc(s.q)}</p><div class="alts">${s.rekkef.map((i, n) => `<button class="alt" data-i="${i}" aria-pressed="${s.svar === i}"><i>${n + 1}</i><span>${esc(s.alt[i])}</span></button>`).join('')}</div>`;
    const velg = i => { satt(i); el.querySelectorAll('.alt').forEach(b => b.setAttribute('aria-pressed', +b.dataset.i === i)); };
    el.onclick = e => { const b = e.target.closest('.alt'); if (b) velg(+b.dataset.i); }; tast(e => { const n = '1234'.indexOf(e.key); if (n >= 0) velg(s.rekkef[n]); });
  } else if (s.type === 'rekke'){
    el.innerHTML = `<p class="over">Sett i riktig rekkefølge. Dra, eller bruk pilene.</p><p class="spm">${esc(o.q)}</p><div></div>`; rekkeliste(el.lastChild, s.svar || s.start, satt);
  } else {
    const la = SPRAK === 'la', pek = s.type === 'pek';
    el.innerHTML = `<div class="arbeid"><div id="plass" class="m3d"></div><div><p class="over">${esc(MODELLER[o.mid].navn)}. ${pek ? 'Trykk på' : ''}</p>${pek ? `<p class="spm ${la ? 'la' : ''}">${esc(navnPa(o.s))}</p><p class="note">Det du har valgt, er gult. Du kan ombestemme deg.</p>` : `<p class="spm">Hva heter den gule delen på ${la ? 'latin' : 'norsk'}?</p><input class="enlinje" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Navnet">`}</div></div>`;
    const inn = el.querySelector('input'); if (inn){ inn.value = s.svar || ''; inn.oninput = () => satt(inn.value.trim() ? inn.value : null); }
    modell(el.querySelector('#plass'), o.mid, pek ? {pek(k){ if (k === null) return; satt(k); visning.farg({[k]:'valgt'}); }} : {}).then(M => { if (!M) return; if (!pek) M.farg({[o.k]:'valgt'}, true); else if (s.svar !== null) M.farg({[s.svar]:'valgt'}); });
  }
}
function eksamenBekreft(){
  const igjen = eks.rad.filter(s => s.svar === null).length; if (!igjen) return eksamenLever();
  document.querySelector('.dom')?.remove(); app.insertAdjacentHTML('beforeend', `<section class="dom" role="alertdialog" aria-label="Levere?"><h2>Vil du levere nå?</h2><p>${igjen} ${igjen === 1 ? 'spørsmål er' : 'spørsmål er'} ikke besvart.</p><div class="rad"><button class="btn main" id="jaLever">Lever likevel</button><button class="btn ghost" id="neiLever">Fortsett</button></div></section>`);
  const d = app.querySelector('.dom'); d.scrollIntoView({block:'center'}); document.getElementById('jaLever').onclick = () => eksamenLever(); document.getElementById('neiLever').onclick = () => { d.remove(); const u = eks.rad.findIndex(s => s.svar === null); eks.i = u; eksamenVis(); };
}
function eksamenLever(tid){
  const E = eks; if (!E) return; eks = null; const per = new Map();
  for (const s of E.rad){ const o = s.o, v = s.svar;
    s.p = v === null ? 0 : s.type === 'valg' ? +(v === 0) : s.type === 'pek' ? +(v === o.k) : s.type === 'skrivnavn' ? +(sjekkNavn(v, o.s, MODELLER[o.mid].spor.filter(x => x !== o.s), SPRAK === 'la') === 'ok') : o.steg.filter((x, i) => x === v[i]).length / o.steg.length;
    const t = per.get(o.tema) || [0, 0]; t[0] += s.p; t[1]++; per.set(o.tema, t); }
  // Kasuistikkspørsmål teller samlet, så historien repeteres hvis ett av svarene var feil
  const samlet = new Map(); for (const s of E.rad){ const a = samlet.get(s.o.key) || []; a.push(s.p); samlet.set(s.o.key, a); }
  for (const [k, a] of samlet){ const p = a.reduce((x, y) => x + y) / a.length; sett(k, p === 1 ? 3 : p >= .5 ? 2 : 1); }
  const sum = E.rad.reduce((a, s) => a + s.p, 0), n = E.rad.length, p = prosent(sum, n), sek = Math.round((Math.min(Date.now(), E.slutt) - E.start) / 1000);
  const hist = lager.json('kroppen-eksamen', []); hist.push({t:Date.now(), p, n, sek}); lager.set('kroppen-eksamen', JSON.stringify(hist.slice(-50)));
  const tall = x => String(Math.round(x * 10) / 10).replace('.', ',');
  const duSvarte = s => s.svar === null ? 'Ikke besvart.' : s.type === 'valg' ? esc(s.alt[s.svar]) : s.type === 'pek' ? begge(MODELLER[s.o.mid].spor[s.svar]) : s.type === 'skrivnavn' ? esc(s.svar) : `${Math.round(s.p * s.o.steg.length)} av ${s.o.steg.length} på riktig plass`;
  const riktig = s => s.type === 'valg' ? `<b>${esc(s.alt[0])}</b><br>${esc(s.hvorfor)}` : fasit(s.o), sp = s => s.type === 'valg' ? s.q : s.type === 'rekke' ? s.o.q : tittel(s.o);
  ramme(`<h1>${tid ? 'Tiden er ute' : 'Eksamen er levert'}</h1><p class="poeng">${p} %</p><p class="lead">${tall(sum)} av ${n} poeng på ${Math.floor(sek / 60)} min ${sek % 60} s. Det du bommet på, ligger nå i repetisjonen.</p>
    <h2>Per tema</h2><div class="tabell">${[...per].sort((a, b) => a[1][0] / a[1][1] - b[1][0] / b[1][1]).map(([id, [a, b]]) => `<div class="trad"><a href="#${id}">${esc(FAG.get(id).navn)}</a><span class="strek" style="--c:${FAG.get(id).c}"><i style="width:${prosent(a, b)}%"></i></span><span>${tall(a)} av ${b}</span></div>`).join('')}</div>
    <h2>Gjennomgang</h2><div class="gjennom">${E.rad.map(s => `<details class="${s.p === 1 ? 'p1' : s.p ? 'pd' : 'p0'}"><summary><i>${s.p === 1 ? 'Riktig' : s.p ? 'Delvis' : 'Feil'}</i><span>${esc(sp(s))}</span></summary><div>${s.p === 1 ? '' : `Du svarte: ${duSvarte(s)}<br>Riktig svar: `}${riktig(s)}</div></details>`).join('')}</div>
    <div class="rad"><a class="btn main" href="#eksamen">Ny eksamen</a><a class="btn ghost" href="#">Tilbake til oppgavene</a></div>`, true);
}

/* ---------- Fremgang ---------- */
function fremgang(){
  const rader = TEMAER.map(([id, c]) => ({id, c, navn:FAG.get(id).navn, t:tell(finn(id))})), alt = tell(ALLE), hist = lager.json('kroppen-eksamen', []);
  // Svakest: temaet der du bommer oftest, når du har svart nok til at det sier noe
  const svak = rader.filter(r => r.t.ganger >= 8 && r.t.bom).sort((a, b) => b.t.bom / b.t.ganger - a.t.bom / a.t.ganger)[0];
  ramme(`<a class="tilbake" href="#">← Oppgaver</a><h1>Fremgang</h1><p class="lead">Du kan ${alt.kan} av ${alt.totalt} oppgaver. En oppgave regnes som kunnskap du kan når du har svart riktig tre repetisjoner på rad.</p>
    ${svak ? `<div class="svar" style="margin:0 0 20px"><b class="tit">Øv mest på ${esc(svak.navn.toLowerCase())}</b><p>Der bommer du på ${prosent(svak.t.bom, svak.t.ganger)} % av svarene. <a href="#${svak.id}">Gå til temaet</a></p></div>` : ''}
    <h2>Per tema</h2><div class="tabell">${rader.map(r => `<div class="trad"><a href="#${r.id}">${esc(r.navn)}</a>${strek(r.t, r.c)}<span>${r.t.kan} av ${r.t.totalt}</span></div>`).join('')}</div>
    <p class="note">Sterk farge er det du kan. Svak farge er det du holder på å lære.</p>
    <h2>Per oppgavetype</h2><div class="tabell">${Object.entries(TYPER).map(([type, [navn]]) => { const t = tell(finn(null, type)); return `<div class="trad"><span>${type === 'bygg' ? 'Navn og pek på modellen' : navn}</span>${strek(t, 'var(--ok)')}<span>${t.kan} av ${t.totalt}</span></div>`; }).join('')}</div>
    ${hist.length ? `<h2>Eksamener</h2><div class="tabell">${hist.slice(-10).reverse().map(histrad).join('')}</div>` : ''}
    <p class="note" style="margin-top:20px">Fremgangen i anatomidelen (skjelett, muskler, organer og blodårer) ser du på <a href="./#fremgang">forsiden</a>.</p>`, true);
}

/* ---------- Navigasjon ---------- */
function rute(){
  okt = null; eks = null; const h = location.hash.slice(1), [del, x, y] = h.split('/');
  if (FAG.has(del)) return x && MODELLER[x] ? settNavn(x, y === 'skriv' ? 'skriv' : 'dra') : temaside(del);
  if (del === 'eksamen') return eksamenOppsett(); if (del === 'fremgang') return fremgang();
  hjem(); if (h === 'repetisjon' && tell(ALLE).klar) startValg('rep');
}
function startValg(hva, tema){
  const l = finn(tema), na = Date.now(), tilbake = '#' + (tema || '');
  if (hva === 'rep'){ const k = l.filter(o => status(o.key)?.forfall <= na).sort((a, b) => status(b.key).bom - status(a.key).bom).slice(0, 20); return start(samle(k), 'Repetisjon', tilbake); }
  if (hva === 'nytt') return start(blanding(l.filter(o => !status(o.key)).length ? l.filter(o => !status(o.key)) : l, 15), 'Nye oppgaver', tilbake);
  start(blanding(l, 15), FAG.get(tema).navn, tilbake);
}
addEventListener('hashchange', rute);
app.addEventListener('click', e => {
  const t = e.target.closest('button,a'); if (!t) return; const d = t.dataset;
  // Lenke til siden du allerede er på: da kommer det ikke noe hashchange
  if (t.tagName === 'A' && t.getAttribute('href').startsWith('#') && t.hash === location.hash.replace(/^#$/, '')) { e.preventDefault(); return rute(); }
  if (d.start) return startValg(d.start, d.tema || null);
  if (d.ov){ const l = finn(d.tema || null, d.ov), n = {kort:20, flervalg:15, kasus:5, rekke:8, skriv:5, bygg:12}[d.ov]; return start(samle(forst(l, n)), d.tema ? `${FAG.get(d.tema).navn}: ${TYPER[d.ov][0].toLowerCase()}` : TYPER[d.ov][0], '#' + (d.tema || '')); }
  if (d.navn) return settNavn(d.mid, d.navn);
  if (d.sprak || d.retning){ if (d.sprak){ SPRAK = d.sprak; lager.set('kroppen-sprak', SPRAK); } else { RETNING = d.retning; lager.set('kroppen-ov-retning', RETNING); } const y = scrollY; rute(); return scrollTo(0, y); }
  if ('neste' in d) return neste();
  if ('slutt' in d) return oppsummering();
});

try {
  const hent = u => fetch(new URL(u, import.meta.url)).then(r => { if (!r.ok) throw new Error(u); return r.json(); });
  const [m, ...f] = await Promise.all([hent('modeller/modeller.json'), ...TEMAER.map(([id]) => hent(`fag/${id}.json`))]);
  MODELLER = m.modeller; f.forEach(x => FAG.set(x.id, x)); byggOppgaver();
  lager.set('kroppen-ov-tall', JSON.stringify(Object.fromEntries(TEMAER.map(([id, c]) => [id, [FAG.get(id).navn, finn(id).length, c]])))); // forsiden bruker dette til fremgangen
  rute();
} catch (err){
  console.error(err); app.innerHTML = `<h1>Oppgaver</h1><p class="lead">Oppgavene kunne ikke lastes. Siden må åpnes fra en webserver, ikke direkte som fil. (${esc(err.message)})</p>`;
}
