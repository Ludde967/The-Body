# Bruk: GOOGLE_TTS_KEY=... python3 tools/lag_lyd.py leksjoner/hjertesyklus.json [stemmenavn]
# Lager én MP3 per setning med Google Cloud Text-to-Speech (norsk stemme), og en manifest.json som
# fysiologisiden bruker for å spille av lyden i takt med tekstingen. Nøkkelen lagres ikke noe sted.
# Filnavnet er en hash av stemme + tekst, så bare nye eller endrede setninger lages på nytt.
import json, os, sys, hashlib, base64, urllib.request
KEY = os.environ['GOOGLE_TTS_KEY']; API = 'https://texttospeech.googleapis.com/v1/'
def call(path, body=None):
    req = urllib.request.Request(API + path + ('&' if '?' in path else '?') + 'key=' + KEY,
        data=json.dumps(body).encode() if body else None, headers={'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(req, timeout=60))
def pick_voice():
    vs = [v['name'] for v in call('voices?languageCode=nb-NO')['voices']]
    for pref in ('Chirp3-HD', 'Neural2', 'Wavenet'):
        hit = sorted(v for v in vs if pref in v)
        if hit: return hit[0], vs
    return vs[0], vs
lesson_path = sys.argv[1]; L = json.load(open(lesson_path))
voice, all_voices = (sys.argv[2], None) if len(sys.argv) > 2 else pick_voice()
print('Stemme:', voice, '' if all_voices is None else f'(tilgjengelig: {", ".join(all_voices)})')
out = os.path.join('lyd', L['id']); os.makedirs(out, exist_ok=True)
files = {}
for part in L['parts']:
    for ch in part['ch']:
        for text in ch['text']:
            name = hashlib.sha1((voice + '|' + text).encode()).hexdigest()[:14] + '.mp3'; files[text] = name
            dst = os.path.join(out, name)
            if os.path.exists(dst): continue
            r = call('text:synthesize', {'input': {'text': text}, 'voice': {'languageCode': 'nb-NO', 'name': voice},
                                         'audioConfig': {'audioEncoding': 'MP3', 'sampleRateHertz': 24000}})
            open(dst, 'wb').write(base64.b64decode(r['audioContent'])); print('  laget', ch['id'], name)
for f in os.listdir(out):                                   # rydd bort lyd for setninger som ikke finnes lenger
    if f.endswith('.mp3') and f not in files.values(): os.remove(os.path.join(out, f))
json.dump({'voice': voice, 'credit': 'Stemmen er laget med Google Cloud Text-to-Speech. Teksten vises alltid, også uten lyd.', 'files': files},
          open(os.path.join(out, 'manifest.json'), 'w'), ensure_ascii=False, indent=1)
L['audio'] = f'lyd/{L["id"]}/manifest.json'
json.dump(L, open(lesson_path, 'w'), ensure_ascii=False, indent=2)
print(len(files), 'setninger klare i', out)
