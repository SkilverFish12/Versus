# 2026-12-02: Duelo Marcado/Segunda Opinião/Intervalo com escolha única; Estruturas viram alvos (sem botão ATACAR ESTRUTURA)
import sys
def R(s, a, b, n=1):
    c = s.count(a)
    assert c == n, (c, a[:90])
    return s.replace(a, b)
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read()
    # 1) escolhas únicas nas linhas (l.ef usa grp/esc, não grpEx)
    s = R(s, "l.ef.push({ k: 'fn', grpEx: 'duelo', on: q === 0,", "l.ef.push({ k: 'fn', esc: true, grp: 'duelo', on: q === 0,")
    s = R(s, "l.ef.push({ k: 'fn', on: q === 0, grpEx: 'sop',", "l.ef.push({ k: 'fn', on: q === 0, esc: true, grp: 'sop',")
    s = R(s, "l.ef.push({ k: 'fn', grpEx: 'intervalo', on: !l.ef.length,", "l.ef.push({ k: 'fn', esc: true, grp: 'intervalo', on: !l.ef.length,")
    # 2) alcance do Ataque Básico compartilhado
    a0 = "  function alvoBasico(c, j, x){\n    const aj = S.ativo[0], alc = "
    i = s.index(a0); k = s.index(", alcN2 = nevoaAtiva() ? Math.min(2, alc) : alc;\n", i)
    expr = s[i + len(a0):k]
    s = s[:i] + "  const alcBas = c => { const alc = " + expr + "; return nevoaAtiva() ? Math.min(2, alc) : alc; };\n  function alvoBasico(c, j, x){\n    const aj = S.ativo[0], alcN2 = alcBas(c);\n" + s[k + len(", alcN2 = nevoaAtiva() ? Math.min(2, alc) : alc;\n"):]
    s = R(s, "const aj = S.ativo[0], alc = kP(c) === 'cupido' ? 3 : kP(c) === 'espreitador' ? 99 : 1;\n    return (S.est || []).filter(",
             "const aj = S.ativo[0], alc = alcBas(c);\n    return (S.est || []).filter(")
    s = R(s, "  function defEst(z, apt){",
          "  // Estruturas que o Ataque Básico pode mirar agora (tocar na casa, como num personagem)\n"
          "  const estBasico = c => (temEf(c, 'banido') || temEf(c, 'besta12') || temEf(c, 'juramento') || hipnoEf(c) || (pazAtiva() && !temEf(c, 'enterrado'))) ? [] : estAtacaveis(c).filter(z => z.tipo === 'Caixão' || !ocupante(z.cell));\n"
          "  function defEst(z, apt){")
    # 3) botão ATACAR ESTRUTURA sai; Ataque Básico libera com estrutura no alcance
    s = R(s, "    if (estAtacaveis(c, true).length) h += btn('data-ac=\"atkest\"', '🎯', 'ATACAR ESTRUTURA', '1 ação · Ataque Básico num Galho, Pássaro, Ilusão, Retrato, Cópia ou Aparato', r < 1 ? 'sem ações' : !estAtacaveis(c).length ? 'nenhuma estrutura ao alcance' : '');\n", "")
    s = R(s, "temEf(c, 'enterrado') ? 'Enterrado: use ATACAR ESTRUTURA no Caixão' : pazAtiva() && !(kP(c) === 'cupido' && enem.length) ? 'Eu Vim em Paz' : temEf(c, 'juramento') ? 'Promessa não age' : (c.pos && !enem.length) ? 'nenhum alvo ao alcance' : '');",
             "temEf(c, 'enterrado') ? (estBasico(c).length ? '' : 'Enterrado: ataque o Caixão') : pazAtiva() && !(kP(c) === 'cupido' && enem.length) ? 'Eu Vim em Paz' : temEf(c, 'juramento') ? 'Promessa não age' : (c.pos && !enem.length && !estBasico(c).length) ? 'nenhum alvo ao alcance' : '');")
    s = R(s, "    if (modo.t === 'basico') pecas((j, i, x) => alvoBasico(c, j, x)).forEach(p => out.toks.add(p.join(',')));\n",
             "    if (modo.t === 'basico') { pecas((j, i, x) => alvoBasico(c, j, x)).forEach(p => out.toks.add(p.join(','))); estBasico(c).forEach(z => out.casas.add(z.cell)); }\n")
    s = R(s, "    if (modo.t === 'basico') {\n      if (!tok || !d0.toks.has(tok)) return true;",
             "    if (modo.t === 'basico') {\n      if (!tok && cellId) { const z = estBasico(ativoC()).find(y => y.cell === cellId); if (z) { modo = null; rBoard(); rPainel(); atacarEstrutura(z); } return true; }\n      if (!tok || !d0.toks.has(tok)) return true;")
    s = R(s, "modo.t === 'basico' ? '👊 ATAQUE BÁSICO: toque num inimigo ' + (c && c.compr ? 'em linha reta a até 3 casas (Compressão Atômica)' : 'adjacente') :",
             "modo.t === 'basico' ? '👊 ATAQUE BÁSICO: toque num inimigo ' + (c && c.compr ? 'em linha reta a até 3 casas (Compressão Atômica)' : 'adjacente') + (c && estBasico(c).length ? ' ou numa Estrutura marcada' : '') :")
    s = R(s, "return 'Enterrado: só pode atacar o Caixão (botão ATACAR ESTRUTURA)';", "return 'Enterrado: só pode atacar o Caixão (Ataque Básico)';")
    # 4) habilidades: estrutura conta como alvo (libera o botão, respeita Duelo/Hipnose), áreas mostram as estruturas
    s = R(s, "const estC = h0.t.includes('ATAQUE') && ld !== 'aliado' ? (S.est",
             "const estC = h0.t.includes('ATAQUE') && ld !== 'aliado' && !hpx && !(c.pos && pazAtiva()) ? (S.est")
    s = R(s, "    if (c.pos && a.tipo === 'peca' && !a.alvos.length) return h.n ===",
             "    if (c.pos && a.tipo === 'peca' && !a.alvos.length && !(a.estCasas || []).length) return h.n ===")
    s = R(s, "if (a.tipo === 'peca') (a.estCasas || []).forEach(id => out.casas.add(id)); }",
             "if (a.tipo === 'peca') (a.estCasas || []).forEach(id => out.casas.add(id)); if (a.tipo === 'todos' && a.area && modo.h.t.includes('ATAQUE') && lado(modo.h) !== 'aliado') (S.est || []).forEach(z => { if (estAtacavel(z, S.ativo[0]) && a.area.includes(z.cell) && !ocupante(z.cell)) out.casas.add(z.cell); }); }")
    # 5) textos do livro
    s = R(s, "Estruturas com corpo (Galho, Pássaro, Ilusão, Cópia e outras) podem ser atacadas com Ataque Básico ou habilidade. Quando dá, aparece o botão <b>ATACAR ESTRUTURA</b> no painel. Elas se desfazem com 1 acerto.",
             "Estruturas com corpo (Galho, Pássaro, Ilusão, Cópia e outras) são alvos como os personagens: no Ataque Básico ou numa habilidade de Ataque, toque na casa da Estrutura marcada. Áreas (Raio, Linha, Todo) também as atingem. Elas se desfazem com 1 acerto.")
    assert 'ATACAR ESTRUTURA' not in s.replace("modo.t === 'atkEst' ? '🎯 ATACAR ESTRUTURA", ''), 'sobrou'
    open(f, 'w', encoding='utf-8').write(s)
    print('ok', f)

