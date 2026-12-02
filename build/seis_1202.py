import sys
def R(s, a, b, n=1):
    c = s.count(a); assert (c >= 1 if n == 0 else c == n), (c, a[:90]); return s.replace(a, b)
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read()
    s = R(s, "dv = hh * 3 + bonusDn + contraAlvo(c, T(l.alvo), 'dn');", "dv = Math.min(12, hh * 3) + bonusDn + contraAlvo(c, T(l.alvo), 'dn');")
    s = R(s, "txt: dv + ' de dano (' + hh + ' × 3' + (ex.length", "txt: dv + ' de dano (' + hh + ' × 3' + (hh * 3 > 12 ? ', teto de 12' : '') + (ex.length")
    s = R(s, "Cada 10<\\/strong> que ele tirar rola mais um dado, que também pode acertar e dar outro 10.", "Cada 10<\\/strong> que ele tirar rola mais um dado, que também pode acertar e dar outro 10. O dano dos tiros é no máximo <strong>12<\\/strong>.")
    s = R(s, "Cada 10</strong> que ele tirar rola mais um dado, que também pode acertar e dar outro 10.", "Cada 10</strong> que ele tirar rola mais um dado, que também pode acertar e dar outro 10. O dano dos tiros é no máximo <strong>12</strong>.", 0) if 'Cada 10</strong> que ele tirar' in s else s
    a = "<li>🎯 Passivas também miram Estruturas:"; assert s.count(a) == 1
    s = s.replace(a, "<li>🔫 Seis Tiros: o dano dos tiros agora é no máximo 12 (o +2 do Quanto Maior, Melhor continua somando).</li>" + a)
    open(f, 'w', encoding='utf-8').write(s); print('ok', f)
