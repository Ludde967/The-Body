/* Blodprøver: forklaringene i Lær, prøvesvaret i Øv og blodgassen i Utforsk. Tallene og tekstene ligger i data-blod.js */
import { el, $ } from './kjerne.js?v=733d99b5';
import { REF } from './data-blod.js?v=b65b52a7';
const no = x => String(x).replace('.', ',').replace('-', '−');
const grense = (r, kj) => kj === 'm' && r.length > 4 ? [r[4], r[5]] : [r[2], r[3]];
const omrade = ([a, b]) => a === null ? `under ${no(b)}` : `${no(a)}–${no(b)}`.replace(/^(−[^–]+)–/, '$1 til ');
const maal = (x, [a, b], navn) => x > b ? 'hoy' : a !== null && x < a ? 'lav' : '';

export function visProver(s, under){
  if (!s.prover.length) return;
  under.append(el(`<div>${s.prover.map(([id, hva, hoy, lav]) => { const r = REF[id], to = r.length > 4;
    return `<section class="prove"><div class="topp"><b>${r[0]}</b><span>${to ? `Kvinner ${omrade(grense(r, 'k'))}, menn ${omrade(grense(r, 'm'))}` : omrade(grense(r))} ${r[1]}</span></div><p>${hva}</p><div class="hl"><div><b>Høy</b>${hoy}</div><div><b>Lav</b>${lav}</div></div></section>`; }).join('')}</div>`));
}

export function visKasus(k, venstre){
  const rader = Object.entries(k.p).map(([id, x]) => ({id, x, r:REF[id], g:grense(REF[id], k.kj)})); rader.forEach(q => q.f = maal(q.x, q.g));
  const t = el(`<div class="kort" style="padding:6px 8px"><table class="prover"><thead><tr><th>Prøve</th><th>Svar</th><th>Referanse</th></tr></thead><tbody>${rader.map(q => `<tr><td><button type="button" aria-pressed="false">${q.r[0]}</button></td><td>${no(q.x)}</td><td>${omrade(q.g)} ${q.r[1]}</td></tr>`).join('')}</tbody></table></div>`);
  const tr = [...t.querySelectorAll('tbody tr')], kn = [...t.querySelectorAll('tbody button')]; venstre.append(t);
  kn.forEach((b, i) => b.onclick = () => { const pa = b.getAttribute('aria-pressed') !== 'true'; b.setAttribute('aria-pressed', pa); tr[i].classList.toggle('mrk', pa); });
  return {addEventListener(){}, forst(_, spm, videre){
    spm.innerHTML = '<h3>Hvilke svar er utenfor referansen?</h3><p>Kryss dem av i tabellen, og trykk Sjekk.</p><div class="rad"><button type="button" class="knapp">Sjekk</button></div>';
    $('button', spm).onclick = () => {
      let fant = 0, alle = 0, feil = 0;
      rader.forEach((q, i) => { const pa = kn[i].getAttribute('aria-pressed') === 'true'; kn[i].disabled = true; if (q.f){ alle++; tr[i].classList.add(q.f, pa ? 'fant' : 'glemt'); tr[i].children[1].textContent = `${no(q.x)} ${q.f === 'hoy' ? '↑' : '↓'}`; tr[i].children[1].setAttribute('aria-label', `${no(q.x)}, ${q.f === 'hoy' ? 'høy' : 'lav'}`); if (pa) fant++; } else if (pa){ feil++; tr[i].classList.add('unodig'); } });
      const d = document.createElement('div'); spm.innerHTML = `<p class="dom ${fant === alle && !feil ? 'ok' : ''}">${fant === alle && !feil ? 'Du fant alle' : `Du fant ${fant} av ${alle}`}</p>${feil ? `<p>${feil === 1 ? 'Ett svar du krysset av, er' : `${feil} svar du krysset av, er`} innenfor referansen.</p>` : ''}`;
      spm.append(d); videre2(d);
    };
    const videre2 = d => { const topp = [...spm.childNodes].filter(n => n !== d); videre(); spm.prepend(...topp); };
  }};
}

