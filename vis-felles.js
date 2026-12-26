/* Felles diagram for leksjonene: paneler med kurver over samme x-akse, en gul strek du kan dra,
   prikker som følger kurvene, et merke for punktet som forklares, og elementer som bare vises for visse fokus.
   x-aksen er en verdi u. Leksjonens klokke t gjøres om til u med u(t) (vanligvis u = t), og tilbake med tOf(u).
   Et element med data-f="a b" vises bare når kapitlets focus har a eller b. */
const NS = 'http://www.w3.org/2000/svg';
export function makeChart(svg, o){
  const X0 = o.X0 ?? 46, X1 = o.X1 ?? 408, [U0, U1] = o.domain, u = o.u || (t => t), tOf = o.tOf || (x => x);
  const xs = v => X0 + (v - U0) / (U1 - U0) * (X1 - X0);
  const top = o.top ?? 34, bottom = o.panels.at(-1).y1;
  for (const p of o.panels) p.y = v => p.y1 - (v - p.min) / (p.max - p.min) * (p.y1 - p.y0);
  const path = (fn, p, a = U0, b = U1, n = 300) => { let d = ''; for (let i = 0; i <= n; i++){ const x = a + (b - a) * i / n, v = fn(x); if (v == null || isNaN(v)) continue;
    d += (d ? 'L' : 'M') + xs(x).toFixed(1) + ',' + p.y(Math.max(p.min - (p.max - p.min) * .02, Math.min(p.max * 1.02, v))).toFixed(1); } return d; };
  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
  let h = `<g font-family="Inter Tight,system-ui,sans-serif" font-size="10.5" fill="#9fb0c2">
    <rect class="fband" x="0" y="${top - 26}" width="0" height="${bottom - top + 34}" fill="#3b82d6" opacity=".14" rx="4"/>`;
  for (const b of o.bands || []) h += `<rect x="${xs(b.a)}" y="6" width="${xs(b.b) - xs(b.a)}" height="16" fill="${b.c}"/><text x="${(xs(b.a) + xs(b.b)) / 2}" y="18" text-anchor="middle" fill="#e6edf5" font-weight="600">${esc(b.n)}</text>`;
  for (const p of o.panels){
    for (const v of p.ticks || []) h += `<line x1="${X0}" x2="${X1}" y1="${p.y(v)}" y2="${p.y(v)}" stroke="#223040"/><text x="${X0 - 6}" y="${p.y(v) + 3.5}" text-anchor="end">${String(v).replace('.', ',')}</text>`;
    if (p.zero != null) h += `<line x1="${X0}" x2="${X1}" y1="${p.y(p.zero)}" y2="${p.y(p.zero)}" stroke="#4b5b6e"/>`;
    if (p.unit) h += `<text x="6" y="${(p.y0 + p.y1) / 2}" transform="rotate(-90 12 ${(p.y0 + p.y1) / 2})" text-anchor="middle" fill="#7f90a3">${esc(p.unit)}</text>`;
    if (p.name) h += `<text x="${X0 + 4}" y="${p.y0 - 4}" fill="#c9d3de" font-weight="600">${esc(p.name)}</text>`;
  }
  for (const [v, l] of o.xticks || []) h += `<line x1="${xs(v)}" x2="${xs(v)}" y1="${bottom}" y2="${bottom + 4}" stroke="#4b5b6e"/><text x="${xs(v)}" y="${bottom + 15}" text-anchor="middle">${esc(l)}</text>`;
  if (o.xlabel) h += `<text x="${X1}" y="${bottom + 28}" text-anchor="end" fill="#7f90a3">${esc(o.xlabel)}</text>`;
  for (const p of o.panels) for (const c of p.curves || [])
    h += `<path d="${path(c.fn, p, c.a ?? U0, c.b ?? U1)}" fill="none" stroke="${c.c}" stroke-width="${c.w || 2.2}" ${c.dash ? `stroke-dasharray="${c.dash}"` : ''} ${c.f ? `data-f="${c.f}"` : ''} ${c.nf ? `data-nf="${c.nf}"` : ''}/>`
      + (c.label ? `<text x="${xs(c.lx)}" y="${p.y(c.ly)}" fill="${c.lc || c.c}" ${c.anchor ? `text-anchor="${c.anchor}"` : ''} ${c.f ? `data-f="${c.f}"` : ''} ${c.nf ? `data-nf="${c.nf}"` : ''}>${esc(c.label)}</text>` : '');
  h += (o.extra ? o.extra({xs, P:o.panels, path}) : '');
  h += `<g class="pin"></g><line class="cur" x1="0" x2="0" y1="6" y2="${bottom + 6}" stroke="#ffd23f" stroke-width="1.6"/>`;
  const dots = o.panels.flatMap(p => (p.curves || []).filter(c => c.dot !== false).map(c => ({c, p})));
  h += dots.map((d, i) => `<circle class="dot" data-i="${i}" r="3.8" fill="${d.c.c}" ${d.c.f ? `data-f="${d.c.f}"` : ''} ${d.c.nf ? `data-nf="${d.c.nf}"` : ''}/>`).join('') + '</g>';
  svg.innerHTML = h;
  if (o.aria) svg.setAttribute('aria-label', o.aria);
  const cur = svg.querySelector('.cur'), fb = svg.querySelector('.fband'), pinG = svg.querySelector('.pin'), dotEls = [...svg.querySelectorAll('.dot')], fEls = [...svg.querySelectorAll('[data-f],[data-nf]')];
  let lastFocus = null, pinFor = null;
  return {
    xs, P:o.panels,
    draw(t, focus, range, ch){
      const uu = u(t), x = xs(uu); cur.setAttribute('x1', x); cur.setAttribute('x2', x);
      dots.forEach((d, i) => { const v = d.c.fn(uu); if (v == null || isNaN(v) || uu < (d.c.a ?? U0) || uu > (d.c.b ?? U1)) { dotEls[i].setAttribute('r', 0); return; } dotEls[i].setAttribute('r', 3.8); dotEls[i].setAttribute('cx', x); dotEls[i].setAttribute('cy', d.p.y(v)); });
      if (range && Math.abs(range[1] - range[0]) < o.period * .99){ const a = xs(u(range[0])), b = xs(u(range[1] - 1e-6)); fb.setAttribute('x', Math.min(a, b)); fb.setAttribute('width', Math.abs(b - a)); } else fb.setAttribute('width', 0);
      const fk = focus.join(' ');
      if (fk !== lastFocus){ lastFocus = fk; for (const e of fEls){ const on = e.dataset.f ? e.dataset.f.split(' ').some(f => focus.includes(f)) : true, off = e.dataset.nf ? e.dataset.nf.split(' ').some(f => focus.includes(f)) : false; e.style.display = on && !off ? '' : 'none'; } }
      if (ch && pinFor !== ch){ pinFor = ch;
        if (ch.pin === undefined) pinG.innerHTML = '';
        else { const px = xs(u(ch.pin)), left = px > (X0 + X1) / 2, w = ch.title.length * 5.4;
          pinG.innerHTML = `<line x1="${px}" x2="${px}" y1="${top - 8}" y2="${bottom + 4}" stroke="#ffffff" stroke-width="1.2" stroke-dasharray="3 3" opacity=".8"/>
            <rect x="${left ? px - 18 - w : px + 6}" y="${top + 2}" width="${w + 12}" height="17" rx="8" fill="#ffffff"/>
            <text x="${left ? px - 12 : px + 12}" y="${top + 14}" font-size="10.5" font-weight="600" fill="#10161f" text-anchor="${left ? 'end' : 'start'}">${esc(ch.title)}</text>`; } }
    },
    timeAt(e){ const r = svg.getBoundingClientRect(), vb = svg.viewBox.baseVal, x = (e.clientX - r.left) / r.width * vb.width;
      const uu = U0 + Math.max(0, Math.min(1, (x - X0) / (X1 - X0))) * (U1 - U0); return Math.max(0, Math.min(o.period - o.period * 1e-4, tOf(uu))); },
  };
}
// Glatt overgang 0..1
export const sm = (a, b, x) => { const k = Math.max(0, Math.min(1, (x - a) / (b - a))); return k * k * (3 - 2 * k); };
export const lerp = (a, b, k) => a + (b - a) * k;
export const fmt = (v, d = 1) => v.toFixed(d).replace('.', ',');
export function svgEl(tag, attrs = {}, parent){ const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); parent && parent.appendChild(e); return e; }
// Et tegnet nærbilde over 3D-scenen (alveolen, nefronet, nyren i snitt)
export function scene2d(host, viewBox, aria){
  const d = document.createElement('div'); d.className = 'scene2d'; d.hidden = true;
  d.innerHTML = `<svg viewBox="${viewBox}" role="img" aria-label="${aria}" preserveAspectRatio="xMidYMid meet"></svg>`;
  host.insertBefore(d, host.querySelector('.hud')); return d;
}
