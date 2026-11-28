# 2026-11-28 (c2): ajustes depois do teste no navegador das curas dos Apoiadores.
# O app já lê "recupera X PV" do texto (Contraprova, Manipulando Emoções); a cura28 só faz o que o texto não cobre.
P = '/mnt/project-files/versus/'
R = [
 ("    if (h.n === 'Manipulando Emoções') linhasR.forEach(l => { if (!ali(l)) return; l.ef.push(supFx('💗 recupera 3 PV e perde a Penalidade mais recente', (t, msg) => { const v = cura12(t, 3, c), p = tirarPenRecente(t); msg.push('💗 ' + CH[t.k].nome + ' +' + v + ' PV' + (p ? ', tirou ' + p : '')); })); });\n",
  "    if (h.n === 'Manipulando Emoções') linhasR.forEach(l => { if (!ali(l)) return; l.ef.push(supFx('💗 perde a Penalidade mais recente', (t, msg) => { const p = tirarPenRecente(t); msg.push('💗 ' + CH[t.k].nome + (p ? ' perdeu ' + p : ' não tinha Penalidade')); })); });\n", True),
 ("    if (h.n === 'Contraprova') linhasR.forEach(l => { if (!ali(l)) return; l.ef.push(supFx('🔮 a ferida é menor do que parecia: recupera 4 PV', (t, msg) => { const v = cura12(t, 4, c); msg.push('🔮 ' + CH[t.k].nome + ' +' + v + ' PV'); })); });\n", "", True),
 ("'Marca Temporal', 'Contraprova'].concat(NOV6, NOV12).includes(h.n)) ajustaSup(", "'Marca Temporal', 'Contraprova', 'Manipulando Emoções', 'Mão Leve'].concat(NOV6, NOV12).includes(h.n)) ajustaSup(", False),
]
app = open(P + 'Versus_Jogo.html', encoding='utf-8').read(); js = open(P + 'contracapas/build/js_1127.js', encoding='utf-8').read()
for a, b, nj in R:
    assert app.count(a) == 1, a[:60]; app = app.replace(a, b)
    if nj: assert js.count(a) == 1, a[:60]; js = js.replace(a, b)
open(P + 'Versus_Jogo.html', 'w', encoding='utf-8').write(app); open(P + 'contracapas/build/js_1127.js', 'w', encoding='utf-8').write(js); print('ok')
