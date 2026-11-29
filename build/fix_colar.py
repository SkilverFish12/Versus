F = '/home/user/work/Versus_Jogo.html'
s = open(F, encoding='utf-8').read()
a = "const aspectoDe = ch => ch.key === 'ceifadora' ? null :"
b = "const aspectoDe = ch => ch.key === 'ceifadora' || ch.key === 'colar' ? null :"
assert s.count(a) == 1
s = s.replace(a, b)
open(F, 'w', encoding='utf-8').write(s)
x = "const CH = Object.fromEntries(DATA.chars.map(c => [c.key, c]));"
open('/home/user/work/_teste.html', 'w', encoding='utf-8').write(s.replace(x, x + " window.__ev = c => eval(c); window.TUT_ref = k => { for (let j=0;j<2;j++){ const i=S.times[j].findIndex(x=>x.k===k); if(i>=0) return [j,i]; } };"))
print('ok')
