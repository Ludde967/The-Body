/* Hvilken vevstype hver del på dybdesidene får, så overflaten ser ut som ekte vev. Navnene til høyre står i VEV i vev.js.
   Delene på mikroskopnivå (celler og kar i områdene med «alene») står ikke her og beholder de enkle fargene.
   Felles gjelder alle sidene, også nye. */
const FELLES = {arterie:'arterie', arterie2:'arterie', vene:'vene', vene2:'vene', muskel:'muskel', muskel2:'muskel', muskel3:'muskel', nerve:'nerve', nerve2:'nerve', brusk:'brusk', fett:'fett', baand:'sene', band:'sene', band2:'sene', sene:'sene', hud:'hud', hud2:'hud', hud3:'hud', knute:'lymfeknute', kjertel:'kjertel', luftror:'luftror', tarm:'tarm', hjerte:'hjerte', lunge:'lunge', lever:'lever', milt:'milt', nyre:'nyre'};
const rekke = (navn, n, vev, fra = 1) => Object.fromEntries(Array.from({length: n}, (_, i) => [navn + (i + fra), vev]));
const KART = {
  mage: {svelg:'spiseror', spiseror:'spiseror', ...rekke('mage', 5, 'mage'), folder:'slimhinne', ...rekke('tynn', 3, 'tarm'), ...rekke('tykk', 5, 'kolon'), ...rekke('lever', 8, 'lever'), galle:'galle', galle2:'galle', ...rekke('pank', 3, 'kjertel'), gang:'urinvei', taenia:'taenia'},
  hjerne: {panne:'hjerne', isse:'hjerne', tinning:'hjerne', bakhode:'hjerne', limbisk:'hjerne', fure:'sulcus', kjerne:'kjerne', kjertel:'kjertel-rod', hvit:'hvit', nerve:'nerve', csf:'csf', pleksus:'slimhinne', hinne:'hinne', stamme:'hjernestamme', stammebane:'hvit', rodkjerne:'kjerne', motorkjerne:'kjerne', sansekjerne:'kjerne', vermis:'lillehjerne', lillehjerne:'lillehjerne', ganglion:'kjerne', indrehvit:'hvit', margned:'hvit'},
  hjerte: {hoyre1:'hjerte', hoyre2:'hjerte', venstre1:'hjerte', venstre2:'hjerte', lungeart:'lungearterie', lungeven:'lungevene', ...rekke('klaff', 4, 'klaff'), ...rekke('pap', 4, 'hjerte'), ...rekke('kr', 7, 'arterie'), ...rekke('vn', 5, 'vene')},
  hormon: {hyp:'kjerne', hypof:'kjertel-rod', epif:'kjertel-rod', skjold:'skjoldkjertel', biskj:'kjertel', thymus:'tymus', pank:'kjertel', biny:'binyre', egg:'eggstokk', test:'testis'},
  kjonn: {livmor:'livmor', hals:'livmorhals', egg:'eggstokk', leder:'eggleder', skjede:'skjede', test:'testis', bit:'testis', sled:'urinvei', sbl:'prostata', spr:'urinvei', pro:'prostata', ror:'urinvei', svamp:'slimhinne', blare:'blaere', tarm:'kolon'},
  ledd: {skive:'brusk', hinne:'hinne', kapsel:'hinne'},
  lunge: {...rekke('lapp', 5, 'lunge'), ...rekke('seg', 10, 'lunge'), muskel:'diafragma', ...rekke('rør', 5, 'luftror'), lungeart:'lungearterie', lungeven:'lungevene', brusk1:'brusk', brusk2:'brusk', brusk3:'brusk', brusk4:'brusk-elastisk', stemme:'sene', stemme2:'slimhinne', ...rekke('mus', 5, 'muskel')},
  lymfe: {bane:'lymfekar', tunge:'tunge', del:{thymus:'tymus', milt:'milt', ganemandel:'slimhinne', svelgmandel:'slimhinne', tungemandel:'tunge'}},
  munn: {tunge:'tunge', gane:'slimhinne', gane2:'slimhinne', mandel:'slimhinne', brusk:'brusk-elastisk', gingiva:'slimhinne', ...rekke('kjertel', 3, 'kjertel'), gang:'urinvei'},
  nese: {brusk2:'brusk', brusk3:'brusk', ...rekke('skjell', 3, 'slimhinne'), gane:'slimhinne', tube:'slimhinne', kjertel:null},
  nyre: {binyre:'binyre', ureter:'urinvei', blare:'blaere', ror:'urinvei'},
  ore: {gang:'hud', tube:'slimhinne', nerve:null},
  oye: {tarsus:'brusk', kjertel:'kjertel'},
};
/** Delene som alltid beholder fargekoden, fordi grensene mellom dem ikke kan ses i et ekte organ. */
export const ALLTID_KODE = /^seg\d/;
export function vevFor(tema, kind, id){ const k = KART[tema] || {}; return k.del?.[id] ?? (kind in k ? k[kind] : FELLES[kind]) ?? null; }
/** Sider der fargekodene er på fra starten, fordi de små delene ellers er vanskelige å finne. */
export const KODE_PAA = new Set(['lymfe', 'ledd']);
