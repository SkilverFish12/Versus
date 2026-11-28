# 2026-11-28: 3 cenários novos (34-36): Quartel em Chamas, Estúdio das Lutas do Poder, Hospital São Lázaro.
# Manual (cap07h) e app (DATA.cen + regras automáticas). Pedido do Derec: "aplique os cenários".
import json, shutil, os
B = '/mnt/project-files/versus/'
BK = B + 'backups_2026-11-05/antes_1128cen/'; os.makedirs(BK, exist_ok=True)
for f in ('Versus_Jogo.html', 'Versus_Manual_1a_Edicao.html', 'contracapas/build/js_1127.js'): shutil.copy(B + f, BK + os.path.basename(f))
S = '<strong>'; E = '</strong>'
CEN = [
 dict(key='quartel', icon='🚒', nome='QUARTEL EM CHAMAS', cor='#d8401a', helper=None,
  lore='O quartel onde a Sirene trabalha, na noite do incêndio que ela nunca esqueceu. O fogo não para de andar, e só a água segura ele.',
  regra=f'O fogo começa na casa central ({S}F6{E}). No fim de cada rodada, role 1d6 para a direção (1 Nordeste, 2 Leste, 3 Sudeste, 4 Sudoeste, 5 Oeste, 6 Noroeste): cada casa em chamas acende a casa vizinha nessa direção. Quem começar o turno numa casa em chamas sofre {S}3 de dano{E}. As casas {S}C1, C8, I1 e I8{E} são Hidrantes: quem estiver num Hidrante ou ao lado dele pode gastar {S}1 ação{E} para apagar as 2 casas em chamas mais próximas dele (a até 3 casas). A Mangueira da Sirene também apaga as casas em chamas da linha.',
  dl='PRESSÃO', dica='O fogo cresce rodada após rodada. Quem cuida dos Hidrantes perde ações, mas ganha espaço para o time.'),
 dict(key='estudio', icon='🎤', nome='ESTÚDIO DAS LUTAS DO PODER', cor='#c8287a', helper=None,
  lore='O estúdio de TV onde o Apresentador comanda as Lutas do Poder. A plateia vota a cada intervalo, e quem dá o melhor show ganha a noite.',
  regra=f'No fim de cada rodada, o personagem que causou mais dano naquela rodada vira o {S}Astro da Noite{E}: {S}+1 dado{E} em todos os testes durante a rodada seguinte (empate: ninguém). A casa central ({S}F6{E}) é o Palco: quem começar o turno nele tem {S}+1 casa de alcance{E} e {S}−1 na Defesa{E} até o fim do turno, porque todo mundo está olhando.',
  dl='ESTRATÉGIA', dica='Times que concentram o dano num só personagem ganham o Astro quase toda rodada.'),
 dict(key='hospital', icon='🏥', nome='HOSPITAL SÃO LÁZARO', cor='#4a9aa0', helper=None,
  lore='O hospital abandonado onde a Sutura aprendeu a desmontar o próprio corpo. Ainda há macas pelos corredores, e ninguém sabe quem as arruma.',
  regra=f'As casas {S}D2, D8, F4, F8, H2 e H8{E} são Macas. Quem começar o turno ferido numa Maca recupera {S}4 PV{E}, e aquela Maca some (cada uma cura uma vez só). Quem estiver numa Maca tem {S}−1 na Defesa{E}, porque está deitado.',
  dl='ESTRATÉGIA', dica='Correr para a Maca no meio da luta é um risco: cura, mas deixa o personagem mais fácil de acertar até o próximo turno dele.'),
]
def painel(n, c):
    return (f'<div class="panel panel-white"><div class="section-title" style="--accent:{c["cor"]}">{n} · {c["icon"]} {c["nome"]}</div>'
            f'<p style="font-style:italic;color:#555;font-size:13px">{c["lore"]}</p><p>{c["regra"]}</p>'
            f'<div class="callout"><span class="callout-label">{c["dl"]}</span><p style="margin:0">{c["dica"]}</p></div></div>')
def pagina(sid, ini, cs):
    ps = [painel(ini + i, c) for i, c in enumerate(cs)]
    rows = '<div class="panels" style="grid-template-columns:1fr 1fr">' + ''.join(ps[:2]) + '</div>'
    rows += '<div class="panels" style="grid-template-columns:1fr;max-width:50%;margin:0 auto">' + ps[2] + '</div>'
    return (f'<section class="folha" id="{sid}" data-label="CAP. 07 · MAIS CENÁRIOS">\n<div class="page"><div class="page-header"><span>VERSUS · COMBATES CÔMICOS</span><span>CAPÍTULO 07 · CENÁRIOS</span></div>' + rows + '</div>\n</section>\n')
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)

