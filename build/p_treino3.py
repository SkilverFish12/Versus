# Treinos: sem números de dano/cura ao montar a mesa, balão mini sobre o quadro de rolar,
# mesas variadas (time da equipe sugerida, inimigos e direção variam), Breu e Fresta com as duas peças
F = '/home/user/work/Versus_Jogo.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

# 1) cena: não mostrar animações de dano/cura/turno ao montar
rep("""      modo = null; selTok = null; hist = [];
      render(); tirarVS();""", """      modo = null; selTok = null; hist = [];
      if (window.VSFX) VSFX.pular(); render(); tirarVS();""")
rep("""          S.vez = 0; render();
          const b = $('#ptTimes [data-initurno="' + P(K).join(',') + '"]'); if (b && !b.disabled) b.click();
          render();
          return tm;""", """          const quieto = () => { if (window.VSFX) VSFX.pular(); render(); };
          S.vez = 0; quieto();
          const c0 = C(K); if (c0 && K === 'eclipse') { c0.irmao = fresta ? 1 : 0; }
          const b = $('#ptTimes [data-initurno="' + P(K).join(',') + '"]'); if (b && !b.disabled) { if (window.VSFX) VSFX.pular(); b.click(); }
          quieto();
          return tm;""")
rep("const vez0 = () => { S.vez = 0; render(); };", "const vez0 = () => { S.vez = 0; if (window.VSFX) VSFX.pular(); render(); };")

# 2) balão mini quando o quadro de rolar/aplicar está aberto
rep("      const bw = Math.min(380, W - 24); bal.style.width = bw + 'px';",
    "      let mini = false; try { mini = !!(p.mini && (typeof p.mini === 'function' ? p.mini() : p.mini)); } catch (_) {}\n      bal.classList.toggle('mini', mini);\n      const bw = mini ? Math.min(290, W - 24) : Math.min(380, W - 24); bal.style.width = bw + 'px';")
rep(".tut-balao.tut-oculto{visibility:hidden}", ".tut-balao.tut-oculto{visibility:hidden}.tut-balao.mini{padding:6px 10px;font-size:13px;line-height:1.35}.tut-balao.mini .tut-top,.tut-balao.mini h4,.tut-balao.mini .tut-n{display:none}.tut-balao.mini .tut-pe{margin-top:4px}.tut-balao.mini .tut-b{font-size:15px;padding:3px 10px 1px}")
rep("const pRolar = (dados, x) => ({ alvo: '#rsRolar',", "const pRolar = (dados, x) => ({ mini: true, alvo: '#rsRolar',")
rep("const pAplicar = x => ({ alvo: '#rsAplicar',", "const pAplicar = x => ({ mini: true, alvo: '#rsAplicar',")
rep("const pDireto = x => ({ alvo: () => $('#rsAplicar') || $('#rsRolar'),", "const pDireto = x => ({ mini: true, alvo: () => $('#rsAplicar') || $('#rsRolar'),")
# guia curto dentro do quadro
rep("""              if ($('#mAcao #rsRolar')) return 'O quadro mostra o teste: quantos dados, contra qual Defesa e a chance de acertar cada alvo. Toque em <b>ROLAR</b>.';
              if ($('#mAcao [data-op]')) return 'Escolha uma das opções e toque em <b>APLICAR</b>.';
              return 'A caixa <b>O QUE VAI ACONTECER AO APLICAR</b> mostra o efeito em cada personagem. Toque em <b>APLICAR</b>.';""",
"""              if ($('#mAcao #rsRolar')) return '🎲 Confira o teste no quadro e toque em <b>ROLAR</b>.';
              if ($('#mAcao [data-op]') && !$('#mAcao [data-op].on')) return 'Escolha uma das opções do quadro.';
              return '✓ Confira <b>O QUE VAI ACONTECER</b> e toque em <b>APLICAR</b>.';""")
rep("""          const alvoUso = () => { const q = $('.grp-quadro'); if (q) return q; if (aberto('mAcao')) return $('#mAcao .modal-caixa');""",
    """          const alvoUso = () => { const q = $('.grp-quadro'); if (q) return q; if (aberto('mAcao')) return $('#mAcao #rsRolar') || ($('#mAcao [data-op]') && !$('#mAcao [data-op].on') ? $('#mAcao [data-op]').parentNode : null) || $('#mAcao #rsAplicar') || $('#mAcao .modal-caixa');""")
rep("""          L.push({ pularSe: () => !ctx.ok, alvo: alvoUso,""", """          L.push({ mini: () => aberto('mAcao'), pularSe: () => !ctx.ok, alvo: alvoUso,""")

