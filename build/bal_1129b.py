# 2026-11-29, Derec escolheu: Parte da Assimilação do Gato Xadrez recupera 8 PV (era 6).
def fix(path, app):
    s = open(path, encoding='utf-8').read()
    for a, b, n in [('à beira da morte. Recupera <strong>6 PV</strong> e recebe', 'à beira da morte. Recupera <strong>8 PV</strong> e recebe', 1)] + ([('à beira da morte. Recupera <strong>6 PV<\\/strong> e recebe', 'à beira da morte. Recupera <strong>8 PV<\\/strong> e recebe', 1)] if app else []):
        assert s.count(a) == n, (path, a); s = s.replace(a, b)
    if app:
        a = "Mordida Vampírica causa 5 de dano (era 7). Apresentador: Patrocínio com Medidor dá +4 de dano e 4 PV (era +5 e 5).</li>"
        assert s.count(a) == 1; s = s.replace(a, a + "<li>⚖️ Gato Xadrez: Parte da Assimilação recupera 8 PV (era 6).</li>")
    open(path, 'w', encoding='utf-8').write(s)
fix('/home/user/work/Versus_Jogo.html', True); fix('/home/user/work/Versus_Manual_1a_Edicao.html', False); print('ok')
