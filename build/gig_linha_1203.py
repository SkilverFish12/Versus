# 2026-12-03: Escala Máxima (gigante): o próprio anel não bloqueia Projéteis que miram nela (nem os que ela dispara)
import sys
def R(s, a, b, n=1):
    c = s.count(a); assert c == n, (c, a[:100]); return s.replace(a, b)
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read()
    s = R(s, "const fecha = id => { if (id === c.pos || id === x.pos || id === x.pos2) return false;",
             "const fecha = id => { if (id === c.pos || id === x.pos || id === x.pos2) return false; if ((ehGig(x) && dist(x.pos, id) === 1) || (ehGig(c) && dist(c.pos, id) === 1)) return false;")
    s = R(s, "VERSÃO ATUAL · 03/12/2026</h3><ul>", "VERSÃO ATUAL · 03/12/2026</h3><ul><li>🦍 Escala na Máxima pode ser alvo de Projéteis de longe (o corpo gigante dela não bloqueia mais a mira) e também atira para fora dele.</li>")
    open(f, 'w', encoding='utf-8').write(s); print('ok', f)
