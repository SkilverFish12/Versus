# 2026-12-02 (d): tocar no selo de Estrutura sob um personagem mira o personagem; Caixão alvo de habilidades/áreas/passivas
# com dano dividido; Corrente Gélida desenhada como chão (não parece obstáculo)
import sys
def R(s, a, b, n=1):
    c = s.count(a); assert c == n, (c, a[:100]); return s.replace(a, b)
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read()
    s = R(s, "      if (t && t.closest('svg')) { const [tj, ti] = t.dataset.tok.split(',').map(Number); cellId = S.times[tj][ti].pos; }\n      cliqueModo(cellId, t ? t.dataset.tok : null); return;",
             "      if (t && t.closest('svg')) { const [tj, ti] = t.dataset.tok.split(',').map(Number); cellId = S.times[tj][ti].pos; }\n      const ocS = !t && es && cellId ? ocupante(cellId) : null;\n      cliqueModo(cellId, t ? t.dataset.tok : ocS ? ocS.join(',') : null); return;")
    s = R(s, "      if (!tok && cellId) { const z = estBasico(ativoC()).find(y => y.cell === cellId); if (z) { modo = null; rBoard(); rPainel(); atacarEstrutura(z); } return true; }",
             "      if (cellId && (!tok || !d0.toks.has(tok))) { const z = estBasico(ativoC()).find(y => y.cell === cellId); if (z) { modo = null; rBoard(); rPainel(); atacarEstrutura(z); } return true; }")
    s = R(s, "if (a.tipo === 'peca' && !tok && cellId && (a.estCasas || []).includes(cellId))", "if (a.tipo === 'peca' && (!tok || !d0.toks.has(tok)) && cellId && (a.estCasas || []).includes(cellId))")
    s = R(s, "      if (!tok && cellId) { const ze = copiaEst(c)", "      if (cellId && (!tok || !d0.toks.has(tok))) { const ze = copiaEst(c)")
    s = R(s, "if (!tok && cellId && b.ops && (b.estOps || []).includes(cellId))", "if (cellId && (!tok || !b.ops.includes(tok)) && b.ops && (b.estOps || []).includes(cellId))")
    # Caixão (com o enterrado em cima) também conta
    L = 'livreZ(z)'
    s = R(s, "estAtacavel(z, aj) && !ocupante(z.cell) && (!temPos", "estAtacavel(z, aj) && livreZ(z) && (!temPos")
    s = R(s, "area && area.includes(z.cell) && !ocupante(z.cell)", "area && area.includes(z.cell) && livreZ(z)")
    s = R(s, "estAtacavel(z, S.ativo[0]) && !ocupante(z.cell) && copiasLivres", "estAtacavel(z, S.ativo[0]) && livreZ(z) && copiasLivres")
    s = R(s, "estAtacavel(z, S.ativo[0]) && !ocupante(z.cell) && dist(c.pos, z.cell) >= 4", "estAtacavel(z, S.ativo[0]) && livreZ(z) && dist(c.pos, z.cell) >= 4")
    s = R(s, "estAtacavel(z, S.ativo[0]) && !ocupante(z.cell));", "estAtacavel(z, S.ativo[0]) && livreZ(z));")
    s = R(s, "estAtacavel(y, j) && !ocupante(y.cell)", "estAtacavel(y, j) && livreZ(y)")
    s = R(s, "a.area.includes(z.cell) && !ocupante(z.cell)) out.casas.add(z.cell)", "a.area.includes(z.cell) && livreZ(z)) out.casas.add(z.cell)")
    s = R(s, "  // o Caixão fica sempre na casa de quem está enterrado\n",
             "  const livreZ = z => z.tipo === 'Caixão' || !ocupante(z.cell);\n  // o Caixão fica sempre na casa de quem está enterrado\n")
    s = R(s, "  function estAcerto(z, c, apFica, apDn){\n",
             "  function estAcerto(z, c, apFica, apDn){\n"
             "      if (z.tipo === 'Caixão') { const dn = Math.max(1, apDn || 2), fica = Math.ceil(dn / 2), passa = dn - fica, t = porRef(z.enterrado); z.pv = Math.max(0, (z.pv || 0) - fica); z.info = 'Caixão com ' + z.pv + ' PV e Defesa 7. Metade do dano passa para quem está dentro.';\n"
             "        let tx = '⚰️ Caixão em ' + z.cell + ': −' + fica + ' PV (fica com ' + z.pv + ')'; if (t && !t.elim && passa) { const q = sofrerDano(t, passa, { desvio: true }); tx += '; ' + CH[t.k].nome + ' sofre ' + q.real; } evento(tx); if (z.pv <= 0) { sairCaixao(z); evento('⚰️ O Caixão quebrou!'); } return; }\n"
             "      if (z.tipo === 'Cabeça') { const s2 = porRef(z.autor); if (s2) fimDoadora(s2, z.cell, true); return; }\n")
    # dano da habilidade na Estrutura: usa o dano da ficha ou 2 por acerto (Seis Tiros 3, teto 12)
    s = R(s, "        const apFica = z.tipo === 'Aparato' && dn < 5;\n        extras.push(supFx('🎯 ' + nomeZ + ': atingido' + (apFica ? ', mas o Aparato aguenta (' + dn + ' de dano; precisa de 5)' : z.tipo === 'Retrato' && (z.hits || 1) > 1 ? ' (racha, falta 1 acerto)' : ', se desfaz'), msg => { const z2 = (S.est || []).find(y => y.id === z.id); if (!z2) return; estAcerto(z2, c, apFica, dn);",
             "        const hz = h.x < 0 ? 1 : (r.dados || []).filter(x => x >= def).length, dnZ = dn || Math.min(12, hz * (h.n === 'Seis Tiros' ? 3 : 2)), apFica = z.tipo === 'Aparato' && dnZ < 5;\n        extras.push(supFx('🎯 ' + nomeZ + ': atingido' + (z.tipo === 'Caixão' ? ': ' + dnZ + ' de dano (metade passa para quem está dentro)' : z.tipo === 'Cabeça' ? ': a Doadora Universal acaba' : apFica ? ', mas o Aparato aguenta (' + dnZ + ' de dano; precisa de 5)' : z.tipo === 'Retrato' && (z.hits || 1) > 1 ? ' (racha, falta 1 acerto)' : ', se desfaz'), msg => { const z2 = (S.est || []).find(y => y.id === z.id); if (!z2) return; estAcerto(z2, c, apFica, dnZ);")
    # Corrente Gélida desenhada como chão
    s = R(s, "toks += '<g class=\"es j' + e.dono + (estSel === e.id ? ' sel' : '') + '\" data-est=\"' + e.id + '\" transform=\"translate(' + (p.x + off)",
             "toks += '<g class=\"es j' + e.dono + (e.tipo === 'Corrente' ? ' chao' : '') + (estSel === e.id ? ' sel' : '') + '\" data-est=\"' + e.id + '\" transform=\"translate(' + (p.x + off)")
    s = R(s, ".es polygon{fill:#fff; stroke-width:3; filter:drop-shadow(1px 2px 0 rgba(0,0,0,.6))}",
             ".es polygon{fill:#fff; stroke-width:3; filter:drop-shadow(1px 2px 0 rgba(0,0,0,.6))}\n#ptBoard .es.chao polygon{fill:rgba(120,200,255,.35); stroke-width:1.5; stroke-dasharray:3 3; filter:none}\n#ptBoard .es.chao text{opacity:.75}")
    open(f, 'w', encoding='utf-8').write(s); print('ok d', f)
