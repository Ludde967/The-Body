/* En regionside: setter opp rammen rundt modellen og starter 3D-kroppen (kropp.js) med bare det som hører til regionen.
   HTML-filen sier hvilken region det er med <main data-region="armen">. */
import { REGIONER } from './regioner.js?v=077c5620';
const main = document.querySelector('main'), R = window.__region = REGIONER.find(r => r.id === main.dataset.region);
main.innerHTML = `<section class="stage" id="stage" aria-label="3D-modell: ${R.navn}">
    <div class="loading" id="loading"><span id="loadTxt">Laster ${R.navn.toLowerCase()} …</span><div class="bar"><i id="loadBar"></i></div></div>
    <div class="regions" id="regions" role="group" aria-label="Gå til et sted"></div>
    <div id="fader" role="group" aria-label="Hvor langt inn i kroppen du ser"><div class="navn"></div><div class="spor"><input type="range" id="dyp" min="0" max="400" value="0" step="1" aria-label="Fra hud og innover" aria-orientation="vertical"></div></div>
    <div class="tools">
      <button class="chip" id="bTilbake" hidden>← ${R.hele_navn}</button><button class="chip" id="bKlart" hidden></button>
      <div class="layers" id="lag" role="group" aria-label="Lag"><b>Lag</b></div>
      <div class="layers" id="halvSel" hidden></div>
      <div class="layers" id="sexSel" role="group" aria-label="Kropp"${R.kjonn ? '' : ' hidden'}><b>Kropp</b><button data-s="m">Mann</button><button data-s="f">Kvinne</button></div>
      <button class="chip" id="bAlene" aria-pressed="false" disabled>Vis bare det valgte</button>
      <button class="chip" id="bSkjul" disabled>Skjul det valgte</button>
      <button class="chip" id="bVisSkjult" hidden>Vis skjulte</button>
      <button class="chip" id="bSpraak" aria-pressed="false" hidden>Navn på norsk</button>
      <button class="chip" id="bSpin" aria-pressed="false">Roter</button>
      <button class="chip" id="bReset">Nullstill</button>
    </div>
    <div class="tip" id="tip"></div>
  </section>
  <aside><div class="tabs" role="tablist" aria-label="Visning"><button role="tab" id="tabExplore" aria-selected="true">Utforsk</button><button role="tab" id="tabQuiz" aria-selected="false">Oppgaver</button></div>
    <div class="quiz" id="quiz" hidden aria-live="polite"></div><div class="info" id="info" aria-live="polite"></div>
    <div class="list" id="explore"><input class="search" id="q" type="search" placeholder="Søk i ${R.navn.toLowerCase()}" aria-label="Søk i ${R.navn.toLowerCase()}"><div id="list"></div></div></aside>`;
document.documentElement.style.setProperty('--acc', R.farge); document.documentElement.style.setProperty('--accInk', R.farge);
await import('../kropp.js?v=54233335');
