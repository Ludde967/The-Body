/* Tar bildene til mappekortene og forsiden fra 3D-sidene selv, så de alltid viser de ekte modellene.
   Kjør på nytt når modellene er endret:
     python3 -m http.server 8000 &
     node tools/bilder.mjs                  (alle bildene, som PNG i /tmp/bilder)
     node tools/bilder.mjs skjelett nerver  (bare disse)
   og gjør om til WebP med tools/bilder_webp.py. Trenger Playwright. NPM=<mappe med node_modules> bruker lokale kopier av Three.js.

   Bildene står i bilder.json: side, punktet kameraet ser på (mot: x, y, z), retningen det ser fra (fra), avstanden, og eventuelt
   størrelse (b, h), knapper (av eller på), bare (bare disse delene, etter id), uten (alt unntatt disse)
   og dybde (lagrer også avstanden, til bildene som settes sammen av flere modeller i bilder_webp.py). */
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
      .replace(/(renderInfo\(\); )requestAnimationFrame\(loop\);/, '$1window.__b.tegn = () => { window.__stopp = true; fast.end(); ao.enabled = true; composer.render(); }; window.__b.deler = typeof ORG === "undefined" ? [] : ORG; window.__b.pynt = typeof DECOR === "undefined" ? [] : DECOR; requestAnimationFrame(loop);')});
  });
  await p.goto(`${BASE}/${side}`);
  await p.waitForFunction(() => !document.getElementById('loading'), null, {timeout:300000});
  // Skjelettet og organene vises først i en lett utgave. Vent til alle delene har full detalj.
  if (await p.evaluate(() => [...document.scripts].some(s => s.textContent.includes('__fullt')))) await p.waitForFunction(() => window.__fullt, null, {timeout:300000});
  await p.addStyleTag({content:'.stage{position:fixed!important;inset:0;z-index:99;height:100vh!important;max-height:none!important}.stage>:not(canvas){display:none!important}'});
  await p.waitForTimeout(1500);
  for (const [navn, o] of liste){
    await p.setViewportSize({width:o.b || 1200, height:o.h || 800});
    for (const [k, pa] of Object.entries(o.knapper || {})) await p.evaluate(([k, pa]) => { const b = document.querySelector(k); if ((b.getAttribute('aria-pressed') === 'true') !== pa) b.click(); }, [k, pa]);
    await p.waitForTimeout(1200);
    const url = await p.evaluate(o => {
      const {camera, controls, scene, renderer, THREE, tegn} = window.__b;
      window.__stopp = true;
      // Lyssett som i et fotostudio: ett tydelig hovedlys, mørkere skygger og en lys kant bakfra
      if (!window.__lys){ window.__lys = true; scene.environmentIntensity *= .6;
        scene.traverse(l => { if (l.isHemisphereLight) l.intensity *= .45; if (l.isDirectionalLight) l.intensity *= l.position.z < 0 ? 2.6 : l.position.x < 0 ? .45 : 1.15; }); }
      for (const d of [...window.__b.deler, ...window.__b.pynt]){ const g = d.group || d.mesh || d; if (g.__synlig === undefined) g.__synlig = g.visible;
        g.visible = o.bare ? o.bare.includes(d.base || d.id) : g.__synlig && !(o.uten || []).includes(d.base || d.id); }
      scene.background = new THREE.Color('#263036');
      if (o.brennvidde) camera.fov = o.brennvidde;
      const t = new THREE.Vector3(...o.mot);
      controls.target.copy(t); camera.position.copy(t).add(new THREE.Vector3(...o.fra).normalize().multiplyScalar(o.avstand)); camera.lookAt(t);
      camera.updateProjectionMatrix(); camera.updateMatrixWorld(); renderer.shadowMap.needsUpdate = true;
      tegn();
      const ut = [renderer.domElement.toDataURL('image/png')];
      if (o.dybde){   // avstanden til hvert punkt som farge, så bilder fra to modeller kan settes sammen riktig
        const w = renderer.domElement.width, h = renderer.domElement.height, rt = new THREE.WebGLRenderTarget(w, h), bg = scene.background;
        scene.background = null; renderer.setClearColor('#ffffff', 1);
        scene.overrideMaterial = new THREE.ShaderMaterial({side:THREE.DoubleSide,
          vertexShader:'varying float z; void main(){ vec4 p = modelViewMatrix * vec4(position, 1.); z = -p.z; gl_Position = projectionMatrix * p; }',
          fragmentShader:'varying float z; void main(){ float d = clamp(z / 8., 0., .9999); gl_FragColor = vec4(d, fract(d * 255.), fract(d * 65025.), 1.); gl_FragColor.xy -= gl_FragColor.yz / 255.; }'});
        renderer.setRenderTarget(rt); renderer.clear(); renderer.render(scene, camera);
        const px = new Uint8Array(w * h * 4); renderer.readRenderTargetPixels(rt, 0, 0, w, h, px);
        renderer.setRenderTarget(null); scene.overrideMaterial = null; scene.background = bg;
        const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'), im = x.createImageData(w, h);
        for (let y = 0; y < h; y++) im.data.set(px.subarray((h - 1 - y) * w * 4, (h - y) * w * 4), y * w * 4);
        x.putImageData(im, 0, 0); ut.push(c.toDataURL('image/png'));
      }
      return ut;
    }, o);
    url.forEach((u, i) => fs.writeFileSync(`${UT}/${navn}${i ? '-dybde' : ''}.png`, Buffer.from(u.split(',')[1], 'base64')));
    console.log(navn);
  }
  await p.close();
}
const ko = Object.entries(sider);                                  // tre sider om gangen
await Promise.all([0, 1, 2].map(async () => { while (ko.length) await taSide(ko.shift()); }));
await b.close();