/* Blodgass: velg pH og pCO₂, så regnes bikarbonat ut (Henderson-Hasselbalch, pCO₂ i kPa) */
export function blodgass(rot){
  const E = [['Normal', 7.40, 5.3], ['Diabetisk ketoacidose', 7.12, 2.6], ['KOLS, akutt verre', 7.27, 10.2], ['Panikkanfall', 7.55, 3.2], ['Mye oppkast', 7.52, 6.6], ['Overdose av opioider', 7.18, 9.8]];
  const p = el(`<div class="tosp"><div class="kort gass"><div class="bildeval">${E.map(e => `<button type="button" class="valgt">${e[0]}</button>`).join('')}</div>
    <label>pH<output id="g1"></output><small>Normalt 7,35–7,45</small><input id="i1" type="range" min="6.9" max="7.7" step="0.01"></label>
    <label>pCO₂ (kPa)<output id="g2"></output><small>Normalt 4,3–6,4. Styres av pusten</small><input id="i2" type="range" min="1.5" max="13" step="0.1"></label>
    <label>Bikarbonat (mmol/L)<output id="g3"></output><small>Normalt 22–26. Regnes ut fra pH og pCO₂</small></label></div>
    <div class="panel"><h2 id="gd" aria-live="polite"></h2><ol class="tolk" id="gt"></ol></div></div>`); rot.append(p);
  const a = $('#i1', p), b = $('#i2', p);
  function regn(){
    const ph = +a.value, c = +b.value, h = .23 * c * 10 ** (ph - 6.1), sur = ph < 7.35, bas = ph > 7.45;
    $('#g1', p).textContent = no(ph.toFixed(2)); $('#g2', p).textContent = no(c.toFixed(1)); $('#g3', p).textContent = no(h.toFixed(0));
    const hh = Math.round(h), resp = sur ? c > 6.4 : bas ? c < 4.3 : false, met = sur ? hh < 22 : bas ? hh > 26 : false;
    let d, s3, s4;
    if (!sur && !bas){
      const av = (c > 6.4 && hh > 26) || (c < 4.3 && hh < 22);
      d = av ? 'Normal pH, men både lungene og nyrene er i arbeid' : 'Normal blodgass';
      s4 = av ? 'To avvik som opphever hverandre: enten full kompensasjon eller to sykdommer på en gang. Sykehistorien avgjør.' : 'Ingen kompensasjon trengs.';
    } else {
      const n = sur ? 'acidose' : 'alkalose';
      d = resp && met ? `Blandet respiratorisk og metabolsk ${n}` : resp ? `Respiratorisk ${n}` : met ? `Metabolsk ${n}` : `Lett ${n}`;
      // Bikarbonat endres litt med en gang (0,75 opp eller 1,5 ned per kPa). Først når det er mer enn det, har nyrene rettet opp
      const komp = resp && !met ? (sur ? h > 24 + .75 * (c - 5.3) + 3 : h < 24 - 1.5 * (5.3 - c) - 2) : met && !resp ? (sur ? c < 4.3 : c > 6.4) : false;
      s4 = resp && met ? 'Begge trekker samme vei. Det er alvorlig, for ingen retter opp.' : komp ? (resp ? 'Nyrene prøver å rette opp. Det tar dager, så dette har trolig vart en stund.' : 'Pusten prøver å rette opp. Det skjer i løpet av minutter.') : resp ? 'Nyrene har ikke rukket å rette opp. Det taler for noe akutt. Bikarbonat endrer seg bare litt i starten.' : met ? 'Pusten retter ikke opp tydelig ennå.' : 'Avviket er lite.';
    }
    s3 = hh < 22 ? 'Lavt. Trekker mot surt.' : hh > 26 ? 'Høyt. Trekker mot basisk.' : 'Normalt.';
    $('#gd', p).textContent = d;
    $('#gt', p).innerHTML = [['1. pH', sur ? 'Lav: acidose.' : bas ? 'Høy: alkalose.' : 'Normal.'], ['2. pCO₂', c > 6.4 ? 'Høy. Trekker mot surt.' : c < 4.3 ? 'Lav. Trekker mot basisk.' : 'Normal.'], ['3. Bikarbonat', s3], ['4. Hvem har skylden?', s4]].map(x => `<li><b>${x[0]}</b>${x[1]}</li>`).join('');
    p.querySelectorAll('.bildeval button').forEach((k, i) => k.setAttribute('aria-pressed', E[i][1] === ph && E[i][2] === c));
  }
  p.querySelectorAll('.bildeval button').forEach((k, i) => k.onclick = () => { a.value = E[i][1]; b.value = E[i][2]; regn(); });
  a.oninput = b.oninput = regn; a.value = 7.4; b.value = 5.3; regn();
}
