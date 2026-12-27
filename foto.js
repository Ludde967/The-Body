/* «Se ekte bilde»: viser ekte foto av bein og organer. Bildene ligger i bilder/foto/, og listen med kilde og lisens i bilder/foto/foto.json.
   Bruk: sett inn fotoKnapp('leveren') i teksten. Knappen kommer bare der det finnes bilde, og bildene lastes først når du trykker. */
let liste = {};
export const fotoKlar = fetch(new URL('bilder/foto/foto.json?v=1', import.meta.url)).then(r => r.ok ? r.json() : {}).then(d => { liste = d; document.querySelectorAll('[data-foto-plass]').forEach(e => { e.outerHTML = fotoKnapp(e.dataset.fotoPlass); }); }).catch(() => {});
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

const stil = document.createElement('style'); stil.textContent = `
.foto-knapp{display:inline-flex;align-items:center;gap:8px;min-height:44px;margin:12px 8px 4px 0;padding:0 16px;border:1px solid var(--line);border-radius:10px;background:var(--card);color:var(--ink);font:inherit;font-weight:600;cursor:pointer}
.foto-knapp:hover{border-color:var(--mute)}
.foto-knapp svg{width:19px;height:19px;flex:none}
.foto{border:0;padding:0;margin:auto;width:min(1000px,calc(100vw - 32px));max-height:calc(100dvh - 32px);border-radius:16px;background:var(--card);color:var(--ink);overflow:auto}
.foto::backdrop{background:rgba(8,12,14,.72)}
.foto-topp{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 12px 12px 20px;position:sticky;top:0;background:var(--card);z-index:1}
.foto-topp h2{margin:0;font-size:20px;letter-spacing:-.01em}
.foto-topp button{min-width:44px;min-height:44px;border:1px solid var(--line);border-radius:10px;background:var(--card);color:var(--ink);font:inherit;font-weight:600;padding:0 14px;cursor:pointer}
.foto figure{margin:0 0 8px}
.foto img{display:block;width:100%;height:auto;max-height:66dvh;object-fit:contain;background:var(--stage,#12181b)}
.foto figcaption{padding:12px 20px 16px;max-width:75ch}
.foto small{display:block;margin-top:4px;color:var(--mute);font-size:13px}`;
document.head.append(stil);

/** HTML for knappen, eller en tom plass som fylles når listen er lastet. */
export function fotoKnapp(id){
  if (!Object.keys(liste).length) return `<span data-foto-plass="${esc(id)}"></span>`;
  const n = liste[id]?.length; if (!n) return '';
  return `<button class="foto-knapp" type="button" data-foto="${esc(id)}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M4 7.5h3.5L9 5h6l1.5 2.5H20V19H4z"/><circle cx="12" cy="13" r="3.4"/></svg>${n > 1 ? `Se ekte bilder (${n})` : 'Se ekte bilde'}</button>`;
}
let dialog;
function vis(id){
  if (!dialog){
    dialog = document.createElement('dialog'); dialog.className = 'foto'; dialog.setAttribute('aria-label', 'Ekte bilder'); document.body.append(dialog);
    dialog.addEventListener('click', e => { if (e.target === dialog || e.target.closest('[data-lukk]')) dialog.close(); });
    dialog.addEventListener('keydown', e => e.stopPropagation());
  }
  const F = liste[id];
  dialog.innerHTML = `<div class="foto-topp"><h2>${esc(F[0].navn)}</h2><button type="button" data-lukk>Lukk</button></div>` + F.map(f =>
    `<figure><img src="bilder/foto/${esc(f.fil)}" alt="${esc(f.tekst)}" width="${f.b}" height="${f.h}"><figcaption>${esc(f.tekst)}
      <small>Foto: <a href="${esc(f.kilde)}" target="_blank" rel="noopener">${esc(f.av)}, Wikimedia Commons</a>, ${f.lisensUrl ? `<a href="${esc(f.lisensUrl)}" target="_blank" rel="noopener">${esc(f.lisens)}</a>` : esc(f.lisens)}${f.endret ? '. ' + esc(f.endret) : ''}</small></figcaption></figure>`).join('');
  dialog.showModal(); dialog.scrollTop = 0;
}
document.addEventListener('click', e => { const k = e.target.closest('[data-foto]'); if (k) vis(k.dataset.foto); });
