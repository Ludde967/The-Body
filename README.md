# Kroppen

En læringsnettside om menneskekroppen. Moduler så langt: et interaktivt 3D-skjelett med alle 206 bein, 3D-muskler (186 muskler og sener) i lag fra ytterst til dypt, med utspring, feste, funksjon og nerve, og 3D-organer (over 100 organer og strukturer fra hjernen til bekkenet, med mann- og kvinnemodell) med realistisk vevsutseende, og 3D-blodårer (104 arterier og vener med navn, resten av åretreet uten navn), og 3D-nerver (72 nerver og strukturer med navn, farget etter motorisk, sensorisk, blandet og autonom). Alle har oppgaver der du klikker eller skriver navnet, på norsk eller latin.

## Kjøre lokalt
Siden er helt statisk. Start en enkel server i mappen, for eksempel `python3 -m http.server`, og åpne http://localhost:8000.
(Å åpne index.html direkte som fil fungerer ikke, fordi siden laster datafiler.)

## Filer
- `felles.css` – farger, skrift, meny, mapper og knapper for alle sidene. Petrolgrønt i toppen og bak bildene, lyst der du leser og jobber
- `meny.js` – toppen av hver side, og listen `MAPPER` over alle sidene. En ny side legges til med én linje der, og kommer da både i menyen og som mappekort
- `index.html`, `anatomi.html`, `fysiologi.html`, `fremgang.html` – forsiden, mappene og oversikten over hva du kan
- `skrift/` – skriftene Inter Tight, Bodoni Moda (titler) og Source Serif 4 (latin) (SIL Open Font License), så ingenting hentes fra Google
- `bilder/` – bildene på forsiden og mappekortene, tatt av de ekte 3D-modellene. Når modellene endres: `node tools/bilder.mjs`, så `python3 tools/bilder_webp.py`. Utsnittene står i `tools/bilder.json`. `lag-*.webp` er kroppen på forsiden, lag for lag i nøyaktig samme utsnitt, og `index.html` har navnene som peker på den
- `kropp.html` – hele kroppen: skjelett, muskler, blodårer, nerver og organer i samme modell, med lag som kan slås av og på, og en dybdevisning av hvert organ med årene og nervene det får (listen `FORSYNING` på siden)
- `kropp.js` og `kropp.css` – 3D-motoren til hele kroppen. Den deles av `kropp.html` og regionsidene
- `regioner.html` og `hodet.html`, `halsen.html`, `armen.html`, `brystkassen.html`, `buken.html`, `ryggen.html`, `bekkenet.html`, `beinet.html` – kroppen region for region. Tekstene, stedene og spørsmålene rettes i `region/regioner.js`, der feltene er forklart øverst. Sidene lages med `node tools/regioner.mjs`, og så `python3 tools/versjoner.py`
- Faderen i `kropp.html` går fra hud (0) til indre organer (5). Rekkefølgen står i `TRINN` og `SKALL`. Huden ligger i `hud.json`, `modeller/hud-mann.bin` og `modeller/hud-kvinne.bin`, og lages av `tools/hud_pakk.py` fra hudområdene i Z-Anatomy. Navnene på områdene står i `tools/hud_regioner.py`. Z-Anatomy har bare en mannskropp, så kvinnekroppen er formet ut fra den. Øk `HUD_V` i `kropp.html` når filene endres.
- `rask.js` styrer kvaliteten mens en modell snurres, og `vev.js` lager overflatene (vev, bein, muskel og hud). `dybde/vevkart.js` sier hvilket vev hver del på dybdesidene har.
- `kropp.json` og `modeller/kropp-*.bin` – lette utgaver av musklene, årene og nervene til `kropp.html`. Lag dem på nytt med `tools/kropp_pakk.py` når `muscles.*`, `vessels.*` eller `nerves.*` endres
- `skjelett.html` – 3D-skjelettet med oppgaver (Three.js lastes fra jsDelivr)
- `bones.json` – navn, regioner og plassering av hvert bein i datafilen
- `modeller/` – 3D-geometrien til skjelettet og organene: én lett fil som vises først (`*-lett.bin`), og full detalj per område som hentes etterpå. Øret på nært hold ligger i `ore.bin`
- `nett.js` – leser filene i `modeller/`. `tools/nettpakke.py` skriver dem
- `foto.js` – knappen «Se ekte bilde». Bildene ligger i `bilder/foto/`, og `bilder/foto/foto.json` sier hvilket bein eller organ hvert bilde hører til, hvem som har tatt det og lisensen
- `vev.js` – felles utseende for bein, brusk og alle typer organvev. Brukes av skjelettet, organene, oppgavene og fysiologien
- `tools/skjelett_*.py` og `tools/ore_hent.py` – skriptene som henter beina fra Z-Anatomy og øret fra OpenEar, og pakker dem
- `muskler.html` – 3D-musklene med oppgaver
- `muscles.json` og `muscles.bin` – navn, forklaringer og geometri for musklene (gzip)
- `organer.html` – 3D-organene med oppgaver
- `organs.json` – navn, forklaringer og plassering av hvert organ i datafilene
- `organene.html` – oversikten «Organer», med alle organene på nært hold
- `neglen.html`, `spiseroret.html`, `endetarmen.html`, `galleblaeren.html`, `bukspyttkjertelen.html`, `bukhinnen.html`, `mellomgulvet.html`, `blodareveggen.html`, `hjernehinnene.html`, `hjernens-blodarer.html`, `nervecellen.html`, `nerven.html`, `autonome-nervesystemet.html`, `biskjoldbruskkjertlene.html`, `brystet.html`, `lyskekanalen.html`, `lymfeknuten.html`, `milten.html`, `brisselen.html`, `mandelen.html`, `beinmargen.html`, `blodcellene.html`, `beinvevet.html`, `muskelfiberen.html` – 24 sider for resten av pensum, bygget på samme måte. Modellene lages av `immun.py`, `fordoy.py`, `nervevev.py` og `resten.py` i `tools/tillegg/`
- `hjerne.html`, `oyet.html`, `oret.html`, `nesen.html`, `munnen.html`, `huden.html`, `hjertet.html`, `lungene.html`, `fordoyelsen.html`, `nyrene.html`, `hormoner.html`, `kjonnsorganer.html`, `ledd.html` og `lymfe.html` – dybdesidene. Hver side er bare et oppsett (farger, områder, knapper) til den felles motoren
- `dybde/motor.js` og `dybde/stil.css` – den felles motoren for dybdesidene: visning, utsnitt på nært hold (`alene`), snitt, liste og oppgaver
- `dybde/zoomer.js` og `dybde/zoom.js` – zoomen fra organet og helt inn til mikroskopbildet («Zoom til vevet» på dybdesidene, og lenken fra `mikroskop.html`). `zoomer.js` sier hvilket vev hver side har, hvilke deler kameraet går gjennom og hvor store ting er på ordentlig. `zoom.js` er selve zoomen. Kjør `node tools/zoom_sjekk.mjs` når du har lagt til noe
- `dybde/<tema>.json` og `.bin` – tekster og geometri. Rett tekstene i `tools/tillegg/<tema>.py`, og kjør `python3 tools/tillegg_pakk.py --tekst <tema>`. Uten `--tekst` lages også geometrien på nytt, og da trengs uttrekkene fra Z-Anatomy (`tools/tillegg_hent_*.py`)
- `dybde/temaer.js` – listen over dybdesidene, som søket, flashkortene og fremgangen bruker. Lages av `tools/temaer.mjs`, som leser sidene og `MAPPER`
- `matens-reise.html` og `dybde/reise.js` – maten fra munnen til endetarmen, 11 stopp med animasjon og opplesing i nettleseren
- `blodarer.html` – 3D-blodårene med oppgaver, filter for arterier og vener
- `vessels.json` og `vessels.bin` – navn, forklaringer og geometri for blodårene (gzip)
- `nerver.html` – 3D-nervene med oppgaver, filter for motoriske, sensoriske, blandede og autonome nerver
- `nerves.json` og `nerves.bin` – navn, forklaringer og geometri for nervene (gzip)
- `tools/nerver_*.py` – skriptene som henter nervene fra Z-Anatomy, velger hvilke som får navn (`nerver_definisjoner.py`), tegner dem som mangler og pakker dem
- `tools/blodarer_*.py` – skriptene som henter blodårene fra Z-Anatomy, velger hvilke som får navn (`blodarer_definisjoner.py`) og pakker dem
- `tools/organer_*.py` – skriptene som henter organene fra Z-Anatomy, lager de kvinnelige kjønnsorganene og endetarmen (`organer_kvinne.py`) og pakker dem
- `rask.js` – felles ytelseshjelp for muskel- og organsidene: lett bilde mens modellen beveger seg (forenklede nett, tilpasset oppløsning), full kvalitet når den står stille
- `fysiologi.html` – fysiologi med fortalte animasjoner: hjertesyklusen med roterbart 3D-hjerte, Wiggers-diagram, stemme og teksting, korte kapitler med innholdsliste, og repetisjonskort, pluss emnelisten for kommende leksjoner
- `leksjoner/hjertesyklus.json` – manus for leksjonen: deler, kapitler, tekst, visning og hvilke deler av hjertet som framheves
- `hjerte3d.js` – 3D-hjertet som slår (sammentrekning, klaffer, blodstrøm og ledningssystem regnes ut i skyggeprogrammet)
- `hjerte.json` og `hjerte.bin` – hjertet og de store karene hentet ut av organmodellen med `tools/hjerte_pakk.py`
- `tools/lag_lyd.py` – lager lydfiler med naturlig norsk stemme (Google Cloud Text-to-Speech) til `lyd/<leksjon>/`
- `mikroskop.html` – mikroskopbilder av vevet i mapper etter organsystem, med zoom, navn på strukturene og selvtest
- `mikroskop.json` og `bilder/mikroskop/` – tekster, merker, kilder og bilder. Lages av `tools/mikroskop_lag.py` fra `tools/mikroskop_tekster.py`, der tekstene og merkene rettes
- `sok.js` – søket på hele nettstedet (knapp i toppen, Ctrl+K eller /). Lastes av `meny.js` første gang det brukes. Leser de samme datafilene som sidene og finner navn på norsk og latin, landemerker, forklaringer og leksjonskapitler. Nytt innhold legges til med én linje i `KILDER` øverst i filen
- `oppgaver.js` – felles oppgavemotor (klikk/skriv, norsk/latin, beste resultat)
- `oppgaver.html` – oppgavedelen for fysiologi og organer: flashkort, flervalg, kasuistikker, sett i rekkefølge, skriveoppgaver (studenten ser fasiten og avgjør selv om svaret er bestått), navn og pek på 3D-modellen (norsk og latin), eksamensmodus, repetisjon og fremgang
- `oppgaver/fag/*.json` – innholdet i oppgavene, én fil per tema. Rett eller legg til oppgaver her. I flervalg står riktig svar først, siden rekkefølgen stokkes på siden
- `oppgaver/app.js`, `lagring.js`, `navn.js`, `modell.js` – sidene og øktene, repetisjonen (localStorage `kroppen-ov`), retting av skrevne navn, og 3D-visningen
- `oppgaver/modeller/` – 3D-modellene til oppgavene, pakket fra de andre datafilene med `tools/oppgave_modeller.py`
- `tolkning.html` med `rontgen.html`, `ct.html`, `mr.html`, `ekg.html` og `blodprover.html` – tolkning av undersøkelser. Hver side har Lær (fast rekkefølge) og Øv (kasus med fasit), de fleste også Utforsk
- `tolkning/data-*.js` – innholdet på de fem sidene. Nye kasus legges til der, med riktig svar først i `valg` og kilden i `kilde`. Merkene i bildene er i prosent av bildet
- `tolkning/kjerne.js`, `snitt.js`, `finn.js`, `ekg.js`, `blod.js` – fanene og kasusene, visningen av CT- og MR-snitt, «Finn organet», EKG-papiret og blodprøvene. Fremgangen ligger i localStorage (`kroppen-tolk`)
- `tolkning/bilder/`, `tolkning/snitt/`, `tolkning/ekg/` – ekte bilder, snitt og EKG-opptak med åpen lisens. Kildene står i `ATTRIBUTION-Tolkning.md`
- `flashkort.html` – flashkort for bein, muskler, organer, blodårer og nerver med repetisjon: kort du bommer på kommer igjen i samme økt og prioriteres senere, kort du kan kommer etter 1, 3, 7, 14, 30 og 60 dager. Henter navn og fakta fra datafilene, og forklaringene til beina fra `skjelett.html`. Fremgangen lagres i localStorage (`kroppen-kort`) og vises på `fremgang.html`.
- `tools/versjoner.py` – kjør denne etter hver endring i en `.js`- eller `.css`-fil. Den setter versjon på filene, så nettleseren ikke blander nye sider med gamle filer den husker

