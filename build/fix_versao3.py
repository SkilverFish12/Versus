F = '/home/user/work/Versus_Jogo.html'
s = open(F, encoding='utf-8').read()
a = "<li>🐕 Colar: o Bom Garoto aparecia duas vezes no painel; agora é uma linha só.</li>"
b = a + "<li>📜 Histórias dos personagens: ficam as 21 histórias escritas pelos criadores; os outros personagens mantêm o Sobre. Profanação sem nome real; o nome do Maligno é Conde Velaz.</li>"
assert s.count(a) == 1
s = s.replace(a, b)
open(F, 'w', encoding='utf-8').write(s)
print('ok')
