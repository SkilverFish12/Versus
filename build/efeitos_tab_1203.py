# 2026-12-03: efeitos visíveis nas peças do tabuleiro (selos de efeito, Plano Fantasma translúcido,
# Escala Mínima menor, Enterrado com anel e barra do Caixão), PV das Estruturas (Caixão) no selo/peça
# e legenda dos efeitos em jogo.
import sys
def R(s, a, b, n=1):
    c = s.count(a)
    if n == 0: assert c >= 1, (c, a[:100])
    elif n == -1: pass
    else: assert c == n, (c, a[:100])
    return s.replace(a, b)

FUNCS = r"""
  // ── selos de efeito nas peças ──
  function efIc(e){ const m = e.mods || {};
    if (e.tam12 || (m.est && !e.banido)) return null;
    if (e.banido) return ['👻', 'n']; if (e.enterrado) return ['⚰️', 'p']; if (e.hipnoA) return ['💘', 'p']; if (e.dueloA) return ['⚔️', 'p'];
    if (e.besta12) return ['🐙', 'n']; if (e.juramento) return ['🤝', 'n']; if (e.paz) return ['🕊️', 'n']; if (e.marcado) return ['🎯', 'p']; if (e.teia) return ['🕸️', 'p'];
    if (e.nohab) return ['🚫', 'p']; if (e.nomed) return ['🔇', 'p']; if (e.combustao) return ['🔥', 'p']; if (m.imo) return ['⛓️', 'p'];
    if (e.imuPen) return ['🕊️', 'b']; if (e.intocavel) return ['✋', 'n']; if (e.guarda || m.red > 0) return ['🛡️', 'b'];
    if (ehPen(e)) return ['▼', 'p']; if (ehRef(e)) return ['▲', 'b']; return ['✦', 'n']; }
  function efSelos(c){ const L = [], by = {};
    const add = (ic, cl, nm) => { if (by[ic]) { if (nm && !by[ic].n.includes(nm)) by[ic].n.push(nm); return; } by[ic] = { ic, cl, n: nm ? [nm] : [] }; L.push(by[ic]); };
    if (kP(c) === 'escala' && tamDe(c) !== 'nor') add(TAM12[tamDe(c)][1], 'n', 'Escala: ' + TAM12[tamDe(c)][0]);
    (c.efs || []).forEach(e => { const q = efIc(e); if (q) add(q[0], q[1], e.nome || ''); });
    if (c.imo && !by['⛓️'] && !by['⚰️']) add('⛓️', 'p', 'Imóvel');
    return L; }
  function efSelosSvg(c){ const L = efSelos(c); if (!L.length) return ''; const mx = L.length > 3 ? 2 : 3;
    return L.slice(0, mx).map((b, n) => '<g class="tk-ef ef-' + b.cl + '" transform="translate(' + (-HS * .74).toFixed(1) + ',' + (-17 + n * 15) + ')"><title>' + esc(b.n.join(' · ') || 'efeito') + '</title><circle r="8"/><text y="' + (b.ic.length === 1 ? 3.5 : 3) + '">' + b.ic + '</text></g>').join('') +
      (L.length > mx ? '<g class="tk-ef ef-n" transform="translate(' + (-HS * .74).toFixed(1) + ',' + (-17 + mx * 15) + ')"><title>' + esc(L.slice(mx).map(b => b.n.join(' · ')).join(' · ')) + '</title><circle r="8"/><text y="3.5" class="ef-mais">+' + (L.length - mx) + '</text></g>' : ''); }
  function efLegenda(){ const by = {}; S.times.forEach(t => t.forEach(c => { if (c.elim || !c.pos) return; efSelos(c).forEach(b => { by[b.ic] = by[b.ic] || new Set(); b.n.forEach(n => n && by[b.ic].add(n)); }); }));
    const GEN = { '▼': 'Penalidade', '▲': 'Reforço', '✦': 'efeito' };
    return Object.keys(by).map(ic => { const ns = [...by[ic]]; return '<b class="lg-ef">' + ic + '</b>' + esc((ns.length ? ns.slice(0, 3).join(', ') + (ns.length > 3 ? '…' : '') : GEN[ic] || '')); }); }
  const caixaoDe = c => (S.est || []).find(z => z.tipo === 'Caixão' && z.enterrado === refDe(c));
"""

