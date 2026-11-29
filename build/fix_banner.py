F = '/home/user/work/Versus_Jogo.html'
s = open(F, encoding='utf-8').read()
a = "    if (a.tipo === 'casa') return 'toque numa casa a até ' + alcN(m.aprim ? alcAprim(m.h) : m.h) + ' casas';"
b = "    if (a.tipo === 'casa' && m.h.n === 'Meia-Noite') return 'toque numa casa livre para o Breu e depois em outra para a Fresta';\n    if (a.tipo === 'casa') { const nA = alcN(m.aprim ? alcAprim(m.h) : m.h); return nA > 0 && nA < 90 ? 'toque numa casa a até ' + nA + ' casas' : 'toque numa casa do tabuleiro'; }"
assert s.count(a) == 1
s = s.replace(a, b)
open(F, 'w', encoding='utf-8').write(s)
x = "const CH = Object.fromEntries(DATA.chars.map(c => [c.key, c]));"
open('/home/user/work/_teste.html', 'w', encoding='utf-8').write(s.replace(x, x + " window.__ev = c => eval(c); window.TUT_ref = k => { for (let j=0;j<2;j++){ const i=S.times[j].findIndex(x=>x.k===k); if(i>=0) return [j,i]; } };"))
print('ok')
