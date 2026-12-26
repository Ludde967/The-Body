/* Felles oppgavemotor for skjelettet, musklene, organene og blodårene.
   Oppgavetype: klikk på strukturen eller skriv navnet. Språk: norsk eller latin.
   Språket bestemmer hvilket navn du får i klikkoppgavene og hvilket navn som godtas når du skriver.
   Beste resultat lagres per område, type og språk i localStorage. */
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const ORD = ['første','andre','tredje','fjerde','femte','sjette','sjuende','åttende','niende','tiende','ellevte','tolvte'];
const fold = s => s.replace(/æ/g,'ae').replace(/ø/g,'o').replace(/å/g,'a');
function norm(s){
  s = fold(String(s).toLowerCase()).replace(/syvende/g,'sjuende');
  ORD.forEach((w, i) => { s = s.replace(new RegExp('\\b' + fold(w) + '\\b', 'g'), String(i+1)); });
  return s.normalize('NFKD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9 ]+/g, ' ').replace(/\s+/g, ' ').trim();
}
// «M.», «Mm.», «musculus», «Os» og lignende foran navnet er valgfritt
const bare = s => s.replace(/^(m|mm|musculus|musculi|os|ossa)\s+/, '');
function lev(a, b){ const d = Array.from({length:a.length+1}, (_, i) => [i]); for (let j=1;j<=b.length;j++) d[0][j] = j;
  for (let i=1;i<=a.length;i++) for (let j=1;j<=b.length;j++) d[i][j] = Math.min(d[i-1][j]+1, d[i][j-1]+1, d[i-1][j-1] + (a[i-1]===b[j-1]?0:1)); return d[a.length][b.length]; }
const shuffle = a => { for (let i=a.length-1;i>0;i--){ const j = Math.floor(Math.random()*(i+1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const LANG_KEY = 'kroppen-sprak';
const store = {
  get(k){ try { return localStorage.getItem(k); } catch { return null; } },
  set(k, v){ try { localStorage.setItem(k, v); } catch {} },
};

/* Når dette er sant, skal siden gjøre alt annet enn det det gjelder gjennomsiktig: hele tiden i skriveoppgavene,
   og i klikkoppgavene når svaret vises. */
export const isolerer = Q => !!(Q && Q.target && (Q.mode === 'write' || Q.revealed));
/* Peking farger bare så lenge et klikk teller */
export const kanPeke = Q => !Q || (Q.mode === 'click' && !Q.answered && !Q.done);
/* Utsnitt som viser svaret: [midtpunkt, avstand]. Det du trykket på, kommer med så lenge svaret ikke blir for lite på skjermen */
export function svarUtsnitt(t, feil, centerOf, dist){
  const c = centerOf(t); if (!feil) return [c, dist];
  const f = centerOf(feil), d = (c.distanceTo(f) + (t.size + feil.size) / 2) * 2;
  return d > dist * 2 ? [c, dist] : [c.add(f).multiplyScalar(.5), Math.max(dist, d)];
}

export class Quiz {
  static norm = norm;
  constructor(o){
    this.o = o; this.el = o.el; this.state = null; this.type = 'click';
    this.lang = store.get(LANG_KEY) === 'la' ? 'la' : 'no';
    this.el.addEventListener('click', e => this.onClick(e));
    this.el.addEventListener('submit', e => { e.preventDefault(); this.submit(); });
  }
  key(area, type, lang){ return `${this.o.prefix}-${area}-${type}-${lang}`; }
  best(area, type, lang){
    const v = store.get(this.key(area, type, lang));
    if (v || lang !== 'no' || !this.o.legacy) return v;
    return store.get(`${this.o.prefix}-${area}-${type}`); // resultater fra før språkvalget fantes
  }
  saveBest(area, type, lang, v){ const o = this.best(area, type, lang); if (!o || +o.split('/')[0] < +v.split('/')[0]) store.set(this.key(area, type, lang), v); }
  langName(l = this.lang){ return l === 'la' ? 'latin' : 'norsk'; }

  menu(){
    const {areas, noun} = this.o, t = this.type, l = this.lang;
    this.el.innerHTML = `<h2>Oppgaver</h2><p class="sub">Velg type, språk og område. Navnene vises ikke når du peker i modellen.</p>
      <p class="seglabel">Oppgavetype</p>
      <div class="seg" role="group" aria-label="Oppgavetype">
        <button data-t="click" aria-pressed="${t==='click'}">Klikk på ${noun[2] || noun[0] + 'en'}</button>
        <button data-t="write" aria-pressed="${t==='write'}">Skriv navnet</button></div>
      <p class="seglabel">Språk</p>
      <div class="seg" role="group" aria-label="Språk">
        <button data-l="no" aria-pressed="${l==='no'}">Norsk</button>
        <button data-l="la" aria-pressed="${l==='la'}">Latin</button></div>
      <div class="qgrid">${areas.map(a => { const b = this.best(a.id, t, l);
        return `<button class="qopt${a.big?' big':''}" data-a="${a.id}"><span>${esc(a.navn)}</span><small>${this.o.count(a.id, t)} ${noun[1]}${b ? ' · beste ' + b : ''}</small></button>`; }).join('')}</div>
      <p class="note">${this.o.menuNote(t, l)}</p>`;
  }
  onClick(e){
    const t = e.target.closest('[data-t]'); if (t){ this.type = t.dataset.t; this.menu(); return; }
    const l = e.target.closest('[data-l]'); if (l){ this.lang = l.dataset.l; store.set(LANG_KEY, this.lang); this.menu(); return; }
    const a = e.target.closest('[data-a]'); if (a){ this.start(a.dataset.a, this.type); return; }
    const act = e.target.closest('[data-act]'); if (!act) return;
    const k = act.dataset.act, Q = this.state;
    if (k === 'skip') this.reveal(true); if (k === 'next') this.next(); if (k === 'menu') this.stop();
    if (k === 'retry') this.start(Q.area, Q.mode); if (k === 'wrongs') this.start(Q.area, Q.mode, Q.wrong.slice());
  }
  start(area, type, only){
    const list = only ? only : shuffle(this.o.items(area, type).filter(Boolean));
    this.state = {area, mode:type, lang:this.lang, list, i:0, score:0, tries:0, wrong:[], answered:false, revealed:false, done:false, target:null};
    this.o.onStart(area, type); this.show();
  }
  show(){
    const Q = this.state; Q.target = Q.list[Q.i]; Q.tries = 0; Q.answered = Q.revealed = false;
    this.o.onShow(Q.target, Q.mode); this.render('');
    if (Q.mode === 'write') setTimeout(() => this.el.querySelector('#qIn')?.focus({preventScroll:true}), 50);
  }
  full(t){ return `<b>${esc(this.o.name(t, 'no', true))}</b> <i>(${esc(this.o.name(t, 'la', false))})</i>`; }
  render(fb){
    const Q = this.state, t = Q.target, n = Q.list.length, area = this.o.areas.find(a => a.id === Q.area).navn;
    const head = `<div class="qhead"><span>${esc(area)} · ${Q.mode === 'click' ? 'klikk' : 'skriv'} · ${this.langName(Q.lang)}</span><span>${Q.i+1} av ${n} · ${Q.score} riktige</span></div><div class="qbar"><i style="width:${(Q.i/n*100).toFixed(1)}%"></i></div>`;
    const body = Q.mode === 'click'
      ? `<p class="ask">Klikk på</p><p class="target${Q.lang === 'la' ? ' la' : ''}">${esc(this.o.name(t, Q.lang, this.o.sidedClick))}</p>`
      : `<p class="ask">Hva heter ${this.o.noun[2] || this.o.noun[0] + 'en'} som er markert? Svar på ${this.langName(Q.lang)}.</p><form class="qform" autocomplete="off"><input id="qIn" type="text" lang="${Q.lang === 'la' ? 'la' : 'nb'}" aria-label="Navnet på ${this.langName(Q.lang)}" placeholder="Skriv navnet på ${this.langName(Q.lang)}" ${Q.answered?'disabled':''} autocapitalize="off" spellcheck="false"><button class="btn">Svar</button></form>`;
    const inp = this.el.querySelector('#qIn'), keep = Q.mode === 'write' && inp ? inp.value : '';
    this.el.innerHTML = head + body + fb + `<div class="row">${Q.answered ? `<button class="btn" data-act="next">Neste</button>` : `<button class="btn ghost" data-act="skip">Vis svaret</button>`}<button class="btn ghost" data-act="menu">Avslutt</button></div>`;
    const ni = this.el.querySelector('#qIn'); if (keep && ni) ni.value = keep;
  }
  check(t, raw){
    const SIDEW = /\b(venstre|hoyre|dexter|dextra|dextrum|sinister|sinistra|sinistrum|side)\b/g;
    const raw0 = norm(raw), side = /\b(venstre|hoyre|dexter|dextra|sinister|sinistra)\b/.exec(raw0), ts = this.o.sideOf(t);
    const ans = [...new Set(this.o.answers(t, this.state.lang).flatMap(a => { const n = norm(a); return [n, bare(n), norm(a.replace(/\s*\(.*?\)/g, '')), bare(norm(a.replace(/\s*\(.*?\)/g, '')))]; }))].filter(Boolean);
    // Når navnet selv inneholder høyre/venstre (som «høyre forkammer»), er sideordet en del av svaret og fjernes ikke
    const sideInName = !ts && ans.some(a => { SIDEW.lastIndex = 0; return SIDEW.test(a); });
    let s = sideInName ? bare(raw0) : bare(raw0.replace(SIDEW, ' ').replace(/\s+/g, ' ').trim());
    if (!s) return {ok:false};
    let hit = ans.some(a => { const tol = a.length >= 9 ? 2 : a.length >= 5 ? 1 : 0; return a === s || lev(a, s) <= tol; });
    // Navn som ligner («iliaca interna» og «iliaca externa»): et svar som passer bedre på en annen struktur er ikke en skrivefeil
    if (hit && !ans.includes(s) && this.o.rivals){
      const near = list => Math.min(...list.map(a => lev(a, s))), d = near(ans);
      if (this.o.rivals(t).some(r => near(this.o.answers(r, this.state.lang).map(a => bare(norm(a)))) < d)) hit = false;
    }
    if (hit && side && ts){ const said = /^(venstre|sinist)/.test(side[1]) ? 'v' : 'h'; if (said !== ts) return {ok:false, side:true}; }
    if (!hit){ // riktig navn på feil språk gir et hint
      const other = this.o.answers(t, this.state.lang === 'la' ? 'no' : 'la').map(a => bare(norm(a)));
      if (other.some(a => a === s || lev(a, s) <= (a.length >= 9 ? 2 : 1))) return {ok:false, wrongLang:true};
    }
    return {ok: hit};
  }
  submit(){
    const Q = this.state; if (!Q || Q.done || Q.answered) return;
    const inp = this.el.querySelector('#qIn'), v = inp.value, r = this.check(Q.target, v);
    if (r.ok){ Q.score += Q.tries === 0 ? 1 : 0; Q.answered = true; this.o.onFlash(Q.target, this.o.colors.OK, Infinity); this.render(`<div class="fb ok">Riktig! ${this.full(Q.target)}</div>`); this.nextSoon(1300); return; }
    if (r.wrongLang){ this.render(`<div class="fb no">Riktig ${this.o.noun[0]}, men svar på ${this.langName(Q.lang)}.</div>`); const ni = this.el.querySelector('#qIn'); ni.value = v; ni.select(); return; }
    Q.tries++; if (Q.tries >= 2) return this.reveal(false);
    this.render(`<div class="fb no">${r.side ? `Riktig ${this.o.noun[0]}, men feil side. Prøv igjen.` : 'Ikke helt. Prøv en gang til.'}</div>`);
    const ni = this.el.querySelector('#qIn'); ni.value = v; ni.select();
  }
  click(b){
    const Q = this.state; if (!Q || Q.done || Q.answered || Q.mode !== 'click') return;
    if (this.o.same(b, Q.target)){ Q.score += Q.tries === 0 ? 1 : 0; Q.answered = true; this.o.onFlash(b, this.o.colors.OK, Infinity); this.render(`<div class="fb ok">Riktig! ${this.full(b)}</div>`); this.nextSoon(1100); }
    else { Q.tries++; this.reveal(false, b); }
  }
  // Går bare videre fra oppgaven den ble startet i. Et feil svar på neste oppgave skal bli stående
  nextSoon(ms){ const Q = this.state, i = Q.i; setTimeout(() => { if (this.state === Q && Q.i === i && !Q.done) this.next(); }, ms); }
  // b: det du trykket på. Det blir rødt og svaret grønt, og begge deler står til du går videre
  reveal(skipped, b){
    const Q = this.state, t = Q.target; Q.answered = Q.revealed = true; if (!Q.wrong.includes(t)) Q.wrong.push(t);
    if (b) this.o.onFlash(b, this.o.colors.NO, Infinity);
    this.o.onFlash(t, this.o.colors.OK, Infinity); this.o.onReveal(t, Q.mode, b);
    this.render((b ? `<div class="fb no">Feil. Du trykket på ${esc(this.o.name(b, Q.lang, true))} (rød).</div>` : '')
      + `<div class="fb ${b || skipped ? 'ok' : 'no'}">${b || skipped ? 'Riktig svar er grønt:' : 'Ikke riktig. Svaret er'} ${this.full(t)}</div>`);
  }
  next(){
    const Q = this.state; if (!Q) return; Q.i++;
    if (Q.i < Q.list.length) return this.show();
    Q.done = true; Q.target = null; this.o.onDone(); const n = Q.list.length;
    this.saveBest(Q.area, Q.mode, Q.lang, `${Q.score}/${n}`);
    this.el.innerHTML = `<h2>Ferdig!</h2><p class="sub">${esc(this.o.areas.find(a => a.id === Q.area).navn)} · ${Q.mode === 'click' ? 'klikk' : 'skriv navnet'} · ${this.langName(Q.lang)}</p>
      <div class="score">${Q.score} / ${n}</div><p class="sub">riktige på første forsøk</p>
      ${Q.wrong.length ? `<p class="lmh">Disse må du øve mer på</p><ul class="wrongs">${Q.wrong.map(b => `<li>${esc(this.o.name(b, 'no', true))}<i>${esc(this.o.name(b, 'la', false))}</i></li>`).join('')}</ul>` : '<p>Alt riktig. Imponerende!</p>'}
      <div class="row"><button class="btn" data-act="retry">Prøv igjen</button>${Q.wrong.length ? '<button class="btn ghost" data-act="wrongs">Øv på feilene</button>' : ''}<button class="btn ghost" data-act="menu">Til oppgavene</button></div>`;
  }
  stop(silent){ this.state = null; this.o.onStop(); if (!silent) this.menu(); }
}
