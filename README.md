# Kroppen

En læringsnettside om menneskekroppen. Moduler så langt: et interaktivt 3D-skjelett med alle 206 bein, og 3D-muskler (186 muskler og sener) i lag fra ytterst til dypt, med utspring, feste, funksjon og nerve. Begge har oppgaver der du klikker eller skriver navnet, på norsk eller latin.

## Kjøre lokalt
Siden er helt statisk. Start en enkel server i mappen, for eksempel `python3 -m http.server`, og åpne http://localhost:8000.
(Å åpne index.html direkte som fil fungerer ikke, fordi siden laster datafiler.)

## Filer
- `index.html` – forsiden med temaer, snarveier og fremgang
- `skjelett.html` – 3D-skjelettet med oppgaver (Three.js lastes fra jsDelivr)
- `bones.json` – navn, regioner og plassering av hvert bein i datafilen
- `skeleton.b64.txt` – 3D-geometrien (gzip, base64-kodet)
- `muskler.html` – 3D-musklene med oppgaver
- `muscles.json` og `muscles.b64.txt` – navn, forklaringer og geometri for musklene
- `oppgaver.js` – felles oppgavemotor (klikk/skriv, norsk/latin, beste resultat)

## Lisens og kilder
3D-modellene er fra BodyParts3D, © The Database Center for Life Science, lisensiert under CC BY 4.0
(https://creativecommons.org/licenses/by/4.0/), klargjort av Human Atlas og Dagno (Anatomy Model, CC BY 4.0).
Se `ATTRIBUTION-BodyParts3D.md`. Beinutvalg, komprimering, norske tekster og landemerker er lagt til i dette prosjektet.
Hammeren, ambolten, stigbøylen og halebeinet er tegnet forenklet fordi de mangler i datasettet.
Three.js er MIT-lisensiert.

Muskelmodellen er fra Z-Anatomy (CC BY-SA 4.0), som bygger på BodyParts3D. Se `ATTRIBUTION-Z-Anatomy.md`. De tilpassede muskelfilene deles under CC BY-SA 4.0.
