# 2026-11-29, pedido do Derec: quadro de ações mostra em destaque o que o personagem tem na mesa:
# Dívidas por inimigo, Contagiados, Estruturas e casas criadas (Umbra, Domínio...), efeitos que ele pôs em outros, recursos.
F = '/home/user/work/Versus_Jogo.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:80]); s = s.replace(a, b)

rep("    h += statusTurno(c, j, i);\n    if (modo) h += bannerModo();", "    h += mesaResumo(c) + statusTurno(c, j, i);\n    if (modo) h += bannerModo();")

JS = r"""
  // ── NA MESA: o que o personagem em turno tem espalhado pelo tabuleiro ──
  const EST_LIM = { 'Domínio': 6, 'Cópia': 3, 'Armadilha': 3 };
  const EST_CASA = ['Umbra', 'Domínio', 'Tinta', 'Corrente', 'Cortina', 'Festa'];
  function mesaResumo(c){
    if (!c || !S.times) return '';
    const ch = CH[c.k], ref = refDe(c), j = timeDe(c), nm = ch.nome, k = kP(c);
    const vivos = [0, 1].flatMap(t => S.times[t].map(x => [t, x])).filter(([, x]) => !x.elim && x !== c);
    const ini = vivos.filter(([t]) => t !== j).map(([, x]) => x), ali = vivos.filter(([t]) => t === j).map(([, x]) => x);
    const chips = [], dets = [];
    const chip = (ic, n, txt, tit) => chips.push('<span class="mz"' + (tit ? ' title="' + esc(tit) + '"' : '') + '>' + ic + ' <b>' + n + '</b> ' + txt + '</span>');
    const lista = arr => arr.map(([x, v]) => esc(CH[x.k].nome) + (v !== undefined ? ' <b>' + v + '</b>' : '')).join(' · ');
    // mecânicas próprias que ficam nos inimigos ou aliados
    if (k === 'cobrador') { const L = ini.filter(x => divDe(x)).map(x => [x, divDe(x)]), tot = L.reduce((a, [, v]) => a + v, 0);
      chip('💰', tot, tot === 1 ? 'Dívida' : 'Dívidas', 'total nos inimigos'); dets.push('💰 <b>Dívidas</b>: ' + (L.length ? lista(L) : 'nenhum inimigo deve nada ainda')); }
    if (k === 'peste') { const L = ini.filter(x => contagiado(x));
      chip('🦠', L.length, L.length === 1 ? 'Contagiado' : 'Contagiados', 'cada um dá 3 PV guardados no início do turno'); dets.push('🦠 <b>Contagiados</b>: ' + (L.length ? lista(L.map(x => [x])) : 'nenhum inimigo')); }
    if (k === 'aquarela') { const L = ini.filter(x => x.manchas).map(x => [x, x.manchas]);
      chip('🎨', L.reduce((a, [, v]) => a + v, 0), 'Manchas'); if (L.length) dets.push('🎨 <b>Manchas</b>: ' + lista(L)); }
    if (k === 'tatuadora') { const L = ali.concat([c]).filter(x => x.tat).map(x => [x, x.tat + (x.tat2 ? ' + ' + x.tat2 : '')]);
      chip('🖋️', L.length, L.length === 1 ? 'Tatuado' : 'Tatuados'); if (L.length) dets.push('🖋️ <b>Tatuagens</b>: ' + L.map(([x, v]) => esc(CH[x.k].nome) + ' (' + esc(v) + ')').join(' · ')); }
    // estruturas e casas criadas por ele
    const est = (S.est || []).filter(z => z.cell && (z.autor === ref || z.autorNome === nm)), gr = {};
    est.forEach(z => { (gr[z.tipo] = gr[z.tipo] || []).push(z.cell); });
    Object.entries(gr).forEach(([tp, cells]) => { const ic = (ESTI[tp] || ESTI.Marcador)[1], lim = EST_LIM[tp];
      chip(ic, cells.length + (lim ? '/' + lim : ''), EST_CASA.includes(tp) ? (cells.length === 1 ? 'casa de ' : 'casas de ') + tp : tp, cells.join(', ')); });
    if (est.length) dets.push('📍 ' + Object.entries(gr).map(([tp, cells]) => '<b>' + esc(tp) + '</b> em ' + cells.join(', ')).join(' · '));
    // efeitos que ele colocou em outros personagens
    const ef = {};
    vivos.forEach(([t, x]) => (x.efs || []).forEach(e => { if (e.autor !== nm || !e.nome) return; if (k === 'peste' && /^(Toque Pestilente|Miasma|Os Olhos da Morte)$/.test(e.nome)) return;
      const g = ef[e.nome] = ef[e.nome] || { i: [], a: [] }; const arr = t === j ? g.a : g.i; if (!arr.includes(x)) arr.push(x); }));
    Object.entries(ef).forEach(([n, g]) => { const q = g.i.length + g.a.length;
      chip(g.i.length ? '🎯' : '🤝', q, n, (g.i.length ? 'inimigos' : 'aliados'));
      dets.push('<b>' + esc(n) + '</b>: ' + [g.i.length ? '<span class="mz-i">inimigos</span> ' + g.i.map(x => esc(CH[x.k].nome)).join(', ') : '', g.a.length ? '<span class="mz-a">aliados</span> ' + g.a.map(x => esc(CH[x.k].nome)).join(', ') : ''].filter(Boolean).join(' · ')); });
    // recursos dele
    (RECURSOS[k] || []).forEach(([n, mx]) => chip('◆', rec(c, n) + '/' + mx, n));
    if (!chips.length) return '';
    return '<div class="ac-mesa" style="--ac:' + ch.ac + '"><div class="mz-t">📊 NA MESA</div><div>' + chips.join('') + '</div>' + (dets.length ? '<div class="mz-d">' + dets.map(x => '<div>' + x + '</div>').join('') + '</div>' : '') + '</div>';
  }
"""
rep("  function statusTurno(c, j, i){", JS + "  function statusTurno(c, j, i){")
CSS = ".ac-mesa{margin:0 12px 8px;padding:6px 10px 7px;border:2px solid #000;border-left:7px solid var(--ac);background:#fff7d1;border-radius:8px;font-size:13px;box-shadow:2px 2px 0 #000}.ac-mesa .mz-t{font-family:'Bangers',cursive;letter-spacing:1px;font-size:15px;margin-bottom:3px}.ac-mesa .mz{display:inline-flex;gap:4px;align-items:center;background:#fff;border:2px solid #000;border-radius:999px;padding:1px 9px;margin:2px 5px 2px 0;font-weight:700}.ac-mesa .mz b{font-size:17px;color:var(--ac)}.ac-mesa .mz-d{margin-top:4px;font-size:12.5px;line-height:1.45;color:#333}.ac-mesa .mz-d b{color:#000}.mz-i{color:#c0281e;font-weight:700}.mz-a{color:#1f8a46;font-weight:700}\n"
rep("  .ac-linha{display:flex;", "  " + CSS + "  .ac-linha{display:flex;")
open(F, 'w', encoding='utf-8').write(s)
x = "const CH = Object.fromEntries(DATA.chars.map(c => [c.key, c]));"
open('/home/user/work/_teste.html', 'w', encoding='utf-8').write(s.replace(x, x + " window.__ev = c => eval(c); window.TUT_ref = k => { for (let j=0;j<2;j++){ const i=S.times[j].findIndex(x=>x.k===k); if(i>=0) return [j,i]; } };"))
print('ok')
