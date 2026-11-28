# 2026-11-28 (Derec): Selvagem com estágios da Fome acumulados e Inquieto = voo grátis de 1 casa + atravessa
# (sai o +1 de deslocamento e o movimento da Baforada); Cromo com Atualização por inimigo (como a Armadura Adaptativa).
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:70], s.count(a)); s = s.replace(a, b)
rep("  const faminto12 = c => kP(c) === 'selvagem' && (fomeDe(c) === 'fam' || temEf(c, 'besta12'));",
    "  const faminto12 = c => kP(c) === 'selvagem' && (fomeDe(c) === 'fam' || temEf(c, 'besta12'));\n  // estágios acumulam: Inquieto tem os Tentáculos; Faminto tem Tentáculos e Asas\n  const BST12 = ['kraken', 'asas', 'garras'], bt12 = (c, b) => kP(c) === 'selvagem' && !pOff(c, 'Fome Incontrolável') && (temEf(c, 'besta12') || BST12.indexOf(c.bestia || 'kraken') >= BST12.indexOf(b));")
rep("(c.bestia === 'kraken' || temEf(c, 'besta12'))", "bt12(c, 'kraken')", 2)
rep("(c.bestia === 'garras' || temEf(c, 'besta12'))", "bt12(c, 'garras')", 3)
rep("    if (kP(c) === 'selvagem' && k === 'ds' && (c.bestia === 'asas' || temEf(c, 'besta12'))) v += 1;\n", "")
rep("""    if (kP(c) === 'selvagem' && c.bestia === 'asas' && !temEf(c, 'besta12')) h += btn('data-pasv="n12asas"', '🐉', 'ASAS: MOVER 2', 'sem ação · antes da Baforada · 1x por turno', (c.usadas || []).includes('Baforada') ? 'só antes da Baforada' : (c.usadas || []).includes('Asas de Dragão') ? 'já usado neste turno' : c.imo ? 'Imóvel' : '');""",
    """    if (bt12(c, 'asas') && !temEf(c, 'besta12')) h += btn('data-pasv="n12asas"', '🐉', 'ASAS: VOAR 1 CASA', 'sem ação · 1x por turno · atravessa personagens e Obstáculos', (c.usadas || []).includes('Asas de Dragão') ? 'já usado neste turno' : c.imo ? 'Imóvel' : '');""")
rep("    if (v === 'n12asas') return iniciarModo({ t: 'mover', gratis: 'Asas de Dragão', desl: 2 });", "    if (v === 'n12asas') return iniciarModo({ t: 'mover', gratis: 'Asas de Dragão', desl: 1 });")
rep("(kP(c) === 'selvagem' && c.bestia === 'asas')", "(bt12(c, 'asas') && !temEf(c, 'besta12'))")
rep("asas: ['Asas de Dragão', '🐉', '+1 casa e atravessa personagens e Obstáculos ao se mover']", "asas: ['Asas de Dragão', '🐉', 'voa 1 casa grátis por turno e atravessa personagens e Obstáculos ao se mover']")
rep("bs ? 'Besta Solta: conta como os três estágios (a Fome não sobe)' : MB12[FOME12[f][3]][0] + ' · dano causado:",
    "bs ? 'Besta Solta: conta como os três estágios (a Fome não sobe)' : ['sac', 'inq', 'fam'].slice(0, ['sac', 'inq', 'fam'].indexOf(f) + 1).map(k => MB12[FOME12[k][3]][0]).join(' + ') + ' · dano causado:")
# Cromo: Atualização por inimigo
rep("    if (kP(c) === 'cromo' && !pOff(c, 'Atualização') && c.atu) { v += c.atu; nt.push('Atualização: +' + c.atu + ' de dano'); }",
    "    if (kP(c) === 'cromo' && !pOff(c, 'Atualização')) { const av = (c.atuM || {})[refDe(t)] || 0; if (av) { v += av; nt.push('Atualização: +' + av + ' de dano contra ' + CH[t.k].nome); } }")
rep("if (hit.length) { c.atu = Math.min(2, (c.atu || 0) + 1); msg.push('⚙️ Atualização: +' + c.atu + ' de dano nos próximos ataques'); } else if (c.atu) { c.atu = 0; msg.push('⚙️ Atualização zerou (errou)'); }",
    "if (hit.length) { const m = c.atuM = c.atuM || {}; hit.forEach(l => { const t = S.times[l.alvo[0]][l.alvo[1]], rf = refDe(t); m[rf] = Math.min(2, (m[rf] || 0) + 1); msg.push('⚙️ Atualização: +' + m[rf] + ' de dano nos próximos ataques contra ' + CH[t.k].nome); }); } else if (c.atuM && Object.keys(c.atuM).length) { c.atuM = {}; msg.push('⚙️ Atualização zerou (errou)'); }")
rep("if (c.atu && !pOff(c, 'Atualização')) c.atu = 0;", "if (!pOff(c, 'Atualização')) c.atuM = {};")
rep("    if (!pOff(c, 'Atualização')) c.atu = Math.min(2, (c.atu || 0) + 1);", "    if (!pOff(c, 'Atualização')) { const m = c.atuM = c.atuM || {}, rf = refDe(t); m[rf] = Math.min(2, (m[rf] || 0) + 1); }")
open(p, 'w', encoding='utf-8').write(s); print('selv/cromo ok')
# + Rasgar: if (bt12(c, 'garras')) (parênteses repostos depois do replace)
