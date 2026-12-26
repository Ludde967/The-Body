/* Mappene i fysiologien: ett organsystem per mappe, med leksjonene som er klare og de som kommer.
   En klar leksjon har id (filen leksjoner/<id>.json), og åpnes på leksjon.html?l=<id>. */
export const SYSTEMER = [
  {id:'celle', n:'Cellen og kroppsvæskene', la:'Cellula', c:'#7a8ca3', ikon:'celle',
    om:'Membraner, transport og de elektriske signalene som alt annet bygger på.',
    l:['Transport over cellemembranen', 'Hvilemembranpotensialet', 'Aksjonspotensialet', 'Kroppsvæskene og osmose']},
  {id:'nerve', n:'Nervesystemet', la:'Systema nervosum', c:'#a77be0', ikon:'nerve',
    om:'Signaler, synapser, reflekser, sansene og det autonome nervesystemet.',
    l:['Synapsen og signaloverføring', 'Reflekser og ryggmargen', 'Det autonome nervesystemet', 'Sansene']},
  {id:'muskel', n:'Muskler og bevegelse', la:'Systema musculare', c:'#d36a5a', ikon:'muskel',
    om:'Hvordan muskler trekker seg sammen, og hvordan kraften styres.',
    l:['Skjelettmuskelens kontraksjon', 'Motoriske enheter og kraft', 'Glatt muskulatur']},
  {id:'hjerte', n:'Hjertet og sirkulasjonen', la:'Systema cardiovasculare', c:'#e5484d', ikon:'hjerte',
    om:'Hjertets pumpe, det elektriske systemet, blodtrykk og kapillærene.',
    l:[{id:'hjertesyklus', n:'Hjertesyklusen'}, 'Hjertets elektriske system og EKG', 'Minuttvolum og Frank–Starling', 'Blodtrykk, strøm og motstand', 'Kapillærutveksling og ødem', 'Regulering av blodtrykket']},
  {id:'blod', n:'Blodet og immunforsvaret', la:'Sanguis', c:'#b8323a', ikon:'blod',
    om:'Blodcellene, blodlevring og hvordan kroppen forsvarer seg.',
    l:['Blodcellene og hemoglobin', 'Blodlevring (hemostase)', 'Det medfødte immunforsvaret', 'Det ervervede immunforsvaret']},
  {id:'resp', n:'Respirasjonen', la:'Systema respiratorium', c:'#3b82d6', ikon:'lunge',
    om:'Pustemekanikk, lungevolumer, gassutveksling og transport av oksygen.',
    l:[{id:'lunger', n:'Lungene og pusten'}, 'Regulering av pusten i detalj', 'Ventilasjon og perfusjon']},
  {id:'nyre', n:'Nyrene og urinveiene', la:'Systema urinarium', c:'#d9a23a', ikon:'nyre',
    om:'Filtrasjon, nefronet, konsentrering av urin og væskebalansen.',
    l:[{id:'nyrer', n:'Nyrene og nefronet'}, 'Syre–base-balansen', 'Kalium, kalsium og fosfat', 'Vannlating']},
  {id:'ford', n:'Fordøyelsen', la:'Systema digestorium', c:'#4fb37c', ikon:'mage',
    om:'Fra munn til tarm: fordøyelse, opptak og leverens arbeid.',
    l:['Magesekken og magesaften', 'Fordøyelse og opptak i tarmen', 'Leverens funksjoner', 'Bukspyttkjertelen']},
  {id:'horm', n:'Hormonsystemet', la:'Systema endocrinum', c:'#c2559b', ikon:'hormon',
    om:'Hypofysen, blodsukkeret, stoffskiftet og stress.',
    l:['Hypothalamus og hypofysen', 'Blodsukkerregulering', 'Stoffskiftet og skjoldbruskkjertelen', 'Stress og binyrene']},
  {id:'repro', n:'Forplantningen', la:'Systema genitale', c:'#e07ab0', ikon:'repro',
    om:'Kjønnshormoner, menstruasjonssyklusen og svangerskapet.',
    l:['Menstruasjonssyklusen', 'Mannlig reproduksjon', 'Svangerskap og fødsel']},
];
export const systemFor = id => SYSTEMER.find(s => s.l.some(x => x.id === id));
export const KLARE = SYSTEMER.flatMap(s => s.l.filter(x => x.id).map(x => ({...x, sys:s})));
export const MODULES = [
  {navn:'Skjelett', href:'skjelett.html'}, {navn:'Muskler', href:'muskler.html'}, {navn:'Organer', href:'organer.html'}, {navn:'Blodårer', href:'blodarer.html'}, {navn:'Nerver', href:'nerver.html'}, {navn:'Oppgaver', href:'oppgaver.html'}, {navn:'Flashkort', href:'flashkort.html'},
  {navn:'Fysiologi', href:'fysiologi.html', her:true}, {navn:'Farmakologi'}, {navn:'Sykdomslære'},
];
export const modsHtml = () => MODULES.map(m => m.href ? `<a href="${m.href}" ${m.her ? 'aria-current="page"' : ''}>${m.navn}</a>` : `<span>${m.navn}<small>kommer</small></span>`).join('');
