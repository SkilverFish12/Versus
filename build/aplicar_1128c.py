# 2026-11-28: todo Apoiador cura (aprovado pelo Derec: "Pode aplicar e testar").
# Sonhadora, Betterfly, Golpista, Assobio, Saltadora, Ninguém, Axioma, Fuzuê e Superior ganham cura numa habilidade que já têm.
import json, shutil, os
P = '/mnt/project-files/versus/'
BK = P + 'backups_2026-11-05/antes_1128c/'
os.makedirs(BK, exist_ok=True)
for f in ('Versus_Jogo.html', 'Versus_Manual_1a_Edicao.html', 'contracapas/build/js_1127.js'):
    shutil.copy(P + f, BK + os.path.basename(f))
J = lambda x: json.dumps(x, ensure_ascii=False)[1:-1].replace('</', '<\\/')
TXT = [
 ('Se o alvo não tiver nenhuma Penalidade, custa só <strong>1 ação</strong>.',
  'Em um <strong>aliado</strong> (sem teste): ele cochila por um segundo e acorda como se tivesse dormido a noite inteira, recuperando <strong>4 PV</strong>, sem perder ação. Se o alvo não tiver nenhuma Penalidade, custa só <strong>1 ação</strong>.'),
 ('e Betterfly tem <strong>+1 dado</strong> em todos os testes contra ele.',
  'e Betterfly tem <strong>+1 dado</strong> em todos os testes contra ele. As escamas devolvem a quem ataca o que o alvo perde: Betterfly e os aliados recuperam <strong>2 PV</strong> quando acertam um ataque num inimigo Marcado (uma vez por turno de cada um).'),
 ('tem +1 dado no teste. O efeito some no início do próximo turno do Golpista.',
  'tem +1 dado no teste. Se acertar, o Golpista também furta o fôlego do alvo e repassa: quem do time dele estiver mais ferido a até 3 casas (pode ser ele mesmo) recupera <strong>3 PV</strong>. O efeito some no início do próximo turno do Golpista.'),
 ('e um Pássaro só é atingido quando ele mesmo for o alvo.',
  'e um Pássaro só é atingido quando ele mesmo for o alvo. Se o Pássaro pousar ao lado de um aliado, ele traz ervas no bico: o aliado mais ferido ao lado dele recupera <strong>3 PV</strong> (uma vez por turno).'),
 ('Nada impede o salto: funciona mesmo',
  'Quando teleporta um aliado, o espaço se dobra em volta dele e fecha as feridas: o aliado recupera <strong>3 PV</strong>. Nada impede o salto: funciona mesmo'),
 ('Ninguém acalma um aliado por dentro. Ele recebe <strong>+1 ação</strong> no próximo turno.',
  'Ninguém acalma um aliado por dentro. Ele recebe <strong>+1 ação</strong> no próximo turno, e a calma chega ao corpo: recupera <strong>3 PV</strong> e perde a Penalidade mais recente.'),
 ('ele pode <strong>rerrolar 1 dado que não passou</strong>.',
  'ele pode <strong>rerrolar 1 dado que não passou</strong> e, vendo que a ferida é menor do que parecia, recupera <strong>4 PV</strong>.'),
 ('O alvo não é obrigado a obedecer, mas se desobedecer sofre <strong>5 de dano</strong>.',
  'O alvo não é obrigado a obedecer, mas se desobedecer sofre <strong>5 de dano</strong>, e a bagunça faz o time do Fuzuê rir: quem do time dele estiver mais ferido a até 3 casas do Fuzuê (pode ser ele) recupera <strong>2 PV</strong>.'),
 ('<br>• No início de cada turno do Superior, a casa de Domínio mais antiga some.',
  '<br>• Aliados que começarem o turno numa casa de Domínio sentem o peso do mundo sair das costas e recuperam <strong>2 PV</strong>.<br>• No início de cada turno do Superior, a casa de Domínio mais antiga some.'),
]
BLOCO = r"""
  // ═════════ 2026-11-28 (c): todo Apoiador cura ═════════
  LADO_QQ.push('Sono Instantâneo');
  const turnoTk = () => S.tk + '|' + S.rodada + '|' + (S.ativo || []).join(',');
  function maisFerido(c, rng, de){ const o = de || c.pos; if (!o) return null;
    return S.times[timeDe(c)].filter(x => !x.elim && x.pos && dist(x.pos, o) <= rng && x.max - x.pv > 0).sort((a, b) => (b.max - b.pv) - (a.max - a.pv))[0] || null; }
  function tirarPenRecente(x){ const ps = (x.efs || []).filter(ehPen); if (ps.length) { const pe = ps[ps.length - 1]; tirarEfs(x, z => z === pe); return pe.nome; }
    if (x.dcn) { x.dcn = 0; x.dcv = 0; return 'Dano Contínuo'; } if (x.imo && !(x.efs || []).some(z => z.mods && z.mods.imo)) { x.imo = false; return 'Imóvel'; } return ''; }
  function cura28(h, r, c, aj, linhasR, extras, ini, T, nm){
    const ali = l => !ini(l);
    if (h.n === 'Sono Instantâneo') linhasR.forEach(l => { if (!ali(l)) return; l.ef = [supFx('😴 cochilo: recupera 4 PV, sem perder ação', (t, msg) => { const v = cura12(t, 4, c); msg.push('😴 ' + CH[t.k].nome + ' cochilou: +' + v + ' PV'); })]; });
    if (h.n === 'Manipulando Emoções') linhasR.forEach(l => { if (!ali(l)) return; l.ef.push(supFx('💗 recupera 3 PV e perde a Penalidade mais recente', (t, msg) => { const v = cura12(t, 3, c), p = tirarPenRecente(t); msg.push('💗 ' + CH[t.k].nome + ' +' + v + ' PV' + (p ? ', tirou ' + p : '')); })); });
    if (h.n === 'Contraprova') linhasR.forEach(l => { if (!ali(l)) return; l.ef.push(supFx('🔮 a ferida é menor do que parecia: recupera 4 PV', (t, msg) => { const v = cura12(t, 4, c); msg.push('🔮 ' + CH[t.k].nome + ' +' + v + ' PV'); })); });
    if (h.n === 'Mão Leve' && linhasR.some(l => ini(l) && l.ok)) extras.push(supFx('🫴 Fôlego furtado: quem do time estiver mais ferido a até 3 casas de ' + nm + ' recupera 3 PV', msg => { const y = maisFerido(c, 3); if (!y) { msg.push('🫴 ninguém ferido por perto'); return; } const v = cura12(y, 3, c); msg.push('🫴 ' + CH[y.k].nome + ' +' + v + ' PV (fôlego furtado)'); }));
  }
  // Assobio: Pássaro que pousa ao lado de um aliado traz ervas (1x por turno)
  function passaroCura(z, msg){
    if (!z || !z.cell) return; const turno = turnoTk(); S.passCura = S.passCura || {};
    if (S.passCura[z.dono] === turno) return;
    const L = S.times[z.dono].filter(x => !x.elim && x.pos && dist(x.pos, z.cell) === 1 && x.max - x.pv > 0).sort((a, b) => (b.max - b.pv) - (a.max - a.pv));
    if (!L.length) return; S.passCura[z.dono] = turno; const v = cura12(L[0], 3);
    const t = '🐦 O Pássaro trouxe ervas no bico: ' + CH[L[0].k].nome + ' +' + v + ' PV'; if (msg) msg.push(t); else { log(t + '.'); evento(t); }
  }
"""
JSREP = [  # (antigo, novo, também no js_1127.js?)
 ("if (q.real > 0 && !o.zona && S.ativo) { const a = ativoC(); if (a && kP(a) === 'selvagem'",
  "if (q.real > 0 && o.ataque && !o.zona && S.ativo) { const a = o.atk || ativoC(); if (a && !a.elim && timeDe(a) !== timeDe(t) && marcadoPor(t) && a.bfTk !== turnoTk() && S.times[timeDe(a)].some(b => kP(b) === 'betterfly' && !b.elim)) { a.bfTk = turnoTk(); const cv = cura12(a, 2); if (cv) { log('🦋 Pó de Escamas: ' + CH[a.k].nome + ' acertou um Marcado e recuperou ' + cv + ' PV.'); evento('🦋 ' + CH[a.k].nome + ' +' + cv + ' PV (Marcado)'); } } }\n    if (q.real > 0 && !o.zona && S.ativo) { const a = ativoC(); if (a && kP(a) === 'selvagem'", True),
 ("evento('🎪 ' + CH[c.k].nome + ' desobedeceu o Fuzuê: −' + q.real + ' PV'); }",
  "evento('🎪 ' + CH[c.k].nome + ' desobedeceu o Fuzuê: −' + q.real + ' PV'); if (f && !f.elim && f.pos) { const y = maisFerido(f, 3); if (y) { const v = cura12(y, 2, f); log('🎪 A bagunça faz o time rir: ' + CH[y.k].nome + ' +' + v + ' PV.'); evento('🎪 ' + CH[y.k].nome + ' +' + v + ' PV (risada)'); } } }", True),
 ("if (c.pos && estDe('Cortina', j).some(z => dist(z.cell, c.pos) === 1)) { const cv = cura12(c, 2); if (cv) o.push('💧 Cortina d’Água: +' + cv + ' PV'); }",
  "if (c.pos && estDe('Cortina', j).some(z => dist(z.cell, c.pos) === 1)) { const cv = cura12(c, 2); if (cv) o.push('💧 Cortina d’Água: +' + cv + ' PV'); }\n    // Domínio do Superior: aliado que começa o turno nele recupera 2\n    if (c.pos && estDe('Domínio', j).some(z => z.cell === c.pos)) { const cv = cura12(c, 2); if (cv) o.push('🌌 Domínio: o peso sai das costas, +' + cv + ' PV'); }", True),
 ("S.est.push(ne); if (tipo === 'Domínio') limitarDominio(dono); if (tipo === 'Pássaro') limitarPassaros(dono); }",
  "S.est.push(ne); if (tipo === 'Domínio') limitarDominio(dono); if (tipo === 'Pássaro') { limitarPassaros(dono); passaroCura(ne); } }", False),
 ("if (ne.tipo === 'Pássaro') { const sai = limitarPassaros(ne.dono); if (sai.length) msg.push('o Pássaro de ' + sai.join(', ') + ' foi reposicionado'); }",
  "if (ne.tipo === 'Pássaro') { const sai = limitarPassaros(ne.dono); if (sai.length) msg.push('o Pássaro de ' + sai.join(', ') + ' foi reposicionado'); passaroCura(ne, msg); }", False),
 ("msg => { if (ocupante(dest) || !livre(dest)) return; moverPeca(x, dest); msg.push(CH[x.k].nome + ' saltou para ' + dest); }",
  "msg => { if (ocupante(dest) || !livre(dest)) return; moverPeca(x, dest); msg.push(CH[x.k].nome + ' saltou para ' + dest); if (x !== c) { const v = cura12(x, 3, c); msg.push('🌀 o espaço fechou as feridas: +' + v + ' PV'); } }", False),
 ("return l.alvo[0] !== aj && !temPen(t0); })) { c.gastas = Math.max(0, c.gastas - 1);",
  "return !temPen(t0); })) { c.gastas = Math.max(0, c.gastas - 1);", False),
 ("if (NOV12.includes(h.n)) ajusta12(h, r, c, ch, aj, alvos, linhasR, extras, bonusDn, { T, ini, nm, cref, iniT, txtIni, fimP, txtFim, rod, txtRod, sem, fx });",
  "if (NOV12.includes(h.n)) ajusta12(h, r, c, ch, aj, alvos, linhasR, extras, bonusDn, { T, ini, nm, cref, iniT, txtIni, fimP, txtFim, rod, txtRod, sem, fx });\n    cura28(h, r, c, aj, linhasR, extras, ini, T, nm);", False),
]
ANC = '  // ═════════ 2026-11-28: Cromo'
app = open(P + 'Versus_Jogo.html', encoding='utf-8').read(); man = open(P + 'Versus_Manual_1a_Edicao.html', encoding='utf-8').read(); js = open(P + 'contracapas/build/js_1127.js', encoding='utf-8').read()
assert 'todo Apoiador cura' not in app
for a, b in TXT:
    if J(a) == a:
        n = app.count(a); assert n == 2, ('DATA+ficha', a[:50], n); app = app.replace(a, '\x00')
        app = app.replace('\x00', b, 1).replace('\x00', J(b))   # 1º = ficha (vem antes), 2º = DATA
    else:
        n = app.count(J(a)); assert n == 1, ('DATA', a[:50], n); app = app.replace(J(a), J(b))
        n = app.count(a); assert n == 1, ('ficha app', a[:50], n); app = app.replace(a, b)
    n = man.count(a); assert n == 1, ('ficha man', a[:50], n); man = man.replace(a, b)
for a, b, nojs in JSREP:
    assert app.count(a) == 1, ('js app', a[:60]); app = app.replace(a, b)
    if nojs: assert js.count(a) == 1, ('js', a[:60]); js = js.replace(a, b)
for t in (app, js): assert t.count(ANC) == 1
app = app.replace(ANC, BLOCO.strip('\n') + '\n\n' + ANC); js = js.replace(ANC, BLOCO.strip('\n') + '\n\n' + ANC)
open(P + 'Versus_Jogo.html', 'w', encoding='utf-8').write(app); open(P + 'Versus_Manual_1a_Edicao.html', 'w', encoding='utf-8').write(man); open(P + 'contracapas/build/js_1127.js', 'w', encoding='utf-8').write(js)
print('ok')