for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read()
    # funções novas antes do rBoard
    s = R(s, "  function rBoard(){\n    try { caixaoVarre(); } catch (_) {}\n", FUNCS + "  function rBoard(){\n    try { caixaoVarre(); } catch (_) {}\n")
    # peça: classes fora/mini/enterrado e escala menor na Mínima
    s = R(s, "      const tr = c.carona ? 'translate(' + (p.x + 15).toFixed(1) + ',' + (p.y - 15).toFixed(1) + ') scale(.62)' : 'translate(' + p.x.toFixed(1) + ',' + p.y.toFixed(1) + ')';\n"
             "      toks += '<g class=\"tk j' + j + (sel ? ' sel' : '') + (at ? ' at' : '') + (c.agiu ? ' agiu' : '')",
             "      const fora = temEf(c, 'banido'), mini = escMin(c), cx0 = temEf(c, 'enterrado') ? caixaoDe(c) : null;\n"
             "      const tr = (c.carona ? 'translate(' + (p.x + 15).toFixed(1) + ',' + (p.y - 15).toFixed(1) + ') scale(.62)' : 'translate(' + p.x.toFixed(1) + ',' + p.y.toFixed(1) + ')') + (mini ? ' scale(.7)' : '');\n"
             "      toks += '<g class=\"tk j' + j + (sel ? ' sel' : '') + (at ? ' at' : '') + (c.agiu ? ' agiu' : '') + (fora ? ' fora' : '') + (mini ? ' mini' : '') + (cx0 ? ' cova' : '')")
    # anéis (fora do jogo / caixão) antes do círculo da peça
    s = R(s, "'\" data-tok=\"' + j + ',' + i + '\" transform=\"' + tr + '\">' +\n        '<circle class=\"tk-c\"",
             "'\" data-tok=\"' + j + ',' + i + '\" transform=\"' + tr + '\">' + (fora ? '<title>' + esc(CH[c.k].nome + ': no Plano Fantasma (fora do jogo)') + '</title>' : mini ? '<title>' + esc(CH[c.k].nome + ': Mínima') + '</title>' : '') +\n        '<circle class=\"tk-c\"")
    # selos de efeito no lugar do ⛓ + barra de PV do Caixão
    s = R(s, "(c.imo ? '<text class=\"tk-st\" x=\"' + (-HS * .66) + '\" y=\"' + (-HS * .45) + '\">⛓</text>' : '')",
             "(fora ? '<circle class=\"tk-fora\" r=\"' + (HS * .86).toFixed(1) + '\"/>' : '') + (cx0 ? '<rect class=\"tk-cxa\" x=\"' + (-HS * .86).toFixed(1) + '\" y=\"' + (-HS * .86).toFixed(1) + '\" width=\"' + (HS * 1.72).toFixed(1) + '\" height=\"' + (HS * 1.72).toFixed(1) + '\" rx=\"7\"/><g class=\"tk-cx\"><title>Caixão: ' + (cx0.pv || 0) + '/' + (cx0.pvMax || 10) + ' PV</title><rect class=\"tk-hpb\" x=\"-17\" y=\"' + (HS * .62 + 7) + '\" width=\"34\" height=\"5\" rx=\"2\"/><rect class=\"tk-cxp\" x=\"-17\" y=\"' + (HS * .62 + 7) + '\" width=\"' + (34 * Math.max(0, Math.min(1, (cx0.pv || 0) / (cx0.pvMax || 10)))).toFixed(1) + '\" height=\"5\" rx=\"2\"/></g>' : '') + efSelosSvg(c)")
    # PV das estruturas (Caixão) na peça da estrutura e no selo
    s = R(s, "<text y=\"7\">' + icEst(e) + '</text>' + (estGolpe(e) ?",
             "<text y=\"7\">' + icEst(e) + '</text>' + (e.pv != null ? '<g class=\"es-pv\"><rect x=\"-11\" y=\"12\" width=\"22\" height=\"11\" rx=\"3\"/><text y=\"21\">' + e.pv + '</text></g>' : '') + (estGolpe(e) ?")
    s = R(s, "'/><text y=\"4.5\">' + icEst(e) + '</text></g>'; }); });",
             "'/><text y=\"4.5\">' + icEst(e) + '</text>' + (e.pv != null ? '<g class=\"es-pv\"><rect x=\"-10\" y=\"7\" width=\"20\" height=\"10\" rx=\"3\"/><text y=\"15.5\">' + e.pv + '</text></g>' : '') + '</g>'; }); });")
    s = R(s, "selos += '<g class=\"es-selo j' + e.dono + (estSel === e.id ? ' sel' : '') + '\" data-est=\"' + e.id + '\" transform=\"translate(' + x.toFixed(1) + ',' + y.toFixed(1) + ')\"><title>' + esc(e.tipo + (e.cor ? ' ' + e.cor : '')) + '</title>",
             "selos += '<g class=\"es-selo j' + e.dono + (estSel === e.id ? ' sel' : '') + '\" data-est=\"' + e.id + '\" transform=\"translate(' + x.toFixed(1) + ',' + y.toFixed(1) + ')\"><title>' + esc(e.tipo + (e.cor ? ' ' + e.cor : '') + (e.pv != null ? ': ' + e.pv + ' PV' : '')) + '</title>")
    # painel da estrutura selecionada mostra PV
    s = R(s, "info = '<div class=\"tb-info\" style=\"--tc:var(--j' + es.dono + ')\"><span class=\"tb-ic\">' + icEst(es) + '</span><div><b>' + es.tipo.toUpperCase() + (es.opc ? ' DE ' + esc(es.opc).toUpperCase() : '') + (es.hab ? ' · ' + esc(es.hab) : '') + '</b>",
             "info = '<div class=\"tb-info\" style=\"--tc:var(--j' + es.dono + ')\"><span class=\"tb-ic\">' + icEst(es) + '</span><div><b>' + es.tipo.toUpperCase() + (es.opc ? ' DE ' + esc(es.opc).toUpperCase() : '') + (es.hab ? ' · ' + esc(es.hab) : '') + (es.pv != null ? ' · ' + es.pv + (es.tipo === 'Caixão' ? '/' + (es.pvMax || 10) : '') + ' PV' : '') + '</b>")
    # legenda dos efeitos em jogo
    s = R(s, "    if (!modo && sc && sc.pos) leg.push('<i class=\"lg alc1\"></i>1 ação de Mover', '<i class=\"lg alc2\"></i>2 ações');\n",
             "    if (!modo && sc && sc.pos) leg.push('<i class=\"lg alc1\"></i>1 ação de Mover', '<i class=\"lg alc2\"></i>2 ações');\n    try { efLegenda().forEach(x => leg.push(x)); } catch (_) {}\n")
    # Caixão guarda o máximo
    s = R(s, "novaEst('Caixão', cell, c, { hab: 'Enterrando Vivo', pv: 10, enterrado", "novaEst('Caixão', cell, c, { hab: 'Enterrando Vivo', pv: 10, pvMax: 10, enterrado", -1)
    # CSS
    s = R(s, "  .tk-st{font-size:13px; text-anchor:middle}\n",
             "  .tk-st{font-size:13px; text-anchor:middle}\n"
             "  #ptBoard .tk-ef circle{fill:#111; stroke-width:1.8} #ptBoard .tk-ef text{font-size:10px; text-anchor:middle; pointer-events:none}\n"
             "  .tk-ef.ef-p circle{stroke:#ff4d4d} .tk-ef.ef-b circle{stroke:#3bd060} .tk-ef.ef-n circle{stroke:#d8c8ff}\n"
             "  #ptBoard .tk-ef.ef-p text{fill:#ff6b6b} #ptBoard .tk-ef.ef-b text{fill:#5be07e} #ptBoard .tk-ef text.ef-mais{fill:#fff; font-family:'Bangers',cursive; font-size:10px}\n"
             "  .tk.fora{opacity:.45} .tk.fora .tk-c{stroke-dasharray:5 4} .tk-fora{fill:none; stroke:#c9a6ff; stroke-width:2.5; stroke-dasharray:3 4; animation:tkFora 4s linear infinite}\n"
             "  @keyframes tkFora{to{stroke-dashoffset:-28}}\n"
             "  .tk-cxa{fill:none; stroke:#8a5a2b; stroke-width:4} .tk-cxp{fill:#c08040} .tk-cxt{font-size:9px; fill:#e0b080; font-family:'Bangers',cursive}\n"
             "  #ptBoard g.es-pv rect{fill:#3a2412; stroke:#e0b080; stroke-width:1.2} #ptBoard g.es-pv text{font-family:'Bangers',cursive; font-size:9px; fill:#ffd9a0; text-anchor:middle}\n"
             "  .tb-leg .lg-ef{font-weight:400; margin-right:3px}\n")
    s = R(s, "VERSÃO ATUAL · 02/12/2026</h3><ul>", "VERSÃO ATUAL · 03/12/2026</h3><ul>"
          "<li>👁️ Efeitos aparecem nas peças do tabuleiro: selinhos do lado esquerdo (vermelho = Penalidade, verde = Reforço, ex.: ⛓️ Imóvel, ⚔️ Duelo, 💘 Hipnotizado, 🎯 Marcado, ▼/▲ outros). Toque e segure no selinho para ver o nome. A legenda embaixo do tabuleiro lista os efeitos em jogo.</li>"
          "<li>👻 Quem está no Plano Fantasma fica transparente, com anel tracejado. 🐜 A Escala na forma Mínima fica menor no tabuleiro.</li>"
          "<li>⚰️ O enterrado aparece dentro do Caixão (moldura marrom) com uma segunda barra: a vida do Caixão. O selo do Caixão também mostra os PV.</li>")
    open(f, 'w', encoding='utf-8').write(s)
    print('ok', f)