JS = [  # (antigo, novo, também no js_1127.js)
 ("  const CONTEINER = ['D3', 'D7', 'H3', 'H7'],",
  "  const HIDR = ['C1', 'C8', 'I1', 'I8'], MACAS = ['D2', 'D8', 'F4', 'F8', 'H2', 'H8'];\n  const fogoEm = id => S.cen === 'quartel' && !!S.ce && (S.ce.fogo || []).includes(id), macaEm = id => S.cen === 'hospital' && !!S.ce && (S.ce.macas || []).includes(id);\n  const fogoPerto = c => (!c.pos || !S.ce) ? [] : (S.ce.fogo || []).filter(id => dist(id, c.pos) <= 3).sort((a, b) => dist(a, c.pos) - dist(b, c.pos)).slice(0, 2);\n  const CONTEINER = ['D3', 'D7', 'H3', 'H7'],", False),
 ("    if (S.cen === 'porto' && CONTEINER.includes(c.id)) k.push('conteiner');",
  "    if (S.cen === 'porto' && CONTEINER.includes(c.id)) k.push('conteiner');\n    if (fogoEm(c.id)) k.push('chamas');\n    if (S.cen === 'quartel' && HIDR.includes(c.id)) k.push('hidrante');\n    if (macaEm(c.id)) k.push('maca');\n    if (S.cen === 'estudio' && c.id === 'F6') k.push('palco');", False),
 ("  .hx.conteiner polygon{",
  "  .hx.chamas polygon{fill:#ff8040; stroke:#a02a00; stroke-width:2}\n  .hx.hidrante polygon{fill:#e04040; stroke:#7a1010}\n  .hx.maca polygon{fill:#d8f0f0; stroke:#2a8a90; stroke-width:2.5}\n  .hx.palco polygon{fill:#ffd860; stroke:#c8287a; stroke-width:3}\n  .hx.conteiner polygon{", False),
 ("    if (S.cen === 'porto') leg.push(",
  "    if (S.cen === 'quartel') leg.push('🔥 Casa em chamas (começar o turno nela: 3 de dano) · 🚒 Hidrante (1 ação: apaga as 2 chamas mais próximas)');\n    if (S.cen === 'estudio') leg.push('🎤 Palco (começar o turno nele: +1 casa de alcance e −1 Defesa)');\n    if (S.cen === 'hospital') leg.push('🏥 Maca (começar o turno ferido nela: +4 PV, uma vez; deitado: −1 Defesa)');\n    if (S.cen === 'porto') leg.push(", False),
 ("    if (S.cen === 'quarentena') return ['🦠",
  "    if (S.cen === 'quartel') return ['🚒 Casas em chamas: <b>' + (((S.ce && S.ce.fogo) || []).join(', ') || 'nenhuma') + '</b>. Começar o turno nelas: 3 de dano. No fim da rodada o fogo anda (1d6). Hidrantes em C1, C8, I1 e I8 (aplicado sozinho).', false];\n"
  "    if (S.cen === 'estudio') { const a = S.ce && S.ce.astro && porRef(S.ce.astro); return ['🎤 Astro da Noite: <b>' + (a && !a.elim ? CH[a.k].nome : 'ninguém') + '</b> (+1 dado nesta rodada). Quem causar mais dano na rodada vira o próximo Astro. Palco em F6: +1 alcance e −1 Defesa (aplicado sozinho).', false]; }\n"
  "    if (S.cen === 'hospital') return ['🏥 Macas livres: <b>' + (((S.ce && S.ce.macas) || []).join(', ') || 'nenhuma') + '</b>. Começar o turno ferido numa: +4 PV e ela some. Deitado na Maca: −1 Defesa (aplicado sozinho).', false];\n"
  "    if (S.cen === 'quarentena') return ['🦠", False),
 ("    if (S.cen === 'porto') { ce.caixas = CAIXAS.slice(); }",
  "    if (S.cen === 'porto') { ce.caixas = CAIXAS.slice(); }\n    if (S.cen === 'quartel' && !ce.fogo) { ce.fogo = ['F6']; }\n    if (S.cen === 'hospital' && !ce.macas) { ce.macas = MACAS.slice(); }\n    if (S.cen === 'estudio' && !ce.danoR) { ce.danoR = {}; ce.astro = null; }", False),
 ("        if (S.cen === 'alenya' && !c.elim && c.pos && FENDAS.includes(c.pos)",
  "        if (S.cen === 'quartel' && !c.elim && c.pos && fogoEm(c.pos)) { const q = sofrerDano(c, 3, { zona: true }); const tq = q.real ? '−' + q.real + ' PV' : 'sem dano'; msg += ' Chamas: ' + tq + '.'; aviso = (aviso ? aviso + ' · ' : '') + '🔥 Chamas: ' + tq; }\n"
  "        if (S.cen === 'hospital' && !c.elim && c.pos && macaEm(c.pos) && c.pv < c.max) { const cv = cura12(c, 4); if (cv) { S.ce.macas = S.ce.macas.filter(z => z !== c.pos); msg += ' Maca: +' + cv + ' PV.'; aviso = (aviso ? aviso + ' · ' : '') + '🏥 Maca: +' + cv + ' PV'; } }\n"
  "        if (S.cen === 'estudio' && !c.elim && c.pos === 'F6') { aplicarEf(c, { nome: 'Palco', autor: 'Cenário', faz: '+1 casa de alcance e −1 na Defesa', acaba: 'no fim deste turno', exp: { t: 'fim', ref: j + ',' + i, pula: 0 }, mods: { df: -1 }, alcAm: 1 }); msg += ' Palco: +1 alcance e −1 Defesa.'; aviso = (aviso ? aviso + ' · ' : '') + '🎤 Palco: +1 alcance, −1 Defesa'; }\n"
  "        if (S.cen === 'alenya' && !c.elim && c.pos && FENDAS.includes(c.pos)", False),
 ("    const cdf = (S.cen === 'centro' && c.pos && c.pos !== 'F6' && dist(c.pos, 'F6') === 1) ? 1 : 0;",
  "    const cdf = ((S.cen === 'centro' && c.pos && c.pos !== 'F6' && dist(c.pos, 'F6') === 1) ? 1 : 0) - (c.pos && macaEm(c.pos) ? 1 : 0);", False),
 ("  function cenFimRodada(r){\n    const out = [];",
  "  function cenFimRodada(r){\n    const out = [];\n"
  "    if (S.cen === 'quartel' && S.ce && (S.ce.fogo || []).length) { const n = d(6), di = ONDA_DI[n - 1], F = S.ce.fogo, nv = [];\n"
  "      F.forEach(id => { const p = viz(id, di); if (p && !F.includes(p) && !nv.includes(p)) nv.push(p); }); S.ce.fogo = F.concat(nv);\n"
  "      out.push('🔥 O fogo anda para ' + ['Nordeste', 'Leste', 'Sudeste', 'Sudoeste', 'Oeste', 'Noroeste'][n - 1] + ' (d6 = ' + n + ')' + (nv.length ? ': acendeu ' + nv.join(', ') : '')); }\n"
  "    if (S.cen === 'estudio' && S.ce) { const D = S.ce.danoR || {}, ks = Object.keys(D).filter(k => D[k] > 0).sort((a, b) => D[b] - D[a]); S.ce.danoR = {};\n"
  "      const top = ks.length && (ks.length === 1 || D[ks[0]] > D[ks[1]]) ? porRef(ks[0]) : null; S.ce.astro = top && !top.elim ? refDe(top) : null;\n"
  "      if (top && !top.elim) { aplicarEf(top, { nome: 'Astro da Noite', autor: 'Cenário', faz: '+1 dado em todos os testes', acaba: 'no fim da rodada ' + (r + 1), exp: { t: 'rod', ate: r + 1, fixo: true }, mods: { dd: 1 } }); out.push('🎤 Astro da Noite: ' + CH[top.k].nome + ' (' + D[ks[0]] + ' de dano), +1 dado na próxima rodada'); }\n"
  "      else out.push('🎤 Ninguém virou o Astro da Noite' + (ks.length ? ' (empate)' : '')); }", False),
 ("    if (S.cen === 'quarentena') it.push(['🦠',",
  "    if (S.cen === 'quartel') it.push(['🔥', 'O FOGO ANDA', 'Rola 1d6 para a direção, e cada casa em chamas acende a vizinha (aplicado ao fechar a rodada).']);\n"
  "    if (S.cen === 'estudio') it.push(['🎤', 'ASTRO DA NOITE', 'Quem causou mais dano nesta rodada ganha +1 dado na próxima (aplicado ao fechar a rodada).']);\n"
  "    if (S.cen === 'quarentena') it.push(['🦠',", False),
 # dano causado na rodada (Estúdio)
 ("  function depoisDano12(t, v, o, q){\n    if (!t || !q || !o) return;",
  "  function depoisDano12(t, v, o, q){\n    if (!t || !q || !o) return;\n    if (S.cen === 'estudio' && S.ce && q.real > 0 && !o.zona && S.ativo) { const a = o.atk || ativoC(); if (a && timeDe(a) !== timeDe(t)) { S.ce.danoR = S.ce.danoR || {}; const k = refDe(a); S.ce.danoR[k] = (S.ce.danoR[k] || 0) + q.real; } }", True),
 # Hidrante (botão no painel) e Mangueira apaga as chamas
 ("  function btns12(c, btn){\n    let h = ''; const j = timeDe(c), tk = tk12(), r = restam(c);",
  "  function btns12(c, btn){\n    let h = ''; const j = timeDe(c), tk = tk12(), r = restam(c);\n    if (S.cen === 'quartel' && c.pos && HIDR.some(z => dist(z, c.pos) <= 1) && fogoPerto(c).length) h += btn('data-pasv=\"n12hid\"', '🚒', 'APAGAR O FOGO', '1 ação · Hidrante · apaga ' + fogoPerto(c).join(' e '), r < 1 ? 'sem ações' : '');", True),
 ("  function clique12(c, b){\n    const v = b.dataset.n12 || b.dataset.pasv, j = timeDe(c), tk = tk12(), nm = CH[c.k].nome;",
  "  function clique12(c, b){\n    const v = b.dataset.n12 || b.dataset.pasv, j = timeDe(c), tk = tk12(), nm = CH[c.k].nome;\n    if (v === 'n12hid') { const L = fogoPerto(c); if (!L.length || restam(c) < 1) return; return mudar(() => { c.gastas += 1; S.ce.fogo = S.ce.fogo.filter(id => !L.includes(id)); }, '🚒 ' + nm + ' abriu o Hidrante e apagou ' + L.join(' e ') + ' (1 ação).'); }", True),
 ("      case 'Mangueira': { const L = casasLinha(), est = (S.est || []).filter(z => z.dono !== aj && L.includes(z.cell) && !(ESTI[z.tipo] && ESTI[z.tipo][2]));",
  "      case 'Mangueira': { const L = casasLinha(), est = (S.est || []).filter(z => z.dono !== aj && L.includes(z.cell) && !(ESTI[z.tipo] && ESTI[z.tipo][2]));\n        { const fg = S.cen === 'quartel' && S.ce ? (S.ce.fogo || []).filter(id => L.includes(id)) : []; if (fg.length) extras.push(supFx('💦 O jato apaga as chamas em ' + fg.join(', '), () => { S.ce.fogo = S.ce.fogo.filter(id => !fg.includes(id)); })); }", True),
]
js = open(B + 'contracapas/build/js_1127.js', encoding='utf-8').read()
for f, app in [('Versus_Manual_1a_Edicao.html', False), ('Versus_Jogo.html', True)]:
    s = open(B + f, encoding='utf-8').read()
    assert 'QUARTEL EM CHAMAS' not in s
    s = s.replace('Trinta e três arenas', 'Trinta e seis arenas')
    i = s.find('<section class="folha" id="cap08"'); assert i > 0 and s.count('id="cap07g"') == 1
    s = s[:i] + pagina('cap07h', 34, CEN) + s[i:]
    if app:
        i = s.find('const DATA = ') + 13; D, end = json.JSONDecoder().raw_decode(s, i)
        assert len(D['cen']) == 33; D['cen'] += CEN
        s = s[:i] + json.dumps(D, ensure_ascii=False).replace('</', '<\\/') + s[end:]
        for a, b, nj in JS:
            s = rep(s, a, b)
            if nj: js = rep(js, a, b)
    open(B + f, 'w', encoding='utf-8').write(s); print(f, 'ok')
open(B + 'contracapas/build/js_1127.js', 'w', encoding='utf-8').write(js)
