# Treinos por personagem (Selvagem, Sutura) + menu HISTÓRIAS
import sys
F = sys.argv[1]
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:80])
    s = s.replace(a, b)

LIC = r"""
      // ── TREINOS DE PERSONAGEM ──
      (() => {
        const fomeL = () => [...$$('#ptAcao .ac-linha')].find(e => /FOME/.test(e.textContent)) || $('#ptAcao');
        const cel = id => () => $('#ptBoard g.hx[data-cell="' + id + '"]');
        const celP = id => t => !!(t.closest && t.closest('#ptBoard [data-cell="' + id + '"]'));
        const pBt = (re, nome, x) => ({ alvo: () => habBt(re), permite: habPerm(re), ok: () => !!(modo && modo.t === 'hab') || aberto('mAcao'), t: nome, x });
        const pPas = (k, nome, gr, x) => ({ alvo: '#ptAcao [data-pasv="' + k + '"]', permite: '#ptAcao [data-pasv="' + k + '"]', ok: () => !!(modo && modo.gratis === gr), t: nome, x });
        const pCasa = (key, id, nome, x) => ({ alvo: cel(id), permite: celP(id), ok: () => C(key).pos === id, t: nome, x });
        const pDir = (id, x) => ({ alvo: cel(id), permite: celP(id), ok: () => !!$('#ptAcao [data-confirmar]'), t: 'Escolha a direção', x });
        const pUsar = x => ({ alvo: '#ptAcao [data-confirmar]', permite: '#ptAcao [data-confirmar]', ok: () => aberto('mAcao'), t: 'Confirme', x: x || 'Toque em <b>USAR ▶</b>.' });
        const pDireto = x => ({ alvo: () => $('#rsAplicar') || $('#rsRolar'), permite: '#rsAplicar, #rsRolar', ok: () => !aberto('mAcao'), t: 'Aplicar', x });
        const vez0 = () => { S.vez = 0; render(); };
        const SEL_A = ['selvagem', 'sutura', 'kael'], SUT_A = ['sutura', 'bigorna', 'selvagem'], INI = ['johnny', 'torre', 'mira'];
        const fome = (f, b) => () => { const c = C('selvagem'); c.fome = f; c.bestia = b; c.danoT = 0; };
        return [
      { id: 'p-selvagem', key: 'selvagem', nivel: 'PERSONAGEM', n: 1, ic: '🐺', c: 'var(--red)', nome: 'Selvagem', desc: 'Combatente. A Fome em três estágios, como cada fera muda as habilidades e a Besta Solta.',
        cena: () => cena({ a: SEL_A, b: INI, pos: { selvagem: 'H5', sutura: 'K5', kael: 'K3', johnny: 'F5', torre: 'D7', mira: 'C4' } }),
        passos: [
          { t: 'Treino: Selvagem', x: 'O Selvagem é um <b>Combatente</b> de 25 PV que ataca com <b>Físico</b>. Três feras vivem dentro dele: um Kraken, um Dragão e um Lobisomem. Quanto mais tempo ele passa sem causar dano, mais elas tomam o corpo dele.<br><br>Neste treino você vai ver cada estágio da Fome, o que muda nos inimigos e a Suprema.' },
          pQuem('selvagem', 'o Selvagem'),
          { alvo: fomeL, t: '🍖 Fome Incontrolável', x: 'A passiva dele. A Fome tem 3 estágios e cada um tem uma <b>cota</b> de dano:<br>🐙 <b>Saciado</b> (cota 6) · 🐉 <b>Inquieto</b> (cota 8) · 🐺 <b>Faminto</b> (cota 10).<br><br>No fim do turno, se o dano que ele causou chegou à cota, ele volta a Saciado. Se não chegou, a Fome sobe um estágio. Os estágios acumulam: cada fera nova vem sem esconder as anteriores.' },
          pBt(/MORDIDA/, '🐙 Tentáculos de Kraken', 'Saciado, ele tem os <b>Tentáculos</b>: Golpes ganham +1 casa de alcance e quem ele acerta é puxado 1 casa. Por isso a Mordida (normalmente adjacente) alcança o Predador a 2 casas.<br><br>Toque em <b>MORDIDA FAMINTA</b>.'),
          pAlvo('johnny', 'o Predador', 'A Mordida só mira inimigos. Toque no <b>PREDADOR</b>.'),
          pRolar('alto'),
          pAplicar('Toque em <b>APLICAR</b>: 4 de dano no Predador, e os Tentáculos puxam ele 1 casa para perto do Selvagem.'),
          { alvo: fomeL, t: 'Contando o dano', x: 'A linha da Fome conta o dano do turno: <b>4 de 6</b>. Faltam 2 para a cota.' },
          pEncerrar('selvagem', 'Vamos ver o que acontece quando ele não bate a cota. Toque em <b>✓ ENCERRAR TURNO</b>.'),
          { antes: () => cena({ a: SEL_A, b: INI, pos: { selvagem: 'I5', sutura: 'K5', kael: 'K3', johnny: 'I3', torre: 'F7', mira: 'E7' }, fn: fome('inq', 'asas') }),
            t: '🐉 Inquieto', x: 'Ele terminou o turno abaixo da cota, então a Fome subiu para <b>Inquieto</b> (cota 8). Os Tentáculos continuam e chegam as <b>Asas de Dragão</b>.<br><br>No treino, pulamos para o próximo turno dele.' },
          pQuem('selvagem', 'o Selvagem'),
          pPas('n12asas', 'Asas de Dragão', 'Asas de Dragão', 'Inquieto, uma vez por turno ele voa 1 casa <b>sem gastar ação</b>. E sempre que se move (no voo ou no MOVER) atravessa personagens e Obstáculos.<br><br>Toque em <b>ASAS: VOAR 1 CASA</b>.'),
          pCasa('selvagem', 'H5', 'Voe', 'Toque na casa <b>H5</b>, logo acima dele.'),
          pBt(/BAFORADA/, 'Baforada', 'O Dragão sopra fogo: <b>5 de dano em todo inimigo na linha</b> de 4 casas. Aliados na linha não sofrem nada.<br><br>Toque em <b>BAFORADA</b>.'),
          pDir('G6', 'Linhas pedem uma direção. Toque na casa amarela <b>G6</b>, rumo à Torre e à Mira.'),
          pUsar('As duas estão na linha. Toque em <b>USAR ▶</b>.'),
          pRolar('alto', 'Um teste contra cada inimigo da linha. Toque em <b>ROLAR</b>.'),
          pAplicar('Toque em <b>APLICAR</b>: Torre e Mira perdem 5 PV cada.'),
          { alvo: fomeL, t: 'Ainda faltou', x: '<b>Inquieto pede 8</b>. A Baforada fez 5 em cada inimigo, mas a cota conta o dano por alvo? Não: conta o total do turno. Veja na linha quanto ele já causou. Se chegou a 8, ele volta a Saciado; se não, sobe para Faminto.' },
          pEncerrar('selvagem'),
          { antes: () => cena({ a: SEL_A, b: INI, pos: { selvagem: 'H5', sutura: 'K5', kael: 'K3', johnny: 'G5', torre: 'H6', mira: 'C4' }, fn: fome('fam', 'garras') }),
            t: '🐺 Faminto', x: 'Agora ele está <b>Faminto</b> (cota 10): Tentáculos, Asas e <b>Garras de Lobisomem</b>, que dão <b>+2 de dano e +1 dado</b> nos Golpes. A Mordida passa a causar 4 + 3 + 2 de dano e cura 3 PV.<br><br><b>Cuidado:</b> se terminar o turno Faminto sem bater a cota, ele perde 3 PV.' },
          pQuem('selvagem', 'o Selvagem'),
          pBt(/ABRA/, 'Abraço do Kraken', 'Tentáculos apertam todo inimigo <b>adjacente</b>: 4 de dano e eles ficam <b>Imóveis</b> até o início do próximo turno dele (Saciado, vale no Raio 1 e no Raio 2).<br><br>Toque em <b>ABRAÇO DO KRAKEN</b>.'),
          pUsar('Predador e Torre estão colados nele. Toque em <b>USAR ▶</b>.'),
          pRolar('alto'),
          pAplicar('Toque em <b>APLICAR</b>: com as Garras, são 6 de dano em cada um, e os dois ficam Imóveis (selo ⛓ na ficha deles).'),
          { alvo: fomeL, t: 'Cota batida', x: '12 de dano, acima da cota de 10. No fim do turno ele <b>volta a Saciado</b>: acalma, mas perde as Garras e as Asas.<br><br>É a escolha do Selvagem: segurar o dano para ficar mais forte, ou soltar tudo para não perder PV.' },
          pEncerrar('selvagem'),
          { antes: () => cena({ a: SEL_A, b: INI, med: [3, 2], pos: { selvagem: 'F5', sutura: 'K5', kael: 'K4', johnny: 'A2', torre: 'D3', mira: 'B1' } }),
            t: '★ Besta Solta', x: 'O time tem 3 de Medidor, o preço da Suprema. <b>Besta Solta</b>: por 2 rodadas ele vira um Kraken gigante.' },
          pQuem('selvagem', 'o Selvagem'),
          { alvo: '#ptAcao [data-hab="sup"]', permite: '#ptAcao [data-hab="sup"]', ok: () => !!(modo && modo.t === 'hab') || aberto('mAcao'), t: 'Use a Suprema', x: 'Toque em <b>★ BESTA SOLTA</b>.' },
          pDireto('Sem teste. Toque em <b>APLICAR</b>.'),
          { alvo: '#ptBoard .tb-svg', t: 'Kraken gigante', x: 'Ele ocupa o <b>Raio 1</b>, fica Imóvel e ninguém consegue empurrar, puxar ou arrastar ele. Conta como os três estágios da Fome ao mesmo tempo, e a Fome não sobe. Só não pode usar a Baforada.' },
          { antes: () => { const c = C('selvagem'); c.gastas = 0; render(); }, alvo: '#ptAcao [data-pasv="n12krak"]', permite: '#ptAcao [data-pasv="n12krak"]', ok: () => !!(modo && modo.t === 'hab'), t: '🐙 Tentáculo do Kraken', x: 'O Ataque Básico dele vira um tentáculo em <b>Linha 10</b>, que acerta todos os inimigos na linha. (No treino, devolvemos as ações para você ver o próximo turno.)<br><br>Toque em <b>TENTÁCULO DO KRAKEN</b>.' },
          pDir('E4', 'Toque na casa amarela <b>E4</b>, rumo à Torre e à Mira.'),
          pUsar(),
          pRolar('alto'),
          pAplicar('Toque em <b>APLICAR</b>: cada inimigo acertado sofre o dano e é <b>puxado até ficar colado no Kraken</b>. A Mira para atrás da Torre, porque a Torre ocupa o caminho.'),
          { antes: () => cena({ a: SEL_A, b: INI, pos: { selvagem: 'H5', sutura: 'K5', kael: 'K3', johnny: 'A3', torre: 'B6', mira: 'E5' }, fn: () => { fome('fam', 'garras')(); C('mira').pv = 9; } }),
            t: '🎯 Desafio', x: 'Agora sem dados combinados. O Selvagem está <b>Faminto</b> e a Mira está com 9 PV, a 3 casas.<br><br><b>Derrube a Mira neste turno.</b> Dica: chegue perto e lembre que a Mordida Faminta tem +1 casa de alcance pelos Tentáculos.' },
          { alvo: '#ptAcao', permite: t => !(t.closest && t.closest('[data-fimturno]')), ok: () => { const m = C('mira'); return !!(m && m.elim); }, t: 'Sua vez', x: 'Derrube a Mira. Se os dados não ajudarem, toque em <b>SAIR</b> e comece o treino de novo pelo menu.' },
          { fim: true, t: 'Treino concluído!', x: 'Você viu os três estágios da Fome, as feras acumulando, o Abraço que prende, a Baforada em linha e a Besta Solta.' }
        ] },
      { id: 'p-sutura', key: 'sutura', nivel: 'PERSONAGEM', n: 2, ic: '🩺', c: 'var(--green, #2a9d5a)', nome: 'Sutura', desc: 'Apoiadora. Triagem Fria, as três Peças, a Segunda Opinião que copia efeitos e a Doadora Universal.',
        cena: () => cena({ a: SUT_A, b: INI, pos: { sutura: 'K6', bigorna: 'H6', selvagem: 'F5', johnny: 'D5', torre: 'C7', mira: 'B3' }, fn: () => { C('bigorna').pv = 20; } }),
        passos: [
          { t: 'Treino: Sutura', x: 'A Sutura é uma <b>Apoiadora</b> de 25 PV que ataca com <b>Astúcia</b>. Ela faz as contas antes de tratar alguém: só cuida de quem ainda compensa salvar.<br><br>Neste treino você vai ver como ela ajuda os aliados e como copia efeitos de qualquer personagem.' },
          pQuem('sutura', 'a Sutura'),
          { alvo: '#ptAcao [data-pasv="n12triagem"]', t: '🩺 Triagem Fria', x: 'A passiva dela tem duas partes:<br>• Curas dela valem <b>+3</b> em aliado com metade dos PV ou menos e <b>−2</b> acima disso. A Bigorna está com 20 de 45, então recebe o bônus.<br>• Uma vez por turno, <b>sem gastar ação</b>, ela corre 2 casas em direção ao aliado com menos PV.' },
          pPas('n12triagem', 'Corra até o ferido', 'Triagem Fria', 'Toque em <b>TRIAGEM: CORRER 2 CASAS</b>.'),
          pCasa('sutura', 'I6', 'Escolha a casa', 'As casas amarelas são as que chegam mais perto da Bigorna. Toque em <b>I6</b>.'),
          pBt(/PEÇA/, 'Peça de Reposição', 'Ela desmonta uma parte do corpo e instala num aliado adjacente. São <b>3 Peças</b>, no máximo uma por aliado, e nunca nela mesma.<br><br>Toque em <b>PEÇA DE REPOSIÇÃO</b>.'),
          pAlvo('bigorna', 'a Bigorna'),
          { alvo: '#mAcao [data-op="2"]', permite: '#mAcao [data-op="2"]', ok: () => !!$('#mAcao [data-op="2"].on'), t: 'Escolha a Peça', x: '👁️ <b>Olho Cirúrgico</b>: +1 dado nos ataques e ignora bônus de Defesa de Estruturas e cenário.<br>🦾 <b>Braço Auxiliar</b>: quando o aliado acerta, a Sutura faz um Ataque Básico de Astúcia no mesmo alvo, de onde estiver.<br>🫀 <b>Coração Sobressalente</b>: no início de cada turno do aliado, +3 PV e tira 1 Penalidade.<br><br>Toque em <b>CORAÇÃO SOBRESSALENTE</b>.' },
          pAplicar('Toque em <b>APLICAR</b>. A Peça fica na Bigorna até a Sutura usar a habilidade de novo para trocar ou mover essa Peça.'),
          pEncerrar('sutura'),
          Object.assign(pQuem('bigorna', 'a Bigorna'), { antes: vez0, t: 'O turno da Bigorna', x: 'No treino, pulamos o turno do inimigo. Toque em <b>BIGORNA</b> para começar o turno dela.' }),
          { alvo: '.ac-stat', t: '🫀 O Coração bateu', x: 'No início do turno, a Bigorna recuperou <b>6 PV</b>: 3 do Coração mais 3 da Triagem Fria, porque ela estava com metade dos PV ou menos. Se tivesse uma Penalidade, uma sairia.' },
          pEncerrar('bigorna'),
          Object.assign(pQuem('selvagem', 'o Selvagem'), { antes: vez0, t: 'Uma Penalidade na mesa', x: 'Agora o Selvagem vai prender dois inimigos. A Sutura pode copiar isso depois. Toque em <b>SELVAGEM</b>.' }),
          pBt(/ABRA/, 'Abraço do Kraken', 'Toque em <b>ABRAÇO DO KRAKEN</b>: Predador e Torre ficam Imóveis.'),
          pUsar(),
          pRolar('alto'),
          pAplicar(),
          pEncerrar('selvagem'),
          Object.assign(pQuem('sutura', 'a Sutura'), { antes: () => { S.times[0].forEach(x => { if (x.k === 'sutura') x.agiu = false; }); vez0(); }, t: 'De volta à Sutura', x: 'No treino, a Sutura age de novo na mesma rodada para você ver a Segunda Opinião. Toque em <b>SUTURA</b>.' }),
          pBt(/SEGUNDA/, '🌀 Segunda Opinião', 'Ela repete um tratamento, ou uma doença, em outro paciente. Vale qualquer cura, Reforço ou Penalidade que <b>qualquer personagem</b> recebeu nesta rodada, aliado ou inimigo, de qualquer fonte.<br>• Cura e Reforço vão num aliado, sem teste (cura copiada vale metade; Aprimorada, inteira).<br>• Penalidade vai num inimigo, com teste de Astúcia.<br><br>Toque em <b>SEGUNDA OPINIÃO</b>.'),
          pAlvo('mira', 'a Mira', 'A Mira está livre. Toque na <b>MIRA</b> para copiar nela o Imóvel do Abraço.'),
          pRolar('alto'),
          { alvo: '#mAcao .modal-caixa', t: 'O que copiar', x: 'O quadro lista o que dá para copiar nesse alvo. Num inimigo, só as Penalidades; num aliado, as curas e os Reforços (aqui também apareceria a cura do Coração da Bigorna). Quando há mais de uma, você escolhe uma.' },
          pAplicar('Toque em <b>APLICAR</b>: a Mira também fica Imóvel.'),
          { alvo: '.ac-pas', t: '⚕️ Última Consulta', x: 'A outra passiva. Uma vez por partida, quando um aliado cai, ele ganha <b>um último turno</b> na próxima rodada. Nesse turno não sofre dano nem Penalidades, e depois das ações cai de novo (conta como a mesma eliminação). O site faz isso sozinho.' },
          pEncerrar('sutura'),
          { antes: () => cena({ a: SUT_A, b: INI, med: [3, 2], pos: { sutura: 'K6', bigorna: 'H6', selvagem: 'F5', johnny: 'D5', torre: 'C7', mira: 'B3' } }),
            t: '★ Doadora Universal', x: 'O time tem 3 de Medidor. Na Suprema, a Sutura se desmonta inteira e espalha as peças entre os aliados.' },
          pQuem('sutura', 'a Sutura'),
          { alvo: '#ptAcao [data-hab="sup"]', permite: '#ptAcao [data-hab="sup"]', ok: () => !!(modo && modo.t === 'hab') || aberto('mAcao'), t: 'Use a Suprema', x: 'Toque em <b>★ DOADORA UNIVERSAL</b>.' },
          pUsar('Todos os aliados já estão marcados. Toque em <b>USAR ▶</b>.'),
          pDireto('Sem teste. Toque em <b>APLICAR</b>.'),
          { alvo: '#ptBoard .tb-svg', t: 'Só a Cabeça', x: 'Por 2 rodadas a Sutura sai do tabuleiro e <b>cada aliado recebe as 3 Peças</b> ao mesmo tempo. A <b>Cabeça</b> dela fica como Estrutura em K6: dali, ela usa a Segunda Opinião de graça uma vez por turno.<br><br>A Cabeça pode ser atacada. Se for acertada, a Suprema acaba e ela se remonta ali com metade dos PV atuais. No fim, ela se remonta ao lado de qualquer aliado.' },
          { fim: true, t: 'Treino concluído!', x: 'Você viu a Triagem Fria, as Peças agindo no turno do aliado, a Segunda Opinião copiando uma Penalidade e a Doadora Universal.' }
        ] }
        ];
      })().forEach(x => LICOES.push(x));
"""
rep("""        ] }
    ];

    // ── interface do tutorial ──""", """        ] }
    ];
""" + LIC + """
    // ── interface do tutorial ──""")
