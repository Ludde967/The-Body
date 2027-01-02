/* Sjekker dybde/zoomer.js: at siden, delene, mikroskopbildet og strukturen i bildet finnes. Kjør: node tools/zoom_sjekk.mjs */
import fs from 'node:fs';
const ROT = new URL('../', import.meta.url), les = f => fs.readFileSync(new URL(f, ROT), 'utf8');
const { ZOOMER, MAAL, MIDT } = await import('data:text/javascript;base64,' + Buffer.from(les('dybde/zoomer.js')).toString('base64'));
const snitt = Object.fromEntries(JSON.parse(les('mikroskop.json')).snitt.map(s => [s.id, s])), feil = []; let n = 0;
for (const [k, liste] of Object.entries(ZOOMER)){
  const fil = k.replace('_', '-') + '.html', s = les(fil), i = s.indexOf('\nside({'), S = eval('(' + s.slice(i + 6, s.indexOf('\n</script>', i)).replace(/\);\s*$/, '') + ')');
  const omr = new Set(S.regions.map(r => r.id)), deler = JSON.parse(les(`dybde/${S.data}.json`)).deler.filter(S.med || (() => true)).filter(d => omr.has(d.region)).map(d => d.id);
  for (const [id, steg, celle] of liste){ n++;
    for (const d of steg) if (!deler.includes(d)) feil.push(`${fil}: delen «${d}» finnes ikke`);
    if (!snitt[id]) feil.push(`${fil}: mikroskopbildet «${id}» finnes ikke`); else if (!snitt[id].merker.some(m => m.no === celle)) feil.push(`${fil}: «${celle}» er ikke et merke i ${id}`);
  }
}
for (const id of [...Object.keys(MAAL), ...Object.keys(MIDT)]) if (!snitt[id]) feil.push(`MAAL/MIDT: «${id}» finnes ikke`);
const brukt = new Set(Object.values(ZOOMER).flat().map(z => z[0])); console.log(`${n} zoomer på ${Object.keys(ZOOMER).length} sider, ${brukt.size} mikroskopbilder. Uten organside: ${Object.keys(snitt).filter(x => !brukt.has(x)).join(', ') || 'ingen'}`);
if (feil.length){ console.error(feil.join('\n')); process.exit(1); }
