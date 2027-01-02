/* Felles søk for hele nettstedet.
   Lager søkevinduet. Knappen, snarveiene (Ctrl+K eller /) og lastingen av denne filen ligger i meny.js. Innholdet hentes fra de
   samme datafilene som sidene bruker, første gang søket åpnes, så det finnes ingen egen søkeindeks å holde ved like.

   Nytt innhold: legg til én linje i KILDER. En ny side uten egne data: legg den til i SIDER.
   - Modell: {id, navn, c, fil, liste, side, felt:[[etikett, nøkkel], …]} der hvert element har id, no, la og gjerne alt, sub og geo.
     Siden må kunne åpne «side#id» (med -h/-v når elementet finnes på begge sider).
   - Leksjon: {id:'fysiologi', navn, c, leksjon:'leksjoner/….json', side} der siden kan åpne «side#k» + kapittel-id. */
import { REGIONER } from './region/regioner.js?v=077c5620';
import { TEMAER, felt as temaFelt, mine } from './dybde/temaer.js?v=6dd0b21f';
const KILDER = [
  {id:'skjelett', navn:'Skjelett', c:'#1d9a8c', fil:'bones.json?v=4', liste:'bones', side:'skjelett.html', bein:true},
  {id:'muskler', navn:'Muskler', c:'#e5484d', fil:'muscles.json', liste:'muscles', side:'muskler.html', felt:[['Funksjon', 'f'], ['Utspring', 'o'], ['Feste', 'e'], ['Nerve', 'n']]},
  {id:'organer', navn:'Organer', c:'#e05c8a', fil:'organs.json?v=3', liste:'organs', side:'organer.html', felt:[['Hva det gjør', 'f'], ['Hvor', 'p'], ['Visste du', 'x']]},
  {id:'blodarer', navn:'Blodårer', c:'#b8324f', fil:'vessels.json?v=1', liste:'vessels', side:'blodarer.html', felt:[['Hva den gjør', 'f'], ['Kommer fra eller går til', 'u'], ['Hvor', 'p'], ['Verdt å vite', 'x']]},
  {id:'nerver', navn:'Nerver', c:'#5b7f2b', fil:'nerves.json?v=1', liste:'nerves', side:'nerver.html', felt:[['Hva den gjør', 'f'], ['Muskler', 'm'], ['Følelse', 's'], ['Utspring', 'u'], ['Forløp', 'p'], ['Verdt å vite', 'x']]},
  ...TEMAER.map(t => ({id:t.id, navn:t.navn, c:t.c, fil:`dybde/${t.data}.json`, liste:'deler', med:mine(t), side:t.id + '.html', felt:temaFelt(t)})),
  {id:'mikroskop', navn:'Mikroskop', c:'#8a4fb0', fil:'mikroskop.json', liste:'snitt', side:'mikroskop.html', felt:[['Hva du ser', 'kort'], ['Kjennes igjen på', 'kjenn'], ['Forklaring', 'f']]},
  {id:'regioner', navn:'Regioner', c:'#7a5aa8', regioner:REGIONER},
  {id:'fysiologi', navn:'Fysiologi', c:'#3b82d6', leksjon:'leksjoner/hjertesyklus.json', side:'leksjon.html?l=hjertesyklus'},
  {id:'fysiologi', navn:'Fysiologi', c:'#3b82d6', leksjon:'leksjoner/lunger.json', side:'leksjon.html?l=lunger'},
  {id:'fysiologi', navn:'Fysiologi', c:'#3b82d6', leksjon:'leksjoner/nyrer.json', side:'leksjon.html?l=nyrer'},
];
const SIDER = [
  ['Anatomi', 'anatomi.html', 'oversikt kroppen 3d'],
  ['Skjelettet i 3D', 'skjelett.html', 'bein knokler anatomi utforsk'], ['Oppgaver om skjelettet', 'skjelett.html#oppgaver', 'quiz test bein'],
  ['Musklene i 3D', 'muskler.html', 'anatomi utforsk'], ['Oppgaver om musklene', 'muskler.html#oppgaver', 'quiz test'],
  ['Hele kroppen i 3D', 'kropp.html', 'anatomi samlet kropp lag skjelett muskler organer årer nerver utforsk'],
  ['Kroppen region for region', 'regioner.html', 'anatomi topografisk eksamen samlet'], ...REGIONER.map(r => ['Oppgaver: ' + r.navn, r.fil + '#oppgaver', 'quiz test region']),
  ['Organene i 3D', 'organer.html', 'anatomi utforsk'], ['Oppgaver om organene', 'organer.html#oppgaver', 'quiz test'],
  ['Organer', 'organene.html', 'oversikt dybde nært hold'], ['Sanseorganer', 'sanser.html', 'øye øre nese tunge hud'], ['Alt om fordøyelsen', 'fordoyelsessystemet.html', 'mage tarm lever'], ['Hjerte og lunger', 'hjerte-og-lunger.html', ''], ['Hjernen og nervesystemet', 'nervesystemet.html', 'nervesystemet sentralnervesystemet'], ['Nyrer og urinveier', 'urinveiene.html', ''], ['Hormonkjertler', 'hormonsystemet.html', 'endokrinologi'], ['Kjønnsorganer', 'kjonnsorganer.html', ''], ['Blod og immunforsvar', 'blod-og-immunforsvar.html', 'lymfe'], ['Matens reise', 'matens-reise.html', 'fordøyelsen mat avføring svelging peristaltikk animasjon'],
  ...TEMAER.flatMap(t => [[t.navn + ' i 3D', t.id + '.html', 'anatomi dybde utforsk ' + t.omr.map(o => o[1]).join(' ')], ['Oppgaver: ' + t.navn, t.id + '.html#oppgaver', 'quiz test']]),
  ['Blodårene i 3D', 'blodarer.html', 'arterier vener anatomi utforsk'], ['Oppgaver om blodårene', 'blodarer.html#oppgaver', 'quiz test arterier vener'],
  ['Nervene i 3D', 'nerver.html', 'anatomi utforsk'], ['Oppgaver om nervene', 'nerver.html#oppgaver', 'quiz test'],
  ['Vevet i mikroskopet', 'mikroskop.html', 'histologi vev celler snitt preparat mikroskopi'],
  ['Oppgaver i fysiologi og organlære', 'oppgaver.html', 'quiz test kasuistikk flervalg skriveoppgaver'], ['Eksamensmodus', 'oppgaver.html#eksamen', 'eksamen oppgaver på tid'],
  ...[['hjerte', 'Hjertet og sirkulasjonen'], ['lunger', 'Lungene og pusten'], ['nyrer', 'Nyrene og væskebalansen'], ['fordoyelse', 'Fordøyelsen og leveren'], ['hormoner', 'Hormonene'],
    ['nerve', 'Nervesystemet'], ['bevegelse', 'Skjelettet og musklene'], ['blod', 'Blodet og immunforsvaret'], ['kjonn', 'Kjønnsorganene og reproduksjonen']].map(([id, n]) => ['Oppgaver: ' + n, 'oppgaver.html#' + id, 'quiz test kasuistikk']),
  ['Flashkort', 'flashkort.html', 'repetisjon kort øve'], ['Fysiologi', 'fysiologi.html', 'leksjoner animasjoner'],
  ['Repetisjonskort om hjertesyklusen', 'leksjon.html?l=hjertesyklus#kort', 'flashkort fysiologi'], ['Repetisjonskort om lungene', 'leksjon.html?l=lunger#kort', 'flashkort fysiologi respirasjon'], ['Repetisjonskort om nyrene', 'leksjon.html?l=nyrer#kort', 'flashkort fysiologi nefron'], ['Din fremgang', 'fremgang.html', 'resultater poeng'],
  ['Tolkning av undersøkelser', 'tolkning.html', 'oversikt bilder prøver'], ['Røntgen', 'rontgen.html', 'tolke bilde thorax lunger brudd pneumothorax lungebetennelse hjertesvikt'], ['CT', 'ct.html', 'tolke snitt bilde buk bryst hode blødning lungeemboli blindtarm'],
  ['MR', 'mr.html', 'tolke snitt bilde hjerne slag prolaps korsbånd t1 t2 flair'], ['EKG', 'ekg.html', 'tolke hjerterytme atrieflimmer infarkt grenblokk av-blokk'], ['Blodprøver', 'blodprover.html', 'tolke crp hemoglobin kreatinin kalium leverprøver troponin tsh'], ['Blodgass', 'blodprover.html#utforsk', 'syre base ph acidose alkalose'],
];
const FORSLAG = ['lårbein', 'femoralis', 'hjerteklaff', 'biceps', 'trochanter major', 'systole'];
const FAG = [...new Map([...KILDER, {id:'sider', navn:'Sider', c:'#6b7580'}].map(k => [k.id, k])).values()];
const MAKS = 60, SIST = 'kroppen-sok-sist';