# próxima lição só dentro do mesmo nível
rep("else if (b.dataset.tut === 'prox') { const i = LICOES.indexOf(L); sair(LICOES[i + 1] && LICOES[i + 1].id); }",
    "else if (b.dataset.tut === 'prox') { const i = LICOES.indexOf(L), nx = LICOES[i + 1]; sair(nx && nx.nivel === L.nivel && nx.id); }")
rep("(p.fim ? (LICOES[LICOES.indexOf(L) + 1] ? '<button data-tut=\"prox\" class=\"tut-b\">PRÓXIMA LIÇÃO ▶</button>'",
    "(p.fim ? (LICOES[LICOES.indexOf(L) + 1] && LICOES[LICOES.indexOf(L) + 1].nivel === L.nivel ? '<button data-tut=\"prox\" class=\"tut-b\">' + (L.key ? 'PRÓXIMO TREINO ▶' : 'PRÓXIMA LIÇÃO ▶') + '</button>'")
rep("itens: nv => nivel(nv).map(x => ({ ic: feitos()[x.id] ? '✅' : (nv === 'BÁSICO' ? '🎓' : '🧠'), t: x.n + ' · ' + x.nome.toUpperCase(), c: nv === 'BÁSICO' ? '#2a9d5a' : '#7b2fbe',",
    "itens: nv => nivel(nv).map(x => ({ ic: feitos()[x.id] ? '✅' : x.ic || (nv === 'BÁSICO' ? '🎓' : '🧠'), t: x.key ? x.nome.toUpperCase() : x.n + ' · ' + x.nome.toUpperCase(), c: x.c || (nv === 'BÁSICO' ? '#2a9d5a' : '#7b2fbe'),")
