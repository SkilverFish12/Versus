# 2026-12-03: buff do Ignifrost (aprovado pelo Derec): Resfriado = −1 Defesa, Punho Elemental (Fogo ou Gelo),
# Onda Térmica (Calor empurra 2 / Frio 2 de dano e −2 casas), Suprema 10 de dano com escolha de marca e erro 5,
# Muralha dura até o início do 2º turno do Ignifrost.
import sys
CNT = {}
def R(s, a, b, n=1, tag=None):
    c = s.count(a)
    if n == 0: assert c >= 1, (c, a[:120])
    elif n == -1: pass
    else: assert c == n, (c, a[:120])
    CNT[tag or a[:40]] = CNT.get(tag or a[:40], 0) + c
    return s.replace(a, b)
def RT(s, a, b, n=0):
    """texto nas duas formas: HTML (ficha) e JSON (DATA, com <\\/)"""
    s = R(s, a, b, -1, 'html:' + a[:30])
    aj, bj = a.replace('</', '<\\/'), b.replace('</', '<\\/')
    if aj != a: s = R(s, aj, bj, -1, 'json:' + a[:30])
    return s

PUNHO_D0 = '<strong>Fogo.</strong> Ignifrost golpeia com o punho em chamas: <strong>3 de dano</strong> e o alvo fica <strong>Aquecido</strong>.'
PUNHO_D1 = 'Ignifrost golpeia com o punho em chamas ou coberto de gelo: <strong>3 de dano</strong>. Escolha: Fogo (o alvo fica Aquecido) ou Gelo (o alvo fica Resfriado).'
ONDA_D0 = '<strong>Gelo.</strong> Ignifrost libera uma onda de frio extremo. Todo inimigo atingido fica <strong>Resfriado</strong> e sofre <strong>−1 na Defesa</strong> até o início do próximo turno de Ignifrost.'
ONDA_D1 = 'Ignifrost solta pela linha uma onda de calor ou de frio extremo. Escolha: Calor (todo inimigo atingido fica Aquecido e é empurrado 2 casas para longe de Ignifrost; se bater em algo, sofre 2 de dano) ou Frio (todo inimigo atingido sofre 2 de dano, fica Resfriado e perde 2 casas de deslocamento até o fim do próximo turno dele). Quem já estava com a marca oposta sofre o Choque.'
EXT_0 = 'Gelo deixa o alvo <strong>Resfriado</strong>: ele sofre <strong>−1 casa de deslocamento</strong>.'
EXT_1 = 'Gelo deixa o alvo <strong>Resfriado</strong>: ele sofre <strong>−1 de Defesa</strong>.'
MUR_0 = 'A Muralha é um Obstáculo que bloqueia deslocamento e alcance até o início do próximo turno de Ignifrost.'
MUR_1 = 'A Muralha é um Obstáculo que bloqueia deslocamento e alcance até o início do segundo turno de Ignifrost depois de erguida.'
SUP_0 = 'atingindo todos os inimigos no caminho: <strong>8 de dano</strong>. Quem estava Aquecido ou Resfriado sofre o Choque (4 de dano) e perde <strong>1 ação</strong> no próximo turno. Todos os atingidos ficam <strong>Aquecidos</strong>.'
SUP_1 = 'atingindo todos os inimigos no caminho: <strong>10 de dano</strong>. Quem estava Aquecido ou Resfriado sofre o Choque (4 de dano) e perde <strong>1 ação</strong> no próximo turno. Escolha: Aquecidos (todos os atingidos ficam Aquecidos) ou Resfriados (todos os atingidos ficam Resfriados).'
EST_0 = 'Prepara o alvo e detona. Deixe o inimigo Aquecido ou Resfriado num turno e troque de elemento no seguinte para causar o Choque. Use a Muralha para fechar a fuga de quem você vai detonar.'
EST_1 = 'Prepara o alvo e detona. Marque o inimigo com Fogo ou Gelo e troque de elemento para causar o Choque: o Punho Elemental faz os dois sozinho. Use a Onda Térmica para marcar vários de uma vez e a Muralha para fechar a fuga.'

