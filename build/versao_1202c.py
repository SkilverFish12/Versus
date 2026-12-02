import sys
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read()
    a = "painel: '<h3>VERSÃO ATUAL · 02/12/2026</h3><ul>"; assert s.count(a) == 1
    s = s.replace(a, a +
      "<li>⚔️ Duelo Marcado não hipnotiza mais: o inimigo só é obrigado a mirar o aliado escolhido, sem ser forçado a andar até ele.</li>"
      "<li>🐕 Tô Contigo! fora do turno do Colar agora é usado no turno de um aliado (não mais no turno do inimigo).</li>"
      "<li>💧 Cortina d’Água da Sirene só barra Projéteis e Energia dos inimigos; os aliados atiram através dela.</li>"
      "<li>⚰️ Enterrando Vivo: o Caixão vai junto com o enterrado se ele for empurrado, puxado ou teleportado. Se errar, a terra cede: o alvo fica Imóvel até o fim do próximo turno dele e sofre 4 de dano.</li>"
      "<li>🎯 Passivas também miram Estruturas: Torreta (botão TORRETA MIRA troca entre personagens e Estruturas), Tiro de Tocaia, Cópias Atacam e os Pássaros do Bico de Aço.</li>", 1)
    open(f, 'w', encoding='utf-8').write(s); print('ok v', f)
