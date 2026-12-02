# 2026-12-02 (c): Duelo sem Hipnotizado, Tô Contigo! no turno dos aliados, Cortina só barra inimigos,
# Caixão acompanha o enterrado + SE ERRAR novo, passivas (Torreta, Tocaia, Cópias, Pássaros) miram estruturas
import sys
def R(s, a, b, n=1):
    c = s.count(a)
    assert (True if n == -1 else c >= 1 if n == 0 else c == n), (c, a[:100])
    return s.replace(a, b)
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read()
    # ── Duelo Marcado: restrição de mira própria (dueloA), sem botão/efeito de Hipnotizado
    s = R(s, "hipnoA: refDe(x), duelo12a: true", "dueloA: refDe(x), duelo12a: true")
    s = R(s, "  function hipnoEf(c){", "  function miraEf(c){ const e = c && (c.efs || []).find(z => z.hipnoA || z.dueloA); if (!e) return null; const p = porRef(e.hipnoA || e.dueloA); return p && !p.elim ? e : null; }\n  function hipnoEf(c){")
    s = R(s, "{ const eh = hipnoEf(c); if (eh) return refDe(x) === eh.hipnoA && ", "{ const eh = miraEf(c); if (eh) return refDe(x) === (eh.hipnoA || eh.dueloA) && ")
    s = R(s, "temEf(c, 'juramento') || hipnoEf(c) ||", "temEf(c, 'juramento') || miraEf(c) ||")
    s = R(s, "const hpx = h.t.includes('ATAQUE') && hipnoEf(c)", "const hpx = h.t.includes('ATAQUE') && miraEf(c)")
    s = R(s, "refDe(S.times[j][i]) !== hpx.hipnoA", "refDe(S.times[j][i]) !== (hpx.hipnoA || hpx.dueloA)")
    s = R(s, "{ const c0 = ativoC(), eh = hipnoEf(c0); if (eh && modo && modo.h", "{ const c0 = ativoC(), eh = miraEf(c0); if (eh && modo && modo.h")
    s = R(s, "return x !== c0 && refDe(x) !== eh.hipnoA && (a[0] !== S.ativo[0] || ld0 === 'qualquer'); }); if (fora.length) { modo.sel = modo.sel.filter(a => !fora.includes(a)); const al = porRef(eh.hipnoA); toast('💘 Hipnotizado: só '",
             "return x !== c0 && refDe(x) !== (eh.hipnoA || eh.dueloA) && (a[0] !== S.ativo[0] || ld0 === 'qualquer'); }); if (fora.length) { modo.sel = modo.sel.filter(a => !fora.includes(a)); const al = porRef(eh.hipnoA || eh.dueloA); toast((eh.dueloA ? '⚔️ Duelo Marcado: só ' : '💘 Hipnotizado: só ')")
    s = R(s, "const ESP_FORA = ['fn', 'contra', 'cmods', 'hipnoA',", "const ESP_FORA = ['fn', 'contra', 'cmods', 'hipnoA', 'dueloA',")
    s = R(s, "['fn', 'contra', 'cmods', 'hipnoA', 'casal', 'guarda'].includes(k2)", "['fn', 'contra', 'cmods', 'hipnoA', 'dueloA', 'casal', 'guarda'].includes(k2)")
    # ── Tô Contigo! fora do turno: só no turno de um aliado do Colar
    s = R(s, "S.times[1 - j].forEach((x, xi) => { if (x.elim || kP(x) !== 'colar' || pOff(x, 'Tô Contigo!')) return; S.times[1 - j].forEach((y, yi) => {",
             "S.times[j].forEach((x, xi) => { if (x.elim || x === c || kP(x) !== 'colar' || pOff(x, 'Tô Contigo!')) return; S.times[j].forEach((y, yi) => {")
    s = R(s, "x = S.times[1 - j][xi], y = S.times[1 - j][yi];", "x = S.times[j][xi], y = S.times[j][yi];")
    s = R(s, "Pode ser usada fora do turno do Colar, gastando 1 ação do próximo turno dele.", "Pode ser usada fora do turno do Colar, no turno de um aliado, gastando 1 ação do próximo turno dele.", 0)
    # ── Cortina d'Água: só barra Projéteis e Energia dos inimigos da Sirene
    s = R(s, "ener = /Energ/.test(cat || '') && (S.est || []).some(z => z.tipo === 'Cortina');", "ener = /Energ/.test(cat || '') && (S.est || []).some(z => z.tipo === 'Cortina' && z.dono !== timeDe(c));")
    s = R(s, "if ((proj || ener) && estNa(id).some(e => e.tipo === 'Cortina')) return true;", "if ((proj || ener) && estNa(id).some(e => e.tipo === 'Cortina' && e.dono !== aj)) return true;")
    s = R(s, "Projéteis e Energia não atravessam", "Projéteis e Energia dos inimigos não atravessam", 0)
    # ── Enterrando Vivo: Caixão sempre na casa do enterrado; SE ERRAR novo
    s = R(s, "Dentro, o enterrado <strong>não se move e só pode atacar o Caixão<\\/strong>.", "Dentro, o enterrado <strong>não se move sozinho e só pode atacar o Caixão<\\/strong>; se for empurrado, puxado ou teleportado, o Caixão vai junto.")
    s = R(s, "Dentro, o enterrado <strong>não se move e só pode atacar o Caixão</strong>.", "Dentro, o enterrado <strong>não se move sozinho e só pode atacar o Caixão</strong>; se for empurrado, puxado ou teleportado, o Caixão vai junto.", -1)
    NOVO = "a terra cede embaixo do alvo: ele fica preso até a cintura, Imóvel até o fim do próximo turno dele, e sofre 4 de dano."
    s = R(s, "Quando o Caixão chega a 0, ele sai. Se errar, 6 de dano.", "Quando o Caixão chega a 0, ele sai. Se errar, " + NOVO)
    s = R(s, "<div class=\"sup-erro\"><b>SE ERRAR</b> 6 de dano.</div>", "<div class=\"sup-erro\"><b>SE ERRAR</b> A terra cede embaixo do alvo: ele fica preso até a cintura, Imóvel até o fim do próximo turno dele, e sofre 4 de dano.</div>", -1)
    s = R(s, "novoEf(t, { nome: 'Enterrado', autor: nm, faz: 'dentro do Caixão: não se move e só pode atacar o Caixão', acaba: 'quando o Caixão quebrar', exp: { t: 'man' }, mods: { imo: true }, enterrado: true, intocavel: true }); t.imo = true; }); } }); break;",
             "novoEf(t, { nome: 'Enterrado', autor: nm, faz: 'dentro do Caixão: não se move sozinho e só pode atacar o Caixão (o Caixão vai junto se ele for movido)', acaba: 'quando o Caixão quebrar', exp: { t: 'man' }, mods: { imo: true }, enterrado: true, intocavel: true }); t.imo = true; }); }\n"
             "        else { l.ef = [{ k: 'dano', v: 4 + bonusDn, on: true, txt: (4 + bonusDn) + ' de dano (a terra cedeu)' }]; fx(l, '🪦 Preso até a cintura: Imóvel até o fim do próximo turno dele', t => { aplicarEf(t, { nome: 'Preso na Cova', autor: nm, faz: 'Imóvel (preso até a cintura)', acaba: txtFim(t), exp: fimP(t), mods: { imo: true } }); }); } }); break;")
    s = R(s, "Metade do dano passa para quem está dentro (a parte ímpar fica no Caixão). Perde 1 PV no início de cada turno do enterrado.'",
             "Metade do dano passa para quem está dentro (a parte ímpar fica no Caixão). Perde 1 PV no início de cada turno do enterrado. Vai junto se o enterrado for movido.'")
    s = R(s, "  function estAcerto(z, c, apFica, apDn){",
          "  // o Caixão fica sempre na casa de quem está enterrado\n  function caixaoVarre(){ if (!S || !S.est || !S.times) return; S.est.forEach(z => { if (z.tipo !== 'Caixão' || !z.enterrado) return; const p = porRef(z.enterrado); if (p && !p.elim && p.pos && z.cell !== p.pos) z.cell = p.pos; }); }\n  function estAcerto(z, c, apFica, apDn){")
    s = R(s, "    fendaVarre();\n    transVarre();\n", "    fendaVarre();\n    caixaoVarre();\n    transVarre();\n")
    s = R(s, "  function rBoard(){", "  function rBoard(){\n    try { caixaoVarre(); } catch (_) {}")
    # ── atacarEstrutura com custo opcional (Cópias)
    s = R(s, "  function atacarEstrutura(z, pre){", "  function atacarEstrutura(z, pre, oE){")
    s = R(s, ".then(ok2 => atacarEstrutura(z, { v, ok: ok2 }));", ".then(ok2 => atacarEstrutura(z, { v, ok: ok2 }, oE));")
    s = R(s, "    mudar(() => {\n      c.gastas++;\n      if (!ok) return;\n      estAcerto(z, c, apFica, apDn);",
             "    mudar(() => {\n      if (oE && oE.copia) c.copAtk = (c.copAtk || []).concat(oE.copia); else c.gastas++;\n      if (!ok) return;\n      estAcerto(z, c, apFica, apDn);")
    # ── Cópias atacam estruturas adjacentes
    s = R(s, "const copiaAlvos = c => pecas(", "const copiaEst = c => (S.est || []).filter(z => estAtacavel(z, S.ativo[0]) && !ocupante(z.cell) && copiasLivres(c).some(y => dist(y.cell, z.cell) === 1));\n  const copiaAlvos = c => pecas(")
    s = R(s, "!copiaAlvos(c).length ? 'nenhum inimigo adjacente a uma Cópia' : '');", "!copiaAlvos(c).length && !copiaEst(c).length ? 'nenhum inimigo adjacente a uma Cópia' : '');")
    s = R(s, "copiaAlvos(c).forEach(p => out.toks.add(p.join(','))); copiasLivres(c).forEach(z => out.casas.add(z.cell)); }",
             "copiaAlvos(c).forEach(p => out.toks.add(p.join(','))); copiasLivres(c).forEach(z => out.casas.add(z.cell)); copiaEst(c).forEach(z => out.casas.add(z.cell)); }")
    s = R(s, "    if (modo.t === 'copiaAtk') {\n      if (!tok || !d0.toks.has(tok)) return true;",
             "    if (modo.t === 'copiaAtk') {\n      if (!tok && cellId) { const ze = copiaEst(c).find(y => y.cell === cellId); if (ze) { const zc = copiasLivres(c).find(y => dist(y.cell, ze.cell) === 1); modo = null; rBoard(); rPainel(); atacarEstrutura(ze, null, { copia: zc.id }); } return true; }\n      if (!tok || !d0.toks.has(tok)) return true;")
    s = R(s, "'👥 CÓPIAS ATACAM: toque num inimigo adjacente a uma Cópia livre'", "'👥 CÓPIAS ATACAM: toque num inimigo ou numa Estrutura adjacente a uma Cópia livre'")
    # ── Tiro de Tocaia: estruturas a 4+ casas entram na área (opção marcável no quadro)
    s = R(s, "c.pos && !L.length ? 'nenhum inimigo a 4 casas ou mais' : ''); }", "c.pos && !L.length && !tocaiaEst(c).length ? 'nenhum inimigo a 4 casas ou mais' : ''); }")
    s = R(s, "  const tocaiaAlvos = c => pecas(", "  const tocaiaEst = c => c.pos ? (S.est || []).filter(z => estAtacavel(z, S.ativo[0]) && !ocupante(z.cell) && dist(c.pos, z.cell) >= 4 && !(S.cen === 'fazenda' && MATO.includes(z.cell[0]))) : [];\n  const tocaiaAlvos = c => pecas(")
    s = R(s, "modo = { t: 'hab', h: H_TOCAIA, sup: false, aprim: false, alvosInfo: { tipo: 'todos', alvos: L }, sel: L }; return resolverHab(); }",
             "modo = { t: 'hab', h: H_TOCAIA, sup: false, aprim: false, alvosInfo: { tipo: 'todos', alvos: L, area: tocaiaEst(c).map(z => z.cell) }, sel: L }; return resolverHab(); }")
    # ── Torreta: o Bigorna escolhe se ela mira personagens ou Estruturas
    s = R(s, "      const alv = S.times[1 - j].filter(x => !x.elim && x.pos && !temEf(x, 'intocavel') && dist(z.cell, x.pos) <= 3).sort((a, b) => dist(z.cell, a.pos) - dist(z.cell, b.pos) || a.pv - b.pv)[0];\n      if (!alv) return;",
             "      const ze = c.torEst ? (S.est || []).filter(y => y !== z && estAtacavel(y, j) && !ocupante(y.cell) && dist(z.cell, y.cell) <= 3 && defEst(y, 2) !== null).sort((a, b) => dist(z.cell, a.cell) - dist(z.cell, b.cell))[0] : null;\n"
             "      if (ze) { const n = Math.max(1, aptE(c, 2) + mod(c, 'dd') + dadosCen(c, 2)), v = rolarD10(n), def = defEst(ze, 2), ok = Math.max(...v) >= def, dn = 2 + mod(c, 'dn'), apFica = ze.tipo === 'Aparato' && dn < 5;\n"
             "        regAuto({ q: c, t: 'Torreta (' + z.cell + ') em ' + ze.tipo, apt: 2, d: v, al: [{ nome: ze.tipo + ' (' + ze.cell + ')', def, ok }], sim: 'atingiu', nao: 'errou' });\n"
             "        const t3 = '🔫 Torreta (' + z.cell + ') no ' + ze.tipo + ' em ' + ze.cell + ' [' + v.join(',') + ' vs ' + def + ']: ' + (ok ? (apFica ? 'o Aparato aguentou' : 'atingido') : 'errou'); if (ok) estAcerto(ze, c, apFica, dn); msgs.push(t3); evento(t3); return; }\n"
             "      const alv = S.times[1 - j].filter(x => !x.elim && x.pos && !temEf(x, 'intocavel') && dist(z.cell, x.pos) <= 3).sort((a, b) => dist(z.cell, a.pos) - dist(z.cell, b.pos) || a.pv - b.pv)[0];\n      if (!alv) return;")
    s = R(s, "    let h = ''; const j = timeDe(c), tk = tk12(), r = restam(c);\n",
             "    let h = ''; const j = timeDe(c), tk = tk12(), r = restam(c);\n"
             "    if (kP(c) === 'bigorna' && (S.est || []).some(z => z.tipo === 'Torreta' && z.autor === refDe(c) && z.cell)) h += btn('data-pasv=\"n12tor\"', '🔫', 'TORRETA MIRA: ' + (c.torEst ? 'ESTRUTURAS' : 'PERSONAGENS'), 'sem ação · toque para trocar · ' + (c.torEst ? 'atira na Estrutura inimiga mais perto (se não houver, no inimigo)' : 'atira no inimigo mais perto'), '', c.torEst ? ' on' : '');\n")
    s = R(s, "    if (v === 'n12hid') {", "    if (v === 'n12tor') return mudar(() => { c.torEst = !c.torEst; }, '🔫 Torreta de ' + nm + ' agora mira ' + (c.torEst ? 'personagens' : 'Estruturas') + '.');\n    if (v === 'n12hid') {")
    # ── Bico de Aço: cada Pássaro pode escolher uma Estrutura inimiga
    s = R(s, "  function bicoAvanca(){\n    const b = modo.bico;\n    while (b.i < b.fila.length) {\n      const ops = bicoOps(b.fila[b.i]);\n      if (ops.length > 1) {",
             "  const bicoEst = () => (S.est || []).filter(z => estAtacavel(z, S.ativo[0]) && !ocupante(z.cell));\n"
             "  function bicoAvanca(){\n    const b = modo.bico;\n    while (b.i < b.fila.length) {\n      const ops = bicoOps(b.fila[b.i]); b.estOps = bicoEst().filter(z => !(b.est || []).includes(z.id)).map(z => z.cell);\n      if (ops.length > 1 || b.estOps.length) {")
    s = R(s, "    modo.sel = Object.keys(b.cont).map(r => r.split(',').map(Number));\n    if (!modo.sel.length) {",
             "    modo.sel = Object.keys(b.cont).map(r => r.split(',').map(Number)); modo.estIds = (b.est || []).slice();\n    if (!modo.sel.length && !modo.estIds.length) {")
    s = R(s, "if (a.tipo === 'bico' && modo.bico && modo.bico.ops) { modo.bico.ops.forEach(r => out.toks.add(r)); out.casas.add(modo.bico.fila[modo.bico.i]); }",
             "if (a.tipo === 'bico' && modo.bico && modo.bico.ops) { modo.bico.ops.forEach(r => out.toks.add(r)); out.casas.add(modo.bico.fila[modo.bico.i]); (modo.bico.estOps || []).forEach(id => out.casas.add(id)); }")
    s = R(s, "if (a.tipo === 'bico') { const b = modo.bico; if (!tok || !b.ops || !b.ops.includes(tok)) return true;",
             "if (a.tipo === 'bico') { const b = modo.bico; if (!tok && cellId && b.ops && (b.estOps || []).includes(cellId)) { const ze = bicoEst().find(y => y.cell === cellId); if (ze) { b.est = (b.est || []).concat(ze.id); b.i++; b.ops = null; bicoAvanca(); } return true; } if (!tok || !b.ops || !b.ops.includes(tok)) return true;")
    s = R(s, "(m.aprim ? 'escolha o alvo dele' : 'empate, escolha qual inimigo mais próximo ele ataca')",
             "(m.aprim ? 'escolha o alvo dele' : 'escolha o inimigo mais próximo') + (m.bico.estOps && m.bico.estOps.length ? ' ou uma Estrutura marcada' : '')")
    s = R(s, "const zs = (S.est || []).filter(z => estAtacavel(z, aj) && (m.estAlvo ? z.id === m.estAlvo : area && area.includes(z.cell) && !ocupante(z.cell)));",
             "const zs = (S.est || []).filter(z => estAtacavel(z, aj) && ((m.estIds || []).includes(z.id) || (m.estAlvo ? z.id === m.estAlvo : area && area.includes(z.cell) && !ocupante(z.cell))));")
    open(f, 'w', encoding='utf-8').write(s); print('ok c', f)
