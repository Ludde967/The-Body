/* Felles spiller for alle fysiologileksjonene: leksjon.html?l=<id>.
   Leksjonen (leksjoner/<id>.json) har deler og korte kapitler. Bildet (3D-modell, tegning og diagram)
   kommer fra en egen modul, oppgitt som "visual" i leksjonen. Den har dette grensesnittet:
     create(ctx) -> { modes:[{m,label}], sound?, credit, period(ch), applyView(ch, mode, now, force), home(),
                      frame({t, prev, dt, real, ch, sent, range, focus}), timeAt(e) -> t | null, ready } */
import { systemFor, KLARE, modsHtml } from './fysiologi-data.js?v=dc6eeb9d';
const $ = id => document.getElementById(id);
const store = { get(k){ try { return localStorage.getItem(k); } catch { return null; } }, set(k, v){ try { localStorage.setItem(k, v); } catch {} } };
$('mods').innerHTML = modsHtml();

const ID = (new URLSearchParams(location.search).get('l') || 'hjertesyklus').replace(/[^a-z0-9-]/g, '');
let LESSON;
try { LESSON = await (await fetch(`leksjoner/${ID}.json`)).json(); }
catch { $('lH1').textContent = 'Fant ikke leksjonen'; $('lLead').innerHTML = '<a href="fysiologi.html">Gå til fysiologien</a> for å velge en annen.'; throw new Error('ingen leksjon ' + ID); }
const SYS = systemFor(ID);
document.title = `${LESSON.title} · Fysiologi · Kroppens Oppbygning og Funksjon`;
$('lH1').textContent = LESSON.title; $('lTitle').textContent = LESSON.title;
if (LESSON.lead) $('lLead').textContent = LESSON.lead;
if (SYS){ $('crumbSys').textContent = SYS.n; $('crumbSys').href = 'fysiologi.html#' + SYS.id; $('lKicker').textContent = `Fysiologi · ${SYS.n}`; }
const CH = LESSON.parts.flatMap((p, pi) => p.ch.map((c, ci) => ({...c, part:pi, partName:p.n, num:`${pi + 1}.${ci + 1}`})));

/* ---------- Tilstand ---------- */
const st = {ch:0, sent:0, playing:false, frozen:false, scrub:false, t:0, hold:0, gen:0, voiceOn:true, soundOn:false, soundTouched:false, rate:1, voice:null,
  seen:new Set(JSON.parse(store.get('kroppen-fys-sett-' + LESSON.id) || '[]'))};
const saveSeen = () => store.set('kroppen-fys-sett-' + LESSON.id, JSON.stringify([...st.seen]));

/* ---------- Bildet ---------- */
let ac = null;
function initAudio(){ if (!ac) try { ac = new (window.AudioContext || window.webkitAudioContext)(); } catch {} if (ac && ac.state === 'suspended') ac.resume(); }
function thump(freq, dur, gain){
  if (!ac || !st.soundOn) return;
  const t0 = ac.currentTime, o = ac.createOscillator(), g = ac.createGain(), f = ac.createBiquadFilter();
  o.type = 'sine'; o.frequency.setValueAtTime(freq * 1.6, t0); o.frequency.exponentialRampToValueAtTime(freq, t0 + dur * .6);
  f.type = 'lowpass'; f.frequency.value = freq * 4;
  g.gain.setValueAtTime(0, t0); g.gain.linearRampToValueAtTime(gain, t0 + .012); g.gain.exponentialRampToValueAtTime(.001, t0 + dur);
  o.connect(f).connect(g).connect(ac.destination); o.start(t0); o.stop(t0 + dur + .05);
}
function noise(dur, gain, freq){                       // pustelyd: filtrert sus
  if (!ac || !st.soundOn) return;
  const n = Math.floor(ac.sampleRate * dur), b = ac.createBuffer(1, n, ac.sampleRate), d = b.getChannelData(0);
  for (let i = 0; i < n; i++){ const k = i / n; d[i] = (Math.random() * 2 - 1) * Math.sin(Math.PI * k) ** 1.5; }
  const s = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain(); s.buffer = b;
  f.type = 'bandpass'; f.frequency.value = freq; f.Q.value = .7; g.gain.value = gain;
  s.connect(f).connect(g).connect(ac.destination); s.start();
}
const mod = await import('./' + LESSON.visual);
const vis = await mod.create({host:$('p3d'), chart:$('chart'), chartTitle:$('chartTitle'), dragTxt:$('dragTxt'), hud:$('hPhase'), hint:$('hint3d'),
  loading:$('loading'), loadTxt:$('loadTxt'), lesson:LESSON, thump, noise, st});