for f in sys.argv[1:]:
    CNT.clear()
    s = open(f, encoding='utf-8').read()
    app = 'function marcaTermica' in s
    # ── textos (ficha, DATA, manual) ──
    s = RT(s, PUNHO_D0, PUNHO_D1)
    s = RT(s, ONDA_D0, ONDA_D1)
    s = RT(s, EXT_0, EXT_1)
    s = RT(s, MUR_0, MUR_1)
    ERR = ' Os inimigos que ele não acertar sofrem <strong>%d de dano</strong>.'
    s = RT(s, SUP_0 + ERR % 4, SUP_1 + ERR % 5)
    s = RT(s, SUP_0 + '</p><div class="sup-erro"><b>SE ERRAR</b>' + ERR % 4, SUP_1 + '</p><div class="sup-erro"><b>SE ERRAR</b>' + ERR % 5)
    s = RT(s, SUP_0, SUP_1)
    s = RT(s, EST_0, EST_1)
    # tags/aptidão da Onda na ficha: vira ATAQUE + PENALIDADE
    s = R(s, '<h4>Onda Congelante</h4><div class="pills"><span class="pill t-pen">PENALIDADE</span></div>',
             '<h4>Onda Térmica</h4><div class="pills"><span class="pill t-atq">ATAQUE</span><span class="pill t-pen">PENALIDADE</span></div>', -1, 'ficha onda')
    s = R(s, '{"t": ["PENALIDADE"], "n": "Onda Congelante"', '{"t": ["ATAQUE", "PENALIDADE"], "n": "Onda Térmica"', -1, 'data onda')
    # exemplos do manual
    s = R(s, 'versão aprimorada de <strong>Onda Congelante</strong> (2 ações)', 'versão aprimorada de <strong>Onda Térmica</strong> no Frio (2 ações)', -1, 'ex1')
    s = R(s, 'O 6 atinge só a Sonhadora: −1 casa de deslocamento, −1 na Defesa e perde 1 ação no próximo turno.',
             'O 6 atinge só a Sonhadora: 2 de dano, fica Resfriada (−1 na Defesa), perde 2 casas de deslocamento e 1 ação no próximo turno.', -1, 'ex2')
    s = R(s, 'Sentença com Culpa (−1 na Defesa) e Onda Congelante (−1 na Defesa) no mesmo alvo', 'Sentença com Culpa (−1 na Defesa) e Resfriado (−1 na Defesa) no mesmo alvo', -1, 'ex3')
    s = R(s, 'Punho Incandescente', 'Punho Elemental', -1, 'nome punho')
    s = R(s, 'Onda Congelante', 'Onda Térmica', -1, 'nome onda')
    if app:
        # Resfriado = −1 de Defesa
        s = R(s, "faz: tipo === 'Aquecido' ? 'sofre +1 de dano de cada ataque' : '−1 casa de deslocamento', acaba: 'no fim do próximo turno de ' + nm, exp: { t: 'fim', ref: refDe(c), pula: S.ativo && ativoC() === c ? 1 : 0 }, mods: tipo === 'Aquecido' ? { dr: 1 } : { ds: -1 } });",
                 "faz: tipo === 'Aquecido' ? 'sofre +1 de dano de cada ataque' : '−1 de Defesa', acaba: 'no fim do próximo turno de ' + nm, exp: { t: 'fim', ref: refDe(c), pula: S.ativo && ativoC() === c ? 1 : 0 }, mods: tipo === 'Aquecido' ? { dr: 1 } : { df: -1 } });")
        s = R(s, "quem for atingido fica Resfriado, com −1 casa de deslocamento.' }", "quem for atingido fica Resfriado, com −1 de Defesa.' }")
        # Punho Elemental: Fogo ou Gelo
        s = R(s, "      case 'Punho Elemental':\n        linhasR.forEach(l => { if (ini(l) && l.ok) fx(l, '🔥 fica Aquecido (se estava Resfriado: Choque de 4 de dano)', (t, msg) => marcaTermica(t, 'Aquecido', c, msg)); });",
                 "      case 'Punho Elemental': { const gelo = !!(r.ops && /Gelo/.test(r.ops[r.opSel[0]].nome)), tp = gelo ? 'Resfriado' : 'Aquecido';\n"
                 "        linhasR.forEach(l => { if (!ini(l)) return; l.ef = l.ef.filter(e => e.k === 'dano' || e.k === 'acao'); if (l.ok && !l.ef.some(e => e.k === 'dano')) { const v = (r.aprim ? 5 : 3) + bonusDn; l.ef.unshift({ k: 'dano', v, on: true, txt: v + ' de dano' }); } if (l.ok) fx(l, (gelo ? '❄️ fica Resfriado (se estava Aquecido' : '🔥 fica Aquecido (se estava Resfriado') + ': Choque de 4 de dano)', (t, msg) => marcaTermica(t, tp, c, msg)); }); }")
        # Onda Térmica: Calor (Aquecido + empurra 2) ou Frio (2 dano, Resfriado, −2 casas)
        s = R(s, "      case 'Onda Térmica':\n        linhasR.forEach(l => { if (ini(l) && l.ok) fx(l, '❄️ fica Resfriado (se estava Aquecido: Choque de 4 de dano)', (t, msg) => marcaTermica(t, 'Resfriado', c, msg)); });",
                 "      case 'Onda Térmica': { const frio = !!(r.ops && /Frio/.test(r.ops[r.opSel[0]].nome));\n"
                 "        linhasR.forEach(l => { if (!ini(l)) return; l.ef = l.ef.filter(e => e.k === 'acao'); if (!l.ok) return;\n"
                 "          if (frio) { l.ef.unshift({ k: 'dano', v: 2 + bonusDn, on: true, txt: (2 + bonusDn) + ' de dano (frio)' });\n"
                 "            fx(l, '❄️ fica Resfriado (se estava Aquecido: Choque de 4 de dano) e perde 2 casas de deslocamento até o fim do próximo turno dele', (t, msg) => { marcaTermica(t, 'Resfriado', c, msg); if (!t.elim) { aplicarEf(t, { nome: 'Onda Térmica: Frio', autor: nm, faz: '−2 casas de deslocamento', acaba: txtFim(t), exp: fimP(t), mods: { ds: -2 } }); msg.push(CH[t.k].nome + ' −2 casas de deslocamento'); } }); }\n"
                 "          else fx(l, '🔥 fica Aquecido (se estava Resfriado: Choque de 4 de dano) e é empurrado 2 casas (+2 de dano se bater)', (t, msg) => { marcaTermica(t, 'Aquecido', c, msg); if (!t.elim && t.pos && c.pos) msg.push(...empurrar(t, c.pos, 2, { bloqueio: 2 })); }); }); }")
        # Suprema: marca escolhida (Aquecidos ou Resfriados)
        s = R(s, "          fx(l, 'fica Aquecido (+1 de dano sofrido até o fim do próximo turno de Ignifrost)', x => aplicarEf(x, { nome: 'Aquecido', termica: true, autor: nm, faz: 'sofre +1 de dano de cada ataque', acaba: txtFim(c), exp: fimP(c), mods: { dr: 1 } }));",
                 "          if (!l.ef.some(e => e.k === 'dano')) { const v = 10 + bonusDn + (quente ? 4 : 0); l.ef.unshift({ k: 'dano', v, on: true, txt: v + ' de dano' + (quente ? ' (Choque +4)' : '') }); }\n"
                 "          { const fri = !!(r.ops && /Resfri/.test(r.ops[r.opSel[0]].nome));\n"
                 "          fx(l, fri ? 'fica Resfriado (−1 de Defesa até o fim do próximo turno de Ignifrost)' : 'fica Aquecido (+1 de dano sofrido até o fim do próximo turno de Ignifrost)', x => { tirarEfs(x, e => e.termica); aplicarEf(x, { nome: fri ? 'Resfriado' : 'Aquecido', termica: true, autor: nm, faz: fri ? '−1 de Defesa' : 'sofre +1 de dano de cada ataque', acaba: txtFim(c), exp: fimP(c), mods: fri ? { df: -1 } : { dr: 1 } }); }); }")
        # Muralha: até o início do 2º turno de Ignifrost
        s = R(s, "          if (ne.tipo === 'Muralha') { if (ocupante(ne.cell)) {",
                 "          if (ne.tipo === 'Muralha' && r.nome === 'Muralha Térmica') { ne.exp = { t: 'ini', ref: refDe(c), pula: 1 }; ne.acaba = 'no início do 2º turno de ' + CH[c.k].nome + ' depois de erguida'; }\n"
                 "          if (ne.tipo === 'Muralha') { if (ocupante(ne.cell)) {")
        # VERSÕES
        s = R(s, "VERSÃO ATUAL · 03/12/2026</h3><ul>", "VERSÃO ATUAL · 03/12/2026</h3><ul>"
              "<li>🔥❄️ Ignifrost mais forte: Resfriado agora dá −1 de Defesa (não tira mais deslocamento); Punho Incandescente virou <b>Punho Elemental</b> (Fogo ou Gelo, à escolha); Onda Congelante virou <b>Onda Térmica</b> (Calor: Aquecido e empurrado 2 casas; Frio: 2 de dano, Resfriado e −2 casas); Suprema Choque Térmico causa 10 de dano, deixa todos Aquecidos ou Resfriados (à escolha) e 5 em quem ele errar; a Muralha Térmica dura até o início do 2º turno dele.</li>")
    open(f, 'w', encoding='utf-8').write(s)
    print('ok', f, {k: v for k, v in CNT.items()})
