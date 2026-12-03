# entrada no menu VERSÕES (02/12, Reator/Ignifrost/Carvão)
import sys
LI='<li>☢️ Reator Morto agora é Defensor Controlador (45 PV): ganha 1 Carga sempre que sofre dano de um ataque inimigo e, com 5 Cargas no fim do turno, explode e causa 8 de dano nos inimigos adjacentes. Habilidades novas: Pulso Radioativo (deixa Irradiado), Compressão Atômica (gasta as Cargas) e Blindagem Nuclear.</li><li>🔥 Ignifrost agora é Combatente Devastador (30 PV).</li><li>🔥 Carvão (40 PV): o Calor Radiante tem 3 formas, Anel, Leque e Labareda, que ele escolhe e gira de graça no painel do turno. A Combustão segue a forma escolhida.</li>'
a='<h3>VERSÃO ATUAL · 02/12/2026</h3><ul>'
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read(); assert s.count(a)==1
    open(f,"w",encoding="utf-8").write(s.replace(a,a+LI))
