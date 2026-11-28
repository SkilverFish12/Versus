# 2026-11-28 (Derec): habilidades com variações (Arsenal, Qualquer Coisa Serve, Mugë, Jogo de Mão, Oficina de Campo)
# viram 1 botão com o nome da habilidade; ao tocar abre um quadro com as opções.
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
R = [
("""    habsDe(c).forEach((hb, k) => {
      if (!hb.c) return;
      const mot = motivo(hb, false);
      h += btn('data-hab="' + k + '"', tipoIcone(hb), hb.n.toUpperCase(), custoH(c, hb) + (custoH(c, hb) > 1 ? ' ações' : ' ação') + ' · ' + alcTxt(c, hb).toLowerCase() + ' · ' + (hb.x >= 0 ? 'teste ' + APT[hb.x] : 'sem teste') + (hb.k ? ' · ' + hb.k : ''), mot);
    });""",
"""    const gVis = {}, infoH = hb => custoH(c, hb) + (custoH(c, hb) > 1 ? ' ações' : ' ação') + ' · ' + alcTxt(c, hb).toLowerCase() + ' · ' + (hb.x >= 0 ? 'teste ' + APT[hb.x] : 'sem teste') + (hb.k ? ' · ' + hb.k : '');
    habsDe(c).forEach((hb, k) => {
      if (!hb.c) return;
      const mot = motivo(hb, false);
      if (hb.base && BIG_V[hb.base]) { const g = gVis[hb.base] = gVis[hb.base] || []; g.push([hb, k, mot]); if (g.length === 1) h += '\\u0001G' + hb.base + '\\u0001'; return; }
      h += btn('data-hab="' + k + '"', tipoIcone(hb), hb.n.toUpperCase(), infoH(hb), mot);
    });
    if (grupoAb && !gVis[grupoAb]) grupoAb = null;
    Object.keys(gVis).forEach(gb => { const L = gVis[gb], livres = L.filter(x => !x[2]), cs = [...new Set(L.map(x => custoH(c, x[0])))].sort();
      h = h.replace('\\u0001G' + gb + '\\u0001', btn('data-grupo="' + gb.replace(/"/g, '&quot;') + '"', tipoIcone(L[0][0]), gb.toUpperCase() + ' ▾', L.length + ' opções · ' + cs.join(' ou ') + (cs.length === 1 && cs[0] === 1 ? ' ação' : ' ações') + ' · toque para escolher', livres.length ? '' : L[0][2], grupoAb === gb ? ' on' : '')); });
    if (grupoAb) { const L = gVis[grupoAb];
      h += '<div class="grp-fundo" data-grupofx="1"><div class="grp-quadro" style="--ac:' + ch.ac + '"><div class="grp-tit"><b>' + grupoAb.toUpperCase() + '</b><button class="grp-x" data-grupofx="1">✕</button></div><small>Escolha uma opção</small>' +
        L.map(([hb, k, mot]) => '<div class="grp-op">' + btn('data-hab="' + k + '"', tipoIcone(hb), hb.n.toUpperCase(), infoH(hb), mot) + '<p>' + String(hb.d || '').replace(/^[^:<]{2,40}:\\s*/, '') + '</p></div>').join('') + '</div></div>'; }"""),
("""    const b = e.target.closest('button'); if (!b || b.disabled) return;
    if (b.dataset.cancelar !== undefined) return cancelarModo();""",
"""    if (e.target.classList && e.target.classList.contains('grp-fundo')) { grupoAb = null; rPainel(); return; }
    const b = e.target.closest('button'); if (!b || b.disabled) return;
    if (b.dataset.grupo !== undefined) { grupoAb = grupoAb === b.dataset.grupo ? null : b.dataset.grupo; rPainel(); return; }
    if (b.dataset.grupofx !== undefined) { grupoAb = null; rPainel(); return; }
    if (b.dataset.hab !== undefined) grupoAb = null;
    if (b.dataset.cancelar !== undefined) return cancelarModo();"""),
("  let aprimorarMarcado = false, pagarCargas = false;", "  let aprimorarMarcado = false, pagarCargas = false, grupoAb = null;"),
(".ac-bt.sup{background:var(--dark); color:#fff; border-color:var(--yellow)}",
 ".ac-bt.sup{background:var(--dark); color:#fff; border-color:var(--yellow)}\n.grp-fundo{position:fixed; inset:0; z-index:450; background:rgba(0,0,0,.7); display:flex; align-items:center; justify-content:center; padding:16px}\n.grp-quadro{background:var(--paper,#fff7e6); border:4px solid #000; box-shadow:6px 6px 0 var(--ac,#000); max-width:520px; width:100%; max-height:86vh; overflow-y:auto; padding:12px 14px; display:flex; flex-direction:column; gap:8px; color:var(--dark)}\n.grp-tit{display:flex; justify-content:space-between; align-items:center; font-family:inherit; font-size:20px; letter-spacing:1px}\n.grp-x{background:#fff; border:3px solid #000; font-size:16px; padding:2px 9px; cursor:pointer}\n.grp-op{display:flex; flex-direction:column; gap:3px}\n.grp-op .ac-bt{width:100%}\n.grp-op p{margin:0 0 4px 4px; font-size:13px; line-height:1.35}\n.ac-bt.on{background:var(--yellow)}"),
]
for a, b in R:
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s); print('grupo ok')
