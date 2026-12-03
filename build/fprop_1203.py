# 2026-12-03: Fora de Proporção: empurrão de 2 casas vai junto com a opção "vira maior" (some a linha solta "se ela crescer")
import sys
def R(s, a, b, n=1):
    c = s.count(a); assert c == n, (c, a[:100]); return s.replace(a, b)
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read()
    s = R(s, "fn: msg => { setTam(c, k, msg, true); if (o.indexOf(k) < o.indexOf(cur)) aplicarEf(c, { nome: 'Fora de Proporção'",
             "fn: msg => { if (o.indexOf(k) > o.indexOf(cur) && c.pos) linhasR.forEach(l => { if (!ini(l) || !l.ok) return; const t = T(l.alvo); if (t && !t.elim && t.pos) msg.push(...empurrar(t, c.pos, 2, { bloqueio: 2 })); }); setTam(c, k, msg, true); if (o.indexOf(k) < o.indexOf(cur)) aplicarEf(c, { nome: 'Fora de Proporção'")
    s = R(s, "sem(l, ['empurra', 'puxa']); if (l.ok && kP(c) === 'escala') fx(l, 'se ela crescer: empurrado 2 casas (+2 de dano se bater)', (t, msg) => { if (cresce() && c.pos) msg.push(...empurrar(t, c.pos, 2, { bloqueio: 2 })); }); });",
             "sem(l, ['empurra', 'puxa']); });")
    s = R(s, "<li>🃏 Golpista: Simulacro do Fora de Proporção",
             "<li>📏 Fora de Proporção: o quadro mostra só as opções de tamanho; o empurrão de 2 casas vem junto com a opção de crescer.</li><li>🃏 Golpista: Simulacro do Fora de Proporção")
    open(f, 'w', encoding='utf-8').write(s); print('ok', f)
