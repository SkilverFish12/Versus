# 2026-12-03: Simulacro (Golpista) usando Fora de Proporção não muda de tamanho (só a Escala tem tamanhos)
import sys
def R(s, a, b, n=1):
    c = s.count(a); assert c == n, (c, a[:100]); return s.replace(a, b)
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read()
    s = R(s, "    const ant = tamDe(c); if (ant === nv) return; const o = ['min', 'nor', 'max'];",
             "    if (kP(c) !== 'escala') return; const ant = tamDe(c); if (ant === nv) return; const o = ['min', 'nor', 'max'];")
    s = R(s, "      case 'Fora de Proporção': { const cur = tamDe(c), outros = ['max', 'nor', 'min'].filter(k => k !== cur), o = ['min', 'nor', 'max'];",
             "      case 'Fora de Proporção': { const cur = tamDe(c), outros = kP(c) === 'escala' ? ['max', 'nor', 'min'].filter(k => k !== cur) : [], o = ['min', 'nor', 'max'];")
    s = R(s, "<li>👁️ Efeitos aparecem nas peças do tabuleiro",
             "<li>🃏 Golpista: Simulacro do Fora de Proporção não muda mais o tamanho dele (só a Escala tem tamanhos).</li><li>👁️ Efeitos aparecem nas peças do tabuleiro")
    s = R(s, "sem(l, ['empurra', 'puxa']); if (l.ok) fx(l, 'se ela crescer:", "sem(l, ['empurra', 'puxa']); if (l.ok && kP(c) === 'escala') fx(l, 'se ela crescer:")
    open(f, 'w', encoding='utf-8').write(s); print('ok', f)
