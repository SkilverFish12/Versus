F = '/home/user/work/Versus_Jogo.html'
s = open(F, encoding='utf-8').read()
a = "O treino espera a animação da Suprema e destaca o painel e o tabuleiro juntos quando a ação pede os dois.</li>"
b = a + "<li>🎓 Treinos mais variados: cada personagem treina com a equipe sugerida dele, contra inimigos e posições diferentes; a mesa monta sem números de dano e cura pulando; o balão fica pequeno quando o quadro de rolar e aplicar está aberto; Breu e Fresta treinam com as duas peças.</li><li>🐕 Colar: o Bom Garoto aparecia duas vezes no painel; agora é uma linha só.</li>"
assert s.count(a) == 1
s = s.replace(a, b)
open(F, 'w', encoding='utf-8').write(s)
print('ok')
