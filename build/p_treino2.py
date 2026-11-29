# Treinos: espera animação, destaque painel+tabuleiro, "o que mudou na mesa", treinos gerados para todos
import sys
F = sys.argv[1]
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

# ── motor ──
rep("""      const p = L.passos[k], el = Q(p.alvo); alvoEl = el;
      const W = innerWidth, H = innerHeight;
      let r = el && el.getBoundingClientRect ? el.getBoundingClientRect() : null;""",
"""      const p = L.passos[k], W = innerWidth, H = innerHeight;
      const fx = document.querySelector('.fx-sup, .fx-vs, .fx-vs2');
      bal.classList.toggle('tut-oculto', !!fx);
      if (fx) { luz.classList.remove('on'); luz.classList.add('fx'); return; }
      luz.classList.remove('fx');
      const elA = Q(p.alvo), lista = Array.isArray(elA) ? elA.filter(e => e && e.getBoundingClientRect) : null, el = lista ? lista[0] : elA; alvoEl = el;
      let r = lista ? (() => { const rs = lista.map(e => e.getBoundingClientRect()).filter(q => q.width > 1 && q.height > 1); if (!rs.length) return null; const l = Math.min(...rs.map(q => q.left)), t = Math.min(...rs.map(q => q.top)), rr = Math.max(...rs.map(q => q.right)), b = Math.max(...rs.map(q => q.bottom)); return { left: l, top: t, right: rr, bottom: b, width: rr - l, height: b - t }; })()
        : el && el.getBoundingClientRect ? el.getBoundingClientRect() : null;""")
rep("if (r && el && getComputedStyle(el).position !== 'fixed' && (r.top < 60",
    "if (r && el && !lista && getComputedStyle(el).position !== 'fixed' && (r.top < 60")
rep("""      setTimeout(() => { const el = Q(p.alvo); if (el && el.scrollIntoView)""",
    """      setTimeout(() => { let el = Q(p.alvo); if (Array.isArray(el)) el = null; if (el && el.scrollIntoView)""")
# texto dinâmico, pular, pularSe
rep("""      const p = L.passos[k]; avancando = false;
      if (p.antes) { livre = true; try { p.antes(); } finally { livre = false; } }""",
"""      const p = L.passos[k]; avancando = false;
      if (p.antes) { livre = true; try { p.antes(); } catch (er) { console.error(er); } finally { livre = false; } }
      if (p.pularSe && k < L.passos.length - 1) { let v = false; try { v = p.pularSe(); } catch (_) {} if (v) { k++; mostrar(); return; } }
      const pT = typeof p.t === 'function' ? p.t() : p.t, pX = typeof p.x === 'function' ? p.x() : p.x; bal._x = pX;""")
rep("""        '<h4>' + p.t + '</h4><div class="tut-tx">' + p.x + '</div>' +""",
    """        '<h4>' + pT + '</h4><div class="tut-tx">' + pX + '</div>' +""")
rep(""": p.ok ? '<span class="tut-faca">👉 Faça no jogo</span>' : '<button data-tut="ok" class="tut-b">PRÓXIMO ▶</button>') + '</div>';""",
    """: p.ok ? '<span class="tut-faca">👉 Faça no jogo</span>' + (p.pular ? '<button data-tut="ok" class="tut-b sec">PULAR ▶</button>' : '') : '<button data-tut="ok" class="tut-b">PRÓXIMO ▶</button>') + '</div>';""")
rep("""      const p = L.passos[k];
      if (p.ok && !avancando) {""",
"""      const p = L.passos[k];
      if (typeof p.x === 'function') { let nx = ''; try { nx = p.x(); } catch (_) {} if (nx !== bal._x) { bal._x = nx; const e = bal.querySelector('.tut-tx'); if (e) e.innerHTML = nx; } }
      $$('#ptBoard g.tk.tut-pulsa').forEach(g => g.classList.remove('tut-pulsa'));
      if (p.pulsa) { let rf = []; try { rf = p.pulsa() || []; } catch (_) {} rf.forEach(x => { const g = $('#ptBoard g.tk[data-tok="' + x + '"]'); if (g) g.classList.add('tut-pulsa'); }); }
      if (p.ok && !avancando) {""")
