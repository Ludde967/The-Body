/* Sammenligner et navn studenten har skrevet med fasiten. Godtar små skrivefeil, bestemt form og forkortelser som «m.» og «v.» */
export function norm(s){
  return String(s).toLowerCase().replace(/æ/g, 'ae').replace(/ø/g, 'o').replace(/å/g, 'a').normalize('NFKD').replace(/[\u0300-\u036f]/g, '')
    .replace(/\(.*?\)/g, ' ').replace(/[^a-z0-9 ]+/g, ' ').replace(/\s+/g, ' ').trim()
    .replace(/^(m|mm|n|musculus|nervus|os|ossa)\s+(?=\S)/, '').replace(/^(a|aa|arteria|arteriae)\s+(?=\S)/, 'a ').replace(/^(v|vv|vena|venae)\s+(?=\S)/, 'v ');
}
// «A.» og «V.» kan sløyfes, men ikke byttes om: a. renalis er noe annet enn v. renalis
const kar = s => /^[av] /.test(s) ? s[0] : '', utenKar = s => s.replace(/^[av] /, '');
const stamme = s => s.split(' ').map(o => o.length > 5 ? o.replace(/(ene|en|et)$/, '') : o).join(' ');
function lev(a, b){ let ff = null, f = // ff: raden før forrige, så to ombyttede bokstaver teller som én feil
    Array.from({length:b.length + 1}, (_, j) => j);
  for (let i = 1; i <= a.length; i++){ const n = [i]; for (let j = 1; j <= b.length; j++) { n[j] = Math.min(f[j] + 1, n[j-1] + 1, f[j-1] + (a[i-1] === b[j-1] ? 0 : 1));
    if (ff && j > 1 && a[i-1] === b[j-2] && a[i-2] === b[j-1]) n[j] = Math.min(n[j], ff[j-2] + 1); } ff = f; f = n; } return f[b.length]; }
const tall = s => (s.match(/\d+/g) || []).join();
const avstand = (svar, navn) => { let a = norm(svar), b = norm(navn); if (tall(a) !== tall(b) || (kar(a) && kar(b) && kar(a) !== kar(b))) return 99;
  a = utenKar(a); b = utenKar(b); return Math.min(lev(a, b), lev(stamme(a), stamme(b))); };
const taler = navn => { const n = utenKar(norm(navn)).length; return n >= 9 ? 2 : n >= 5 ? 1 : 0; };
const sprakNavn = (s, la) => la ? [s.la, ...s.la.split(/[()]/)].filter(x => norm(x)) : [s.no];
/* s: strukturen, andre: de andre strukturene i modellen, la: svar på latin. Gir 'ok', 'sprak' (riktig, men på feil språk) eller 'feil' */
export function sjekkNavn(svar, s, andre, la){
  if (!norm(svar)) return 'feil';
  // Vet vi fra latinen at strukturen er en arterie, er et svar som begynner på «v.» feil, og omvendt
  const ks = kar(norm(s.la)), kv = kar(norm(svar)); if (ks && kv && ks !== kv) return 'feil';
  const treff = liste => liste.some(n => avstand(svar, n) <= taler(n)), egne = [...sprakNavn(s, la), ...s.alt];
  if (treff(egne)){
    const best = Math.min(...egne.map(n => avstand(svar, n)));
    if (andre.some(o => Math.min(...[o.no, o.la, ...o.alt].map(n => avstand(svar, n))) < best)) return 'feil';
    // Alternativene står ikke merket med språk. Ligner svaret mest på navnet på det andre språket, er det feil språk
    if (!treff(sprakNavn(s, la)) && treff(sprakNavn(s, !la)) && norm(s.no) !== norm(s.la)) return 'sprak';
    return 'ok';
  }
  return treff(sprakNavn(s, !la)) ? 'sprak' : 'feil';
}