$('credit').textContent = vis.credit || '';
if (vis.sound){ $('soundRow').hidden = false; $('soundLbl').textContent = vis.sound; }
$('seg3').innerHTML = vis.modes.map(x => `<button data-m="${x.m}" aria-pressed="false">${x.label}</button>`).join('');
$('seg3').hidden = vis.modes.length < 2;
let userMode = null;
const modeFor = c => userMode || c.view?.mode || vis.modes[0].m;
function setModeBtns(m){ $('seg3').querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.m === m))); }
function applyView(now, force){ const c = CH[st.ch], m = modeFor(c); setModeBtns(m); vis.applyView(c, m, now, force); }
$('seg3').addEventListener('click', e => { const b = e.target.closest('[data-m]'); if (!b) return; userMode = b.dataset.m; applyView(false, true); });
$('bHome').addEventListener('click', () => { userMode = null; applyView(false, true); vis.home(); });

/* ---------- Innhold, fremdrift og tekst ---------- */
let AUDIO = null;   // ferdige lydfiler med naturlig stemme, hvis de finnes
if (LESSON.audio) try { const r = await fetch(LESSON.audio); if (r.ok) AUDIO = await r.json(); } catch {}
if (AUDIO?.credit) $('voiceCredit').textContent = AUDIO.credit;
const words = CH.reduce((s, c) => s + c.text.join(' ').split(/\s+/).length, 0), MIN = Math.round(words / 135);
$('lMeta').textContent = `${LESSON.parts.length} deler · ${CH.length} korte kapitler · omtrent ${MIN} minutter`;
$('startNote').textContent = `Med stemme og tekst, rundt ${MIN} minutter. Du kan hoppe mellom kapitlene når du vil.`;
$('tocList').innerHTML = LESSON.parts.map((p, pi) => (p.stage && p.stage !== LESSON.parts[pi - 1]?.stage ? `<div class="stage-h">${p.stage}</div>` : '') + `<details data-p="${pi}"><summary><i>${pi + 1}</i>${p.n}</summary><ol>` +
  CH.map((c, i) => [c, i]).filter(([c]) => c.part === pi).map(([c, i]) => `<li><button type="button" data-i="${i}"><small>${c.num}</small>${c.title}</button></li>`).join('') + '</ol></details>').join('');
$('tocList').addEventListener('click', e => { const b = e.target.closest('[data-i]'); if (b){ goCh(+b.dataset.i, true); closeToc(); } });
$('prog').innerHTML = CH.map((c, i) => `<button type="button" data-i="${i}" class="${i && c.part !== CH[i - 1].part ? 'sec' : ''}" style="--w:${c.text.join(' ').length}" title="${c.num} ${c.title}" aria-label="Kapittel ${c.num}: ${c.title}"><i><b></b></i></button>`).join('');
$('prog').addEventListener('click', e => { const b = e.target.closest('[data-i]'); if (b) goCh(+b.dataset.i, true); });
function openToc(){ $('toc').classList.add('open'); $('scrim').classList.add('open'); $('bToc').setAttribute('aria-expanded', 'true'); const c = $('tocList').querySelector('[aria-current]'); c && c.focus(); }
function closeToc(){ $('toc').classList.remove('open'); $('scrim').classList.remove('open'); $('bToc').setAttribute('aria-expanded', 'false'); }
$('bToc').addEventListener('click', openToc); $('bTocClose').addEventListener('click', closeToc); $('scrim').addEventListener('click', closeToc);