# abrirTut volta para o menu certo
rep("setTimeout(() => MN.abrirTut && MN.abrirTut(), 60);", "const nvS = sair.nv; setTimeout(() => MN.abrirTut && MN.abrirTut(nvS), 60);")
rep("    function sair(seguinte){\n      if (!L) return;\n", "    function sair(seguinte){\n      if (!L) return;\n      sair.nv = L.nivel;\n")
rep("abrirTut(){ if (tela !== 'capa') return; pilha = [{ m: 'raiz', sel: 1 }]; atual = 'tutorial'; sel = 0; mostrarMenu(false); }",
    "abrirTut(nv){ if (tela !== 'capa') return; pilha = [{ m: 'raiz', sel: 1 }]; atual = 'tutorial'; sel = 0; if (nv === 'PERSONAGEM') { pilha.push({ m: 'tutorial', sel: 2 }); atual = 'tutP'; } mostrarMenu(false); }")
# menu do tutorial
rep("""        { ic: '🧠', t: 'AVANÇADO', c: '#7b2fbe', s: TUT.progresso('AVANÇADO'), d: 'Quatro lições: movimento nas habilidades, obstáculos e estruturas, rodada e vitória, e as ferramentas da mesa.', ok: () => abrir('tutA') },
        { volta: 1 }""", """        { ic: '🧠', t: 'AVANÇADO', c: '#7b2fbe', s: TUT.progresso('AVANÇADO'), d: 'Quatro lições: movimento nas habilidades, obstáculos e estruturas, rodada e vitória, e as ferramentas da mesa.', ok: () => abrir('tutA') },
        { ic: '🦸', t: 'PERSONAGENS', c: 'var(--red)', s: TUT.progresso('PERSONAGEM'), d: 'Treinos de cada personagem: a passiva, cada habilidade, o Aprimorar e a Suprema, jogando de verdade e vendo o que muda nos inimigos e nos aliados. Também abrem pelo botão 🎓 TREINAR na ficha.', ok: () => abrir('tutP') },
        { volta: 1 }""")