/* ---------- Tekst: æ, ø, å, aksenter og store bokstaver skal ikke ha noe å si ---------- */
const TEGN = {'æ':'ae', 'ø':'o', 'å':'a', 'œ':'oe', 'ß':'ss'};
// Gir den forenklede teksten, og hvor hvert tegn sto i originalen (til utheving)
function forenkle(s){
  s = String(s ?? ''); let ut = ''; const pos = [];
  for (let i = 0; i < s.length; i++){
    const c = s[i].toLowerCase(), f = TEGN[c] ?? c.normalize('NFKD').replace(/[\u0300-\u036f]/g, '');
    for (const t of f){ const u = /[a-z0-9]/.test(t) ? t : ' '; if (u === ' ' && (!ut || ut.endsWith(' '))) continue; ut += u; pos.push(i); }
  }
  return {t:ut, pos};
}
// aa for å og oe for ø, for den som skriver uten norsk tastatur
const norm = s => forenkle(s).t.trim();
const ordene = q => { const n = norm(q); return n ? n.split(' ') : []; };
const KORT = {musculus:'m', musculi:'mm', arteria:'a', arteriae:'aa', vena:'v', venae:'vv', nervus:'n', nervi:'nn', ligamentum:'lig'};
const LANG = Object.fromEntries(Object.entries(KORT).map(([l, k]) => [k, l]));
// «M. biceps brachii» skal også finnes som «musculus biceps brachii», og omvendt
const varianter = s => { const n = norm(s), i = n.indexOf(' '); if (i < 0) return n ? [n] : []; const f = n.slice(0, i), b = LANG[f] || KORT[f]; return b ? [n, b + n.slice(i)] : [n]; };
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;', "'":'&#39;'}[c]));

