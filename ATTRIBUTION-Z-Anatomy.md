# Attribution: skjelettet, musklene, organene, blodårene og nervene

## Z-Anatomy

3D-modellene av musklene, senene, utspring/feste-flekkene og bakgrunnsskjelettet på muskelsiden kommer fra
[Z-Anatomy](https://github.com/Z-Anatomy/Models-of-human-anatomy) (Gauthier Kervyn og Marcin Zielinski),
«Z-Anatomy – The libre 3D atlas of anatomy», lisensiert under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

- Kilde: `Z-Anatomy.zip` (Blender-mal, `Startup.blend`), repositoriets standardgren hentet desember 2026.
- Z-Anatomy bygger på BodyParts3D, © The Database Center for Life Science, nå lisensiert under
  [CC BY 4.0](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html).

## Endringer gjort i dette prosjektet

- Valgt ut 186 muskler og sener og slått sammen deler av samme muskel (for eksempel de tre delene av deltamuskelen).
- Bare høyre side er lagret; venstre side speiles i nettleseren.
- Nettene er forenklet (kvadratisk forenkling) og koordinatene kvantisert til 16 bit, pakket med gzip og base64.
- Akser er gjort om fra Z opp til Y opp. Senedelen av hver muskel er lagret som en verdi per punkt.
- Norske navn, latinske navn, regioner, lag og alle forklaringer er skrevet for dette prosjektet.

## Lisens for de tilpassede filene

`muscles.json` og `muscles.b64.txt` er en bearbeidelse av Z-Anatomy og deles derfor under samme lisens,
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Skjelettet

Alle 206 bein, tennene og brusken på skjelettsiden (`bones.json` og `modeller/skjelett-*.bin`), og trommehinnen, sneglehuset og buegangene i `modeller/ore.bin`,
kommer fra samme kilde, Z-Anatomy (`Startup.blend`), og deles under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Endringer gjort i dette prosjektet:

- Nettene er forenklet, koordinatene avrundet og pakket med gzip. Bare den ene siden er lagret, den andre speiles.
- For hvert punkt er det lagret hvor innhul overflaten er og hvor mye lys som slipper til.
- Overflaten (farger, porer, striper) lages i nettleseren og er ikke en del av Z-Anatomy.
- Norske navn, forklaringer og landemerker er skrevet for dette prosjektet.

## Organmodellen

Organene på organsiden (`organs.json` og `modeller/organer-*.bin`) kommer fra samme kilde, Z-Anatomy (`Startup.blend`), og deles under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Endringer gjort i dette prosjektet:

- Valgt ut 88 organer og strukturer og slått sammen deler av samme organ (for eksempel hjernevindinger til lapper og fire klaffeflikker til én klaff).
- Modifikatorene i Blender (glatting, tykkelse, kurver som rør) er brukt, og hjernevindingene er glattet ut.
- Nettene er forenklet og koordinatene kvantisert til 16 bit, pakket med gzip og base64. Akser er gjort om fra Z opp til Y opp.
- For hvert punkt er det lagret hvor innhul overflaten er, slik at furer og kontaktflater kan tegnes mørkere.
- Vevsutseendet (farger, lapper, blodårer i overflaten) lages i nettleseren og er ikke en del av Z-Anatomy.
- Norske navn, latinske navn, regioner, lag og alle forklaringer er skrevet for dette prosjektet.
- Endetarmen og analkanalen er skilt ut fra objektet «Sigmoid colon», og sigmoideum fra den nederste delen av «Descending colon».
- De kvinnelige kjønnsorganene finnes ikke i Z-Anatomy. De er modellert for dette prosjektet (`tools/organer_kvinne.py`) og plassert i det samme bekkenet.
  I kvinnemodellen er urinblæren, endetarmen og sigmoideum presset litt til side der livmoren og skjeden trenger plass.

## Blodåremodellen

Blodårene på blodåresiden (`vessels.json` og `vessels.bin`) kommer fra samme kilde, Z-Anatomy (`Startup.blend`), og deles under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Endringer gjort i dette prosjektet:

- 104 arterier og vener er valgt ut og har fått norske navn og forklaringer. Deler av samme åre er slått sammen.
- De andre årene er slått sammen per område og vises uten navn. Noen svært små årer er tatt bort.
- Rørene er forenklet, koordinatene kvantisert til 16 bit og pakket med gzip. Akser er gjort om fra Z opp til Y opp.
- Hjertet, nyrene og skjelettet er tatt med som bakgrunn.

## Nervemodellen

Nervene på nervesiden (`nerves.json` og `nerves.bin`) kommer fra samme kilde, Z-Anatomy (`Startup.blend`), og deles under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Endringer gjort i dette prosjektet:

- 72 nerver og strukturer er valgt ut og har fått norske navn og forklaringer. Grener av samme nerve er slått sammen. Resten vises uten navn.
- Rørene er laget på nytt fra senterlinjene med en tykkelse som gjør nervene synlige. De er tykkere enn i virkeligheten.
- N. phrenicus, n. laryngeus recurrens og n. gluteus inferior mangler i Z-Anatomy og er tegnet for dette prosjektet (`tools/nerver_pakk.py`).
- Starten av n. musculocutaneus er ført opp til fasciculus lateralis, og venstre n. vagus er ført utenfor aortabuen i stedet for gjennom den.
- Koordinatene er kvantisert til 16 bit og pakket med gzip. Akser er gjort om fra Z opp til Y opp.
- Hjernen, hjertet, aorta og skjelettet er tatt med som forenklet bakgrunn.

## Dybdesidene

Modellene i `dybde/` (ledd, lymfe, hjernen, øyet, øret, nesen, munnen, huden, hjertet, lungene, fordøyelsen, nyrene, hormonkjertlene og
kjønnsorganene) bygger på samme kilde, Z-Anatomy (`Startup.blend`), og deles under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Endringer gjort i dette prosjektet:

- Delene er valgt ut, slått sammen, glattet, forenklet og kvantisert til 16 bit. De har fått norske navn, farger og forklaringer.
- Øyet, hjertet, magesekken, nyren og blæren er skåret opp, og snittflatene er tegnet på nytt.
- Dette er tegnet for prosjektet og finnes ikke i Z-Anatomy: hudblokken, netthinnen, sneglehuset på tvers, luktslimhinnen, tannen og smaksløken
  i snitt, hjerteveggen og hjertemuskelcellen, ledningssystemet i hjertet, lungeblærene og gassutvekslingen, tarmtottene, mageveggen og leverlappen,
  nefronet og filteret, hypofysen, skjoldbruskfolliklene, binyrelagene og den langerhanske øya på nært hold, den åpne livmoren, eggstokken,
  testikkelen, sædkanalen og prostata på tvers. Størrelsene og antallet celler er forenklet for å vise prinsippet.
- Dette er også tegnet for prosjektet: lymfeknuten, vevet i milten og brisselen, mandelen og Peyers plakk, beinmargen, blodcellene,
  spiserørsveggen, endetarmen på langs, galleveiene på nært hold, bukhinnen på langs, hjernehinnene, nervecellen, synapsen, nerven på tvers, koblingene
  i det autonome nervesystemet, brystet, neglen, åreveggen, lyskekanalen, beinvevet, muskelfiberen og biskjoldbruskkjertelen på nært hold.
- Noen lymfeknutegrupper er satt sammen på nytt eller har fått andre navn enn i Z-Anatomy, så de følger vanlig klinisk inndeling.
- I «Matens reise» er maten, galle, bukspytt og bevegelsene i tarmen tegnet for prosjektet.