function renderCaption(){
  const c = CH[st.ch];
  $('capWhere').textContent = `Del ${c.part + 1} av ${LESSON.parts.length}: ${c.partName} · kapittel ${c.num}`;
  $('capTitle').textContent = c.title;
  $('capText').innerHTML = c.text.map((x, i) => `<span class="${i < st.sent ? 'done' : i === st.sent && st.playing ? 'cur' : ''}">${x}</span>`).join(' ');
  $('prog').querySelectorAll('button').forEach((b, i) => b.style.setProperty('--f', i < st.ch || st.seen.has(i) && i !== st.ch ? '100%' : i === st.ch ? Math.round(st.sent / c.text.length * 100) + '%' : '0%'));
  $('tocList').querySelectorAll('[data-i]').forEach(b => { const i = +b.dataset.i; b.toggleAttribute('aria-current', false); if (i === st.ch) b.setAttribute('aria-current', 'step'); b.classList.toggle('seen', st.seen.has(i)); });
  $('tocList').querySelectorAll('details').forEach(d => { const pi = +d.dataset.p, mine = CH.map((x, i) => [x, i]).filter(([x]) => x.part === pi);
    d.classList.toggle('cur', pi === c.part); d.classList.toggle('done', pi !== c.part && mine.every(([, i]) => st.seen.has(i)));
    if (st.lastPart !== c.part) d.open = pi === c.part; });
  st.lastPart = c.part;
  $('bPrev').disabled = st.ch === 0; $('bNext').disabled = st.ch === CH.length - 1;
}
const rangeOf = c => c.range || [0, vis.period(c)];
function goCh(i, play){
  st.gen++; stopSpeech(); st.scrub = false; if (st.frozen) setFrozen(false);
  st.ch = Math.max(0, Math.min(CH.length - 1, i)); st.sent = 0;
  const c = CH[st.ch]; st.t = rangeOf(c)[0]; st.hold = 0; userMode = null;
  if (!st.soundTouched) setSound(!!c.sound);
  applyView(false);
  history.replaceState(null, '', '#k' + c.id);
  if (play) startPlaying(); else renderCaption();
}
function startPlaying(){ if (st.frozen) setFrozen(false); st.playing = true; $('startBox').hidden = true; setPlayBtn(); speakSentence(); }
function pause(){ st.playing = false; st.gen++; stopSpeech(); setPlayBtn(); renderCaption(); }
function setPlayBtn(){
  $('tPlay').textContent = st.playing ? 'Pause' : 'Spill av';
  $('iPlay').innerHTML = st.playing ? '<path d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z" fill="currentColor"/>' : '<path d="M7 4.5v15l12-7.5z" fill="currentColor"/>';
}