/* ---------- Hente innholdet ---------- */
// Forklaringene og landemerkene til beina står i skjelett.html, og hentes derfra så de bare finnes ett sted
const blokk = (src, navn) => (new RegExp(`const ${navn} = \\{([\\s\\S]*?)\\n\\};`).exec(src) || [])[1] || '';
function tekster(src, navn){
  const ut = {};
  for (const m of blokk(src, navn).matchAll(/(?:'([^']+)'|([A-Za-z_]\w*))\s*:\s*'((?:[^'\\]|\\.)*)'/g)) ut[m[1] || m[2]] = m[3].replace(/\\'/g, "'");
  return ut;
}
const merker = s => [...s.matchAll(/\['([^']+)','([^']+)',\[/g)].map(m => [m[1], m[2]]);
function landemerker(src){
  const ut = {}, vert = merker((/const VERT = ([\s\S]*?);\n/.exec(src) || [])[1] || '');
  for (const m of blokk(src, 'LM').matchAll(/^ {2}([a-z0-9]+):(\[\[[\s\S]*?\]\]),?$/gm)) ut[m[1]] = merker(m[2]);
  for (const m of blokk(src, 'LM').matchAll(/([a-z0-9]+):VERT/g)) ut[m[1]] = vert;
  const id = (/const LM_ID = (.*)/.exec(src) || [])[1] || '';
  for (const m of id.matchAll(/'([^']+)':(LM\.(\w+)|\[\[.*?\]\])/g)) ut[m[1]] = m[3] ? ut[m[3]] : merker(m[2]);
  return ut;
}
const hent = async (f, somTekst) => { const r = await fetch(f); if (!r.ok) throw new Error(f); return somTekst ? r.text() : r.json(); };

function post(fag, no, la, lenke, sted, alt, felt){
  return {fag, no, la, lenke, sted, felt:felt.filter(f => f[1]),
    navn:[varianter(no), varianter(la)], alt:(alt || []).flatMap(varianter),
    tekst:norm([sted, ...felt.map(f => f[1])].join(' '))};
}
async function lesKilde(k){
  if (k.regioner) return k.regioner.flatMap(r => [post(k.id, r.navn, r.la, r.fil, 'Region', [], [['', r.om]]), ...r.steder.map(s => post(k.id, s.navn, s.la, `${r.fil}#${s.id}`, `Sted i ${r.navn.toLowerCase()}`, [], [['', s.om], ...s.fakta, ['Hos pasienten', s.klinikk]]))]);
  if (k.leksjon){
    const l = await hent(k.leksjon);
    return l.parts.flatMap(p => p.ch.map(c => post(k.id, c.title, '', `${k.side}#k${c.id}`, `${l.title} · ${p.n}`, [], c.text.map(t => ['', t]))));
  }
  const [d, src] = await Promise.all([hent(k.fil), k.bein ? hent(k.side, true).catch(() => '') : '']);
  if (!k.bein) return d[k.liste].filter(k.med || (() => true)).map(x => {
    const sider = x.paired || (x.geo && x.geo.p === undefined && x.geo.h);
    return post(k.id, x.no, x.la, `${k.side}#${x.id}${sider ? '-h' : ''}`, x.sub, x.alt, k.felt.map(([e, n]) => [e, x[n]]));
  });
  // Bein: høyre og venstre slås sammen, og hvert landemerke får sitt eget treff
  const T = tekster(src, 'T'), EKSTRA = tekster(src, 'EXTRA'), LM = landemerker(src), sett = new Map(), ut = [];
  for (const b of d[k.liste]){ const n = b.no + '|' + b.la; if (!sett.has(n) || b.side === 'h') sett.set(n, b); }
  for (const b of sett.values()){
    const base = b.id.replace(/-[vh]$/, ''), lenke = `${k.side}#${b.id}`;
    ut.push(post(k.id, b.no, b.la, lenke, b.sub, [], [['', T[b.type]], ['', EKSTRA[base]]]));
    const lm = new Map((LM[base] || LM[b.type] || []).map(m => [m.join('|'), m]));
    for (const [no, la] of lm.values()) ut.push({...post(k.id, no, la, lenke, `Landemerke på ${b.no.toLowerCase()}`, [], []), merke:true});
  }
  return ut;
}
let indeks = null, mangler = [];
function last(){
  return indeks ||= Promise.allSettled(KILDER.map(lesKilde)).then(r => {
    mangler = KILDER.filter((k, i) => r[i].status === 'rejected').map(k => k.navn);
    if (mangler.length) indeks = null;                          // prøv igjen neste gang søket åpnes
    return [...r.flatMap(x => x.value || []), ...SIDER.map(([n, h, o]) => post('sider', n, '', h, 'Side', [o], []))];
  });
}

/* ---------- Søket ---------- */
// Hvor godt ett ord treffer i en tekst: helt ord, starten av et ord, eller inne i et ord («bein» i «lårbein»)
function treff(t, o){
  let i = t.indexOf(o), best = 0;
  while (i >= 0){
    const start = i === 0 || t[i - 1] === ' ', slutt = i + o.length === t.length || t[i + o.length] === ' ';
    best = Math.max(best, start && slutt ? 3 : start ? 2 : o.length > 2 ? 1 : 0);
    if (best === 3) break;
    i = t.indexOf(o, i + 1);
  }
  return best;
}
function avstand(a, b, maks){
  if (Math.abs(a.length - b.length) > maks) return 9;
  let f = Array.from({length:b.length + 1}, (_, j) => j);
  for (let i = 1; i <= a.length; i++){
    const n = [i]; for (let j = 1; j <= b.length; j++) n[j] = Math.min(f[j] + 1, n[j - 1] + 1, f[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    if (Math.min(...n) > maks) return 9; f = n;
  }
  return f[b.length];
}
// Andre former av et ord: «nervus» og «n», og grunnformen av «lårbeinet» og «lungene»
const former = o => { const l = LANG[o] || KORT[o], stamme = o.length > 4 ? o.replace(/(ene|en|et|er|a)$/, '') : o; return [o, ...(l ? [l] : []), ...(stamme !== o && stamme.length > 2 ? [stamme] : [])]; };
// I forklaringene teller korte ord bare som hele ord, så «LAD» ikke treffer «skulderblad»
const iTekst = (t, o) => { const n = treff(t, o); return n >= (o.length < 3 ? 3 : o.length < 4 ? 2 : 1) ? n : 0; };
function poeng(p, ord, hele){
  let sum = 0;
  const navn = p.navn.flat(), sider = p.fag === 'sider';
  for (const ordet of ord){
    let s = 0;
    former(ordet).forEach((o, i) => {
      const n = Math.max(0, ...navn.map(x => treff(x, o))), a = n === 3 ? 0 : Math.max(0, ...p.alt.map(x => treff(x, o)));
      s = Math.max(s, (Math.max(n * 30, a * (sider ? 4 : 24)) || iTekst(p.tekst, o) * 4) * (i ? .9 : 1));
    });
    if (!s) return 0;
    sum += s;
  }
  sum /= ord.length;
  if (navn.includes(hele)) sum += 100; else if (ord.length === 1 && former(hele).some(x => navn.includes(x))) sum += 90; else if (p.alt.includes(hele)) sum += 70; else if (navn.some(x => x.startsWith(hele))) sum += 25;
  return sum - Math.min(9, Math.min(...navn.map(x => x.length)) / 8) - (p.merke ? 3 : 0);
}
function sok(alle, q){
  const kjor = ord => { const hele = ord.join(' ');
    return alle.map(p => [poeng(p, ord, hele), p]).filter(x => x[0] > 0).sort((a, b) => b[0] - a[0] || a[1].no.localeCompare(b[1].no, 'nb')).map(x => x[1]); };
  const ord = ordene(q); if (!ord.length) return {ord, res:[]};
  let res = kjor(ord); if (res.length) return {ord, res};
  // Uten norsk tastatur: aa for å, oe for ø
  const uten = ord.map(o => o.replace(/aa/g, 'a').replace(/oe/g, 'o'));
  if (uten.join() !== ord.join() && (res = kjor(uten)).length) return {ord:uten, res};
  // Sammensatte ord: «hjerteklaff» finner det som handler om både hjerte og klaff
  const finnes = o => alle.some(p => poeng(p, [o], o));
  const delt = uten.flatMap(o => { if (o.length > 7 && !finnes(o)) for (let i = o.length - 4; i > 3; i--){ const d = [o.slice(0, i), o.slice(i)]; if (d.every(finnes)) return d; } return [o]; });
  if (delt.length > uten.length && (res = kjor(delt)).length) return {ord:delt, res};
  // Skrivefeil: bytt hvert ukjent ord med det nærmeste ordet i navnene
  const ordbok = new Set(alle.flatMap(p => [...p.navn.flat(), ...p.alt]).flatMap(n => n.split(' ')).filter(o => o.length > 3));
  const rettet = uten.map(o => {
    if (o.length < 4 || finnes(o)) return o;
    const maks = o.length > 6 ? 2 : 1; let best = o, d = maks + 1;
    for (const w of ordbok) for (const kand of w.length > o.length ? [w, w.slice(0, o.length)] : [w]){ const a = avstand(o, kand, maks) + (kand === w ? 0 : .5); if (a < d){ d = a; best = kand; } }
    return best;
  });
  return rettet.join() === uten.join() ? {ord, res:[]} : {ord:rettet, res:kjor(rettet), rettet:rettet.join(' ')};
}
function uthev(s, ord){
  const {t, pos} = forenkle(s), på = new Set();
  for (const o of ord.flatMap(former)) for (let i = t.indexOf(o); i >= 0; i = t.indexOf(o, i + 1)){
    if (o.length < 3 && i && t[i - 1] !== ' ') continue;
    for (let j = i; j < i + o.length; j++) på.add(pos[j]);
  }
  let ut = '', inne = false; s = String(s ?? '');
  for (let i = 0; i < s.length; i++){ const m = på.has(i); if (m !== inne){ ut += m ? '<mark>' : '</mark>'; inne = m; } ut += esc(s[i]); }
  return ut + (inne ? '</mark>' : '');
}
// Et utdrag av forklaringen: der ordet står, hvis det ikke var navnet som traff
function utdrag(p, ord){
  const utenfor = ord.filter(o => !former(o).some(x => p.navn.flat().some(n => treff(n, x)))), alle = utenfor.flatMap(former);
  const f = alle.length && p.felt.find(([, t]) => alle.some(o => iTekst(norm(t), o))) || p.felt[0]; if (!f) return '';
  let t = f[1];
  const {t:n, pos} = forenkle(t), i = Math.max(-1, ...alle.map(o => o.length > 2 ? n.indexOf(o) : (' ' + n + ' ').indexOf(` ${o} `)));
  if (i >= 0 && pos[i] > 70){ const a = t.indexOf(' ', pos[i] - 50); t = '… ' + t.slice(a + 1); }
  return (f[0] ? `<b>${f[0]}:</b> ` : '') + uthev(t, utenfor);
}

/* ---------- Utseende ---------- */
const stil = document.createElement('style');
stil.textContent = `
html:has(dialog.sok[open]){overflow:hidden}
dialog.sok{--b:#fff;--i:#0f2126;--m:#52646a;--l:#d9e1e4;--h:#e9eff1;
  width:min(720px,calc(100vw - 32px));max-width:none;height:min(680px,calc(100dvh - 12vh));max-height:none;margin:8vh auto auto;padding:0;border:1px solid var(--l);border-radius:18px;background:var(--b);color:var(--i);
  font:16px/1.45 "Inter Tight",system-ui,sans-serif;box-shadow:0 30px 80px -20px rgba(0,0,0,.6);overflow:hidden}
dialog.sok[open]{display:flex;flex-direction:column}
dialog.sok::backdrop{background:rgba(8,12,15,.6)}
.sok *{box-sizing:border-box}
.sok-felt{display:flex;align-items:center;gap:10px;padding:10px 10px 10px 18px;border-bottom:1px solid var(--l);flex:none}
.sok-felt svg{width:18px;height:18px;flex:none}
.sok-felt input{flex:1;min-width:0;font:inherit;font-size:18px;border:0;outline:0;background:none;color:inherit;min-height:44px;padding:0}
.sok-felt input::placeholder{color:var(--m)}
.sok-felt input::-webkit-search-cancel-button{display:none}
.sok-felt button{font:inherit;font-size:14px;font-weight:600;min-height:40px;padding:0 14px;border:0;border-radius:10px;background:var(--h);color:inherit;cursor:pointer}
.sok-fag{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;padding:10px 16px;flex:none}
.sok-fag:empty{display:none}
.sok-fag::-webkit-scrollbar{display:none}
.sok-fag button{flex:none;display:inline-flex;align-items:center;gap:6px;font:inherit;font-size:14px;min-height:36px;padding:0 12px;border-radius:999px;border:1px solid var(--l);background:none;color:inherit;cursor:pointer}
.sok-fag button[aria-pressed=true]{background:var(--i);border-color:var(--i);color:var(--b)}
.sok-fag i,.sok-res .f i{width:9px;height:9px;border-radius:50%;background:var(--c);flex:none}
.sok-fag small{font-size:13px;opacity:.7;font-variant-numeric:tabular-nums}
.sok-status{margin:0;padding:4px 18px 8px;font-size:14px;color:var(--m);flex:none}
.sok-status:empty{display:none}
.sok-kropp{flex:1;overflow-y:auto;overscroll-behavior:contain;padding:0 8px max(12px,env(safe-area-inset-bottom))}
.sok-res a{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 12px;padding:11px 12px;border-radius:12px;text-decoration:none;color:inherit;scroll-margin:8px}
.sok-res a.paa{background:var(--h)}
.sok-res .n{font-weight:600;overflow-wrap:anywhere}
.sok-res .n em{font-family:"Source Serif 4",Georgia,serif;font-weight:400;color:var(--m);margin-left:8px}
.sok-res .f{display:inline-flex;align-items:center;gap:6px;font-size:13px;color:var(--m);white-space:nowrap;align-self:start;padding-top:2px}
.sok-res .u{grid-column:1/-1;font-size:14px;color:var(--m);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.sok-res .u b{font-weight:600}
.sok mark{background:#ffe08a;color:inherit;border-radius:3px}
.sok h2{font-size:14px;font-weight:600;color:var(--m);margin:14px 12px 8px}
.sok-tom{display:flex;flex-wrap:wrap;gap:8px;padding:0 12px}
.sok-tom button{font:inherit;font-size:15px;min-height:40px;padding:0 14px;border-radius:999px;border:1px solid var(--l);background:none;color:inherit;cursor:pointer}
.sok-tom button:hover{background:var(--h)}
.sok :focus-visible{outline:3px solid #0c6470;outline-offset:1px}
.sok-felt input:focus-visible{outline:0}
@media (max-width:600px){dialog.sok{width:100vw;height:100dvh;margin:0;border:0;border-radius:0}.sok-felt{padding-left:14px}.sok-res .n em{display:block;margin-left:0}}
`;
document.head.append(stil);

const LUPE = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>';
const dlg = document.createElement('dialog');
dlg.className = 'sok'; dlg.setAttribute('aria-label', 'Søk på hele nettsiden');
dlg.innerHTML = `<div class="sok-felt">${LUPE}<input type="search" role="combobox" aria-expanded="false" aria-controls="sokRes" aria-autocomplete="list" aria-label="Søk på hele nettsiden" placeholder="Søk på norsk eller latin" autocomplete="off" autocapitalize="none" spellcheck="false" enterkeyhint="go"><button type="button" data-lukk>Lukk</button></div>
  <div class="sok-fag" role="group" aria-label="Vis bare"></div><p class="sok-status" role="status"></p><div class="sok-kropp"></div>`;
document.body.append(dlg);
const felt = dlg.querySelector('input'), fagEl = dlg.querySelector('.sok-fag'), status = dlg.querySelector('.sok-status'), kropp = dlg.querySelector('.sok-kropp');

/* ---------- Søkevinduet ---------- */
let fag = '', valgt = 0, vist = [], runde = 0;
const sist = () => { try { const v = JSON.parse(localStorage.getItem(SIST)); return Array.isArray(v) ? v : []; } catch { return []; } };
function velg(i, rull){
  valgt = i;
  kropp.querySelectorAll('[role=option]').forEach((a, j) => { a.classList.toggle('paa', j === i); a.setAttribute('aria-selected', String(j === i)); if (j === i && rull) a.scrollIntoView({block:'nearest'}); });
  vist.length ? felt.setAttribute('aria-activedescendant', 'sok-' + i) : felt.removeAttribute('aria-activedescendant');
}
function tegnTom(){
  vist = []; fagEl.innerHTML = ''; status.textContent = ''; felt.setAttribute('aria-expanded', 'false'); felt.removeAttribute('aria-activedescendant');
  const s = sist(), knapper = l => `<div class="sok-tom">${l.map(q => `<button type="button" data-q="${esc(q)}">${esc(q)}</button>`).join('')}</div>`;
  kropp.innerHTML = (s.length ? '<h2>Sist du søkte</h2>' + knapper(s) : '') + '<h2>Prøv for eksempel</h2>' + knapper(FORSLAG);
}
async function oppdater(){
  const q = felt.value, r = ++runde;
  if (!norm(q)) return tegnTom();
  const vent = setTimeout(() => { if (r === runde) status.textContent = 'Henter innholdet …'; }, 150);
  const alle = await last(); clearTimeout(vent);
  if (r !== runde) return;
  const {ord, res, rettet} = sok(alle, q), antall = {};
  for (const p of res) antall[p.fag] = (antall[p.fag] || 0) + 1;
  if (fag && !antall[fag]) fag = '';
  const liste = fag ? res.filter(p => p.fag === fag) : res;
  vist = liste.slice(0, MAKS);
  fagEl.innerHTML = res.length ? `<button type="button" data-fag="" aria-pressed="${!fag}">Alt <small>${res.length}</small></button>` +
    FAG.filter(f => antall[f.id]).map(f => `<button type="button" data-fag="${f.id}" aria-pressed="${fag === f.id}" style="--c:${f.c}"><i></i>${f.navn} <small>${antall[f.id]}</small></button>`).join('') : '';
  const feil = mangler.length ? ` Fikk ikke lastet ${mangler.join(' og ').toLowerCase()}, så noe kan mangle.` : '';
  status.textContent = (!res.length ? `Ingen treff på «${q.trim()}». Prøv et kortere ord, eller det latinske navnet.` : rettet ? `Ingen treff på «${q.trim()}». Viser treff på «${rettet}».` : liste.length > MAKS ? `Viser de ${MAKS} beste av ${liste.length} treff.` : '') + feil;
  felt.setAttribute('aria-expanded', String(!!vist.length));
  kropp.innerHTML = `<div class="sok-res" id="sokRes" role="listbox" aria-label="Treff">${vist.map((p, i) => { const f = FAG.find(x => x.id === p.fag), u = utdrag(p, ord), sted = p.fag === 'sider' ? '' : uthev(p.sted, ord);
    return `<a role="option" id="sok-${i}" tabindex="-1" href="${esc(p.lenke)}" style="--c:${f.c}"><span class="n">${uthev(p.no, ord)}${p.la && p.la !== p.no ? `<em lang="la">${uthev(p.la, ord)}</em>` : ''}</span><span class="f"><i></i>${f.navn}</span>${sted || u ? `<span class="u">${[sted, u].filter(Boolean).join(' · ')}</span>` : ''}</a>`; }).join('')}</div>`;
  kropp.scrollTop = 0; velg(0);
}
export function apne(){ if (dlg.open) return; last(); dlg.showModal(); felt.select(); oppdater(); }
function husk(){ const q = felt.value.trim(); if (q) try { localStorage.setItem(SIST, JSON.stringify([q, ...sist().filter(x => x.toLowerCase() !== q.toLowerCase())].slice(0, 6))); } catch {} }

felt.addEventListener('input', oppdater);
dlg.addEventListener('keydown', e => {
  e.stopPropagation();                                          // sidens egne snarveier (Esc, piler, mellomrom) skal ikke slå inn bak vinduet
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') return e.preventDefault();
  if (e.target !== felt || e.isComposing) return;
  if ((e.key === 'ArrowDown' || e.key === 'ArrowUp') && vist.length){ e.preventDefault(); velg((valgt + (e.key === 'ArrowDown' ? 1 : -1) + vist.length) % vist.length, true); }
  else if (e.key === 'Enter'){ e.preventDefault(); document.getElementById('sok-' + valgt)?.click(); }
});
kropp.addEventListener('pointermove', e => { const a = e.target.closest('[role=option]'); if (a && !a.classList.contains('paa')) velg(+a.id.slice(4)); });
dlg.addEventListener('click', e => {
  if (e.target === dlg || e.target.closest('[data-lukk]')) return dlg.close();
  const b = e.target.closest('button');
  if (b?.dataset.q !== undefined){ felt.value = b.dataset.q; fag = ''; felt.focus(); return oppdater(); }
  if (b?.dataset.fag !== undefined){ fag = b.dataset.fag; felt.focus({preventScroll:true}); return oppdater(); }
  const a = e.target.closest('a[role=option]'); if (!a) return;
  husk();
  if (e.ctrlKey || e.metaKey || e.shiftKey) return;             // ny fane: la søket stå
  dlg.close();
  // Samme side: siden følger med på adressen selv. Gå ut av oppgavefanen og opp til modellen, så treffet er synlig
  const til = new URL(a.href);
  if (til.pathname === location.pathname && til.hash !== '#oppgaver'){
    const utforsk = document.getElementById('tabExplore'); if (utforsk?.getAttribute('aria-selected') === 'false') utforsk.click();
    const stage = document.getElementById('stage'); if (stage) setTimeout(() => stage.scrollIntoView({block:'nearest'}), 60);
  }
});
