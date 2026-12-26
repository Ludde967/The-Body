/* Lagring og repetisjon for oppgavedelen.
   Hver oppgave har en boks fra 0 til 6. Riktig svar flytter den én boks opp, og den kommer igjen etter 1, 3, 7, 14, 30 og 60 dager.
   Feil svar sender den tilbake til start. Samme regler som i flashkort.html, men eget lager: kroppen-ov = {nøkkel: [boks, forfall, bom, repetisjoner]}.
   Nøkkelen er «tema:type:id», så forsiden kan telle per tema uten å laste fagfilene. */
export const lager = {
  get(k){ try { return localStorage.getItem(k); } catch { return null; } },
  set(k, v){ try { localStorage.setItem(k, v); } catch {} },
  json(k, d){ try { return JSON.parse(this.get(k)) ?? d; } catch { return d; } },
};
const DAG = 864e5, MIN = 6e4, INT = [0, 1, 3, 7, 14, 30, 60], NOKKEL = 'kroppen-ov';
let S = lager.json(NOKKEL, {});
export const status = k => { const v = S[k]; return v ? {boks:v[0], forfall:v[1], bom:v[2], ganger:v[3]} : null; };
// r: 1 = feil, 2 = delvis, 3 = riktig
export function beregn(k, r, na = Date.now()){
  const o = status(k) || {boks:0, forfall:na, bom:0, ganger:0}, n = {...o, ganger:o.ganger + 1};
  if (r === 1){ n.boks = 0; n.forfall = na; n.bom++; }
  else if (r === 2){ n.boks = Math.max(1, o.boks); n.forfall = na + (o.boks === 0 ? 10 * MIN : INT[n.boks] * DAG / 2); }
  else { n.boks = Math.min(6, o.boks + 1); n.forfall = na + INT[n.boks] * DAG; }
  return n;
}
export function sett(k, r){ const n = beregn(k, r); S[k] = [n.boks, n.forfall, n.bom, n.ganger]; lager.set(NOKKEL, JSON.stringify(S)); }
export const omTid = ms => ms < MIN ? 'nå' : ms < 60 * MIN ? Math.round(ms / MIN) + ' min' : ms < DAG ? Math.round(ms / 36e5) + ' t' : Math.round(ms / DAG) + ' d';
export function tell(liste, na = Date.now()){
  const r = {totalt:liste.length, ny:0, klar:0, laerer:0, kan:0, bom:0, ganger:0};
  for (const o of liste){ const s = status(o.key); if (!s){ r.ny++; continue; }
    if (s.forfall <= na) r.klar++; if (s.boks >= 3) r.kan++; else r.laerer++; r.bom += s.bom; r.ganger += s.ganger; }
  return r;
}
addEventListener('storage', e => { if (e.key === NOKKEL) S = lager.json(NOKKEL, {}); });