rep("""      if (t && t.closest && (t.closest('.tut-balao') || t.closest('#etapas'))) return;""",
    """      if (t && t.closest && (t.closest('.tut-balao') || t.closest('#etapas') || t.closest('.fx-sup, .fx-vs, .fx-vs2'))) return;""")
rep(".f2-treino{", ".tut-balao.tut-oculto{visibility:hidden}.tut-luz.fx{box-shadow:none;outline:none}#ptBoard g.tk.tut-pulsa{animation:tutTk 1s ease-in-out infinite}@keyframes tutTk{50%{filter:drop-shadow(0 0 7px #ffd400) brightness(1.35)}}.tut-mudou{margin:6px 0 0;padding-left:18px;max-height:42vh;overflow:auto}.tut-mudou li{margin:0 0 6px}.tut-mudou small{opacity:.7}.tut-tags{font-size:12.5px;font-weight:700;color:#7a5b00;margin-bottom:6px}.tm-d{color:#c0281e}.tm-c{color:#1f8a46}.f2-treino{")

# ── ferramentas compartilhadas (antes do bloco dos treinos) ──
TOOLS = r"""
      // ── ferramentas dos treinos: o que mudou na mesa ──
      const TRN = (() => {
        const limpa = t => String(t || '').replace(/<[^>]+>/g, '');
        const foto = () => ({ c: S.times.flat().map(c => ({ c, pv: c.pv, pos: c.pos || null, elim: !!c.elim, imo: !!c.imo, efs: (c.efs || []).map(e => e.nome) })), est: (S.est || []).map(e => e.id), log: (S.log || []).length });
        function mudou(f0, K){
          const out = [], refs = []; if (!f0 || !S.times) return { html: '', refs };
          const r0 = K ? P(K) : null;
          S.times.forEach((tm, j) => tm.forEach((c, i) => {
            const a = f0.c.find(x => x.c === c); if (!a) return; const L0 = [];
            if (c.elim && !a.elim) L0.push('<b class="tm-d">caiu</b>');
            else if (c.pv !== a.pv) L0.push((c.pv < a.pv ? '<b class="tm-d">−' + (a.pv - c.pv) : '<b class="tm-c">+' + (c.pv - a.pv)) + ' PV</b> (' + a.pv + ' → ' + c.pv + ')');
            if ((c.pos || null) !== a.pos) L0.push(c.pos ? (a.pos ? 'foi de ' + a.pos + ' para <b>' + c.pos + '</b>' : 'voltou ao tabuleiro em <b>' + c.pos + '</b>') : 'saiu do tabuleiro');
            if (c.imo && !a.imo) L0.push('ficou <b>Imóvel</b>');
            (c.efs || []).forEach(e => { if (!a.efs.includes(e.nome)) L0.push('＋ <b>' + e.nome + '</b>' + (e.faz ? ': ' + limpa(e.faz) : '')); });
            a.efs.forEach(n => { if (!(c.efs || []).some(e => e.nome === n)) L0.push('− ' + n + ' acabou'); });
            if (!L0.length) return;
            refs.push(j + ',' + i);
            const papel = r0 && j === r0[0] ? (i === r0[1] ? 'quem usou' : 'aliado') : 'inimigo';
            out.push('<li><b>' + CH[c.k].icon + ' ' + CH[c.k].nome + '</b> <small>(' + papel + ')</small><br>' + L0.join('<br>') + '</li>');
          }));
          (S.est || []).forEach(e => { if (!f0.est.includes(e.id) && e.cell) out.push('<li>🏗️ Estrutura <b>' + (e.tipo || '') + '</b> em ' + e.cell + (e.info ? ': ' + limpa(e.info) : '') + '</li>'); });
          return { html: out.length ? '<ul class="tut-mudou">' + out.join('') + '</ul>' : '', refs };
        }
        return { foto, mudou, limpa };
      })();
"""
rep("      // ── TREINOS DE PERSONAGEM ──\n", TOOLS + "      // ── TREINOS DE PERSONAGEM ──\n")

