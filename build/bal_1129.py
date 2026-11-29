# 2026-11-29, Derec: Mordida Vampírica 7 -> 5 de dano; Patrocínio com Medidor +5/5 -> +4/4.
import sys
GATO = len(sys.argv) > 1 and sys.argv[1] == 'gato'
def fix(path, app):
    s = open(path, encoding='utf-8').read()
    def rep(a, b, n):
        nonlocal s
        c = s.count(a); assert c == n, (path, c, a[:70]); s = s.replace(a, b)
    rep('<strong>7 de dano</strong>, e o Duque', '<strong>5 de dano</strong>, e o Duque', 1)
    rep('+5 de dano e 5 PV no lugar de +3 e 3.', '+4 de dano e 4 PV no lugar de +3 e 3.', 2 if app else 1)
    if app:
        rep('<strong>7 de dano<\\/strong>, e o Duque', '<strong>5 de dano<\\/strong>, e o Duque', 1)
        rep("const pv = r.aprim ? 5 : 3; fx(l, '💰 próximo ataque", "const pv = r.aprim ? 4 : 3; fx(l, '💰 próximo ataque", 1)
    open(path, 'w', encoding='utf-8').write(s)
fix('/home/user/work/Versus_Jogo.html', True)
fix('/home/user/work/Versus_Manual_1a_Edicao.html', False)
print('ok')
