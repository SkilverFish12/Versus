# 2026-11-28: textos novos de Sutura, Cromo e Selvagem (DATA + ficha do app + ficha do manual).
import sys
app_p, man_p = sys.argv[1], sys.argv[2]
app = open(app_p, encoding='utf-8').read(); man = open(man_p, encoding='utf-8').read()
J = lambda x: x.replace('</', '<\\/')
TXT = [
 ("Curas dela valem <strong>+3</strong> em aliado com metade dos PV ou menos e <strong>−2</strong> em aliado acima disso. <strong>Vantagem: Precisão Cirúrgica.</strong>",
  "Curas dela valem <strong>+3</strong> em aliado com metade dos PV ou menos e <strong>−2</strong> em aliado acima disso. Uma vez por turno, sem gastar ação, ela corre <strong>2 casas</strong> em direção ao aliado com menos PV, o caso mais grave da mesa. <strong>Vantagem: Precisão Cirúrgica.</strong>"),
 ("Ela copia <strong>a última cura, o último Reforço ou a última Penalidade</strong> que qualquer personagem recebeu nesta rodada",
  "Ela escolhe <strong>uma das curas, dos Reforços ou das Penalidades</strong> que qualquer personagem recebeu nesta rodada"),
 ("Cada vez que o Cromo acerta um ataque, ganha <strong>+1 de dano</strong> nos próximos ataques (até <strong>+2</strong>). O bônus some na hora em que ele erra um ataque.",
  "Cada vez que o Cromo acerta um inimigo, ganha <strong>+1 de dano</strong> nos próximos ataques contra esse mesmo inimigo (até <strong>+2</strong> contra cada um). Os bônus somem na hora em que ele erra um ataque."),
 ("A Fome tem 3 estágios, e cada um traz à tona uma parte das feras:<br>• <strong>Saciado</strong> (cota 6): Tentáculos de Kraken, Golpes com +1 casa de alcance e quem ele acerta é puxado 1 casa.<br>• <strong>Inquieto</strong> (cota 8): Asas de Dragão, +1 casa de deslocamento e atravessa personagens e Obstáculos ao se mover.<br>• <strong>Faminto</strong> (cota 10): Garras de Lobisomem, +2 de dano e +1 dado em Golpes.",
  "A Fome tem 3 estágios, e cada estágio traz mais uma fera à tona sem esconder as anteriores:<br>• <strong>Saciado</strong> (cota 6): Tentáculos de Kraken, Golpes com +1 casa de alcance e quem ele acerta é puxado 1 casa.<br>• <strong>Inquieto</strong> (cota 8): os Tentáculos e as Asas de Dragão. Uma vez por turno, sem gastar ação, ele voa <strong>1 casa</strong>, e atravessa personagens e Obstáculos sempre que se move.<br>• <strong>Faminto</strong> (cota 10): os Tentáculos, as Asas e as Garras de Lobisomem, +2 de dano e +1 dado em Golpes."),
 (" em todo inimigo na linha. Se estiver Inquieto, ele pode se mover 2 casas antes de soprar.", " em todo inimigo na linha."),
]
for a, b in TXT:
    na, nj = app.count(a), app.count(J(a))
    if J(a) == a:
        assert na == 2, ('app', a[:50], na); app = app.replace(a, '\x00'); app = app.replace('\x00', b, 1).replace('\x00', J(b))
    else:
        assert na == 1 and nj == 1, ('app', a[:50], na, nj); app = app.replace(J(a), J(b)).replace(a, b)
    nm = man.count(a); assert nm == 1, ('man', a[:50], nm); man = man.replace(a, b)
open(app_p, 'w', encoding='utf-8').write(app); open(man_p, 'w', encoding='utf-8').write(man); print('txt ok')