/* ---------- Stemmen: ferdige lydfiler hvis de finnes, ellers talesyntesen i nettleseren. Én setning om gangen. ---------- */
const synth = window.speechSynthesis, player = new Audio(); player.preload = 'auto';
function stopSpeech(){ if (synth) try { synth.cancel(); } catch {} try { player.pause(); } catch {} player.onended = player.onerror = null; clearTimeout(st.timer); clearTimeout(st.dog); }
const fileFor = text => AUDIO && AUDIO.files && AUDIO.files[text] ? LESSON.audio.replace(/[^/]*$/, '') + AUDIO.files[text] : null;
function speakSentence(){
  const g = ++st.gen, c = CH[st.ch], text = c.text[st.sent];
  renderCaption();
  const est = Math.max(2.2, text.split(/\s+/).length * .43) / st.rate * 1000;
  const done = () => { if (g !== st.gen) return; clearTimeout(st.dog); st.sent++;
    if (st.sent < c.text.length) speakSentence();
    else { st.seen.add(st.ch); saveSeen();
      if (st.ch < CH.length - 1) st.timer = setTimeout(() => { if (g === st.gen) goCh(st.ch + 1, true); }, 800);
      else { st.playing = false; setPlayBtn(); renderCaption(); } } };
  const file = fileFor(text);
  if (st.voiceOn && file){
    player.src = file; player.playbackRate = st.rate; player.onended = done;
    player.onerror = () => { if (g === st.gen) st.timer = setTimeout(done, est); };
    player.play().catch(() => { if (g === st.gen) st.timer = setTimeout(done, est); });
    const nx = c.text[st.sent + 1] ?? CH[st.ch + 1]?.text[0], nf = nx && fileFor(nx); if (nf) fetch(nf).catch(() => {});
  } else if (st.voiceOn && st.voice && synth){
    const u = new SpeechSynthesisUtterance(text);
    u.voice = st.voice; u.lang = st.voice.lang; u.rate = st.rate * .95;
    u.onend = done; u.onerror = e => { if (e.error !== 'interrupted' && e.error !== 'canceled') done(); };
    synth.speak(u);
    st.dog = setTimeout(done, est * 2.2 + 4000);
  } else st.timer = setTimeout(done, est + 300);
}
function pickVoices(){
  if (!synth) return [];
  const all = synth.getVoices().filter(v => /^(nb|no|nn)([-_]|$)/i.test(v.lang));
  const score = v => (/natural|online|neural|premium|enhanced/i.test(v.name) ? 4 : 0) + (/google/i.test(v.name) ? 2 : 0) + (/nb/i.test(v.lang) ? 1 : 0) + (v.localService ? 0 : 1);
  return all.sort((a, b) => score(b) - score(a));
}
function setupVoices(){
  if (AUDIO){ $('bVoice').disabled = false; $('voiceRow').hidden = true; $('vNote').hidden = true; return; }
  const vs = pickVoices(), sel = $('sVoice'), saved = store.get('kroppen-stemme');
  if (!vs.length){
    st.voice = null; $('bVoice').disabled = true; $('bVoice').setAttribute('aria-checked', 'false');
    $('vNote').hidden = false; $('vNote').textContent = synth ? 'Fant ingen norsk stemme i nettleseren din, så forklaringen går som tekst i lesetempo.' : 'Nettleseren din kan ikke lese opp tekst, så forklaringen går som tekst i lesetempo.';
    $('startNote').textContent = `Som tekst i lesetempo, rundt ${MIN} minutter. Du kan hoppe mellom kapitlene når du vil.`;
    return;
  }
  $('bVoice').disabled = false; $('vNote').hidden = true; $('bVoice').setAttribute('aria-checked', String(st.voiceOn));
  st.voice = vs.find(v => v.name === saved) || vs[0];
  $('voiceRow').hidden = vs.length < 2;
  sel.innerHTML = vs.map(v => `<option ${v === st.voice ? 'selected' : ''}>${v.name.replace(/</g, '')}</option>`).join('');
}
setupVoices();
if (synth && !AUDIO){ synth.addEventListener?.('voiceschanged', setupVoices); setTimeout(setupVoices, 700); }
const restart = () => { if (st.playing){ st.gen++; stopSpeech(); speakSentence(); } };
$('sVoice').addEventListener('change', e => { st.voice = pickVoices().find(v => v.name === e.target.value) || st.voice; store.set('kroppen-stemme', st.voice.name); restart(); });
$('sRate').addEventListener('change', e => { st.rate = +e.target.value; if (AUDIO) player.playbackRate = st.rate; else restart(); });
$('bVoice').addEventListener('click', () => { st.voiceOn = !st.voiceOn; $('bVoice').setAttribute('aria-checked', String(st.voiceOn)); restart(); });
$('bPlay').addEventListener('click', () => { initAudio(); st.playing ? pause() : (st.sent >= CH[st.ch].text.length ? goCh(st.ch + 1 < CH.length ? st.ch + 1 : 0, true) : startPlaying()); });
$('bStart').addEventListener('click', () => { initAudio(); startPlaying(); });
$('bPrev').addEventListener('click', () => goCh(st.ch - 1, st.playing));
$('bNext').addEventListener('click', () => goCh(st.ch + 1, st.playing));
function setFrozen(on){ st.frozen = on; $('bAnim').setAttribute('aria-checked', String(on)); }
$('bAnim').addEventListener('click', () => setFrozen(!st.frozen));
function setSound(on){ st.soundOn = on; $('bSound').setAttribute('aria-checked', String(on)); }
$('bSound').addEventListener('click', () => { initAudio(); st.soundTouched = true; setSound(!st.soundOn); });
$('bSet').addEventListener('click', e => { e.stopPropagation(); const o = $('setPop').hidden; $('setPop').hidden = !o; $('bSet').setAttribute('aria-expanded', String(o)); });
document.addEventListener('click', e => { if (!e.target.closest('.setwrap')){ $('setPop').hidden = true; $('bSet').setAttribute('aria-expanded', 'false'); } });
addEventListener('keydown', e => {
  if (e.target.closest('input,select,textarea,[role=button]') || e.metaKey || e.ctrlKey || e.altKey) return;
  if (e.key === 'ArrowRight'){ goCh(st.ch + 1, st.playing); } else if (e.key === 'ArrowLeft'){ goCh(st.ch - 1, st.playing); }
  else if (e.key === 'Escape') closeToc();
});

