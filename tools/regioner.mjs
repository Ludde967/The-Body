/* Lager HTML-filen til hver region i region/regioner.js (armen.html osv.). Sidene er like, bare med ulik tittel og region.
   Kjør etter at en region er lagt til eller har fått nytt navn:
     node tools/regioner.mjs && python3 tools/versjoner.py */
import fs from 'node:fs';
import { REGIONER } from '../region/regioner.js';
const ROT = new URL('../', import.meta.url), mal = fs.readFileSync(new URL('kropp.html', ROT), 'utf8');
const bunn = mal.slice(mal.indexOf('<footer>'), mal.indexOf('<script type="module" src="kropp.js')).replace('organs.b64.txt', 'modeller/');
for (const r of REGIONER) fs.writeFileSync(new URL(r.fil, ROT), `<!DOCTYPE html>
<html lang="nb">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${r.navn} i 3D · Kroppens Oppbygning og Funksjon</title>
<meta name="description" content="${r.navn} (${r.la}) i 3D, med bein, muskler, blodårer og nerver samlet. ${r.kort}">
<link rel="preload" href="skrift/inter-tight.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="bilder/ikon.png">
<link rel="stylesheet" href="felles.css">
<link rel="stylesheet" href="dybde/stil.css">
<link rel="stylesheet" href="kropp.css">
<link rel="stylesheet" href="region/stil.css">
<link rel="stylesheet" href="mobil.css">
</head>
<body>
<script src="meny.js"></script>
<main data-region="${r.id}"></main>
${bunn}<script type="module" src="region/side.js"></script>
<script type="module" src="mobil.js"></script>
</body>
</html>
`);
console.log(REGIONER.map(r => `${r.fil}: ${r.steder.length} steder, ${r.sporsmal.length} spørsmål`).join('\n'));
