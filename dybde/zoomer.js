/* Zoomen fra organ til mikroskopbilde: hvilket vev hver organside kan zoome inn til. Motoren ligger i zoom.js.
   [id i mikroskop.json, delene kameraet går gjennom på vei inn (id i dybde/<data>.json, utenfra og inn), strukturen zoomen ender på, og eventuelt hvor mange ganger nærmere (2,1 ellers)]
   Nytt vev legges til med én linje. Kjør node tools/zoom_sjekk.mjs etterpå, så ser du om alle navnene finnes. */
export const ZOOMER = {
  hjertet:[['hjertemuskel', ['venstre-hjertekammer', 'myokard-midtre'], 'Kittlinje'], ['arterie', ['lad', 'kransarterie-i-vegg'], 'Indre elastiske membran']],
  blodareveggen:[['arterie', ['a-media'], 'Indre elastiske membran']],
  lungene:[['alveoler', ['hoyre-overlapp', 'alveoler'], 'Alveolevegg'], ['trakea', ['luftroret'], 'Epitel']],
  strupehodet:[['brusk', ['skjoldbrusken'], 'Lakune']],
  nesen:[['nese', ['neseslimhinnen'], 'Kjertler']],
  nyrene:[['nyrebark', ['nyren', 'nyrebarken'], 'Glomerulus', 1.5], ['nyremarg', ['nyren', 'nyrepyramide'], 'Samlerør på tvers'], ['urinleder', ['urinlederen'], 'Overgangsepitel']],
  urinblaeren:[['urinleder', ['urinlederen'], 'Overgangsepitel']],
  fordoyelsen:[['spiseror', ['spiseroret'], 'Indre muskellag'], ['magesekk', ['corpus'], 'Parietalceller'], ['duodenum', ['duodenum'], 'Brunners kjertler'], ['tynntarm', ['jejunum'], 'Tarmtotte'], ['tykktarm', ['colon-ascendens'], 'Krypt'], ['lever', ['lever-iv'], 'Sentralvene'], ['pankreas', ['pancreas-hale'], 'Langerhansk øy']],
  spiseroret:[['spiseror', ['spiseror-bryst', 'so-ring'], 'Indre muskellag']],
  magesekken:[['magesekk', ['corpus', 'parietalceller'], 'Parietalceller']],
  tynntarmen:[['tynntarm', ['jejunum', 'tarmtotter'], 'Tarmtotte'], ['duodenum', ['duodenum'], 'Brunners kjertler'], ['glattmuskel', ['ileum', 'ringmuskel'], 'Kjerne']],
  tykktarmen:[['tykktarm', ['colon-ascendens'], 'Krypt']],
  endetarmen:[['tykktarm', ['ampulla', 'k-krypter'], 'Krypt']],
  leveren:[['lever', ['lever-iv', 'leverceller'], 'Sentralvene']],
  bukspyttkjertelen:[['pankreas', ['p-hale', 'betaceller'], 'Langerhansk øy']],
  bukhinnen:[['fettvev', ['store-nett'], 'Kjerne']],
  munnen:[['tunge', ['tungen'], 'Flerlaget plateepitel'], ['mandel', ['ganemandelen'], 'Lymfocytter']],
  tungen:[['tunge', ['tungen'], 'Flerlaget plateepitel']],
  hormoner:[['skjoldbrusk', ['skjoldbruskkjertelen'], 'Follikkelceller'], ['binyre', ['binyrene'], 'Zona fasciculata'], ['pankreas', ['bukspyttkjertelen'], 'Langerhansk øy'], ['thymus', ['brisselen'], 'Hassalls legeme', 1.5], ['eggstokk', ['eggstokkene'], 'Eggcelle', 1.4], ['testikkel', ['testiklene'], 'Leydigceller']],
  skjoldbruskkjertelen:[['skjoldbrusk', ['skjoldbruskkjertelen', 'follikkelceller'], 'Follikkelceller']],
  binyrene:[['binyre', ['binyrene', 'zona-fasciculata'], 'Zona fasciculata']],
  kvinnens_organer:[['livmor', ['livmoren'], 'Livmorkjertel'], ['eggstokk', ['eggstokken'], 'Eggcelle', 1.4], ['eggleder', ['egglederen'], 'Slimhinnefold']],
  livmoren:[['livmor', ['endometriet'], 'Livmorkjertel'], ['eggleder', ['tuba-ampulla'], 'Slimhinnefold']],
  eggstokken:[['eggstokk', ['sekundarfollikkel'], 'Eggcelle', 1.4]],
  mannens_organer:[['testikkel', ['testikkelen'], 'Spermatocytt'], ['prostata', ['prostata'], 'Kjertelepitel']],
  testikkelen:[['testikkel', ['saedkanaler', 'spermatocytter'], 'Spermatocytt']],
  prostata:[['prostata', ['perifer-sone'], 'Kjertelepitel']],
  huden:[['tykkhud', ['hornlaget'], 'Piggcellelaget'], ['hodebunn', ['talgkjertel'], 'Talgkjertel'], ['fettvev', ['fettlapper'], 'Kjerne']],
  hjerne:[['hjernebark', ['gyri-occipitales'], 'Pyramidecelle'], ['lillehjerne', ['lobulus-semilunaris-superior'], 'Purkinjecelle']],
  lillehjernen:[['lillehjerne', ['lobulus-semilunaris-superior'], 'Purkinjecelle']],
  ryggmargen:[['ryggmarg', ['cornu-anterius'], 'Grå substans']],
  nerven:[['nerve', ['fasikkel-aksoner'], 'Nervefiber']],
  beinvevet:[['bein', ['b-havers'], 'Haversk kanal']],
  muskelfiberen:[['skjelettmuskel', ['f-fiber'], 'Kjerne']],
  mellomgulvet:[['skjelettmuskel', ['d-muskel'], 'Kjerne']],
  blodcellene:[['blod', ['hematokrit'], 'Nøytrofil granulocytt']],
  lymfe:[['lymfeknute', ['axillares-centrales'], 'Sinus under kapselen'], ['milt', ['milt'], 'Sentralarterie'], ['thymus', ['thymus'], 'Hassalls legeme', 1.5], ['mandel', ['ganemandel'], 'Lymfocytter']],
  lymfeknuten:[['lymfeknute', ['lymfefollikkel'], 'Sinus under kapselen']],
  milten:[['milt', ['milten', 'pals'], 'Sentralarterie']],
  brisselen:[['thymus', ['brisselen-h', 'hassalls-legemer'], 'Hassalls legeme', 1.5]],
  mandelen:[['mandel', ['mandelfollikler'], 'Lymfocytter']],
};
export const zoomerFor = fil => ZOOMER[fil.replace('.html', '').replace('-', '_')] || [];
/** Siden mikroskopbildet kan nås fra. Går helst gjennom et nærbilde på veien, ellers den første siden som har det. */
export function zoomSide(id){
  const s = Object.entries(ZOOMER).map(([k, l]) => [k, l.find(z => z[0] === id)]).filter(x => x[1]).sort((a, b) => b[1][1].length - a[1][1].length)[0];
  return s ? `${s[0].replace('_', '-')}.html#zoom-${id}` : null;
}

