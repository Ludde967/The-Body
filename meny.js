/* Menyen på hele nettstedet, og listen over mappene. Dette er det eneste stedet sidene er listet opp.

   En ny side trenger bare dette:
     <link rel="stylesheet" href="felles.css?v=cbf935ce">            i <head>
     <script src="meny.js"></script>                      først i <body>, lager toppen av siden
     <main class="side"> … </main>
   og én linje i MAPPER under. Da kommer den i menyen og som mappe på siden over. Søket lastes først når det brukes.

   En side: {navn, la, href, om, bilde}. «la» er det latinske navnet, og kan utelates. «om» og «bilde» brukes på mappekortet (bilder/<bilde>.webp, 960 × 640).
   skjult:true tar siden ut av menyen til den er klar. ogsa: flere filer som hører til samme sted. */
(() => {
const MAPPER = [
  {id:'anatomi', navn:'Anatomi', href:'anatomi.html', bilde:'anatomi', om:'Hvordan kroppen er bygd. Snu og zoom i 3D, med navn på norsk og latin.', sider:[
    {navn:'Hele kroppen', la:'Corpus humanum', href:'kropp.html', bilde:'kropp', om:'Skru av og på skjelett, muskler, årer, nerver og organer i én kropp, og gå i dybden i hvert organ.'},
    {navn:'Skjelett', la:'Systema skeletale', href:'skjelett.html', bilde:'skjelett', om:'Alle 206 bein, med landemerker.'},
    {navn:'Muskler', la:'Systema musculare', href:'muskler.html', bilde:'muskler', om:'186 muskler og sener i lag, med utspring, feste, funksjon og nerve.'},
    {navn:'Organer', la:'Viscera', href:'organer.html', bilde:'organer', om:'Fra hjernen til bekkenet, hos mann og kvinne.'},
    {navn:'Blodårer', la:'Vasa sanguinea', href:'blodarer.html', bilde:'blodarer', om:'104 arterier og vener, og hva de forsyner.'},
    {navn:'Nerver', la:'Nervi', href:'nerver.html', bilde:'nerver', om:'72 nerver, hva de styrer og hva som skjer ved skade.'},
    {navn:'Mikroskop', la:'Histologia', href:'mikroskop.html', bilde:'mikroskop', om:'Vevet i organene, slik det ser ut i mikroskopet.'},
  ]},
  {id:'fysiologi', navn:'Fysiologi', href:'fysiologi.html', ogsa:['leksjon.html'], bilde:'fysiologi', om:'Hvordan kroppen virker, forklart med stemme, 3D og diagrammer.'},
  {id:'tolkning', navn:'Tolkning av undersøkelser', kort:'Undersøkelser', href:'tolkning.html', bilde:'tolkning', om:'Les røntgen, CT, MR, EKG og blodprøver.', sider:[
    {navn:'Røntgen', href:'rontgen.html', bilde:'rontgen', om:'Lungene, hjertet, skjelettet og magen, i fast rekkefølge.'},
    {navn:'CT', href:'ct.html', bilde:'ct', om:'Bla gjennom brystet og buken, snitt for snitt.'},
    {navn:'MR', href:'mr.html', bilde:'mr', om:'Hjernen, ryggen og kneet i ulike serier.'},
    {navn:'EKG', href:'ekg.html', bilde:'ekg', om:'Fra puls og rytme til infarkt, på ekte opptak.'},
    {navn:'Blodprøver', href:'blodprover.html', bilde:'blodprover', om:'Blodstatus, nyrer, lever, hjerte og blodgass.'},
  ]},
  {id:'oppgaver', navn:'Oppgaver', href:'oppgaver.html', bilde:'oppgaver', om:'Test deg selv, og repeter det du bommer på.', sider:[
    {navn:'Alle oppgaver', href:'oppgaver.html'},
    {navn:'Flashkort', href:'flashkort.html'},
    {navn:'Eksamen', href:'oppgaver.html#eksamen'},
  ]},
  {id:'fremgang', navn:'Fremgang', href:'fremgang.html'},
];

const klar = l => l.filter(x => !x.skjult);
const fil = (location.pathname.split('/').pop() || 'index.html').replace(/^([\w-]+)$/, '$1.html');
const filAv = h => h.split(/[?#]/)[0];
const erHer = x => filAv(x.href) === fil || (x.ogsa || []).includes(fil);
const mappe = MAPPER.find(m => erHer(m) || (m.sider || []).some(erHer));
// Undersiden du er på. Der to undersider deler fil (Alle oppgaver og Eksamen), avgjør adressen
const underside = () => { const l = (mappe?.sider || []).filter(erHer); return l.find(x => x.href.includes('#') && x.href.endsWith(location.hash) && location.hash) || l[0]; };
const lenke = (x, her) => `<a href="${x.href}"${her ? ' class="her" aria-current="page"' : ''}>${x.kort || x.navn}</a>`;
const LUPE = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>';
const mac = /Mac|iPhone|iPad/.test(navigator.platform || '');

const topp = document.createElement('header');
topp.className = 'meny';
function tegn(){
  const u = underside(), under = mappe ? klar(mappe.sider || []) : [];
  topp.innerHTML = `<div class="meny-rad">
    <a class="meny-logo" href="./"><span>Kroppens Oppbygning</span><span>og Funksjon</span></a>
    <nav class="meny-hoved" aria-label="Hovedmeny">${klar(MAPPER).map(m => lenke(m, m === mappe)).join('')}</nav>
    <button class="meny-knapp meny-sok" type="button" data-sok aria-label="Søk på hele nettsiden">${LUPE}<span>Søk</span><kbd>${mac ? '⌘K' : 'Ctrl K'}</kbd></button>
    <button class="meny-knapp meny-apne" type="button" aria-expanded="false" aria-controls="menyAlt">Meny</button></div>` +
    (under.length ? `<nav class="meny-under" aria-label="${mappe.navn}">${under.map(x => lenke(x, x === u)).join('')}</nav>` : '') +
    `<nav class="meny-alt" id="menyAlt" aria-label="Hele menyen">${klar(MAPPER).map(m => `<section><a href="${m.href}">${m.navn}</a>${m.sider ? `<div>${klar(m.sider).map(x => lenke(x, x === u)).join('')}</div>` : ''}</section>`).join('')}</nav>`;
  const v = topp.querySelector('.meny-under .her'); if (v) v.parentNode.scrollLeft = v.offsetLeft - 60;  // på mobil: vis valgt side i raden
}
document.currentScript.after(topp);
tegn();
addEventListener('hashchange', () => { if ((mappe?.sider || []).filter(erHer).length > 1) tegn(); else lukk(); });

function lukk(){ topp.querySelector('.meny-alt').classList.remove('pa'); topp.querySelector('.meny-apne').setAttribute('aria-expanded', 'false'); }
topp.addEventListener('click', e => {
  if (e.target.closest('.meny-apne')){ const pa = topp.querySelector('.meny-alt').classList.toggle('pa'); e.target.closest('button').setAttribute('aria-expanded', pa); }
  else if (e.target.closest('.meny-alt a')) lukk();
});
document.addEventListener('click', e => { if (!topp.contains(e.target)) lukk(); });
addEventListener('keydown', e => { if (e.key === 'Escape') lukk(); });

/* Mappekort: <div class="mapper" data-mapper="anatomi"></div> viser sidene i den mappen, data-mapper="alle" viser hovedmappene */
// Radene fylles alltid helt ut: to store først, så tre og tre, og to til slutt hvis det trengs. Tallene er kolonner av 12.
function bredder(n){
  if (n < 3) return Array(n).fill(12 / n);
  const r = [7, 5]; n -= 2;
  while (n > 0){ const k = n === 4 || n === 2 ? 2 : n === 1 ? 1 : 3; r.push(...(k === 2 ? (n === 4 ? [5, 7] : [7, 5]) : Array(k).fill(12 / k))); n -= k; }
  return r;
}
const kort = (x, i, l) => { const s = bredder(l.length)[i], m = l.length % 2 && !i ? 12 : 6;
  return `<a class="mappe${s > 4 ? ' bred' : ''}" style="--s:${s};--m:${m}" href="${x.href}"><span class="mappe-bilde"><img src="bilder/${x.bilde}.webp" width="960" height="640" alt=""${i > 1 ? ' loading="lazy"' : ''} decoding="async"></span><b>${x.navn}</b>${x.la ? `<span class="la" lang="la">${x.la}</span>` : ''}<span class="t">${x.om}</span></a>`; };
document.addEventListener('DOMContentLoaded', () => document.querySelectorAll('[data-mapper]').forEach(el => {
  const id = el.dataset.mapper;
  el.innerHTML = klar(id === 'alle' ? MAPPER : MAPPER.find(m => m.id === id).sider).filter(x => x.bilde).map(kort).join('');
}));
window.undersider = id => klar(MAPPER.find(m => m.id === id).sider);   // forsiden bruker samme liste

/* Søket hentes først når noen er på vei til å bruke det */
let sok = null;
const hentSok = () => sok ||= import('./sok.js?v=870b1757');
const apneSok = () => hentSok().then(m => m.apne());
document.addEventListener('pointerover', e => { if (e.target.closest?.('[data-sok]')) hentSok(); });
document.addEventListener('click', e => { if (e.target.closest('[data-sok]')) apneSok(); });
addEventListener('keydown', e => {
  if ((e.ctrlKey || e.metaKey) && !e.altKey && !e.shiftKey && e.key.toLowerCase() === 'k'){ e.preventDefault(); apneSok(); }
  else if (e.key === '/' && !e.ctrlKey && !e.metaKey && !e.target.closest?.('input,textarea,select,[contenteditable]')){ e.preventDefault(); apneSok(); }
});

/* Siden du peker på, hentes før du klikker, så den åpnes med en gang */
if (HTMLScriptElement.supports?.('speculationrules')){
  const s = document.createElement('script'); s.type = 'speculationrules';
  s.textContent = JSON.stringify({prefetch:[{where:{href_matches:'/*'}, eagerness:'moderate'}]});
  document.head.append(s);
}
})();