# 2026-12-02 (b): Coveiro
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read()
    # Enterrando Vivo: "Se errar, 6 de dano." entra no SE ERRAR automático
    s = R(s, "/(?:não acertar sofrem|Se errar, o alvo sofre) (\\d+) de dano/.exec(limpo(h.d))",
             "/(?:não acertar sofrem|Se errar, o alvo sofre|Se errar,) (\\d+) de dano/.exec(limpo(h.d))")
    # Seis Tiros: mostra os dados extras dos 10 e conta no total de acertos
    s = R(s, ".join('') + '</div>' : '') : '';",
             ".join('') + '</div>' : '') + (r.seis ? Object.values(r.seis).filter(a => a && a.length).slice(0, 1).map(ex => '<p class=\"rs-etp2\">💥 CADA 10 ROLOU MAIS UM DADO</p><div class=\"dd-dados dd-x\">' + ex.map((x, n) => '<i style=\"animation-delay:' + (400 + n * 120) + 'ms\" class=\"' + (defL !== null ? (x >= defL ? 'hit' : 'miss') : 'miss') + '\">' + x + '</i>').join('') + '</div>').join('') : '') : '';")
    s = R(s, "const hits = rolou ? r.dados.concat(r.dadosX && r.xAlvo && r.xAlvo[a.join(',')] ? r.dadosX.slice(0, r.xAlvo[a.join(',')]) : [])",
             "const hits = rolou ? r.dados.concat(r.dadosX && r.xAlvo && r.xAlvo[a.join(',')] ? r.dadosX.slice(0, r.xAlvo[a.join(',')]) : []).concat(r.seis ? r.seis[r.dados.join(',') + '|' + a.join(',')] || [] : [])")
    open(f, 'w', encoding='utf-8').write(s)
    print('ok b', f)
