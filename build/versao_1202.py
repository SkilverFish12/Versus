import sys
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read()
    a = "s: 'ATUAL: 30/11'"; assert s.count(a) == 1; s = s.replace(a, "s: 'ATUAL: 02/12'")
    a = "painel: '<h3>VERSÃO ATUAL · 30/11/2026</h3>"; assert s.count(a) == 1
    s = s.replace(a, "painel: '<h3>VERSÃO ATUAL · 02/12/2026</h3><ul>"
      "<li>🎯 Estruturas que podem ser atacadas (Galho, Pássaro, Ilusão, Cópia, Retrato, Aparato, Bloco, Torreta, Caixão e as outras com corpo) agora são alvos como personagens: no Ataque Básico ou numa habilidade de Ataque, toque na casa marcada. Raio, Linha e Todo o Tabuleiro também as atingem. O botão ATACAR ESTRUTURA saiu.</li>"
      "<li>⚔️ Duelo Marcado escolhe só um aliado. Segunda Opinião e Intervalo Comercial também ficaram com escolha única.</li>"
      "<li>⚰️ Enterrando Vivo: se errar, o alvo sofre os 6 de dano. O mesmo vale para Apenas um Campeão e Caça ao Leviatã (4 de dano ao errar).</li>"
      "<li>🔫 Seis Tiros mostra os dados a mais que cada 10 rolou, e eles contam nos acertos.</li></ul><h3>VERSÃO 30/11/2026</h3>")
    open(f, 'w', encoding='utf-8').write(s); print('ok', f)