# 3) mesas variadas: aliados da equipe sugerida, inimigos e direção mudam por personagem
rep("""        const timesDe = K => { const a = [K].concat(POOL_A.filter(x => x !== K).slice(0, 2)); return { a, b: POOL_B.filter(x => x !== K && !a.includes(x)).slice(0, 3) }; };""",
"""        const hashK = K => [...K].reduce((h, ch) => (h * 31 + ch.charCodeAt(0)) >>> 0, 7);
        const INI_P = ['oliva', 'johnny', 'mira', 'fantasma', 'sable', 'torre', 'cavalo', 'kael', 'bispo', 'ceifadora', 'dinamo', 'carvao', 'saltadora', 'gatoxadrez', 'invicto', 'assobio'].filter(k => CH[k]);
        const timesDe = K => {
          const hk = hashK(K), eq = (typeof EQUIPES !== 'undefined' ? EQUIPES : []).filter(e => e.k.includes(K) && e.k.every(x => CH[x]));
          let a = eq.length ? [K].concat(eq[hk % eq.length].k.filter(x => x !== K)) : null;
          if (!a || a.length < 3) a = [K].concat(POOL_A.filter(x => x !== K && CH[x]).slice(0, 2));
          const pool = INI_P.filter(x => !a.includes(x)), b = [];
          for (let n = 0; b.length < 3 && n < pool.length; n++) { const x = pool[(hk + n * 5) % pool.length]; if (!b.includes(x)) b.push(x); }
          return { a, b, rot: hk % 6, eq: eq.length ? eq[hk % eq.length].n : '' };
        };""")
rep("""        function montar(K, tpl, fn){
          const tm = timesDe(K), pos = { [K]: 'F6' }, ps = TPL[tpl];
          [tm.b[0], tm.b[1], tm.b[2], tm.a[1], tm.a[2]].forEach((k, n) => { pos[k] = cellAt('F6', ps[n][0], ps[n][1]); });""",
"""        function montar(K, tpl, fn, fresta){
          const tm = timesDe(K), pos = { [K]: 'F6' }, ps = TPL[tpl];
          [tm.b[0], tm.b[1], tm.b[2], tm.a[1], tm.a[2]].forEach((k, n) => { pos[k] = cellAt('F6', (ps[n][0] + tm.rot) % 6, ps[n][1]); });""")
rep("""            const c = C(K); if (c && c.max > 5) c.pv = c.max - 5;
            if (fn) fn(tm);""", """            const c = C(K); if (c && c.max > 5) c.pv = c.max - 5;
            if (c && K === 'eclipse') { const z = [[(3 + tm.rot) % 6, 3], [(2 + tm.rot) % 6, 3], [(4 + tm.rot) % 6, 3]].map(([d, q]) => cellAt('F6', d, q)).find(id => id && !S.times.flat().some(x => x.pos === id)); if (z) c.pos2 = z; }
            if (fn) fn(tm);""")
# Breu e Fresta: habilidades "Só Fresta" jogam com a peça da Fresta
rep("""          const tries = sup ? ['perto', 'medio', 'longe', 'aliados'] : ordem(h);
          const bt = () => sup ? $('#ptAcao [data-hab="sup"]') : btnDe(h.n);
          for (const t of tries) { const tm = montar(K, t);""",
"""          const tries = sup ? ['perto', 'medio', 'longe', 'aliados'] : ordem(h);
          const bt = () => sup ? $('#ptAcao [data-hab="sup"]') : btnDe(h.n), fr = /^Só Fresta/.test(limpa(h.d));
          for (const t of tries) { const tm = montar(K, t, null, fr);""")
rep("""          const tm = montar(K, tries[0]), b = bt();
          return { ok: false, tm,""", """          const tm = montar(K, tries[0], null, fr), b = bt();
          return { ok: false, tm,""")
rep("""(ctx.nota ? '<br><br>🔁 No treino já trocamos""", """(K === 'eclipse' && ctx.ok ? '<br><br>👥 Breu e Fresta são duas peças no tabuleiro. ' + (/^Só Fresta/.test(limpa(h.d)) ? 'Aqui quem age é a <b>Fresta</b> (a peça com o emblema dela).' : /^Só Breu/.test(limpa(h.d)) ? 'Aqui quem age é o <b>Breu</b>.' : 'Numa partida, toque na peça que vai agir.') : '') + (ctx.nota ? '<br><br>🔁 No treino já trocamos""")
# intro: diz com quem treina
rep("""'<br><br>Você vai usar cada habilidade numa mesa de treino, com dados combinados, e ver o que muda nos inimigos e nos aliados.' },""",
    """'<br><br>Você vai usar cada habilidade numa mesa de treino, com dados combinados, e ver o que muda nos inimigos e nos aliados.' + (() => { const tm = timesDe(K); return '<br><br>👥 Treina ao lado de <b>' + tm.a.slice(1).map(x => CH[x].nome).join(' e ') + '</b>' + (tm.eq ? ' (equipe sugerida <i>' + tm.eq + '</i>)' : '') + ', contra <b>' + tm.b.map(x => CH[x].nome).join(', ') + '</b>.'; })() },""")
open(F, 'w', encoding='utf-8').write(s)
x = "const CH = Object.fromEntries(DATA.chars.map(c => [c.key, c]));"
open('/home/user/work/_teste.html', 'w', encoding='utf-8').write(s.replace(x, x + " window.__ev = c => eval(c); window.TUT_ref = k => { for (let j=0;j<2;j++){ const i=S.times[j].findIndex(x=>x.k===k); if(i>=0) return [j,i]; } };"))
print('ok')