/* ---------- Dra streken i diagrammet ---------- */
const chartEl = $('chart');
const dragMsg = () => { $('dragHint').hidden = !vis.dragText; $('dragTxt').textContent = vis.dragText || ''; };
chartEl.addEventListener('pointerdown', e => { const t = vis.timeAt(e, CH[st.ch]); if (t == null) return;
  if (st.playing) pause(); st.scrub = true; chartEl.setPointerCapture(e.pointerId); st.t = t; $('dragTxt').textContent = 'Slipp for å se øyeblikket. Trykk «Spill av» for å fortsette forklaringen.'; });
chartEl.addEventListener('pointermove', e => { if (st.scrub && e.buttons){ const t = vis.timeAt(e, CH[st.ch]); if (t != null) st.t = t; } });
const endScrub = () => { if (!st.scrub) return; st.scrub = false; setFrozen(true); };
chartEl.addEventListener('pointerup', endScrub); chartEl.addEventListener('pointercancel', endScrub);

/* ---------- Animasjonsløkka ---------- */
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
let last = performance.now(), lastPanel = null;
function frame(now){
  const real = Math.max(0, Math.min(.05, (now - last) / 1000)); last = now;
  const c = CH[st.ch], P = vis.period(c), full = rangeOf(c), [a, b] = c.seg?.[st.sent] || full;
  const prev = st.t; let dt = 0;
  const pinned = c.pin !== undefined && st.playing && st.sent === 0 && !st.scrub;   // første setning: bildet står stille i øyeblikket som forklares
  if (pinned){ st.t += (c.pin - st.t) * Math.min(1, real * 6); st.hold = 0; }
  else if (!st.frozen && !st.scrub && !document.hidden){
    if (st.hold > 0){ st.hold -= real; if (st.hold <= 0) st.t = a; }
    else {
      dt = real * (c.rate ?? 1) * (reduce ? .6 : 1); st.t += dt;
      if (st.t >= b){ if (b - a >= P - P * .0125) st.t -= P; else { st.t = b - P * 1e-4; st.hold = .7; } }
    }
  }
  if (st.t < 0) st.t = 0;
  vis.frame({t:st.t, prev, dt, real, ch:c, sent:st.sent, range:c.seg?.[st.sent] || full, focus:c.focus || [], playing:st.playing});
  if (lastPanel !== vis.dragText) { lastPanel = vis.dragText; if (!st.scrub) dragMsg(); }
  requestAnimationFrame(frame);
}
const fromHash = () => { const m = /^#k([\w-]+)$/.exec(location.hash); return m ? CH.findIndex(c => c.id === m[1]) : -1; };
{ let i = fromHash();
  if (i < 0 && st.seen.size && st.seen.size < CH.length) i = CH.findIndex((_, k) => !st.seen.has(k));   // fortsett der du slapp
  if (i > 0){ st.ch = i; st.t = rangeOf(CH[i])[0]; } }
addEventListener('hashchange', () => { const i = fromHash(); if (i >= 0 && i !== st.ch) goCh(i, false); });
if (!st.soundTouched) setSound(!!CH[st.ch].sound);
applyView(true); renderCaption(); dragMsg();
requestAnimationFrame(frame);
addEventListener('pagehide', stopSpeech);
document.addEventListener('visibilitychange', () => { if (document.hidden && st.playing) pause(); });
if (location.hash === '#kort') setTimeout(() => $('kort').scrollIntoView(), 50);

/* ---------- Repetisjonskort: spørsmål og navn (norsk og latin) ---------- */
const CARDS = (LESSON.cards || []).map((c, i) => Array.isArray(c) ? {q:c[0], a:c[1]}
  : i % 2 ? {q:`<span class="la">${c.la}</span><br><small>Hva heter dette på norsk, og hva gjør det?</small>`, a:`<b>${c.no}</b>. ${c.d}`}
          : {q:`<b>${c.no}</b><br><small>Hva heter dette på latin, og hva gjør det?</small>`, a:`<span class="la">${c.la}</span>. ${c.d}`});
$('fcTitle').textContent = LESSON.title;
const FK = LESSON.cardsKey || 'kroppen-kort-' + LESSON.id;
let known = new Set(JSON.parse(store.get(FK) || '[]').filter(i => i < CARDS.length)), queue = [], cardI = -1;
const fc = $('fcCard');
function shuffle(a){ for (let i = a.length - 1; i > 0; i--){ const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function nextCard(){
  if (!queue.length) queue = shuffle(CARDS.map((_, i) => i).filter(i => !known.has(i)));
  const was = fc.classList.contains('flip'); fc.classList.remove('flip');
  const n = known.size;
  $('fcStat').textContent = `${n} av ${CARDS.length} kort kan du.` + (n === CARDS.length ? ' Alle sitter! Trykk «Start på nytt» for å øve igjen.' : '');
  $('fcBar').style.width = (n / CARDS.length * 100) + '%';
  if (!queue.length){ cardI = -1; $('fcNum').textContent = 'Ferdig'; $('fcQ').textContent = `Du kan alle kortene i ${LESSON.title.toLowerCase()}.`; $('fcA').textContent = 'Trykk «Start på nytt» for å gå gjennom dem igjen.'; $('fcYes').disabled = $('fcNo').disabled = true; return; }
  $('fcYes').disabled = $('fcNo').disabled = false;
  cardI = queue.shift();
  setTimeout(() => { $('fcNum').textContent = `Kort ${CARDS.length - known.size - queue.length} av ${CARDS.length - known.size} igjen`; $('fcQ').innerHTML = CARDS[cardI].q; $('fcA').innerHTML = CARDS[cardI].a; }, was ? 220 : 0);
}
fc.addEventListener('click', () => fc.classList.toggle('flip'));
fc.addEventListener('keydown', e => { if (e.key === ' ' || e.key === 'Enter'){ e.preventDefault(); fc.classList.toggle('flip'); } });
$('fcYes').addEventListener('click', () => { if (cardI < 0) return; known.add(cardI); store.set(FK, JSON.stringify([...known])); nextCard(); });
$('fcNo').addEventListener('click', () => { if (cardI < 0) return; queue.splice(Math.min(queue.length, 2), 0, cardI); nextCard(); });
$('fcReset').addEventListener('click', () => { known.clear(); store.set(FK, '[]'); queue = []; nextCard(); });
if (CARDS.length) nextCard(); else $('kort').hidden = true;

/* ---------- Flere leksjoner ---------- */
$('more').innerHTML = KLARE.filter(x => x.id !== ID).map(x => `<a href="leksjon.html?l=${x.id}"><i style="width:10px;height:10px;border-radius:50%;background:${x.sys.c}"></i>${x.n}</a>`).join('')
  + '<a href="fysiologi.html">Alle organsystemene →</a>';
