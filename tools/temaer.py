"""Lager dybde/temaer.js: listen over dybdesidene (navn, farge, områder og antall deler), som søket, flashkortene og fremgangen bruker.
Alt leses fra sidene selv og fra dybde/<tema>.json. Kjør etter at en dybdeside er lagt til eller har fått nye områder eller deler:
    python3 tools/temaer.py && python3 tools/versjoner.py"""
import json, pathlib, re
ROT = pathlib.Path(__file__).resolve().parent.parent
SIDER = ['hjerne', 'oyet', 'oret', 'nesen', 'munnen', 'huden', 'hjertet', 'lungene', 'fordoyelsen', 'nyrene', 'hormoner', 'kjonnsorganer', 'ledd', 'lymfe']
def finn(m, s): return re.search(m, s)[1]
ut = []
for id in SIDER:
    s = (ROT / f'{id}.html').read_text(encoding='utf8'); s = s[s.index('side({'):]; data = finn(r"data:'([^']+)'", s); deler = json.loads((ROT / f'dybde/{data}.json').read_text(encoding='utf8'))['deler']
    a = s.index('regions:['); n = 0
    for i, c in enumerate(s[a:], a):
        n += (c == '[') - (c == ']')
        if c == ']' and not n: break
    omr = [list(x) for x in re.findall(r"\{id:'([^']+)', navn:'([^']+)'", s[a:i])]; med = {o[0] for o in omr}
    alle = re.search(r"altOppgave:'([^']+)'", s) or re.search(r"\balt:'([^']+)'", s)
    ut.append({'id': id, 'data': data, 'navn': finn(r"tittel:'([^']+)'", s), 'prefix': finn(r"prefix:'([^']+)'", s), 'c': finn(r"farge:'([^']+)'", s), 'n': len({(d['no'], d['la']) for d in deler if d['region'] in med}), 'omr': omr, 'alle': alle[1] if alle else 'Hele kroppen', **({'hormon': True} if "'Hormoner', 'h'" in s else {})})
(ROT / 'dybde/temaer.js').write_text('''// Laget av tools/temaer.py. Ikke rett her.
export const TEMAER = [
''' + ''.join('  ' + json.dumps(t, ensure_ascii=False, separators=(',', ':')) + ',\n' for t in ut) + '''];
export const felt = t => [['Hva det gjør', 'f'], ...(t.hormon ? [['Hormoner', 'h']] : []), ['Hvor', 'p'], ['Verdt å vite', 'x']];
// Siden som viser et organ fra organs.json på nært hold: etter id, så gruppe (sub), så region
const SIDE = {hypofysen:'hormoner', epifysen:'hormoner', binyren:'hormoner', spiseroret:'fordoyelsen', brisselen:'lymfe', milten:'lymfe', mellomgulvet:'lungene',
  'Munnen og svelget':'munnen', 'Spyttkjertlene':'munnen', 'Strupehodet':'lungene', 'Hormonkjertler på halsen':'hormoner', 'Hjertet':'hjertet', 'De store blodårene':'hjertet', 'Lungene og luftveiene':'lungene',
  'Fordøyelsen':'fordoyelsen', 'Lever, galle og bukspytt':'fordoyelsen', 'Nyrene og binyrene':'nyrene', 'Urinveiene':'nyrene', 'Endetarmen og analkanalen':'fordoyelsen', hjerne:'hjerne', bekken:'kjonnsorganer'};
export const dybdeside = o => TEMAER.find(t => t.id === (SIDE[o.id] || SIDE[o.sub] || SIDE[o.region]));
''', encoding='utf8')
print(*[f"{t['id']}: {t['n']} deler, {len(t['omr'])} områder" for t in ut], sep='\n')
