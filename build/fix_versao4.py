F = '/home/user/work/Versus_Jogo.html'
s = open(F, encoding='utf-8').read()
a = "o nome do Maligno é Conde Velaz.</li>"
b = a + "<li>📊 NA MESA no quadro de ações: mostra em destaque as Dívidas de cada inimigo, os Contagiados, as casas de Umbra e Domínio, as Estruturas do personagem, os efeitos que ele colocou em inimigos e aliados e os recursos dele.</li>"
assert s.count(a) == 1
s = s.replace(a, b)
open(F, 'w', encoding='utf-8').write(s)
print('ok')
