# 2026-11-28 (Derec): Sutura. Triagem Fria ganha corrida grátis de 2 casas rumo ao aliado com menos PV;
# Segunda Opinião deixa escolher qualquer cura, Reforço ou Penalidade recebidos na rodada (lista S.l12).
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:70], s.count(a)); s = s.replace(a, b)
rep("t.pv += cv; if (cv) S.ult12c = { v, r: S.rodada }; return cv; }",
    "t.pv += cv; if (cv) { S.ult12c = { v, r: S.rodada }; l12add({ tipo: 'cura', v, quem: CH[t.k].nome }); } return cv; }\n  function l12add(o){ if (!S) return; S.l12 = (S.l12 || []).filter(x => x.r === S.rodada); S.l12.push(Object.assign({ r: S.rodada }, o)); if (S.l12.length > 12) S.l12.shift(); }")
rep("S.ult12c = { v: ef.v, r: S.rodada };", "S.ult12c = { v: ef.v, r: S.rodada }; l12add({ tipo: 'cura', v: ef.v, quem: CH[t.k].nome });")
rep("    if (pen) S.ult12p = { e: cp, r: S.rodada, quem: CH[alvo.k].nome }; else S.ult12r = { e: cp, r: S.rodada, quem: CH[alvo.k].nome }; }",
    "    if (pen) S.ult12p = { e: cp, r: S.rodada, quem: CH[alvo.k].nome }; else S.ult12r = { e: cp, r: S.rodada, quem: CH[alvo.k].nome }; l12add({ tipo: pen ? 'pen' : 'ref', e: cp, quem: CH[alvo.k].nome }); }")
rep("""      case 'Segunda Opinião': { const so = [];
        if (S.ult12c && S.ult12c.r === S.rodada) so.push(['cura', '💚 Copiar a última cura (' + S.ult12c.v + ' PV → ' + (r.aprim ? S.ult12c.v : Math.floor(S.ult12c.v / 2)) + ')', false]);
        if (S.ult12r && S.ult12r.r === S.rodada) so.push(['ref', '✨ Copiar o último Reforço: ' + S.ult12r.e.nome + ' (' + S.ult12r.e.faz + ', de ' + S.ult12r.quem + ')', false]);
        if (S.ult12p && S.ult12p.r === S.rodada) so.push(['pen', '☠️ Copiar a última Penalidade: ' + S.ult12p.e.nome + ' (' + S.ult12p.e.faz + ', de ' + S.ult12p.quem + ')', true]);
        linhasR.forEach(l => { const inim = ini(l), t = T(l.alvo); l.ef = [];
          so.filter(s => s[2] === inim).forEach((s, q) => l.ef.push({ k: 'fn', on: q === 0, txt: s[1], fn: x => {
            if (s[0] === 'cura') cura12(x, r.aprim ? S.ult12c.v : Math.floor(S.ult12c.v / 2), c);
            else { const e = JSON.parse(JSON.stringify(s[0] === 'ref' ? S.ult12r.e : S.ult12p.e));""",
"""      case 'Segunda Opinião': { const so = [], vistos = new Set(), L12 = (S.l12 || []).filter(x => x.r === S.rodada).slice().reverse();
        if (!L12.length) ['ult12c', 'ult12r', 'ult12p'].forEach(k => { const u = S[k]; if (u && u.r === S.rodada) L12.push(Object.assign({ tipo: k === 'ult12c' ? 'cura' : k === 'ult12r' ? 'ref' : 'pen' }, u)); });
        L12.forEach(u => { const ch = u.tipo === 'cura' ? 'cura' + u.v : u.tipo + (u.e && u.e.nome) + (u.e && u.e.faz); if (vistos.has(ch)) return; vistos.add(ch);
          if (u.tipo === 'cura') so.push(['cura', '💚 Copiar a cura de ' + u.v + ' PV' + (u.quem ? ' que ' + u.quem + ' recebeu' : '') + ' (→ ' + (r.aprim ? u.v : Math.floor(u.v / 2)) + ' PV)', false, u]);
          else so.push([u.tipo, (u.tipo === 'ref' ? '✨ Copiar o Reforço ' : '☠️ Copiar a Penalidade ') + u.e.nome + ' (' + u.e.faz + ', de ' + u.quem + ')', u.tipo === 'pen', u]); });
        linhasR.forEach(l => { const inim = ini(l), t = T(l.alvo); l.ef = [];
          so.filter(s => s[2] === inim).forEach((s, q) => l.ef.push({ k: 'fn', on: q === 0, grpEx: 'sop', txt: s[1], fn: x => {
            if (s[0] === 'cura') cura12(x, r.aprim ? s[3].v : Math.floor(s[3].v / 2), c);
            else { const e = JSON.parse(JSON.stringify(s[3].e));""")
# Triagem Fria: corrida grátis
rep("    if (v === 'n12asas') return iniciarModo({ t: 'mover', gratis: 'Asas de Dragão', desl: 1 });",
    "    if (v === 'n12asas') return iniciarModo({ t: 'mover', gratis: 'Asas de Dragão', desl: 1 });\n    if (v === 'n12triagem') { const a = triagemAlvo(c); if (!a) return; return iniciarModo({ t: 'mover', gratis: 'Triagem Fria', desl: 2, rumo: [a] }); }")
rep("""    if (bt12(c, 'asas') && !temEf(c, 'besta12')) h += btn(""",
    """    if (kP(c) === 'sutura' && !pOff(c, 'Triagem Fria') && c.pos) { const a = triagemAlvo(c); h += btn('data-pasv="n12triagem"', '🩺', 'TRIAGEM: CORRER 2 CASAS', 'sem ação · 1x por turno · em direção a ' + (a ? CH[a.k].nome + ' (' + a.pv + ' PV)' : 'quem tem menos PV'), (c.usadas || []).includes('Triagem Fria') ? 'já usado neste turno' : c.imo ? 'Imóvel' : !a ? 'nenhum aliado no tabuleiro' : dP(c.pos, a) <= 1 ? 'já está ao lado de ' + CH[a.k].nome : ''); }
    if (bt12(c, 'asas') && !temEf(c, 'besta12')) h += btn(""")
rep("  const faminto12 = c =>", "  function triagemAlvo(c){ const L = S.times[timeDe(c)].filter(x => x !== c && !x.elim && x.pos); return L.sort((a, b) => a.pv - b.pv || dP(c.pos, a) - dP(c.pos, b))[0] || null; }\n  const faminto12 = c =>")
open(p, 'w', encoding='utf-8').write(s); print('sutura ok')
