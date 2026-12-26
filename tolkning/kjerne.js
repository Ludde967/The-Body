/* Felles for de fem tolkningssidene: fanene Lær, Utforsk og Øv, bilder med merker, og kasusene.
   Hver side kaller start({id, laer, utforsk, kasus, …}). Adressen styrer hva som vises:
   #laer eller #laer-3, #utforsk, #ov (listen) og #ov-<kasus>. Fremgangen ligger i localStorage «kroppen-tolk». */
export const $ = (s, r = document) => r.querySelector(s);
export const el = (html) => { const t = document.createElement('template'); t.innerHTML = html.trim(); return t.content.firstElementChild; };
export const lager = {
  les(){ try { return JSON.parse(localStorage.getItem('kroppen-tolk')) || {}; } catch { return {}; } },
  sett(k, v){ try { const d = this.les(); d[k] = v; localStorage.setItem('kroppen-tolk', JSON.stringify(d)); } catch {} },
};
const liten = t => /^.[a-zæøå ]/.test(t) ? t[0].toLowerCase() + t.slice(1) : t;
const stokk = l => { l = [...l]; for (let i = l.length - 1; i > 0; i--){ const j = Math.floor(Math.random() * (i + 1)); [l[i], l[j]] = [l[j], l[i]]; } return l; };

/* Merkene er i prosent av bildet: {e:[x,y,rx,ry]} ellipse, {l:[x1,y1,x2,y2]} strek, {p:[x,y]} bare tallet */
const form = m => m.e ? `<ellipse class="fyll" cx="${m.e[0]}" cy="${m.e[1]}" rx="${m.e[2]}" ry="${m.e[3]}"/>` : m.l ? `<line x1="${m.l[0]}" y1="${m.l[1]}" x2="${m.l[2]}" y2="${m.l[3]}"/>` : '';
const sted = m => m.t || (m.e ? [m.e[0], m.e[1] - m.e[3]] : m.l ? [m.l[0], m.l[1]] : m.p);

/* Et bilde (eller flere å bytte mellom) med kontrast, stor visning og merker */
export function bilde(bilder){
  const b = el(`<div class="scene bilde"><div class="flate"><span class="ark"><img alt=""><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"></svg></span></div>
    <div class="verktoy"><span class="bildeval"></span><label>Kontrast <input type="range" min="60" max="240" value="100"></label><button type="button" class="mork" data-stor>Stort bilde</button></div></div>`);
  const ark = $('.ark', b), img = $('img', b), svg = $('svg', b), val = $('.bildeval', b); let na = 0, merker = [], valgt = null;
  if (bilder.length > 1) bilder.forEach((x, i) => { const k = el(`<button type="button" class="mork">${x.navn}</button>`); k.onclick = () => vis(i); val.append(k); }); else val.remove();
  function tegn(){
    ark.querySelectorAll('.pinne').forEach(p => p.remove());
    const her = merker.filter(m => (m.b || 0) === na);
    svg.innerHTML = her.filter(m => valgt === null || m.nr === valgt).map(form).join('');
    her.forEach(m => { const [x, y] = sted(m), p = el(`<button type="button" class="pinne${m.nr === valgt ? ' pa' : ''}" style="left:${x}%;top:${y}%" aria-label="Funn ${m.nr}">${m.nr}</button>`); p.onclick = () => b.velg(m.nr === valgt ? null : m.nr, true); ark.append(p); });
  }
  function vis(i){ na = i; img.src = `tolkning/bilder/${bilder[i].src}.webp`; img.alt = bilder[i].alt || ''; [...val.children].forEach((k, j) => k.setAttribute('aria-pressed', j === i)); tegn(); }
  b.merk = (l, v = null) => { merker = l; valgt = v; const m = v !== null && l.find(x => x.nr === v); if (m && (m.b || 0) !== na) vis(m.b || 0); else tegn(); };
  b.velg = (nr, meld) => { valgt = nr; const m = nr !== null && merker.find(x => x.nr === nr); if (m && !merker.some(x => x.nr === nr && (x.b || 0) === na)) vis(m.b || 0); else tegn(); if (meld) b.dispatchEvent(new CustomEvent('valgt', {detail:nr})); };
  b.vis = vis;
  $('input', b).oninput = e => { img.style.filter = `contrast(${e.target.value}%)`; };
  const stor = $('[data-stor]', b), sett = pa => { b.classList.toggle('stor', pa); stor.textContent = pa ? 'Lukk' : 'Stort bilde'; document.body.style.overflow = pa ? 'hidden' : ''; };
  stor.onclick = () => sett(!b.classList.contains('stor'));
  b.addEventListener('keydown', e => { if (e.key === 'Escape') sett(false); });
  b.lukk = () => sett(false);
  vis(0); return b;
}

