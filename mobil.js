/* Mobiltilpasning for 3D-sidene. Rører ikke sidens egen logikk, bare leser hva som vises:
   - holder høyden på toppen oppdatert, så modellen fyller skjermen under den
   - viser et kort i modellen med det valgte, med «Les mer» som blar ned til infoen
   - blar opp til modellen når du velger fra listen eller starter en oppgave
   - viser en kort hjelp om fingerbevegelser første gang */
const narrow = matchMedia('(max-width: 860px)');
const $ = id => document.getElementById(id);
const stage = $('stage'), info = $('info'), quiz = $('quiz'), header = document.querySelector('header');

function setHdr(){ if (header) document.documentElement.style.setProperty('--hdr', header.offsetHeight + 'px'); }
setHdr(); addEventListener('resize', setHdr); if (window.ResizeObserver && header) new ResizeObserver(setHdr).observe(header);

const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const scrollToEl = el => el.scrollIntoView({block:'start', behavior: reduce ? 'auto' : 'smooth'});
const stageVisible = () => { const r = stage.getBoundingClientRect(); return r.top > -40 && r.top < innerHeight * .25; };

/* Kortet med det valgte */
const peek = document.createElement('div');
peek.className = 'mpeek'; peek.setAttribute('aria-hidden', 'true');
peek.innerHTML = '<div><b></b><i></i></div><button type="button" class="more">Les mer ↓</button><button type="button" class="x" aria-label="Lukk">×</button>';
stage && stage.appendChild(peek);
let closedFor = null;
function updatePeek(){
  if (!info || !stage) return;
  const h = info.querySelector('h1'), la = info.querySelector('.latin');
  const sel = h && !info.querySelector('.stats');               // standardvisningen har tallbokser, et valgt element har ikke
  const name = sel ? h.textContent.trim() : '';
  if (name !== closedFor) closedFor = null;
  peek.querySelector('b').textContent = name;
  peek.querySelector('i').textContent = sel && la ? la.textContent.trim() : '';
  peek.classList.toggle('on', !!sel && !closedFor);
}
peek.addEventListener('click', e => {
  if (e.target.closest('.more')) scrollToEl(info);
  if (e.target.closest('.x')){ closedFor = peek.querySelector('b').textContent; peek.classList.remove('on'); }
});
if (info) new MutationObserver(updatePeek).observe(info, {childList:true, subtree:true, characterData:true});
updatePeek();

/* Velger du noe fra listen under modellen, blar siden opp så du ser det i modellen */
$('list')?.addEventListener('click', e => {
  if (!narrow.matches || !e.target.closest('button[data-id]')) return;
  setTimeout(() => { if (!stageVisible()) scrollToEl(stage); }, 60);
});

/* Når en oppgave starter: vis modellen øverst, med spørsmålet rett under */
let inQuiz = false;
if (quiz) new MutationObserver(() => {
  const now = !!quiz.querySelector('.qhead');
  if (now && !inQuiz && narrow.matches && !stageVisible()) scrollToEl(stage);
  inQuiz = now;
}).observe(quiz, {childList:true});

/* Kort hjelp om fingerbevegelser, første gang på en berøringsskjerm */
const HELP_KEY = 'kroppen-mobilhjelp';
let seen = false; try { seen = !!localStorage.getItem(HELP_KEY); } catch {}
if (stage && !seen && matchMedia('(pointer: coarse)').matches){
  const help = document.createElement('div');
  help.className = 'mhelp';
  help.innerHTML = 'Dra med én finger for å rotere<br>Klyp for å zoome · to fingre flytter<br>Trykk på en del for å velge den';
  const hide = () => { help.classList.add('off'); setTimeout(() => help.remove(), 500); try { localStorage.setItem(HELP_KEY, '1'); } catch {} };
  // vises først når modellen er lastet
  const load = $('loading'), t0 = Date.now();
  const show = () => {
    if (load && load.isConnected && getComputedStyle(load).display !== 'none' && !load.hidden && Date.now() - t0 < 60000) return setTimeout(show, 400);
    stage.appendChild(help);
    stage.addEventListener('pointerdown', hide, {once:true});
    setTimeout(hide, 9000);
  };
  show();
}
