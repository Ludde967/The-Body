/* Tar bildene til mappekortene og forsiden fra 3D-sidene selv, så de alltid viser de ekte modellene.
   Kjør på nytt når modellene er endret:
     python3 -m http.server 8000 &
     node tools/bilder.mjs                  (alle bildene, som PNG i /tmp/bilder)
     node tools/bilder.mjs skjelett nerver  (bare disse)
   og gjør om til WebP med tools/bilder_webp.py. Trenger Playwright. NPM=<mappe med node_modules> bruker lokale kopier av Three.js.

   Bildene står i bilder.json: side, punktet kameraet ser på (mot: x, y, z), retningen det ser fra (fra), avstanden, og eventuelt
   gjor, zoom og flytt (dybdesidene: skript som velger utsnitt, hvor mye nærmere, og forskyvning i andel av avstanden),
   rutenett (lagrer hvilken del som ligger hvor i bildet),
   størrelse (b, h), knapper (av eller på), bare (bare disse delene, etter id) og uten (alt unntatt disse). Bildene får gjennomsiktig bakgrunn. */
import { createRequire } from 'node:module';
import fs from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const UT = process.env.UT || '/tmp/bilder', BASE = process.env.BASE || 'http://localhost:8000', NPM = process.env.NPM;
const BILDER = JSON.parse(fs.readFileSync(new URL('bilder.json', import.meta.url)));
const valgt = process.argv.slice(2);
fs.mkdirSync(UT, {recursive:true});