# Selvagem: desafio destaca painel + tabuleiro
rep("""          { alvo: '#ptAcao', permite: t => !(t.closest && t.closest('[data-fimturno]')), ok: () => { const m = C('mira'); return !!(m && m.elim); }, t: 'Sua vez', x: 'Derrube a Mira. Se os dados não ajudarem, toque em <b>SAIR</b> e comece o treino de novo pelo menu.' },""",
    """          { alvo: () => [$('#ptAcao'), $('#ptBoard')], permite: t => !(t.closest && t.closest('[data-fimturno]')), ok: () => { const m = C('mira'); return !!(m && m.elim); }, pular: true, t: 'Sua vez', x: () => (modo ? 'O jogo pede: <b>' + TRN.limpa(($('.ac-modo') || {}).innerText || '').split('\\n')[0].replace('✕ CANCELAR', '') + '</b><br>Toque no tabuleiro ou na lista do painel.' : 'Escolha a ação no painel. Quando ela pedir uma casa ou um alvo, toque no tabuleiro.') + '<br><br>Derrube a Mira. Se os dados não ajudarem, toque em <b>PULAR</b>.' },""")
# Sutura: Doadora mostra na mesa as Peças dos aliados
rep("""          { alvo: '#ptAcao [data-hab="sup"]', permite: '#ptAcao [data-hab="sup"]', ok: () => !!(modo && modo.t === 'hab') || aberto('mAcao'), t: 'Use a Suprema', x: 'Toque em <b>★ DOADORA UNIVERSAL</b>.' },""",
    """          { alvo: '#ptAcao [data-hab="sup"]', permite: '#ptAcao [data-hab="sup"]', ok: () => !!(modo && modo.t === 'hab') || aberto('mAcao'), t: 'Use a Suprema', x: 'Toque em <b>★ DOADORA UNIVERSAL</b>.', antes: () => { TRN.f0 = TRN.foto(); } },""")
rep("""          { alvo: '#ptBoard .tb-svg', t: 'Só a Cabeça', x: 'Por 2 rodadas""",
    """          { alvo: '#ptBoard .tb-svg', t: 'O que mudou na mesa', antes: () => { TRN.m = TRN.mudou(TRN.f0, 'sutura'); }, pulsa: () => TRN.m.refs, x: () => 'Os aliados que piscam no tabuleiro receberam as Peças. Cada selo é um bônus de verdade, já valendo:' + TRN.m.html },
          { alvo: '#ptBoard .tb-svg', t: 'Só a Cabeça', x: 'Por 2 rodadas""")