rep("      tutA: () => ({ cam: '› TUTORIAL › AVANÇADO',", "      tutP: () => ({ cam: '› TUTORIAL › PERSONAGENS', itens: TUT.itens('PERSONAGEM').map(x => Object.assign(x, { ok: (o => () => transicao(o))(x.ok) })).concat([{ volta: 1 }]) }),\n      tutA: () => ({ cam: '› TUTORIAL › AVANÇADO',")
# botão TREINAR nas fichas
rep("  window.TUT = TUT;\n", """  window.TUT = TUT;
  TUT.LICOES.filter(x => x.key).forEach(x => $$('#f-' + x.key + ' .f2-hist').forEach(a => { if (!a.parentNode.querySelector('[data-treinar]')) a.insertAdjacentHTML('afterend', '<a class="f2-hist f2-treino" href="#" data-treinar="' + x.id + '">🎓 TREINAR</a>'); }));
  document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-treinar]'); if (!b || TUT.ativo()) return; e.preventDefault(); e.stopPropagation(); TUT.iniciar(b.dataset.treinar); }, true);
""")
rep(".f2-hist{display:block;", ".f2-treino{margin-top:8px;background:#2a9d5a!important;color:#fff!important;cursor:pointer}.f2-hist{display:block;")
# ── HISTÓRIAS no menu principal ──
rep("""        { ic: '📜', t: 'HISTÓRIAS', c: 'var(--estrategista)', trav: true, d: 'O modo história ainda está sendo escrito. Em breve, as aventuras do universo de Versus.' },""",
    """        temHist ? { ic: '📜', t: 'HISTÓRIAS', c: 'var(--estrategista)', d: 'O mundo de Versus, as eras e as organizações, e a história de cada personagem que luta nele.', ok: () => abrir('historias') }
          : { ic: '📜', t: 'HISTÓRIAS', c: 'var(--estrategista)', trav: true, d: 'As histórias do universo de Versus estão sendo escritas.' },""")
