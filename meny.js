/* Menyen på hele nettstedet, og listen over mappene. Dette er det eneste stedet sidene er listet opp.

   En ny side trenger bare dette:
     <link rel="stylesheet" href="felles.css?v=95176877">            i <head>
     <script src="meny.js"></script>                      først i <body>, lager toppen av siden
     <main class="side"> … </main>
   og én linje i MAPPER under. Da kommer den i menyen og som mappe på siden over. Søket lastes først når det brukes.

   En side: {navn, la, href, om, bilde}. «la» er det latinske navnet, og kan utelates. «om» og «bilde» brukes på mappekortet (bilder/<bilde>.webp, 960 × 640).
   skjult:true tar siden ut av menyen til den er klar. ogsa: flere filer som hører til samme sted.
   Har en side selv «sider» (Organer og mappene i den), er den en mappe i mappen. Inne i den viser menyraden sidene i den mappen, med vei tilbake først. */
(() => {
const MAPPER = [
  {id:'anatomi', navn:'Anatomi', href:'anatomi.html', bilde:'anatomi', om:'Hvordan kroppen er bygd. Snu og zoom i 3D, med navn på norsk og latin.', sider:[
    {navn:'Hele kroppen', la:'Corpus humanum', href:'kropp.html', bilde:'kropp', om:'Skru av og på skjelett, muskler, årer, nerver og organer i én kropp, og gå i dybden i hvert organ.'},
    {navn:'Skjelett', la:'Systema skeletale', href:'skjelett.html', bilde:'skjelett', om:'Alle 206 bein, med landemerker.'},
    {navn:'Ledd', la:'Juncturae', href:'ledd.html', bilde:'ledd', om:'Leddbånd, menisker, skiver og slimposer i alle de store leddene.'},
    {navn:'Muskler', la:'Systema musculare', href:'muskler.html', bilde:'muskler', om:'186 muskler og sener i lag, med utspring, feste, funksjon og nerve.'},
    {navn:'Organer', la:'Viscera', href:'organene.html', bilde:'organer', om:'Åtte mapper, fra sanseorganer til hormonkjertler. Gå inn i hvert organ og se det på nært hold.', sider:[
      {navn:'Alle organer i 3D', la:'Viscera', href:'organer.html', bilde:'organer-alle', om:'Alle organene på plass i kroppen, hos mann og kvinne.'},
      {navn:'Sanseorganer', la:'Organa sensuum', href:'sanser.html', bilde:'oyet', om:'Øyet, øret, nesen, tungen og huden.', sider:[
        {navn:'Øyet', la:'Oculus', href:'oyet.html', bilde:'oyet', om:'Åpne øyet, og se sansecellene i netthinnen på nært hold.'},
        {navn:'Øret', la:'Auris', href:'oret.html', bilde:'oret', om:'Fra ytre øret til hårcellene i sneglehuset.'},
        {navn:'Nesen', la:'Nasus', href:'nesen.html', bilde:'nesen', om:'Nesehulen, bihulene og cellene som lukter.'},
        {navn:'Tungen', la:'Lingua', href:'tungen.html', bilde:'tungen', om:'Papillene, musklene og smaksløken.'},
        {navn:'Huden', la:'Cutis', href:'huden.html', bilde:'huden', om:'Alle lagene i huden, hårsekken, kjertlene og følelegemene.'},
      ]},
      {navn:'Fordøyelsen', la:'Systema digestorium', href:'fordoyelsessystemet.html', bilde:'fordoyelsen', om:'Fra munnen til endetarmen, med leveren og bukspyttkjertelen.', sider:[
        {navn:'Matens reise', la:'Iter cibi', href:'matens-reise.html', bilde:'matens-reise', om:'Følg maten fra munnen til den kommer ut igjen, stopp for stopp.'},
        {navn:'Hele fordøyelsen', la:'Systema digestorium', href:'fordoyelsen.html', bilde:'fordoyelsen-hele', om:'Alle organene på plass i kroppen.'},
        {navn:'Munnen og tennene', la:'Cavitas oris', href:'munnen.html', bilde:'munnen', om:'Tennene, ganen og spyttkjertlene, med en åpnet tann.'},
        {navn:'Magesekken', la:'Gaster', href:'magesekken.html', bilde:'magesekken', om:'Delene, foldene og cellene som lager syren.'},
        {navn:'Tynntarmen', la:'Intestinum tenue', href:'tynntarmen.html', bilde:'fordoyelsen', om:'De tre delene, og tarmtottene på nært hold.'},
        {navn:'Tykktarmen', la:'Intestinum crassum', href:'tykktarmen.html', bilde:'tykktarmen', om:'Fra blindtarmen til analkanalen.'},
        {navn:'Leveren', la:'Hepar', href:'leveren.html', bilde:'leveren', om:'De åtte segmentene, og leverlappen på nært hold.'},
      ]},
      {navn:'Hjerte og lunger', la:'Cor et pulmones', href:'hjerte-og-lunger.html', bilde:'hjertet', om:'Hjertet, lungene og strupehodet.', sider:[
        {navn:'Hjertet', la:'Cor', href:'hjertet.html', bilde:'hjertet', om:'Åpne hjertet og se klaffene, kransårene og ledningssystemet.'},
        {navn:'Lungene', la:'Pulmones', href:'lungene.html', bilde:'lungene', om:'Segmentene, bronkiene og lungeblærene der gassene byttes.'},
        {navn:'Strupehodet', la:'Larynx', href:'strupehodet.html', bilde:'strupehodet', om:'Bruskene, stemmebåndene og musklene som styrer stemmen.'},
      ]},
      {navn:'Hjernen og ryggmargen', la:'Systema nervosum centrale', href:'nervesystemet.html', bilde:'hjerne', om:'Hjernen, hjernestammen, lillehjernen og ryggmargen.', sider:[
        {navn:'Hjernen', la:'Encephalon', href:'hjerne.html', bilde:'hjerne', om:'Vindingene, kjernene og delene under hjernebarken.'},
        {navn:'Hjernekamrene og hinnene', la:'Ventriculi et meninges', href:'hjernekamrene.html', bilde:'hjernekamrene', om:'Der hjernevæsken lages og renner.'},
        {navn:'Hjernestammen', la:'Truncus encephali', href:'hjernestammen.html', bilde:'hjernestammen', om:'Kjernene til hjernenervene, og banene som går gjennom.'},
        {navn:'Lillehjernen', la:'Cerebellum', href:'lillehjernen.html', bilde:'lillehjernen', om:'Delene som styrer balanse og presise bevegelser.'},
        {navn:'Ryggmargen', la:'Medulla spinalis', href:'ryggmargen.html', bilde:'ryggmargen', om:'Kuttet på tvers, med banene opp og ned.'},
      ]},
      {navn:'Nyrer og urinveier', la:'Systema urinarium', href:'urinveiene.html', bilde:'nyrene', om:'Nyrene, urinlederne, blæren og urinrøret.', sider:[
        {navn:'Nyrene', la:'Renes', href:'nyrene.html', bilde:'nyrene', om:'Nyren åpnet, et helt nefron og filteret.'},
        {navn:'Urinblæren', la:'Vesica urinaria', href:'urinblaeren.html', bilde:'urinblaeren', om:'Urinlederne, blæren innenfra og lukkemusklene.'},
      ]},
      {navn:'Hormonkjertler', la:'Systema endocrinum', href:'hormonsystemet.html', bilde:'hormoner', om:'Hypofysen, skjoldbruskkjertelen, binyrene og de andre.', sider:[
        {navn:'Alle kjertlene', la:'Glandulae endocrinae', href:'hormoner.html', bilde:'hormoner-alle', om:'Hvor de sitter, og hvilke hormoner de lager.'},
        {navn:'Hypofysen', la:'Hypophysis', href:'hypofysen.html', bilde:'hormoner', om:'Forlappen, baklappen og forbindelsen til hjernen.'},
        {navn:'Skjoldbruskkjertelen', la:'Glandula thyroidea', href:'skjoldbruskkjertelen.html', bilde:'skjoldbruskkjertelen', om:'Folliklene, og biskjoldbruskkjertlene bak.'},
        {navn:'Binyrene', la:'Glandulae suprarenales', href:'binyrene.html', bilde:'binyrene', om:'De tre sonene i barken, og margen.'},
      ]},
      {navn:'Kjønnsorganer', la:'Systemata genitalia', href:'kjonnsorganer.html', bilde:'kjonnsorganer', om:'Kvinnens og mannens organer, hver for seg.', sider:[
        {navn:'Kvinnens organer', la:'Organa genitalia feminina', href:'kvinnens-organer.html', bilde:'kvinnens-organer', om:'Livmoren, eggstokkene og egglederne på plass i bekkenet.'},
        {navn:'Livmoren', la:'Uterus', href:'livmoren.html', bilde:'livmoren', om:'Lagene, hulrommet og egglederne.'},
        {navn:'Eggstokken', la:'Ovarium', href:'eggstokken.html', bilde:'kjonnsorganer', om:'Fra hvilende follikkel til eggløsning og gult legeme.'},
        {navn:'Mannens organer', la:'Organa genitalia masculina', href:'mannens-organer.html', bilde:'mannens-organer', om:'Veien fra testikkelen til urinrøret.'},
        {navn:'Testikkelen', la:'Testis', href:'testikkelen.html', bilde:'testikkelen', om:'Sædkanalene, bitestikkelen og cellene inni.'},
        {navn:'Prostata', la:'Prostata', href:'prostata.html', bilde:'prostata', om:'Sonene på tvers, og hvorfor de er viktige.'},
      ]},
      {navn:'Blod og immunforsvar', la:'Systema lymphoideum', href:'blod-og-immunforsvar.html', bilde:'lymfe', om:'Lymfeknutene, milten, brisselen og beinmargen.', sider:[
        {navn:'Lymfesystemet', la:'Systema lymphoideum', href:'lymfe.html', bilde:'lymfe', om:'Lymfeknutene, lymfebanene, milten og brisselen, og hvor kreft sprer seg.'},
      ]},
    ]},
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
const erHer = x => filAv(x.href) === fil || (x.ogsa || []).includes(fil) || (x.sider || []).some(erHer);
const mappe = MAPPER.find(erHer);
let indre = null;   // den innerste mappen siden ligger i
for (let m = mappe; m; ){ const n = (m.sider || []).find(x => x.sider?.some(erHer)); if (n) indre = n; m = n; }
// Undersiden du er på. Der to undersider deler fil (Alle oppgaver og Eksamen), avgjør adressen
const underside = () => { const l = (mappe?.sider || []).filter(erHer); return l.find(x => x.href.includes('#') && x.href.endsWith(location.hash) && location.hash) || l[0]; };
const lenke = (x, her) => `<a href="${x.href}"${her ? ' class="her" aria-current="page"' : ''}>${x.kort || x.navn}</a>`;
const LUPE = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>';
const mac = /Mac|iPhone|iPad/.test(navigator.platform || '');

const topp = document.createElement('header');
topp.className = 'meny';
function tegn(){
  const u = indre ? indre.sider.find(erHer) : underside(), under = mappe ? klar((indre || mappe).sider || []) : [];
  topp.innerHTML = `<div class="meny-rad">
    <a class="meny-logo" href="./"><span>Kroppens Oppbygning</span><span>og Funksjon</span></a>
    <nav class="meny-hoved" aria-label="Hovedmeny">${klar(MAPPER).map(m => lenke(m, m === mappe)).join('')}</nav>
    <button class="meny-knapp meny-sok" type="button" data-sok aria-label="Søk på hele nettsiden">${LUPE}<span>Søk</span><kbd>${mac ? '⌘K' : 'Ctrl K'}</kbd></button>
    <button class="meny-knapp meny-apne" type="button" aria-expanded="false" aria-controls="menyAlt">Meny</button></div>` +
    (under.length ? `<nav class="meny-under" aria-label="${(indre || mappe).navn}">${indre ? `<a href="${indre.href}" class="opp"><span aria-hidden="true">‹</span> ${indre.navn}</a>` : ''}${under.map(x => lenke(x, x === u)).join('')}</nav>` : '') +
    `<nav class="meny-alt" id="menyAlt" aria-label="Hele menyen">${klar(MAPPER).map(m => `<section><a href="${m.href}">${m.navn}</a>${m.sider ? `<div>${klar(m.sider).map(x => lenke(x, x === u || x === indre)).join('')}</div>${klar(m.sider).flatMap(x => x.sider || []).filter(x => x.sider).map(x => `<details${x === indre ? ' open' : ''}><summary>${x.navn}</summary><div>${klar(x.sider).map(y => lenke(y, y === u)).join('')}</div></details>`).join('')}` : ''}</section>`).join('')}</nav>`;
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
  el.innerHTML = klar(id === 'alle' ? MAPPER : (MAPPER.find(m => m.id === id) || indreMapper.find(x => filAv(x.href) === id + '.html')).sider).filter(x => x.bilde).map(kort).join('');
}));
const indreMapper = MAPPER.flatMap(function alle(m){ return (m.sider || []).flatMap(x => x.sider ? [x, ...alle(x)] : []); });
window.undersider = id => klar(MAPPER.find(m => m.id === id).sider);   // forsiden bruker samme liste

/* Søket hentes først når noen er på vei til å bruke det */
let sok = null;
const hentSok = () => sok ||= import('./sok.js?v=e280d543');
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