## Lisens og kilder
Skjelettet er fra Z-Anatomy (CC BY-SA 4.0), som bygger på BodyParts3D, © The Database Center for Life Science. Alle 206 bein, også øreknoklene og halebeinet, er ekte modeller.
Øregangen, ansiktsnerven og chorda tympani er fra OpenEar (Sieber m.fl. 2019, CC BY 4.0). Se `ATTRIBUTION-Z-Anatomy.md` og `ATTRIBUTION-OpenEar.md`.
Three.js er MIT-lisensiert.

Muskelmodellen er fra Z-Anatomy (CC BY-SA 4.0), som bygger på BodyParts3D. Se `ATTRIBUTION-Z-Anatomy.md`. De tilpassede muskel- og organfilene deles under CC BY-SA 4.0.
Organmodellen er også fra Z-Anatomy. Den er en mannskropp, så de kvinnelige kjønnsorganene (livmor, livmorhals, eggstokker, eggledere, bånd, skjede, klitoris, vestibulærløker, Bartholins kjertler, og kjønnslepper) er modellert for dette prosjektet i `tools/organer_kvinne.py` og lagt inn i det samme bekkenet. På organsiden velger du mann eller kvinne. Endetarmen og analkanalen er skilt ut fra Z-Anatomys «Sigmoid colon».

Mikroskopbildene er fra Wikimedia Commons, under ulike åpne lisenser. Opphav og lisens står under hvert bilde på siden og i `ATTRIBUTION-Mikroskop.md`.
Bildene, snittene og EKG-ene i `tolkning/` er ekte og avidentifiserte, med åpne lisenser (CC0 og CC BY). Se `ATTRIBUTION-Tolkning.md`.
