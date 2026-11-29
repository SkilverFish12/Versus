F = '/home/user/work/Versus_Jogo.html'
s = open(F, encoding='utf-8').read()
a = "<li>🎓 Treinos de personagem: no Tutorial › Personagens ou no botão TREINAR da ficha, o Selvagem e a Sutura ganharam um treino jogável com cada mecânica e o efeito nos inimigos e aliados.</li>"
b = "<li>🎓 Treinos de personagem para os 72: no Tutorial › Personagens (por classe) ou no botão TREINAR da ficha. Cada habilidade é usada numa mesa de treino e o quadro O QUE MUDOU NA MESA mostra o efeito em cada inimigo e aliado, que pisca no tabuleiro. O treino espera a animação da Suprema e destaca o painel e o tabuleiro juntos quando a ação pede os dois.</li>"
assert s.count(a) == 1
s = s.replace(a, b)
open(F, 'w', encoding='utf-8').write(s)
print('ok')