# ── treinos gerados para todos os outros ──
GEN = r"""
      // ── TREINOS GERADOS A PARTIR DA FICHA (todos os outros personagens) ──
      (() => {
        const FEITOS = new Set(LICOES.filter(x => x.key).map(x => x.key));
        const up = t => String(t || '').toUpperCase(), limpa = TRN.limpa;
        const btnDe = nome => [...$$('#ptAcao [data-hab], #ptAcao [data-grupo]')].find(b => up(b.innerText).includes(up(nome)));
        const cellAt = (o, d, k) => { const c = CELL[o]; return c ? AX[(c.q + DIR6[d][0] * k) + ',' + (c.r + DIR6[d][1] * k)] || null : null; };
        const TPL = { perto: [[0, 1], [0, 2], [1, 1], [3, 1], [4, 1]], medio: [[0, 2], [0, 3], [1, 2], [3, 1], [2, 2]], longe: [[0, 4], [0, 5], [1, 4], [3, 2], [4, 2]], aliados: [[0, 4], [1, 4], [2, 4], [3, 1], [4, 1]] };
        const ordem = h => { const a = up(h.a), n = +((a.match(/\d+/) || [0])[0]);
          if (/ADJACENTE|RAIO 1\b|PESSOAL/.test(a)) return ['perto', 'medio', 'aliados', 'longe'];
          if (n >= 4) return ['medio', 'longe', 'perto', 'aliados'];
          return ['perto', 'medio', 'longe', 'aliados']; };
        const POOL_A = ['kael', 'bispo', 'torre', 'cupido', 'cavalo'], POOL_B = ['oliva', 'johnny', 'mira', 'fantasma', 'sable', 'invicto'];
        const timesDe = K => { const a = [K].concat(POOL_A.filter(x => x !== K).slice(0, 2)); return { a, b: POOL_B.filter(x => x !== K && !a.includes(x)).slice(0, 3) }; };
        function montar(K, tpl, fn){
          const tm = timesDe(K), pos = { [K]: 'F6' }, ps = TPL[tpl];
          [tm.b[0], tm.b[1], tm.b[2], tm.a[1], tm.a[2]].forEach((k, n) => { pos[k] = cellAt('F6', ps[n][0], ps[n][1]); });
          cena({ a: tm.a, b: tm.b, med: [5, 2], pos, fn: () => {
            const livres = [[5, 1], [5, 2], [2, 1], [4, 2], [2, 3]].map(([d, q]) => cellAt('F6', d, q)).filter(Boolean);
            S.times.flat().forEach(c => { if (!c.pos) { const z = livres.find(id => !S.times.flat().some(x => x.pos === id)); if (z) c.pos = z; } });
            tm.a.slice(1).forEach(k => { const c = C(k); if (c) c.pv = Math.ceil(c.max / 2); });
            const c = C(K); if (c && c.max > 5) c.pv = c.max - 5;
            if (fn) fn(tm);
          } });
          S.vez = 0; render();
          const b = $('#ptTimes [data-initurno="' + P(K).join(',') + '"]'); if (b && !b.disabled) b.click();
          render();
          return tm;
        }
        function prep(K, h, sup){
          const tries = sup ? ['perto', 'medio', 'longe', 'aliados'] : ordem(h);
          const bt = () => sup ? $('#ptAcao [data-hab="sup"]') : btnDe(h.n);
          for (const t of tries) { const tm = montar(K, t); const b = bt(); if (b && !b.disabled) return { ok: true, tm, tpl: t }; }
          const tm = montar(K, tries[0]), b = bt();
          return { ok: false, tm, motivo: b ? limpa(b.innerText).replace(/\s+/g, ' ').trim() : 'esta habilidade não aparece como botão nesta situação' };
        }
        const info = h => [h.c != null && h.c >= 0 ? (h.c === 0 ? 'sem ação' : h.c + (h.c > 1 ? ' ações' : ' ação')) : '', h.a ? h.a.toLowerCase() : '', h.x >= 0 ? 'teste de ' + ['Físico', 'Destreza', 'Visão', 'Astúcia'][h.x] : 'sem teste', h.k || ''].filter(Boolean).join(' · ');
        function passosHab(K, h, sup, aprim){
          let ctx = { ok: false, motivo: '' }, f0 = null, m = { html: '', refs: [] };
          const nm = (sup ? '★ ' : '') + h.n, bt = () => sup ? $('#ptAcao [data-hab="sup"]') : btnDe(h.n);
          const feito = () => {
            if (!ctx.ok || aberto('mAcao') || modo || $('.grp-fundo') || (typeof filaPos !== 'undefined' && filaPos.length)) return false;
            const L = S.log || [], novos = L.slice(f0.log).map(x => typeof x === 'string' ? x : (x.t || x.txt || x.tx || ''));
            const c = C(K);
            return novos.some(x => String(x).includes(h.n)) || (!!c && (c.gastas || 0) > ctx.g0) || (sup && !!c && c.supUsada);
          };
          const guia = () => {
            if ($('.grp-fundo')) return 'Escolha uma das opções no quadro.';
            if (aberto('mAcao')) {
              if ($('#mAcao #rsRolar')) return 'O quadro mostra o teste: quantos dados, contra qual Defesa e a chance de acertar cada alvo. Toque em <b>ROLAR</b>.';
              if ($('#mAcao [data-op]')) return 'Escolha uma das opções e toque em <b>APLICAR</b>.';
              return 'A caixa <b>O QUE VAI ACONTECER AO APLICAR</b> mostra o efeito em cada personagem. Toque em <b>APLICAR</b>.';
            }
            if (modo) { const bn = $('.ac-modo'), tx = bn ? limpa(bn.innerText).split('\n')[0].replace('✕ CANCELAR', '').trim() : '';
              return 'O jogo pede: <b>' + tx + '</b><br>Toque no tabuleiro (casas amarelas ou personagens) ou na lista do painel' + ($('#ptAcao [data-confirmar]') ? ' e depois em <b>USAR ▶</b>' : '') + '.'; }
            return 'Toque em <b>' + up(nm) + '</b> no painel.';
          };
          const alvoUso = () => { const q = $('.grp-quadro'); if (q) return q; if (aberto('mAcao')) return $('#mAcao .modal-caixa'); if (modo) return [$('.ac-modo'), $('#ptBoard')]; return bt(); };
          const L = [
            { antes: () => { ctx = prep(K, h, sup); const c = C(K); ctx.g0 = c ? c.gastas || 0 : 0; f0 = TRN.foto(); },
              alvo: () => bt() || '#ptAcao', t: nm,
              x: () => '<div class="tut-tags">' + (sup ? 'SUPREMA · ' + (h.m || '3') + ' Medidor · ' : '') + info(h) + '</div>' + h.d + (h.p && !sup ? '<br><br><b>⚡ Aprimorada:</b> ' + h.p : '') + (ctx.ok ? '' : '<br><br>🔒 Nesta mesa de treino o botão fica travado (<i>' + ctx.motivo + '</i>). Numa partida, ela fica livre quando a condição da ficha acontece.') }
          ];
          if (aprim) L.push({ pularSe: () => !ctx.ok || !$('.ac-apr'), alvo: '.ac-apr', permite: t => !!t.closest('.ac-apr'), ok: () => !!($('#acApr') && $('#acApr').checked), t: '⚡ Aprimorar', x: 'Marque <b>⚡ APRIMORAR</b> antes de usar. Gasta 1 Medidor do time e a habilidade ganha o efeito <b>+1 MEDIDOR</b> da ficha: ' + h.p });
          L.push({ pularSe: () => !ctx.ok, alvo: alvoUso, permite: t => !!(t.closest && !t.closest('[data-fimturno]') && !t.closest('#ptMenu')), ok: feito, pular: true, t: 'Use ' + nm, x: guia, dados: 'alto' });
          L.push({ pularSe: () => !ctx.ok, antes: () => { m = TRN.mudou(f0, K); }, alvo: '#ptBoard .tb-svg', pulsa: () => m.refs, t: 'O que mudou na mesa',
            x: () => m.html ? 'Quem pisca no tabuleiro foi afetado:' + m.html : 'Nada mudou de PV, posição ou selo agora. Este efeito aparece depois, na hora certa (no próximo turno, quando alguém ataca ou quando a condição da ficha acontece).' });
          return L;
        }
        const ordemCl = { DEFENSOR: 0, COMBATENTE: 1, APOIADOR: 2 };
        DATA.chars.filter(c => !FEITOS.has(c.key)).sort((a, b) => (ordemCl[a.classe] - ordemCl[b.classe]) || a.sub.localeCompare(b.sub) || a.nome.localeCompare(b.nome)).forEach(ch => {
          const K = ch.key, pas = ch.habs.filter(h => !h.a), ats = ch.habs.filter(h => h.a);
          const primP = ats.find(h => h.p);
          const lic = { id: 'p-' + K, key: K, nivel: 'PERSONAGEM', ic: ch.icon, c: ch.ac, nome: ch.nome.charAt(0) + ch.nome.slice(1).toLowerCase(), cl: ch.classe,
            desc: ch.classe.charAt(0) + ch.classe.slice(1).toLowerCase() + ' · ' + ch.sub.charAt(0) + ch.sub.slice(1).toLowerCase() + '. ' + (pas.length ? 'Passivas, ' : '') + 'cada habilidade e a Suprema, com o que muda na mesa.' };
          lic.cena = () => montar(K, 'perto');
          lic.passos = [
            { t: 'Treino: ' + ch.nome, x: '<div class="tut-tags">' + ch.classe + ' · ' + ch.sub + ' · ' + ch.pv + ' PV · Ataque Básico de ' + ({ FIS: 'Físico', DES: 'Destreza', VIS: 'Visão', AST: 'Astúcia' }[ch.atk] || ch.atk) + '</div>' + (ch.estilo || '') + '<br><br>Você vai usar cada habilidade numa mesa de treino, com dados combinados, e ver o que muda nos inimigos e nos aliados.' },
            ...pas.map(h => ({ alvo: () => [...$$('#ptAcao [data-pasv], #ptAcao .ac-linha, #ptAcao .ac-escp, #ptAcao button')].find(e => up(e.innerText).includes(up(h.n))) || $('#ptAcao .ac-pas') || '#ptAcao', t: '🔸 Passiva: ' + h.n, x: h.d + '<br><br><small>Passivas funcionam sozinhas, sem gastar ação. Quando têm escolha ou botão, eles aparecem no painel do turno.</small>' })),
            ...ats.flatMap(h => passosHab(K, h, false, h === primP)),
            ...passosHab(K, ch.supH, true, false),
            { antes: () => { montar(K, 'medio', tm => { const e = C(tm.b[0]); if (e) e.pv = 4; lic.alvoD = tm.b[0]; }); },
              alvo: () => [$('#ptAcao'), $('#ptBoard')], permite: t => !!(t.closest && !t.closest('[data-fimturno]') && !t.closest('#ptMenu')), ok: () => { const e = C(lic.alvoD); return !!(e && e.elim); }, pular: true, t: '🎯 Desafio',
              x: () => (modo ? 'O jogo pede: <b>' + limpa(($('.ac-modo') || {}).innerText || '').split('\n')[0].replace('✕ CANCELAR', '').trim() + '</b><br>Toque no tabuleiro ou na lista do painel.<br><br>' : '') + 'Turno livre, sem dados combinados: derrube <b>' + (CH[lic.alvoD] ? CH[lic.alvoD].nome : '') + '</b>, que está com 4 PV. Escolha a ação no painel; quando ela pedir uma casa ou um alvo, toque no tabuleiro. Se os dados não ajudarem, toque em <b>PULAR</b>.' },
            { fim: true, t: 'Treino concluído!', x: 'Você usou cada habilidade de ' + ch.nome + ' e viu o que ela muda na mesa. Dá para voltar a este treino quando quiser, pelo menu ou pelo botão 🎓 TREINAR da ficha.' }
          ];
          LICOES.push(lic);
        });
        LICOES.filter(x => x.nivel === 'PERSONAGEM').forEach((x, n) => { x.n = n + 1; if (!x.cl) x.cl = (CH[x.key] || {}).classe; });
      })();
"""
rep("""      })().forEach(x => LICOES.push(x));
""", """      })().forEach(x => LICOES.push(x));
""" + GEN)
# menu de personagens agrupado por classe
rep("tutP: () => ({ cam: '› TUTORIAL › PERSONAGENS', itens: TUT.itens('PERSONAGEM').map(x => Object.assign(x, { ok: (o => () => transicao(o))(x.ok) })).concat([{ volta: 1 }]) }),",
    """tutP: () => ({ cam: '› TUTORIAL › PERSONAGENS', itens: ['DEFENSOR', 'COMBATENTE', 'APOIADOR'].map(cl => ({ ic: cl === 'DEFENSOR' ? '🛡️' : cl === 'COMBATENTE' ? '⚔️' : '💚', t: cl + 'ES', c: cl === 'DEFENSOR' ? 'var(--blue)' : cl === 'COMBATENTE' ? 'var(--red)' : '#2a9d5a', s: TUT.progresso('PERSONAGEM', cl), d: 'Os treinos dos ' + cl.toLowerCase() + 'es.', ok: () => { MN.clP = cl; abrir('tutPc'); } })).concat([{ volta: 1 }]) }),
      tutPc: () => ({ cam: '› TUTORIAL › PERSONAGENS › ' + (MN.clP || '') + 'ES', itens: TUT.itens('PERSONAGEM', MN.clP).map(x => Object.assign(x, { ok: (o => () => transicao(o))(x.ok) })).concat([{ volta: 1 }]) }),""")
