# Gigante (Escala Máxima, Profanação) não conseguia andar: o anel do próprio corpo contava como obstáculo para ele.
F = '/home/user/work/Versus_Jogo.html'
s = open(F, encoding='utf-8').read()
a = "const pode = id => { if (!ps.obs && obstaculo(id)) return false;"
b = "const gg = ehGig(c), pode = id => { if (!ps.obs && (gg ? obstGig(id, c) : obstaculo(id))) return false;"
assert s.count(a) == 1; s = s.replace(a, b)
a = "const gigAnel = id => !!S.times && S.times.some(t => t.some(y => ehGig(y) && dist(y.pos, id) === 1));"
b = a + "\n  // casa onde um Gigante pode parar: o corpo dele (Raio 1) não pode encostar em outra peça, em outro Gigante nem em obstáculo\n  const obstGig = (id, c) => bloqueada(id) || estNa(id).some(e => ESTI[e.tipo] && ESTI[e.tipo][2]) || S.times.some(t => t.some(y => y !== c && !y.elim && y.pos && (dist(y.pos, id) === 1 || (ehGig(y) && dist(y.pos, id) <= 2))));"
assert s.count(a) == 1; s = s.replace(a, b)
open(F, 'w', encoding='utf-8').write(s)
x = "const CH = Object.fromEntries(DATA.chars.map(c => [c.key, c]));"
open('/home/user/work/_teste.html', 'w', encoding='utf-8').write(s.replace(x, x + " window.__ev = c => eval(c); window.TUT_ref = k => { for (let j=0;j<2;j++){ const i=S.times[j].findIndex(x=>x.k===k); if(i>=0) return [j,i]; } };"))
print('ok')