/* Hvor stort det er på ordentlig: vanlige mål hos mennesket, ikke målt i bildet. */
export const MAAL = {
  fettvev:'En fettcelle er ofte 0,05–0,1 mm i tverrmål.', brusk:'En bruskcelle er omtrent 0,01–0,03 mm.', bein:'Et osteon er omtrent 0,2 mm bredt.',
  skjelettmuskel:'En muskelfiber er 0,01–0,1 mm tykk, men kan være mange centimeter lang.', glattmuskel:'En glatt muskelcelle er under 0,01 mm tykk.',
  tykkhud:'Overhuden i håndflaten er omtrent 1 mm tykk.', hodebunn:'Et hårstrå er omtrent 0,05–0,1 mm tykt.', hjertemuskel:'En hjertemuskelcelle er omtrent 0,1 mm lang og 0,01–0,02 mm tykk.',
  arterie:'En rød blodcelle er omtrent 0,007 mm.', blod:'En rød blodcelle er omtrent 0,007 mm.', trakea:'Flimmerhårene er bare 0,005–0,007 mm lange.', alveoler:'En lungeblære er omtrent 0,2 mm i tverrmål.',
  magesekk:'Slimhinnen i magesekken er omtrent 1 mm tykk.', duodenum:'En tarmtotte er 0,5–1 mm høy.', tynntarm:'En tarmtotte er 0,5–1 mm høy.', tykktarm:'En krypt er omtrent 0,5 mm dyp.',
  lever:'En levercelle er 0,02–0,03 mm.', pankreas:'En Langerhansk øy er ofte 0,1–0,2 mm.', nyrebark:'En glomerulus er omtrent 0,2 mm.', urinleder:'Hele urinlederen er bare 3–5 mm tykk.',
  skjoldbrusk:'En follikkel er ofte omtrent 0,2 mm.', binyre:'Binyrebarken er omtrent 1 mm tykk.', lymfeknute:'En lymfocytt er omtrent 0,01 mm.', thymus:'En lymfocytt er omtrent 0,01 mm.', mandel:'En lymfocytt er omtrent 0,01 mm.',
  lillehjerne:'Cellekroppen til en Purkinjecelle er omtrent 0,03 mm.', hjernebark:'Hjernebarken er 2–4 mm tykk.', nerve:'De myeliniserte nervefibrene er omtrent 0,002–0,02 mm tykke.', testikkel:'En sædkanal er omtrent 0,2 mm bred.', eggstokk:'En moden eggcelle er omtrent 0,1 mm.'};
/* Hvor i bildet zoomen treffer, når midten ikke er det beste stedet. */
export const MIDT = {tykkhud:[.5, .62], hjertemuskel:[.34, .6], spiseror:[.52, .42], duodenum:[.52, .64], tynntarm:[.5, .6], hjernebark:[.5, .42], thymus:[.45, .55], trakea:[.55, .35], tunge:[.55, .3]};
