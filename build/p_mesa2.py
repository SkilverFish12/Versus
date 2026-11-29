# NA MESA: mostra 0 das estruturas/casas típicas de cada personagem antes de criar a primeira
F = '/home/user/work/Versus_Jogo.html'
s = open(F, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:80]; s = s.replace(a, b)
rep("  const EST_CASA = ['Umbra',", "  const EST_DE = { bigorna: ['Bloco de Aço', 'Torreta'], vale: ['Galho'], ignifrost: ['Muralha'], neo: ['Aparato'], assobio: ['Pássaro'], saltadora: ['Fenda'], arquiteto: ['Ilusão'], ritmista: ['Pista'], aquarela: ['Tinta'], andarilho: ['Mala'], semelhante: ['Cópia'], superior: ['Domínio'], abissal: ['Corrente'], pressagio: ['Umbra'], pescador: ['Âncora'], espreitador: ['Armadilha'], tecelao: ['Pedra'], sirene: ['Cortina'], coveiro: ['Cova'], fuzue: ['Festa'], kazan: ['Bola de Fogo'], tharen: ['Nuvem'] };\n  const EST_CASA = ['Umbra',")
rep("    est.forEach(z => { (gr[z.tipo] = gr[z.tipo] || []).push(z.cell); });", "    (EST_DE[k] || []).forEach(tp => { gr[tp] = []; });\n    est.forEach(z => { (gr[z.tipo] = gr[z.tipo] || []).push(z.cell); });")
rep("    if (est.length) dets.push('📍 ' + Object.entries(gr).map(", "    if (est.length) dets.push('📍 ' + Object.entries(gr).filter(([, cells]) => cells.length).map(")
open(F, 'w', encoding='utf-8').write(s)
x = "const CH = Object.fromEntries(DATA.chars.map(c => [c.key, c]));"
open('/home/user/work/_teste.html', 'w', encoding='utf-8').write(s.replace(x, x + " window.__ev = c => eval(c); window.TUT_ref = k => { for (let j=0;j<2;j++){ const i=S.times[j].findIndex(x=>x.k===k); if(i>=0) return [j,i]; } };"))
print('ok')