/* Funnlisten ved siden av bildet. Trykk på et funn, og det vises alene i bildet */
export function funnliste(funn, scene){
  const l = el(`<ol class="funn">${funn.map((f, i) => `<li><button type="button"><i>${i + 1}</i><span>${f.t}</span></button></li>`).join('')}</ol>`), k = [...l.querySelectorAll('button')];
  const merker = funn.flatMap((f, i) => (f.m || []).map(m => ({...m, nr:i + 1})));
  const marker = nr => k.forEach((x, i) => x.classList.toggle('pa', i + 1 === nr));
  let na = null;
  k.forEach((x, i) => x.onclick = () => { na = na === i + 1 ? null : i + 1; marker(na); scene.velg?.(na); });
  scene.addEventListener('valgt', e => { na = e.detail; marker(na); });
  scene.merk?.(merker); return l;
}

const kildeHtml = k => k ? `<p class="kilde">Bilde: ${k.hvem}. <a href="${k.url}">${k.tittel || 'Kilden'}</a>, <a href="${k.lisens === 'CC0' ? 'https://creativecommons.org/publicdomain/zero/1.0/' : `https://creativecommons.org/licenses/by/${k.lisens.split(' ')[2]}/`}">${k.lisens}</a>${k.endret ? `. ${k.endret}` : ''}.</p>` : '';
export { kildeHtml };