const b = await chromium.launch({args:['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']});
const sider = {};
for (const [navn, o] of Object.entries(BILDER)) if (!valgt.length || valgt.includes(navn)) (sider[o.side] ||= []).push([navn, o]);
async function taSide([side, liste]){
  const p = await b.newPage({viewport:{width:1200, height:800}});
  p.on('pageerror', e => console.error(side, e.message));
  if (NPM) await p.route('https://cdn.jsdelivr.net/npm/**', r => {
    const f = `${NPM}/${r.request().url().split('/npm/')[1].replace(/@[\d.]+/, '')}`;
    return fs.existsSync(f) ? r.fulfill({path:f, contentType:'text/javascript', headers:{'access-control-allow-origin':'*'}}) : r.abort();
  });
  // Gi verktøyet tilgang til kameraet, og la siden tegne bare når vi ber om det
  await p.route(u => u.pathname.endsWith('/' + side), async r => {
    const s = await (await r.fetch()).text();
    await r.fulfill({contentType:'text/html', body:s
      .replace(/(const controls = new OrbitControls\(camera, renderer\.domElement\);)/, '$1 window.__b = {camera, controls, scene, renderer, THREE};')
      .replace(/requestAnimationFrame\(loop\);\s*\}/, 'if (!window.__stopp) requestAnimationFrame(loop); }')
      .replace(/(renderInfo\(\); )requestAnimationFrame\(loop\);/, '$1window.__b.tegn = () => { window.__stopp = true; fast.end(); ao.enabled = true; composer.render(); }; window.__b.velg = pick; window.__b.deler = typeof ORG === "undefined" ? [] : ORG; window.__b.pynt = typeof DECOR === "undefined" ? [] : DECOR; requestAnimationFrame(loop);')});
  });
  await p.goto(`${BASE}/${side}`);
  await p.waitForFunction(() => !document.getElementById('loading'), null, {timeout:300000});
  // Skjelettet og organene vises først i en lett utgave. Vent til alle delene har full detalj.
  if (await p.evaluate(() => [...document.scripts].some(s => s.textContent.includes('__fullt')))) await p.waitForFunction(() => window.__fullt, null, {timeout:300000});
  await p.addStyleTag({content:'.stage{position:fixed!important;inset:0;z-index:99;height:100vh!important;max-height:none!important}.stage>:not(canvas){display:none!important}'});
  await p.waitForTimeout(1500);
  // Dybdesidene (dybde/motor.js) gir fra seg kameraet selv. Der velges utsnittet med et klikk (gjor), og zoom går nærmere
  // «Hele kroppen» og regionsidene (kropp.js) gjør det samme
  const dybde = await p.evaluate(() => { const c = window.__side; if (c) window.__b = {camera:c.camera, controls:c.controls, scene:c.scene, renderer:c.renderer, THREE:c.THREE, tegn:() => c.tegn(), deler:[], pynt:[]}; const k = window.__kropp; if (k) window.__b = {camera:k.camera, controls:k.controls, scene:k.scene, renderer:k.renderer, THREE:k.THREE, tegn:() => k.tegn(), deler:[], pynt:[]}; return !!c || !!k; });
  if (dybde) await p.waitForFunction(() => window.__fullt, null, {timeout:300000});
  for (const [navn, o] of liste){
    await p.setViewportSize({width:o.b || 1200, height:o.h || 800});
    for (const [k, pa] of Object.entries(o.knapper || {})) await p.evaluate(([k, pa]) => { const b = document.querySelector(k); if ((b.getAttribute('aria-pressed') === 'true') !== pa) b.click(); }, [k, pa]);
    if (o.gjor){ await p.waitForTimeout(800); await p.evaluate(o.gjor); await p.waitForTimeout(6000); }
    await p.waitForTimeout(1200);
    const url = await p.evaluate(o => {
      const {camera, controls, scene, renderer, THREE, tegn} = window.__b;
      window.__stopp = true; camera.clearViewOffset();
      // Lyssett som i et fotostudio: ett tydelig hovedlys, mørkere skygger og en lys kant bakfra
      if (!window.__lys && o.mot){ window.__lys = true; scene.environmentIntensity *= .6;
        scene.traverse(l => { if (l.isHemisphereLight) l.intensity *= .45; if (l.isDirectionalLight) l.intensity *= l.position.z < 0 ? 2.6 : l.position.x < 0 ? .45 : 1.15; }); }
      for (const d of [...window.__b.deler, ...window.__b.pynt]){ const g = d.group || d.mesh || d; if (g.__synlig === undefined) g.__synlig = g.visible;
        g.visible = o.bare ? o.bare.includes(d.base || d.id) : g.__synlig && !(o.uten || []).includes(d.base || d.id); }
      if (o.brennvidde) camera.fov = o.brennvidde;
      const t = o.mot ? new THREE.Vector3(...o.mot) : controls.target.clone();
      if (!o.mot){ camera.position.sub(t).divideScalar(o.zoom || 1); if (o.fra) camera.position.copy(new THREE.Vector3(...o.fra).normalize().multiplyScalar(camera.position.length())); camera.position.add(t); if (o.flytt){ const d = new THREE.Vector3(...o.flytt).multiplyScalar(camera.position.distanceTo(t)); t.add(d); camera.position.add(d); } camera.lookAt(t); }
      else controls.target.copy(t), camera.position.copy(t).add(new THREE.Vector3(...o.fra).normalize().multiplyScalar(o.avstand)); camera.lookAt(t);
      camera.updateProjectionMatrix(); camera.updateMatrixWorld(); renderer.shadowMap.needsUpdate = true;
      // Gjennomsiktig bakgrunn: tegn på svart og på hvitt, og regn ut hvor mye som slipper gjennom i hvert punkt
      const W = renderer.domElement.width, H = renderer.domElement.height, bilde = f => { scene.background = new THREE.Color(f); tegn();
        const c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d', {willReadFrequently:true}); x.drawImage(renderer.domElement, 0, 0); return [c, x, x.getImageData(0, 0, W, H)]; };
      const [, , sv] = bilde('#000000'), [lc, lx, hv] = bilde('#ffffff'), a = sv.data, l = hv.data, full = Math.max(l[0], l[(W - 1) * 4]);
      for (let i = 0; i < a.length; i += 4){
        const g = 1 - Math.min(1, Math.max(0, (l[i] - a[i] + l[i+1] - a[i+1] + l[i+2] - a[i+2]) / 3 / full));
        for (let k = 0; k < 3; k++) l[i+k] = g ? Math.min(255, a[i+k] / g) : 0;
        l[i+3] = g * 255;
      }
      lx.putImageData(hv, 0, 0);
      return lc.toDataURL('image/png');
    }, o);
    // rutenett: hvilken del som ligger i hvert punkt av bildet, til å plassere navnene på forsiden
    if (o.rutenett) fs.writeFileSync(`${UT}/${navn}-rutenett.json`, JSON.stringify(await p.evaluate(n => { const r = window.__b.renderer.domElement.getBoundingClientRect(), ut = [];
      for (let y = .5; y < n; y++) for (let x = .5; x < n; x++){ const d = window.__b.velg({clientX:r.left + x / n * r.width, clientY:r.top + y / n * r.height}); if (d) ut.push([+(x / n * 100).toFixed(1), +(y / n * 100).toFixed(1), d.id, d.la]); } return ut; }, o.rutenett)));
    fs.writeFileSync(`${UT}/${navn}.png`, Buffer.from(url.split(',')[1], 'base64'));
    console.log(navn);
  }
  await p.close();
}
const ko = Object.entries(sider);                                  // tre sider om gangen
await Promise.all([0, 1, 2].map(async () => { while (ko.length) await taSide(ko.shift()); }));
await b.close();
