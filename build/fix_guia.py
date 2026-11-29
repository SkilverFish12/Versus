F = '/home/user/work/Versus_Jogo.html'
s = open(F, encoding='utf-8').read()
a = """'</b><br>Toque no tabuleiro (casas amarelas ou personagens) ou na lista do painel' + ($('#ptAcao [data-confirmar]') ? ' e depois em <b>USAR ▶</b>' : '') + '.'; }"""
b = """'</b><br>Toque no tabuleiro (casas amarelas ou personagens) ou na lista do painel' + ($('#ptAcao [data-confirmar]') ? ' e depois em <b>USAR ▶</b>' : [...$$('.ac-modo button')].some(x => /PRONTO/.test(x.innerText)) ? ' e depois em <b>✓ PRONTO</b>' : '') + '.'; }"""
if a in s:
    s = s.replace(a, b)
    open(F, 'w', encoding='utf-8').write(s)
x = "const CH = Object.fromEntries(DATA.chars.map(c => [c.key, c]));"
open('/home/user/work/_teste.html', 'w', encoding='utf-8').write(s.replace(x, x + " window.__ev = c => eval(c); window.TUT_ref = k => { for (let j=0;j<2;j++){ const i=S.times[j].findIndex(x=>x.k===k); if(i>=0) return [j,i]; } };"))

R = '/tmp/claude-0/t/treinog.js'
t = open(R).read()
t = t.replace("if ((b = q('.grp-quadro button')[0])) { b.click(); return 'grp'; }", "if ((b = q('.grp-quadro [data-hab]:not([disabled])')[0])) { b.click(); return 'grp'; }")
t = t.replace("const cs = [...document.querySelectorAll('#ptBoard g.hx.mv')]; if (cs.length) { const g = cs[Math.floor(cs.length/2)];",
 "window.__nc = (window.__nc || 0) + 1; const pr = [...document.querySelectorAll('.ac-modo button')].find(x => /PRONTO/.test(x.innerText)); if (pr && window.__nc % 3 === 0) { pr.click(); return 'pronto'; } const occ = new Set(window.__ev('S.times.flat().map(c=>c.pos).filter(Boolean)')); const all = [...document.querySelectorAll('#ptBoard g.hx.mv')]; const cs = all.filter(g => !occ.has(g.getAttribute('data-cell'))); const L2 = cs.length ? cs : all; if (L2.length) { const g = L2[window.__nc % L2.length];")
open(R, 'w').write(t)
print('ok', '__nc' in t)