rep("const nivel = nv => LICOES.filter(x => x.nivel === nv);", "const nivel = (nv, cl) => LICOES.filter(x => x.nivel === nv && (!cl || x.cl === cl));")
rep("itens: nv => nivel(nv).map(x =>", "itens: (nv, cl) => nivel(nv, cl).map(x =>")
rep("progresso: nv => { const f = feitos(), v = nv ? nivel(nv) : LICOES;", "progresso: (nv, cl) => { const f = feitos(), v = nv ? nivel(nv, cl) : LICOES.filter(x => x.nivel !== 'PERSONAGEM');")
# handcrafted precisam de cl
rep("{ id: 'p-selvagem', key: 'selvagem', nivel: 'PERSONAGEM', n: 1,", "{ id: 'p-selvagem', key: 'selvagem', cl: 'COMBATENTE', nivel: 'PERSONAGEM', n: 1,")
rep("{ id: 'p-sutura', key: 'sutura', nivel: 'PERSONAGEM', n: 2,", "{ id: 'p-sutura', key: 'sutura', cl: 'APOIADOR', nivel: 'PERSONAGEM', n: 2,")
# MN precisa expor clP e abrirTut voltar para a classe
rep("abrirTut(nv){ if (tela !== 'capa') return; pilha = [{ m: 'raiz', sel: 1 }]; atual = 'tutorial'; sel = 0; if (nv === 'PERSONAGEM') { pilha.push({ m: 'tutorial', sel: 2 }); atual = 'tutP'; } mostrarMenu(false); }",
    "abrirTut(nv){ if (tela !== 'capa') return; pilha = [{ m: 'raiz', sel: 1 }]; atual = 'tutorial'; sel = 0; if (nv === 'PERSONAGEM') { pilha.push({ m: 'tutorial', sel: 2 }); atual = 'tutP'; if (MN.clP) { pilha.push({ m: 'tutP', sel: ['DEFENSOR', 'COMBATENTE', 'APOIADOR'].indexOf(MN.clP) }); atual = 'tutPc'; } } mostrarMenu(false); }")
# PRÓXIMO TREINO só dentro da mesma classe
rep("else if (b.dataset.tut === 'prox') { const i = LICOES.indexOf(L), nx = LICOES[i + 1]; sair(nx && nx.nivel === L.nivel && nx.id); }",
    "else if (b.dataset.tut === 'prox') { const nx = proxL(L); sair(nx && nx.id); }")
rep("(p.fim ? (LICOES[LICOES.indexOf(L) + 1] && LICOES[LICOES.indexOf(L) + 1].nivel === L.nivel ?",
    "(p.fim ? (proxL(L) ?")
rep("    function proximo(){ if (!L) return;", "    function proxL(l){ const v = LICOES.filter(x => x.nivel === l.nivel && x.cl === l.cl), i = v.indexOf(l); return v[i + 1] || null; }\n    function proximo(){ if (!L) return;")
open(F, 'w', encoding='utf-8').write(s)
print('ok')