rep("""        temHist && { ic: '🌆', t: 'ARQUIVOS DO UNIVERSO', c: 'var(--estrategista)', d: 'O mundo de Versus, as eras, as organizações e quem luta nele.', ok: () => sair('historia') },
""", "")
rep("d: temHist ? 'As regras, as fichas dos personagens, os cenários e os arquivos do universo.' : 'As regras, as fichas dos personagens e os cenários.'",
    "d: 'As regras, as fichas dos personagens, os cenários e a galeria.'")
rep("      manual: () => ({ cam: '› MANUAL', itens: [", """      historias: () => ({ cam: '› HISTÓRIAS', itens: [
        { ic: '🌆', t: 'O MUNDO DE VERSUS', c: 'var(--estrategista)', d: 'As regiões, as eras, os titãs e as organizações que mudaram tudo.', ok: () => irHist('mundo') },
        { ic: '🦸', t: 'OS PERSONAGENS', c: 'var(--red)', d: 'Quem luta no Versus: a origem e quem é hoje cada um dos ' + DATA.chars.length + ' personagens.', ok: () => irHist('elenco') },
        { ic: '🗃️', t: 'ARQUIVOS', c: '#d98a00', d: 'Futuro Morto, os escritos da Era Antiga e o arquivo do jornal Cheio de Notícias.', ok: () => irHist('lore') },
        { ic: '📖', t: 'MODO HISTÓRIA', c: '#555', trav: true, d: 'As aventuras jogáveis do universo de Versus. Em breve.' },
        { volta: 1 }
      ]}),
      manual: () => ({ cam: '› MANUAL', itens: [""")
rep("    const sair = t => transicao(() => ir(t));\n", "    const sair = t => transicao(() => ir(t));\n    const irHist = id => transicao(() => { ir('historia'); const L = livros.historia, k = L.tem(id); if (k >= 0) L.mostrar(k); });\n")
rep('<span class="toc-num">36</span><span class="toc-text"><span class="tt">Quem Luta no Versus</span>', '<span class="toc-num">72</span><span class="toc-text"><span class="tt">Quem Luta no Versus</span>')
open(F, 'w', encoding='utf-8').write(s)
print('ok')
