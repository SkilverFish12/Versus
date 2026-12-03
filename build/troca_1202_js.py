# -*- coding: utf-8 -*-
"""Parte 2 da troca de 02/12: automação no app (index.html / jogar.html).
Reator Morto DEF (Cargas por dano sofrido, explosão 8, Pulso, Compressão, Blindagem)
e Carvão (formas do Calor Radiante: Anel, Leque, Labareda; Combustão segue a forma).
Uso: python3 troca_1202_js.py index.html jogar.html"""
import sys

def R(s, a, b, n=1):
    c = s.count(a)
    assert c == n, (c, n, a[:120])
    return s.replace(a, b)

def patch(s):
    # ---------- REATOR ----------
    s = R(s, "if (kP(c) === 'reator' && rec(c, 'Cargas') >= 5 && !c.basicoFeito) aviso = '☢️ O núcleo do Reator Morto explode: inimigos no Raio 1 sofrem 10 de dano e as Cargas zeram.';",
             "if (kP(c) === 'reator' && !pOff(c, 'Núcleo Instável') && rec(c, 'Cargas') >= 5) aviso = '☢️ Núcleo Instável: o Reator Morto explode, inimigos adjacentes sofrem 8 de dano e as Cargas zeram.';")
    s = R(s, "if (c.pos) pecas((pj, pi, x) => refDe(x)[0] !== refDe(c)[0] && x.pos && dist(x.pos, c.pos) <= 1).forEach(([pj, pi]) => sofrerDano(S.times[pj][pi], 10, {}));",
             "if (c.pos) pecas((pj, pi, x) => refDe(x)[0] !== refDe(c)[0] && x.pos && dP(c.pos, x) <= 1).forEach(([pj, pi]) => sofrerDano(S.times[pj][pi], 8, {}));")
    s = R(s, "if (custoH(c, h) > restam(c) && !(kP(c) === 'reator' && ((pagarCargas && rec(c, 'Cargas') >= 2 && h.n !== 'Blindagem Nuclear') || (h.n === 'Blindagem Nuclear' && rec(c, 'Cargas') >= 1)))) return 'ações insuficientes';",
             "if (custoH(c, h) > restam(c)) return 'ações insuficientes';")
    s = R(s, "    if (kP(c) === 'reator') h += btn('data-ac=\"carga\"', '⚛️', 'CARREGAR', '2 ações · +1 Carga (' + rec(c, 'Cargas') + '/5)', r < 2 ? 'ações insuficientes' : rec(c, 'Cargas') >= 5 ? 'Cargas no máximo' : '');\n", "")
    s = R(s, "      (kP(c) === 'reator' ? '<label class=\"ac-apr' + (rec(c, 'Cargas') >= 2 ? '' : ' off') + '\"><input type=\"checkbox\" id=\"acCarga\"' + (pagarCargas && rec(c, 'Cargas') >= 2 ? ' checked' : '') + (rec(c, 'Cargas') >= 2 ? '' : ' disabled') + '> ⚛️ PAGAR a próxima habilidade com 2 Cargas (sem gastar ações)</label>' : '') +\n", "")
    s = R(s, "    if (b.dataset.ac === 'carga') return mudar(() => { setRec(c, 'Cargas', rec(c, 'Cargas') + 1); c.gastas += 2; }, '⚛️ ' + CH[c.k].nome + ' carregou: ' + (rec(c, 'Cargas') + 1) + ' Carga(s).');\n", "")
    # ganha Carga ao sofrer dano de ataque inimigo
    a = "    if (kP(t) === 'dinamo' && !pOff(t, 'Bateria Viva') && o.ataque && real >= 4 && t.pv > 0 && rec(t, 'Cargas') < 3) { setRec(t, 'Cargas', rec(t, 'Cargas') + 1); nota.push('Bateria Viva: Dínamo +1 Carga'); }\n"
    s = R(s, a, a + "    if (kP(t) === 'reator' && !pOff(t, 'Núcleo Instável') && o.ataque && real > 0 && t.pv > 0 && rec(t, 'Cargas') < 5 && !(o.atk && timeDe(o.atk) === timeDe(t))) { setRec(t, 'Cargas', rec(t, 'Cargas') + 1); nota.push('Núcleo Instável: Reator Morto +1 Carga (' + rec(t, 'Cargas') + '/5)'); }\n")
    # Ataque Básico deixa de usar Cargas
    s = R(s, "    if (kP(c) === 'reator' && rec(c, 'Cargas')) { bonus += 2 * rec(c, 'Cargas'); notas.push(rec(c, 'Cargas') + ' Carga(s): +' + 2 * rec(c, 'Cargas') + ' de dano se acertar'); }\n", "")
    s = R(s, "      if (r.basico && kP(c) === 'reator' && r.linhas.some(l => l.ok) && rec(c, 'Cargas')) { setRec(c, 'Cargas', 0); c.basicoFeito = true; msg.push('Cargas consumidas'); }\n", "")
    s = R(s, "      if (r.basico && kP(c) === 'reator') c.basicoFeito = true;\n", "")
    s = R(s, "    if (kP(c) === 'reator' && pagarCargas && rec(c, 'Cargas') >= 2 && h.n !== 'Blindagem Nuclear') { r.custo = 0; r.pagaCargas = true; r.notas = r.notas.concat('⚛️ paga com 2 Cargas no lugar das ações'); }\n", "")
    s = R(s, "      if (r.pagaCargas) { setRec(c, 'Cargas', rec(c, 'Cargas') - 2); pagarCargas = false; msg.push('⚛️ pagou com 2 Cargas'); }\n", "")
    # Compressão Atômica: habilidade normal em Linha 3, +2 de dano por Carga e gasta todas
    s = R(s, "      case 'Compressão Atômica':\n        extras.push(supFx('☢️ O próximo Ataque Básico tem alcance Linha 3 e atinge todos os inimigos dessa linha (uma só rolagem)', () => { c.compr = true; }));\n        break;\n", "")
    s = R(s, "    if (kH(c, h) === 'reator' && h.n === 'Fissão Descontrolada' && (rec(c, 'Cargas') - (pagarCargas && rec(c, 'Cargas') >= 2 ? 2 : 0)) > 0) { const cg = (rec(c, 'Cargas') - (pagarCargas && rec(c, 'Cargas') >= 2 ? 2 : 0)); ef.dano = (ef.dano || 0) + 2 * cg; r.notas = r.notas.concat(cg + ' Carga(s): +' + 2 * cg + ' de dano' + (cg < rec(c, 'Cargas') ? ' (2 Cargas pagam a Suprema antes do dano)' : '')); }",
             "if (kH(c, h) === 'reator' && (h.n === 'Fissão Descontrolada' || h.n === 'Compressão Atômica') && rec(c, 'Cargas') > 0) { const cg = rec(c, 'Cargas'); ef.dano = (ef.dano || 0) + 2 * cg; r.notas = r.notas.concat(cg + ' Carga(s): +' + 2 * cg + ' de dano'); }")
    s = R(s, "    if (kH(c, h) === 'reator' && (h.n === 'Fissão Descontrolada') && (rec(c, 'Cargas') - (pagarCargas && rec(c, 'Cargas') >= 2 ? 2 : 0)) > 0) { const cg = (rec(c, 'Cargas') - (pagarCargas && rec(c, 'Cargas') >= 2 ? 2 : 0)); extras.push({ k: 'gastaCargas', v: cg, on: true, txt: '⚛️ consumir ' + cg + ' Carga(s)' + (cg < rec(c, 'Cargas') ? ' (e mais 2 para pagar a Suprema)' : '') }); }",
             "    if (kH(c, h) === 'reator' && (h.n === 'Fissão Descontrolada' || h.n === 'Compressão Atômica') && rec(c, 'Cargas') > 0) { const cg = rec(c, 'Cargas'); extras.push({ k: 'gastaCargas', v: cg, on: true, txt: '⚛️ consumir ' + cg + ' Carga(s)' }); }")
    # Blindagem Nuclear: sempre 1 ação; sem Cargas, redução de dano 1
    s = R(s, "[{ nome: 'Sem Cargas', txt: '+1 casa de deslocamento' }];", "[{ nome: 'Sem Cargas', txt: 'dano sofrido −1' }];")
    s = R(s, "if (q) ef.def = q; else delete ef.def;", "if (q) { ef.def = q; delete ef.red; } else { delete ef.def; ef.red = 1; }")
    s = R(s, "    if (kH(c, h) === 'reator' && h.n === 'Blindagem Nuclear') { const sc = r.ops && r.ops[r.opSel[0]].cargas; r.custo = (sc || r.pagaCargas) ? 0 : custoH(c, h); if (sc && !r.notas.some(x => /basta o gasto/.test(x))) r.notas = r.notas.concat('⚛️ Com Cargas, basta o gasto de Cargas: não custa ações'); }\n", "")
    s = R(s, "    if (kH(c, h) === 'reator' && h.n === 'Blindagem Nuclear' && r.ops && !r.ops[r.opSel[0]].cargas) extras.push({ k: 'selfdesl', v: 1, on: true, txt: ch.nome + ' +1 de deslocamento' });\n", "")

    # ---------- CARVÃO ----------
    a = "  const vizinhas = id => DIR6.map((_, di) => viz(id, di)).filter(Boolean);\n"
    s = R(s, a, a + """  // Calor Radiante do Carvão: 6 casas ligadas a ele, em Anel, Leque ou Labareda (x.calor = {f, d})
  const CALOR_F = { anel: 'Anel', leque: 'Leque', labareda: 'Labareda' };
  function calorCasas(x){
    if (!x || !x.pos || !CELL[x.pos]) return [];
    const f = (x.calor && x.calor.f) || 'anel', d = (x.calor && x.calor.d) || 0, out = [];
    if (f === 'labareda') { let id = x.pos; for (let k = 0; k < 6; k++) { id = viz(id, d); if (!id) break; out.push(id); } return out; }
    if (f === 'leque') { const a = viz(x.pos, d), l = viz(x.pos, (d + 5) % 6), r = viz(x.pos, (d + 1) % 6);
      [l, a, r, l && viz(l, d), a && viz(a, d), r && viz(r, d)].forEach(id => { if (id && !out.includes(id)) out.push(id); }); return out; }
    return vizinhas(x.pos);
  }
  // inimigo c está numa casa do Calor do Carvão x?
  const noCalor = (x, c) => { const f = (x.calor && x.calor.f) || 'anel'; if (f === 'anel') return dP(x.pos, c) <= 1; const cs = calorCasas(x); return cs.includes(c.pos) || (!!c.pos2 && cs.includes(c.pos2)); };
""")
    s = R(s, "['carvao', 'Calor Radiante', () => 1, 'calor'],", "['carvao', 'Calor Radiante', () => 0, 'calor'],")
    s = R(s, "        if (e.combustao || e.quadrado) r = 1;\n",
             "        if (e.combustao && kP(x) === 'carvao') { out.push({ cells: calorCasas(x), cell: x.pos, raio: 0, dono: j, tipo: 'calor', nome: 'Combustão (Carvão): 6 de dano' }); return; }\n        if (e.combustao || e.quadrado) r = 1;\n")
    a = "      AURA_PAS.forEach(([k, pas, rf, tipo]) => { if (x.k !== k || pOff(x, pas)) return;"
    s = R(s, a, "      if (x.k === 'carvao' && !pOff(x, 'Calor Radiante') && !temEf(x, 'combustao')) out.push({ cells: calorCasas(x), cell: x.pos, raio: 0, dono: j, tipo: 'calor', nome: AURA_NOME.calor + ' · ' + CALOR_F[(x.calor && x.calor.f) || 'anel'] });\n" + a)
    s = R(s, "AREAS.filter(a => a.cell && a.cell !== c.id && dist(a.cell, c.id) <= a.raio)", "AREAS.filter(a => a.cells ? a.cells.includes(c.id) : (a.cell && a.cell !== c.id && dist(a.cell, c.id) <= a.raio))", 2)
    s = R(s, "kP(x) === 'carvao' && !pOff(x, 'Calor Radiante') && x.pos && !temEf(x, 'combustao') && dP(x.pos, c) <= 1)", "kP(x) === 'carvao' && !pOff(x, 'Calor Radiante') && x.pos && !temEf(x, 'combustao') && noCalor(x, c))")
    s = R(s, "if (!c.combT && !x.elim && x.pos && temEf(x, 'combustao') && dP(x.pos, c) <= 1)", "if (!c.combT && !x.elim && x.pos && temEf(x, 'combustao') && noCalor(x, c))")
    s = R(s, "temEf(x, 'combustao') && dist(x.pos, cellId) <= 1 && !(de && dist(x.pos, de) <= 1))", "temEf(x, 'combustao') && calorCasas(x).includes(cellId) && !(de && calorCasas(x).includes(de)))")
    s = R(s, "extras.push(supFx('Durante 2 rodadas, inimigo que entrar no Raio 1 de Carvão ou começar o turno nele sofre 6 de dano (automático)', () => novoEf(c, { nome: 'Combustão', autor: nm, faz: 'inimigos que entram no Raio 1 ou começam o turno nele sofrem 6 de dano',",
             "extras.push(supFx('Durante 2 rodadas, inimigo que entrar nas casas do Calor Radiante ou começar o turno nelas sofre 6 de dano (automático)', () => novoEf(c, { nome: 'Combustão', autor: nm, faz: 'inimigos que entram nas casas do Calor Radiante ou começam o turno nelas sofrem 6 de dano',")
    # painel: escolher a forma e girar
    a = "    if (kP(c) === 'ritmista') h += '<div class=\"ac-linha\"><b>🎶 RITMO:</b>"
    s = R(s, a, "    if (kP(c) === 'carvao' && !pOff(c, 'Calor Radiante')) { const cf = (c.calor && c.calor.f) || 'anel';\n      h += '<div class=\"ac-linha\"><b>🔥 CALOR:</b>' + Object.keys(CALOR_F).map(f => '<button class=\"tg' + (cf === f ? ' on' : '') + '\" data-calor=\"' + f + '\">' + CALOR_F[f] + '</button>').join('') + '<button class=\"tg\" data-calor=\"girar\"' + (cf === 'anel' ? ' disabled' : '') + '>↻ GIRAR</button><small>de graça · as casas andam com ' + ch.nome + '</small></div>'; }\n" + a)
    a = "    if (b.dataset.forma2) {"
    s = R(s, a, "    if (b.dataset.calor) { const v = b.dataset.calor, cl = c.calor || { f: 'anel', d: 0 }; if (v === 'girar' && cl.f === 'anel') return; const nv = v === 'girar' ? { f: cl.f, d: (cl.d + 1) % 6 } : { f: v, d: cl.d || 0 };\n      return mudar(() => { c.calor = nv; }, '🔥 ' + CH[c.k].nome + ': Calor Radiante em ' + CALOR_F[nv.f] + (v === 'girar' ? ' (girou)' : '') + '.'); }\n" + a)
    # 'até o fim do próximo turno de cada um' = de cada alvo (Pulso Radioativo)
    s = R(s, "    if (/DO ALVO/.test(trecho) && alvo) return alvo;", "    if (/DO ALVO|DE CADA UM/.test(trecho) && alvo) return alvo;")
    return s

for fn in sys.argv[1:]:
    s = open(fn, encoding='utf-8').read()
    s = patch(s)
    open(fn, 'w', encoding='utf-8').write(s)
    print('ok', fn)
