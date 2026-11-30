# 2026-11-30, Derec: Peça Nova do Cromo com preços novos.
# Braço de Aço −1 Destreza (era Físico); Mira Biônica −1 Físico (era Astúcia); Pernas Turbo −1 Visão (era perder 5 PV).
def fix(path, app):
    s = open(path, encoding='utf-8').read()
    def rep(a, b, n):
        nonlocal s
        c = s.count(a); assert c == n, (path, c, a[:80]); s = s.replace(a, b)
    k = 2 if app else 1
    rep('<strong>Braço de Aço</strong>: −1 de Físico e', '<strong>Braço de Aço</strong>: −1 de Destreza e', 1)
    rep('<strong>Mira Biônica</strong>: −1 de Astúcia e', '<strong>Mira Biônica</strong>: −1 de Físico e', 1)
    rep('<strong>Pernas Turbo</strong>: perde 5 PV e ganha', '<strong>Pernas Turbo</strong>: −1 de Visão e', 1)
    rep('sem gastar ação: a aptidão volta, mas os PV perdidos não voltam.', 'sem gastar ação, e a aptidão volta.', k)
    if app:
        rep('<strong>Braço de Aço<\\/strong>: −1 de Físico e', '<strong>Braço de Aço<\\/strong>: −1 de Destreza e', 1)
        rep('<strong>Mira Biônica<\\/strong>: −1 de Astúcia e', '<strong>Mira Biônica<\\/strong>: −1 de Físico e', 1)
        rep('<strong>Pernas Turbo<\\/strong>: perde 5 PV e ganha', '<strong>Pernas Turbo<\\/strong>: −1 de Visão e', 1)
        rep("braco: ['Braço de Aço', '🦾', '−1 de Físico, +1 de dano nos ataques', { dn: 1 }], mira: ['Mira Biônica', '🎯', '−1 de Astúcia, +1 dado nos ataques', { dd: 1 }], pernas: ['Pernas Turbo', '🦿', 'perde 5 PV, +2 casas de deslocamento', { ds: 2 }]",
            "braco: ['Braço de Aço', '🦾', '−1 de Destreza, +1 de dano nos ataques', { dn: 1 }], mira: ['Mira Biônica', '🎯', '−1 de Físico, +1 dado nos ataques', { dd: 1 }], pernas: ['Pernas Turbo', '🦿', '−1 de Visão, +2 casas de deslocamento', { ds: 2 }]", 1)
        rep("    if (k === 'pernas' && !adia) { if (c.pv <= 5) { msg.push('Pernas Turbo: PV de menos para trocar as pernas'); return; } c.pv -= 5; }\n", "", 1)
        rep("msg.push(PN12[k][1] + ' ' + PN12[k][0] + ' ligada' + (k === 'pernas' && !adia ? ' (−5 PV)' : adia ? ' (sem o preço até o próximo turno)' : ''));",
            "msg.push(PN12[k][1] + ' ' + PN12[k][0] + ' ligada' + (adia ? ' (sem o preço até o próximo turno)' : ''));", 1)
        rep("if (e.pn12 === 'pernas') { c.pv = Math.max(1, c.pv - 5); o.push('🦿 Pernas Turbo cobra o preço: −5 PV'); } else o.push(PN12[e.pn12][1] + ' ' + PN12[e.pn12][0] + ' cobra o preço (−1 de ' + (e.pn12 === 'braco' ? 'Físico' : 'Astúcia') + ')');",
            "o.push(PN12[e.pn12][1] + ' ' + PN12[e.pn12][0] + ' cobra o preço (−1 de ' + ({ braco: 'Destreza', mira: 'Físico', pernas: 'Visão' })[e.pn12] + ')');", 1)
        rep("const b = pnEf(c, 'braco'), m = pnEf(c, 'mira'); if (a === 0 && b && !b.pnAdia) v--; if (a === 3 && m && !m.pnAdia) v--; return v;",
            "const b = pnEf(c, 'braco'), m = pnEf(c, 'mira'), p = pnEf(c, 'pernas'); if (a === 1 && b && !b.pnAdia) v--; if (a === 0 && m && !m.pnAdia) v--; if (a === 2 && p && !p.pnAdia) v--; return v;", 1)
        rep("'desligar não gasta ação: a aptidão volta, os PV não'", "'desligar não gasta ação: a aptidão volta'", 1)
        a = "<li>⚖️ Gato Xadrez: Parte da Assimilação recupera 8 PV (era 6).</li>"
        rep(a, a + "<li>🦾 Cromo: as Peças Novas cobram aptidão. Braço de Aço −1 de Destreza, Mira Biônica −1 de Físico e Pernas Turbo −1 de Visão (não perde mais 5 PV).</li>", 1)
    open(path, 'w', encoding='utf-8').write(s)
fix('/home/user/work/Versus_Jogo.html', True); fix('/home/user/work/Versus_Manual_1a_Edicao.html', False)
s = open('/home/user/work/Versus_Jogo.html', encoding='utf-8').read(); x = "const CH = Object.fromEntries(DATA.chars.map(c => [c.key, c]));"
open('/home/user/work/_teste.html', 'w', encoding='utf-8').write(s.replace(x, x + " window.__ev = c => eval(c);"))
print('ok')
