"""Setter ?v=<innhold> på alle lokale .js- og .css-filer som sidene henter.

Nettleseren husker filer i noen minutter. Uten versjon kan en ny side få en gammel oppgaver.js fra mellomlageret,
og da starter ikke 3D-modellen. Kjør dette etter hver endring i en .js- eller .css-fil, før du sender inn endringen:
    python3 tools/versjoner.py            (oppdaterer filene)
    python3 tools/versjoner.py --sjekk    (feiler hvis noe mangler)
"""
import hashlib, pathlib, re, sys

ROT = pathlib.Path(__file__).resolve().parent.parent
REF = re.compile(r'''((?:\bfrom\s*|\bimport\s*\(?\s*|<script[^>]*\bsrc=|<link[^>]*\bhref=)(["']))((?!https?:|//|three/)[\w./-]+\.(?:js|css))(?:\?v=\w+)?(\2)''')
ferdig, endret = {}, []

def behandle(fil, sti=()):
    """Stempler filene den henter først, så en endring lenger ned også gir ny versjon her."""
    if fil in ferdig: return ferdig[fil]
    if fil in sti: raise SystemExit(f'Sirkel i importene: {fil}')
    for_ = fil.read_text(encoding='utf8')
    def bytt(m):
        mal = (fil.parent / m[3]).resolve()
        if mal == fil: return m[0]  # omtale av seg selv i en kommentar
        if not mal.is_file(): raise SystemExit(f'{fil.name} henter {m[3]}, som ikke finnes')
        return f'{m[1]}{m[3]}?v={behandle(mal, (*sti, fil))}{m[4]}'
    ny = REF.sub(bytt, for_)
    if ny != for_:
        endret.append(fil.relative_to(ROT))
        if '--sjekk' not in sys.argv: fil.write_text(ny, encoding='utf8')
    ferdig[fil] = hashlib.sha256(ny.encode()).hexdigest()[:8]
    return ferdig[fil]

for f in sorted([*ROT.glob('*.html'), *ROT.glob('*.js'), *ROT.glob('oppgaver/*.js')]): behandle(f)
print('Oppdatert:' if endret else 'Alt er oppdatert.', *endret)
if '--sjekk' in sys.argv and endret: sys.exit(1)
