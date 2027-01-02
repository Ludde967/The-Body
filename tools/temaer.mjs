/* Lager dybde/temaer.js: listen over dybdesidene (navn, farge, mappe, områder og deler), som søket, flashkortene og fremgangen bruker.
   Alt leses fra sidene selv, dybde/<data>.json og MAPPER i meny.js. Kjør etter at en side er lagt til eller har fått nye områder eller deler:
     node tools/temaer.mjs && python3 tools/versjoner.py
   Flere sider kan vise den samme delen. Da hører den til den minste siden, så den bare gir ett treff i søket og ett flashkort. */
import fs from 'node:fs';
const ROT = new URL('../', import.meta.url), les = f => fs.readFileSync(new URL(f, ROT), 'utf8');
const meny = les('meny.js'), a = meny.indexOf('const MAPPER = ') + 15, MAPPER = eval(meny.slice(a, meny.indexOf('\n];', a) + 2));
const sider = []; (function gaa(l, mappe){ for (const x of l || []){ if (x.sider) gaa(x.sider, x.navn); else sider.push({fil:x.href, mappe}); } })(MAPPER.find(m => m.id === 'anatomi').sider, 'Anatomi');
const ut = [], DATA = {};
for (const {fil, mappe} of sider){
  const s = les(fil), i = s.indexOf('\nside({'); if (i < 0) continue;
  const S = eval('(' + s.slice(i + 6, s.indexOf('\n</script>', i)).replace(/\);\s*$/, '') + ')'), D = DATA[S.data] ||= JSON.parse(les(`dybde/${S.data}.json`)).deler, omr = S.regions.map(r => [r.id, r.navn]), med = new Set(omr.map(o => o[0]));
  const deler = JSON.parse(JSON.stringify(D)).filter(S.med || (() => true)).filter(d => med.has(d.region) || console.error(fil, 'mangler område', d.region));
  for (const r of med) if (!deler.some(d => d.region === r)) console.error(fil, 'tomt område', r);
  ut.push({id:fil.slice(0, -5), data:S.data, mappe, navn:S.tittel, prefix:S.prefix, c:S.farge, n:deler.length, omr, alle:S.altOppgave || S.alt || 'Hele kroppen', hormon:S.felt.some(f => f[1] === 'h') || undefined, deler});
}
const eier = {};
for (const t of [...ut].sort((x, y) => x.n - y.n)) for (const d of t.deler) eier[t.data + ':' + d.id] ||= t.id;
for (const t of ut){
  const mine = t.deler.filter(d => eier[t.data + ':' + d.id] === t.id), D = DATA[t.data]; t.k = mine.length;
  if (mine.length < D.length){ const subs = [...new Set(mine.map(d => d.sub))], hele = subs.every(s => D.filter(d => d.sub === s).every(d => mine.some(m => m.id === d.id))); if (hele) t.sub = subs; else t.ids = mine.map(d => d.id); }
  delete t.deler;
}
const px = ut.map(t => t.prefix); if (new Set(px).size < px.length) console.error('Samme prefix på to sider', px.filter((p, i) => px.indexOf(p) < i));
fs.writeFileSync(new URL('dybde/temaer.js', ROT), `// Laget av tools/temaer.mjs. Ikke rett her.
export const TEMAER = [
${ut.map(t => '  ' + JSON.stringify(t)).join(',\n')}
];
export const felt = t => [['Hva det gjør', 'f'], ...(t.hormon ? [['Hormoner', 'h']] : []), ['Hvor', 'p'], ['Verdt å vite', 'x']];
// Delene i datafilen som hører til denne siden i søket og flashkortene
export const mine = t => d => t.sub ? t.sub.includes(d.sub) : t.ids ? t.ids.includes(d.id) : true;
// Siden som viser et organ fra organs.json på nært hold: etter id, så gruppe (sub), så region
const SIDE = {hypofysen:'hypofysen', epifysen:'biskjoldbruskkjertlene', biskjoldbruskkjertlene:'biskjoldbruskkjertlene', galleblaeren:'galleblaeren', gallegangen:'galleblaeren', bukspyttkjertelen:'bukspyttkjertelen', 'store-nettet':'bukhinnen', 'lille-nettet':'bukhinnen', binyren:'binyrene', spiseroret:'spiseroret', brisselen:'brisselen', milten:'milten', mellomgulvet:'mellomgulvet', tungen:'tungen', magesekken:'magesekken', tolvfingertarmen:'tynntarmen', tynntarmen:'tynntarmen',
  blindtarmen:'tykktarmen', 'oppadstigende-kolon':'tykktarmen', 'tverrgaende-kolon':'tykktarmen', 'nedadstigende-kolon':'tykktarmen', sigmoideum:'tykktarmen', leveren:'leveren', lillehjernen:'lillehjernen', midthjernen:'hjernestammen', pons:'hjernestammen', 'forlengede-marg':'hjernestammen', ventriklene:'hjernekamrene',
  eggstokken:'eggstokken', eggstokkbandet:'eggstokken', livmoren:'livmoren', livmorhalsen:'livmoren', egglederen:'livmoren', prostata:'prostata', testikkelen:'testikkelen', bitestikkelen:'testikkelen',
  'Munnen og svelget':'munnen', 'Spyttkjertlene':'munnen', 'Strupehodet':'strupehodet', 'Hormonkjertler på halsen':'skjoldbruskkjertelen', 'Hjertet':'hjertet', 'De store blodårene':'hjertet', 'Lungene og luftveiene':'lungene',
  'Fordøyelsen':'fordoyelsen', 'Lever, galle og bukspytt':'fordoyelsen', 'Nyrene og binyrene':'nyrene', 'Urinveiene':'urinblaeren', 'Endetarmen og analkanalen':'endetarmen', 'Kjønnsorganene (mann)':'mannens-organer', 'Indre kjønnsorganer (kvinne)':'kvinnens-organer', hjerne:'hjerne'};
export const dybdeside = o => TEMAER.find(t => t.id === (SIDE[o.id] || SIDE[o.sub] || SIDE[o.region]));
`);
console.log(ut.map(t => `${t.mappe} / ${t.id}: ${t.n} deler (${t.k} egne), ${t.omr.length} områder`).join('\n'));