export function start(side){
  const rot = $('#innhold'), faner = $('#faner'), lagN = k => `${side.id}-${k.id}`;
  const FANER = [['laer', 'Lær'], side.utforsk && ['utforsk', side.utforskNavn || 'Utforsk'], ['ov', 'Øv']].filter(Boolean);
  let rydd = null;

  function laer(nr){
    const S = side.laer, i = Math.min(Math.max(0, nr), S.length - 1), s = S[i];
    const p = el(`<div><ol class="steg" aria-label="Steg">${S.map((x, j) => `<li><button type="button"${j === i ? ' class="her" aria-current="step"' : ''}>${j + 1}. ${x.kort}</button></li>`).join('')}</ol>
      <div class="tosp${side.bred ? ' bred' : ''}"><div class="fast"></div><div class="panel"><p class="teller">Steg ${i + 1} av ${S.length}</p><h2>${s.tittel}</h2>${s.html}<div class="utenpa"></div>
      <div class="rad">${i ? '<button type="button" class="knapp lys" data-g="-1">Tilbake</button>' : ''}${i < S.length - 1 ? '<button type="button" class="knapp" data-g="1">Neste steg</button>' : '<a class="knapp" href="#ov">Øv på ekte kasus</a>'}</div></div></div></div>`);
    p.querySelectorAll('.steg button').forEach((k, j) => k.onclick = () => { location.hash = `laer-${j + 1}`; });
    p.querySelectorAll('[data-g]').forEach(k => k.onclick = () => { location.hash = `laer-${i + 1 + +k.dataset.g}`; });
    rot.replaceChildren(p);
    const her = $('.steg .her', p); her.closest('.steg').scrollLeft = her.offsetLeft - 60;
    rydd = side.visSteg(s, $('.fast', p), $('.utenpa', p)) || null;
    if (!$('.fast', p).children.length) { $('.fast', p).remove(); $('.tosp', p).classList.add('bred'); }
  }

  function liste(){
    const d = lager.les(), riktig = side.kasus.filter(k => d[lagN(k)] === 1).length, neste = side.kasus.find(k => d[lagN(k)] !== 1);
    rot.replaceChildren(el(`<div><p class="teller">${riktig} av ${side.kasus.length} løst riktig</p><ul class="kasusliste">${side.kasus.map((k, i) => { const v = d[lagN(k)];
      return `<li><a href="#ov-${k.id}"><b>${i + 1}. ${k.hvem}</b><span>${k.kort}</span><em class="${v === 1 ? 'ok' : v === 0 ? 'feil' : ''}">${v === 1 ? 'Løst' : v === 0 ? 'Prøv igjen' : 'Ikke prøvd'}</em></a></li>`; }).join('')}</ul>
      ${neste ? `<div class="rad"><a class="knapp" href="#ov-${neste.id}">${riktig || Object.keys(d).some(x => x.startsWith(side.id + '-')) ? 'Fortsett' : 'Start med den første'}</a></div>` : ''}</div>`));
  }

  function kasus(id){
    const i = side.kasus.findIndex(k => k.id === id), k = side.kasus[i]; if (!k) return liste();
    const n = side.kasus[i + 1];
    const p = el(`<div><div class="tosp${side.bred ? ' bred' : ''}"><div class="fast"></div><div class="panel"><p class="teller"><a href="#ov">Alle kasus</a> · ${i + 1} av ${side.kasus.length}</p><h2>${k.hvem}</h2><p>${k.historie}</p><div class="spm"></div></div></div></div>`);
    rot.replaceChildren(p);
    const scene = side.visKasus(k, $('.fast', p)), spm = $('.spm', p);
    rydd = () => scene.lukk?.();
    const spor = () => {
      const valg = stokk(k.valg.map((t, j) => ({t, ok:j === 0})));
      spm.innerHTML = `<h3>${k.sporsmal || 'Hva viser bildet?'}</h3><div class="svar">${valg.map(v => `<button type="button">${v.t}</button>`).join('')}</div><div class="fasit" aria-live="polite"></div>`;
      const kn = [...spm.querySelectorAll('.svar button')];
      kn.forEach((b, j) => b.onclick = () => {
        const ok = valg[j].ok; kn.forEach((x, q) => { x.disabled = true; if (valg[q].ok) x.classList.add('ok'); }); if (!ok) b.classList.add('feil');
        lager.sett(lagN(k), ok ? 1 : 0);
        const f = $('.fasit', spm); f.innerHTML = `<p class="dom ${ok ? 'ok' : 'feil'}">${ok ? 'Riktig' : `Ikke helt. Svaret er ${liten(k.valg[0])}`}</p>`;
        if (k.funn?.length) f.append(el(`<h3>${k.funnTittel || 'Slik ser du det'}</h3>`), funnliste(k.funn, scene));
        f.append(el(`<div>${k.forklaring}${kildeHtml(k.kilde)}<div class="rad">${n ? `<a class="knapp" href="#ov-${n.id}">Neste kasus</a>` : '<a class="knapp" href="#ov">Ferdig, se alle</a>'}${ok ? '' : '<button type="button" class="knapp lys" data-om>Prøv igjen</button>'}</div></div>`));
        const om = $('[data-om]', f); if (om) om.onclick = () => kasus(id);
        scene.fasit?.(k);
        if (matchMedia('(max-width:900px)').matches) f.scrollIntoView({block:'nearest', behavior:'smooth'});
      });
    };
    if (scene.forst) scene.forst(k, spm, spor); else spor();
  }

  function rute(){
    rydd?.(); rydd = null;
    const h = location.hash.slice(1) || 'laer', f = h.split('-')[0], fane = FANER.some(x => x[0] === f) ? f : 'laer';
    faner.innerHTML = FANER.map(([id, n]) => `<a href="#${id}"${id === fane ? ' class="her" aria-current="page"' : ''}>${n}</a>`).join('');
    if (fane === 'laer') laer((+h.split('-')[1] || 1) - 1);
    else if (fane === 'utforsk') { rot.replaceChildren(); rydd = side.utforsk(rot) || null; }
    else h.length > 3 ? kasus(h.slice(3)) : liste();
  }
  addEventListener('hashchange', () => { rute(); const t = faner.getBoundingClientRect().top; if (t < 0) faner.scrollIntoView({block:'start'}); });
  rute();
}
