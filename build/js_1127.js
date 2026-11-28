  // ═════════ 12 de 2026-11-27 (Sirene, Escala, Abissal, Presságio, Cromo, Pescador, Coveiro, Selvagem, Sutura, Colar, Apresentador, Fuzuê) ═════════
  const NOV12 = ['Peça Nova', 'Engenharia Reversa', 'Lâmina do Braço', 'Pistola de Pulso', 'Escopeta Biônica', 'Canhão de Ombro', 'Apenas um Campeão', 'Mordida Faminta', 'Rifle de Precisão', 'Mangueira', 'Carregar', 'Cortina d’Água', 'Ninguém Fica Para Trás', 'Pisão', 'Mini Invasão', 'Fora de Proporção', 'Imensurável', 'Ecolocalização', 'Corrente Gélida', 'Mordida das Profundezas', 'Ressaca', 'Mar de Esquecimento', 'Partilhar', 'Mãos que Acolhem', 'Sufocamento', 'Fora de Controle', 'Mãos Gigantes', 'Propulsores', 'Revanche', 'Arpão', 'Recolher a Linha', 'Ancorar', 'Caça ao Leviatã', 'Cavar a Cova', 'Seis Tiros', 'Rolar para a Cova', 'Enterrando Vivo', 'Rasgar', 'Baforada', 'Abraço do Kraken', 'Besta Solta', 'Tentáculo do Kraken', 'Peça de Reposição', 'Segunda Opinião', 'Doadora Universal', 'Buscar!', 'Latido', 'Tô Contigo!', 'Meu Herói', 'Duelo Marcado', 'Intervalo Comercial', 'Patrocínio', 'Atração Principal', 'O Mestre Mandou', 'Pirraça', 'Redemoinho', 'Algazarra'];
  const H_KRAKEN = { n: 'Tentáculo do Kraken', t: ['ATAQUE'], a: 'LINHA 10', c: 1, x: 0, d: 'Ataque Básico da Besta Solta: acerta todos os inimigos na linha (2 de dano por dado que passar) e puxa cada acertado até ficar adjacente ao Selvagem.', p: null, k: '🥊 Golpe', m: '' };
  const H_MAOS = { n: 'Mãos Gigantes', t: ['PENALIDADE', 'MOBILIDADE'], a: 'ALVO 4', c: 0, x: 3, d: 'Fora de Controle, uma vez por turno e sem gastar ação: agarra um inimigo e o puxa para uma casa adjacente a ela.', p: null, k: '🥊 Golpe', m: '' };
  const tk12 = () => 'k' + (S.tk || 0);
  const vivoK = (j, k) => (S.times[j] || []).find(x => kP(x) === k && !x.elim);
  function novaEst(tipo, cell, c, x){ S.est = S.est || []; const ne = Object.assign({ id: Date.now() + '' + d(9999) + cell, tipo, cell, dono: timeDe(c), autor: refDe(c), autorNome: CH[c.k].nome }, x || {}); S.est.push(ne); return ne; }
  const estDe = (tipo, j) => (S.est || []).filter(z => z.tipo === tipo && (j === undefined || z.dono === j) && z.cell);
  const estEm = (tipo, id) => (S.est || []).find(z => z.tipo === tipo && z.cell === id);
  // cura com a Triagem Fria (quando a Sutura cura)
  function cura12(t, v, de){ if (!t || t.elim) return 0; if (de && kP(de) === 'sutura' && !pOff(de, 'Triagem Fria') && timeDe(de) === timeDe(t)) v += t.pv * 2 <= t.max ? 3 : -2; const cv = Math.max(0, Math.min(t.max - t.pv, v - (t.cr || 0) - (contagiado(t) ? 2 : 0))); t.pv += cv; if (cv) S.ult12c = { v, r: S.rodada }; return cv; }

  // ═════════ 2026-11-28 (c): todo Apoiador cura ═════════
  LADO_QQ.push('Sono Instantâneo');
  const turnoTk = () => S.tk + '|' + S.rodada + '|' + (S.ativo || []).join(',');
  function maisFerido(c, rng, de){ const o = de || c.pos; if (!o) return null;
    return S.times[timeDe(c)].filter(x => !x.elim && x.pos && dist(x.pos, o) <= rng && x.max - x.pv > 0).sort((a, b) => (b.max - b.pv) - (a.max - a.pv))[0] || null; }
  function tirarPenRecente(x){ const ps = (x.efs || []).filter(ehPen); if (ps.length) { const pe = ps[ps.length - 1]; tirarEfs(x, z => z === pe); return pe.nome; }
    if (x.dcn) { x.dcn = 0; x.dcv = 0; return 'Dano Contínuo'; } if (x.imo && !(x.efs || []).some(z => z.mods && z.mods.imo)) { x.imo = false; return 'Imóvel'; } return ''; }
  function cura28(h, r, c, aj, linhasR, extras, ini, T, nm){
    const ali = l => !ini(l);
    if (h.n === 'Sono Instantâneo') linhasR.forEach(l => { if (!ali(l)) return; l.ef = [supFx('😴 cochilo: recupera 4 PV, sem perder ação', (t, msg) => { const v = cura12(t, 4, c); msg.push('😴 ' + CH[t.k].nome + ' cochilou: +' + v + ' PV'); })]; });
    if (h.n === 'Manipulando Emoções') linhasR.forEach(l => { if (!ali(l)) return; l.ef.push(supFx('💗 perde a Penalidade mais recente', (t, msg) => { const p = tirarPenRecente(t); msg.push('💗 ' + CH[t.k].nome + (p ? ' perdeu ' + p : ' não tinha Penalidade')); })); });
    if (h.n === 'Mão Leve' && linhasR.some(l => ini(l) && l.ok)) extras.push(supFx('🫴 Fôlego furtado: quem do time estiver mais ferido a até 3 casas de ' + nm + ' recupera 3 PV', msg => { const y = maisFerido(c, 3); if (!y) { msg.push('🫴 ninguém ferido por perto'); return; } const v = cura12(y, 3, c); msg.push('🫴 ' + CH[y.k].nome + ' +' + v + ' PV (fôlego furtado)'); }));
  }
  // Assobio: Pássaro que pousa ao lado de um aliado traz ervas (1x por turno)
  function passaroCura(z, msg){
    if (!z || !z.cell) return; const turno = turnoTk(); S.passCura = S.passCura || {};
    if (S.passCura[z.dono] === turno) return;
    const L = S.times[z.dono].filter(x => !x.elim && x.pos && dist(x.pos, z.cell) === 1 && x.max - x.pv > 0).sort((a, b) => (b.max - b.pv) - (a.max - a.pv));
    if (!L.length) return; S.passCura[z.dono] = turno; const v = cura12(L[0], 3);
    const t = '🐦 O Pássaro trouxe ervas no bico: ' + CH[L[0].k].nome + ' +' + v + ' PV'; if (msg) msg.push(t); else { log(t + '.'); evento(t); }
  }

  // ═════════ 2026-11-28: Cromo (Peças Novas, Engenharia Reversa, Arsenal, Apenas um Campeão), Selvagem (Fome), Fundadora (Tempo Guardado) ═════════
  const PN12 = { braco: ['Braço de Aço', '🦾', '−1 de Físico, +1 de dano nos ataques', { dn: 1 }], mira: ['Mira Biônica', '🎯', '−1 de Astúcia, +1 dado nos ataques', { dd: 1 }], pernas: ['Pernas Turbo', '🦿', 'perde 5 PV, +2 casas de deslocamento', { ds: 2 }] };
  const pnEf = (c, k) => (c.efs || []).find(e => e.pn12 === k);
  const pnN = c => Object.keys(PN12).filter(k => pnEf(c, k)).length;
  function ligarPeca(c, k, adia, msg){
    if (pnEf(c, k)) return; if (pnN(c) >= 2) { msg.push('já tem 2 Peças ligadas: ' + PN12[k][0] + ' ficou de fora'); return; }
    if (k === 'pernas' && !adia) { if (c.pv <= 5) { msg.push('Pernas Turbo: PV de menos para trocar as pernas'); return; } c.pv -= 5; }
    aplicarEf(c, { nome: 'Peça Nova: ' + PN12[k][0], autor: CH[c.k].nome, faz: PN12[k][2] + (adia ? ' (sem o preço até o próximo turno dele)' : ''), acaba: 'quando o Cromo desligar a Peça', exp: { t: 'man' }, mods: Object.assign({}, PN12[k][3]), pn12: k, pnAdia: !!adia });
    msg.push(PN12[k][1] + ' ' + PN12[k][0] + ' ligada' + (k === 'pernas' && !adia ? ' (−5 PV)' : adia ? ' (sem o preço até o próximo turno)' : ''));
  }
  // Engenharia Reversa: o Cromo recebe os Reforços e as curas do alvo espelhado
  const ESP_FORA = ['fn', 'contra', 'cmods', 'hipnoA', 'casal', 'guarda', 'espelho', 'pn12', 'campeao', 'tam12', 'imens', 'heroi12', 'heroi12m', 'holo12', 'toCont'];
  function copiaRef(cr, e, exp, acaba){
    const cp = JSON.parse(JSON.stringify(Object.assign({}, e, { fn: undefined }))); ESP_FORA.forEach(k => delete cp[k]);
    aplicarEf(cr, Object.assign(cp, { nome: (e.nome || 'Reforço') + ' (espelho)', autor: CH[cr.k].nome, exp, acaba, espCopia: true }));
  }
  function espelhar12(c, t, exp, acaba){
    (t.efs || []).filter(e => ehRef(e) && !e.espCopia && !e.pn12 && !(e.mods && e.mods.est) && !e.peca).forEach(e => copiaRef(c, e, exp, acaba));
    novoEf(t, { nome: 'Espelhado pelo Cromo', autor: CH[c.k].nome, faz: 'o Cromo recebe todo Reforço e toda cura que ele receber', acaba, exp, mods: {}, espelho: refDe(c) });
  }
  function esp12(alvo, e){
    if (!S || !S.times || !alvo || !e || e.espCopia || e.espelho || !e.mods || e.mods.est || e.pn12) return; if (!ehRef(e)) return;
    (alvo.efs || []).filter(z => z.espelho).forEach(z => { const cr = porRef(z.espelho); if (!cr || cr.elim || cr === alvo) return; copiaRef(cr, e, { t: 'ini', ref: z.espelho }, 'no início do próximo turno de ' + CH[cr.k].nome); log('🪞 Engenharia Reversa: ' + CH[cr.k].nome + ' recebeu ' + e.nome + ' também.'); });
  }
  const espPre12 = () => { const o = []; if (!S || !S.times) return o; S.times.forEach(tm => tm.forEach(x => { if (!x.elim) (x.efs || []).filter(z => z.espelho).forEach(z => o.push([x, x.pv, z.espelho])); })); return o; };
  function espPos12(L){ L.forEach(([x, pv, r]) => { const cr = porRef(r); if (!cr || cr.elim || x.elim || x === cr || x.pv <= pv) return; const cv = cura12(cr, x.pv - pv); if (cv) { log('🪞 Engenharia Reversa: ' + CH[cr.k].nome + ' recebeu a cura de ' + CH[x.k].nome + ' também (+' + cv + ' PV).'); evento('🪞 ' + CH[cr.k].nome + ' +' + cv + ' PV (espelho de ' + CH[x.k].nome + ')'); } }); }
  // Arsenal: uma arma por distância e por ações
  Object.assign(BIG_V, { 'Arsenal': [
    { n: 'Lâmina do Braço', a: 'ALVO 2', c: 1, x: 1, k: '🥊 Golpe', d: 'Arsenal: uma lâmina sai do antebraço do Cromo e corta de perto. <strong>4 de dano</strong>.', m: '' },
    { n: 'Pistola de Pulso', a: 'ALVO 5', c: 1, x: 1, k: '⚡ Energia', d: 'Arsenal: a mão do Cromo vira uma pistola e dispara um pulso rápido num alvo a 3 casas ou mais. <strong>3 de dano</strong>.', m: '' },
    { n: 'Escopeta Biônica', a: 'ALVO 2', c: 2, x: 1, k: '🎯 Projétil', d: 'Arsenal: o braço inteiro do Cromo se abre numa escopeta. <strong>6 de dano</strong> e o alvo é <strong>empurrado 2 casas</strong>.', m: 'O empurrão só se acertar.' },
    { n: 'Canhão de Ombro', a: 'ALVO 6', c: 2, x: 1, k: '⚡ Energia', d: 'Arsenal: o ombro do Cromo monta um canhão pesado e dispara num alvo a 3 casas ou mais. <strong>5 de dano</strong>, ignorando bônus de Defesa.', m: '' }] });
  const ARS_LONGE = ['Pistola de Pulso', 'Canhão de Ombro'];
  LADO_QQ.push('Engenharia Reversa'); DOIS_ALVOS['Engenharia Reversa'] = 'alc';
  LADO_INI.push('Mordida Faminta', 'Apenas um Campeão', 'Algazarra', 'Banquete de Sangue');
  // Apenas um Campeão: o tiro que se repete
  function campTiro(c, t, ce){
    const nm = CH[c.k].nome;
    if (!c.pos || !t.pos || dP(c.pos, t) > 6) return '🏆 Apenas um Campeão: ' + CH[t.k].nome + ' está a mais de 6 casas, o tiro não sai neste turno';
    ce.campeao.rep = (ce.campeao.rep || 0) + 1; const pd = pasAtk(c, t, false, true);
    const n = Math.max(1, aptE(c, 1) + mod(c, 'dd') + dadosCen(c, 1) + pd.dd - ce.campeao.rep), def = clamp(defesas(t)[1] + adef(c) + pd.df, 2, 10), v = rolarD10(n), ok = Math.max(...v) >= def;
    regAuto({ q: c, t: 'Apenas um Campeão (repetição ' + ce.campeao.rep + ': −' + ce.campeao.rep + ' dado)', apt: 1, d: v, al: [{ t, def, ok }], sim: '8 de dano e +4 PV', nao: 'errou: a Suprema acaba' });
    if (!ok) { tirarEfs(c, e => e === ce); if (c.atu && !pOff(c, 'Atualização')) c.atu = 0; return '🏆 Apenas um Campeão [' + v.join(',') + ' vs ' + def + ']: errou ' + CH[t.k].nome + ', a Suprema acaba'; }
    const dn = 8 + mod(c, 'dn') + novDn(c, t, false).v + contraAlvo(c, t, 'dn'), q = sofrerDano(t, dn, { ataque: true, atk: c }), cv = cura12(c, 4);
    if (!pOff(c, 'Atualização')) c.atu = Math.min(2, (c.atu || 0) + 1);
    if (t.elim) { ce.campeao.novo = true; ce.campeao.novoTk = tk12(); }
    return '🏆 Apenas um Campeão [' + v.join(',') + ' vs ' + def + ']: ' + CH[t.k].nome + ' −' + q.real + ' PV, ' + nm + ' +' + cv + ' PV' + (t.elim ? '; o alvo caiu, no próximo turno ele escolhe outro' : '');
  }
  // Selvagem: Fome Incontrolável
  const FOME12 = { sac: ['Saciado', '🐙', 6, 'kraken'], inq: ['Inquieto', '🐉', 8, 'asas'], fam: ['Faminto', '🐺', 10, 'garras'] };
  const fomeDe = c => FOME12[c.fome] ? c.fome : 'sac';
  const faminto12 = c => kP(c) === 'selvagem' && (fomeDe(c) === 'fam' || temEf(c, 'besta12'));
  function fome12(c){
    if (kP(c) !== 'selvagem' || pOff(c, 'Fome Incontrolável')) return;
    const nm = CH[c.k].nome;
    if (temEf(c, 'besta12')) c.fome = 'sac';
    else { const f = fomeDe(c), cota = FOME12[f][2], dn = c.danoT || 0;
      if (dn >= cota) { if (f !== 'sac') evento('🍖 ' + nm + ' bateu a cota (' + dn + ' de ' + cota + ') e ficou Saciado'); c.fome = 'sac'; log('🍖 Fome: ' + nm + ' causou ' + dn + ' de dano (cota ' + cota + ') e fica Saciado.'); }
      else if (f === 'fam') { c.pv = Math.max(0, c.pv - 3); log('🍖 Fome: ' + nm + ' causou ' + dn + ' de dano (cota ' + cota + '), continua Faminto e perde 3 PV.'); evento('🍖 ' + nm + ' continua Faminto: −3 PV');
        if (c.pv <= 0) { const [a, b] = refDe(c).split(',').map(Number); eliminar(a, b); } }
      else { c.fome = f === 'sac' ? 'inq' : 'fam'; log('🍖 Fome: ' + nm + ' causou ' + dn + ' de dano (cota ' + cota + ') e fica ' + FOME12[c.fome][0] + '.'); evento('🍖 ' + nm + ' ficou ' + FOME12[c.fome][0] + ' (' + MB12[FOME12[c.fome][3]][0] + ')'); } }
    c.bestia = FOME12[fomeDe(c)][3]; c.danoT = 0;
  }
  // Fundadora: Tempo Guardado (age no turno do inimigo com as ações do Bolsão)
  function tempo12(f, a, n){
    if (!f || f.elim || (f.bolsao || 0) < n || f.tgTk === S.tk) return;
    mudar(() => { f.tgSalvo = { acts: f.acts, gastas: f.gastas, usadas: f.usadas || [], basicoFeito: f.basicoFeito, moveuT: f.moveuT, atacou: f.atacou };
      f.tgInt = { volta: S.ativo.slice(), tk: S.tk }; f.tgTk = S.tk; f.bolsao -= n; f.acts = n; f.gastas = 0; f.usadas = []; f.basicoFeito = false; f.moveuT = false;
      S.ativo = refDe(f).split(',').map(Number); }, '⏳ Tempo Guardado: ' + CH[f.k].nome + ' soltou ' + n + (n > 1 ? ' ações' : ' ação') + ' do Bolsão no turno de ' + CH[a.k].nome + '.');
    toast('⏳ Agora você joga com ' + CH[f.k].nome + ' (' + n + (n > 1 ? ' ações' : ' ação') + '). Toque em ENCERRAR TURNO para voltar ao turno de ' + CH[a.k].nome + '.', 3600);
  }
  function fimTempo12(f){
    const it = f.tgInt; if (!it) return; const a = porRef(it.volta.join(','));
    mudar(() => { const sobra = Math.max(0, f.acts - f.gastas); f.bolsao = Math.min(2, (f.bolsao || 0) + sobra); Object.assign(f, f.tgSalvo || {}); f.tgSalvo = null; f.tgInt = null;
      if (a && !a.elim) S.ativo = it.volta.slice(); else { S.ativo = null; passarVez(); } }, '⏳ ' + CH[f.k].nome + ' volta a esperar' + (a && !a.elim ? '; o turno de ' + CH[a.k].nome + ' continua.' : '.'));
  }
  // ── Presságio: casas de Umbra ──
  function umbraPor(c, cells){ const j = timeDe(c), out = []; cells.forEach(cell => { if (!cell || !CELL[cell] || bloqueada(cell) || estEm('Umbra', cell)) return; novaEst('Umbra', cell, c, { hab: 'Pânico', acaba: 'quando passar de 8 (a mais antiga some)', info: 'Casa de Umbra: inimigo que começa o turno aqui faz um teste de Físico contra Defesa 8. Se falhar, sofre 2 de dano e perde 1 casa de deslocamento.' }); out.push(cell); });
    const L = estDe('Umbra', j); while (L.length > 8) { const z = L.shift(); S.est = S.est.filter(q => q !== z); } return out; }
  // ── Escala: tamanhos ──
  const TAM12 = { min: ['Mínima', '🐜', [-1, 2, 0, -1]], nor: ['Normal', '🧍', [0, 0, 0, 0]], max: ['Máxima', '🦍', [1, 0, 0, -1]] };
  const imens12 = c => (c.efs || []).find(e => e.imens);
  const tamDe = c => kP(c) === 'escala' && !pOff(c, 'Tamanho') ? (c.tam || 'nor') : 'nor';
  const escMin = c => !!c && kP(c) === 'escala' && tamDe(c) === 'min';
  const escMax = c => !!c && kP(c) === 'escala' && tamDe(c) === 'max';
  function setTam(c, nv, msg, viaGolpe){
    const ant = tamDe(c); if (ant === nv) return; const o = ['min', 'nor', 'max'];
    c.tam = nv; tirarEfs(c, e => e.tam12);
    if (nv === 'max') aplicarEf(c, { nome: 'Escala: Máxima', autor: CH[c.k].nome, faz: 'ocupa o Raio 1; +1 dado; −1 de dano de cada ataque; não pode ser empurrada, puxada nem arrastada', acaba: 'quando mudar de tamanho', exp: { t: 'man' }, mods: { est: true }, tam12: true, gigE: true, ancorado: true });
    if (o.indexOf(nv) > o.indexOf(ant) && c.pos) { const salto = ant === 'min' && nv === 'max', n = salto ? 2 : 1;
      S.times.forEach((tm, tj) => tm.forEach(x => { if (x === c || x.elim || !x.pos || dist(x.pos, c.pos) !== 1) return; const m2 = empurrar(x, c.pos, n); if (msg) msg.push(...m2); if (salto && tj !== timeDe(c)) { const q = sofrerDano(x, 3, { ataque: true, golpe: true, atk: c }); if (msg) msg.push(CH[x.k].nome + ' −' + q.real + ' PV (cresceu de uma vez)'); } })); }
    if (msg) msg.push('📏 Escala ficou ' + TAM12[nv][0] + (viaGolpe ? ' (no meio do golpe)' : ''));
  }
  // ── Pescador: Fisgado ──
  function fisgDe(t){ const e = (t.efs || []).find(z => z.fisg); if (!e) return null; const p = porRef(e.fisg); if (!p || p.elim) { tirarEfs(t, z => z === e); return null; }
    if (p.pos && t.pos && dist(p.pos, t.pos) > 6 && !e.anc12) { tirarEfs(t, z => z === e); evento('🪝 O cabo do Pescador soltou ' + CH[t.k].nome + ' (mais de 6 casas)'); return null; } return { p, e }; }
  function fisgar(t, c, nome){ S.times.forEach(tm => tm.forEach(x => { if (x !== t) tirarEfs(x, e => e.fisg === refDe(c)); })); tirarEfs(t, e => e.fisg);
    novoEf(t, { nome: nome || 'Fisgado', autor: CH[c.k].nome, faz: 'preso ao Pescador: não termina movimento a mais de 4 casas dele', acaba: 'quando o Pescador ficar a mais de 6 casas ou fisgar outro', exp: { t: 'man' }, mods: {}, fisg: refDe(c) }); }
  const fisgadoPor = c => { let r = null; S.times.forEach(tm => tm.forEach(x => { if (!x.elim && (x.efs || []).some(e => e.fisg === refDe(c))) r = x; })); return r; };
  // Caça ao Leviatã: o alvo é arrastado atrás do Pescador
  function arrasta12(c, de, para){
    if (kP(c) !== 'pescador' || !S.times) return; let t = null; S.times.forEach(tm => tm.forEach(x => { if (!x.elim && x.pos && (x.efs || []).some(e => e.leviata === refDe(c))) t = x; })); if (!t || t === c) return;
    let n = dist(de, para), alvoP = de;
    for (let k = 0; k < n && t.pos && dist(t.pos, c.pos) > 1; k++) { const op = vizinhas(t.pos).filter(id => id !== c.pos).sort((a, b) => dist(a, alvoP) - dist(b, alvoP))[0]; if (!op || dist(op, alvoP) >= dist(t.pos, alvoP)) break;
      if (!livre(op)) { const q1 = sofrerDano(t, 3, {}), q2 = sofrerDano(c, 3, {}); evento('🐋 Cabo de Aço: ' + CH[t.k].nome + ' bateu ao ser arrastado (−' + q1.real + ' PV) e o Pescador também (−' + q2.real + ' PV)'); break; }
      t.pos = op; }
  }
  // ── Abissal: Correntes Gélidas ──
  function arrastarCorrentes(c, n, msg){ const j = timeDe(c), L = estDe('Corrente', j), feito = new Set();
    L.forEach(z => { const oc = ocupante(z.cell); if (!oc) return; const x = S.times[oc[0]][oc[1]]; if (feito.has(x) || x.elim) return; feito.add(x); if (oc[0] === j) return; if (escMax(x)) { msg.push(CH[x.k].nome + ' é grande demais para a Corrente'); return; }
      const m2 = empurrar(x, null, n, { di: z.di, bloqueio: 2 }); msg.push('🌊 ' + CH[x.k].nome + ' arrastado ' + n + ' casas: ' + m2.join(', ')); });
    return msg; }
  const naCorrente = t => !!t.pos && !!estEm('Corrente', t.pos);
  // ── Sutura: Peças ──
  const PECAS = { olho: ['Olho Cirúrgico', '👁️', '+1 dado nos ataques e ignora bônus de Defesa de Estruturas e cenário'], braco: ['Braço Auxiliar', '🦾', 'quando acerta um ataque, a Sutura faz um Ataque Básico de Astúcia no mesmo alvo (1 de dano por dado que passar)'], coracao: ['Coração Sobressalente', '🫀', 'no início de cada turno recupera 3 PV e tira 1 Penalidade'] };
  const temPeca = (x, k) => (x.efs || []).some(e => e.peca === k && (() => { const s = porRef(e.pecaDe); return s && !s.elim; })());
  function instalarPeca(s, t, k, doada){
    if (!doada) { S.times.forEach(tm => tm.forEach(x => tirarEfs(x, e => e.peca === k && e.pecaDe === refDe(s) && !e.doada))); tirarEfs(t, e => e.peca && !e.doada); }
    aplicarEf(t, { nome: 'Peça: ' + PECAS[k][0] + (doada ? ' (Doadora)' : ''), autor: CH[s.k].nome, faz: PECAS[k][2], acaba: doada ? 'no fim da Doadora Universal' : 'quando a Sutura trocar ou mover a Peça', exp: doada ? { t: 'man' } : { t: 'man' }, mods: k === 'olho' ? { dd: 1 } : {}, peca: k, pecaDe: refDe(s), doada: !!doada });
  }
  // ── registro para a Segunda Opinião ──
  function reg12(alvo, e){ if (!S || !S.times || !e || !e.nome || !e.mods || e.mods.est || e.possE || e.autor === 'Cenário' || e.peca) return; const m = e.mods, pen = ehPen(e), ref = !pen && (Object.keys(m).some(k => typeof m[k] === 'number' && m[k] > 0) || e.imuPen || e.ancorado);
    if (!pen && !ref) return; const cp = JSON.parse(JSON.stringify(Object.assign({}, e, { fn: undefined })));
    if (pen) S.ult12p = { e: cp, r: S.rodada, quem: CH[alvo.k].nome }; else S.ult12r = { e: cp, r: S.rodada, quem: CH[alvo.k].nome }; }
  // ── Colar: Tô Contigo! (a mordida) ──
  function colarMorde(a, tRef, viaHeroi){
    const t = porRef(tRef), col = S.times[timeDe(a)].find(x => kP(x) === 'colar' && !x.elim); if (!t || t.elim || !col) return;
    const e = (a.efs || []).find(z => z.toCont === refDe(col)), alc = e && e.aprim ? 5 : 3;
    const msg = []; mudar(() => {
      if (viaHeroi) { a.heroiN = (a.heroiN && a.heroiN.tk === S.tk) ? { tk: S.tk, n: a.heroiN.n + 1 } : { tk: S.tk, n: 1 }; } else tirarEfs(a, z => z === e);
      S.toPend = null;
      if (col.pos && t.pos && dist(col.pos, t.pos) > 1) { const cs = vizinhas(t.pos).filter(id => livre(id) && !bloqueada(id) && dist(col.pos, id) <= alc).sort((x, y) => dist(col.pos, x) - dist(col.pos, y)); if (!cs.length) { msg.push('o Colar não conseguiu chegar perto de ' + CH[t.k].nome + ' (até ' + alc + ' casas)'); return msg; } moverPeca(col, cs[0]); msg.push('🐕 Colar correu para ' + cs[0]); }
      const n = Math.max(1, aptE(col, 1) + mod(col, 'dd') + dadosCen(col, 1)), v = rolarD10(n), def = clamp(defesas(t)[1] + adef(col), 2, 10), h = v.filter(x => x >= def).length;
      regAuto({ q: col, t: 'Tô Contigo! (mordida)', apt: 1, d: v, al: [{ t, def, ok: h > 0 }], sim: 'mordeu', nao: 'errou' });
      if (h) { const q = sofrerDano(t, Math.max(1, h * 2 + 2 + mod(col, 'dn')), { ataque: true, golpe: true, atk: col, basico: true }); msg.push('🐕 Mordida em ' + CH[t.k].nome + ' [' + v.join(',') + ' vs ' + def + ']: −' + q.real + ' PV'); }
      else msg.push('🐕 Mordida em ' + CH[t.k].nome + ' [' + v.join(',') + ' vs ' + def + ']: errou');
    }, () => '🐕 Tô Contigo!: ' + msg.join(', ') + '.');
  }
  // ── Caixão do Coveiro e Cabeça da Sutura (estruturas que levam dano) ──
  function estNov(z, c, v, def, ok){
    const h = v.filter(y => y >= def).length, dn = ok ? Math.max(1, h * 2 + mod(c, 'dn')) : 0; let txt = '🎯 ' + CH[c.k].nome + ' atacou ' + (z.tipo === 'Cabeça' ? 'a Cabeça' : 'o Caixão') + ' em ' + z.cell + ': ' + v.join(', ') + ' contra Defesa ' + def;
    mudar(() => { c.gastas++; if (!ok) { txt += ' → errou'; return; }
      if (z.tipo === 'Caixão') { const fica = Math.ceil(dn / 2), passa = dn - fica, t = porRef(z.enterrado); z.pv = Math.max(0, (z.pv || 0) - fica); z.info = 'Caixão com ' + z.pv + ' PV e Defesa 7. Metade do dano passa para quem está dentro.';
        txt += ' → ' + dn + ' de dano: o Caixão perde ' + fica + ' (fica com ' + z.pv + ')';
        if (t && !t.elim && passa) { const q = sofrerDano(t, passa, { desvio: true }); txt += ' e ' + CH[t.k].nome + ' sofre ' + q.real; }
        if (z.pv <= 0) { sairCaixao(z); txt += '. O Caixão quebrou!'; } }
      else { const s = porRef(z.autor); txt += ' → acertou: a Doadora Universal acabou'; if (s) fimDoadora(s, z.cell, true); }
    }, () => txt + '.');
    toast(txt, 2600);
  }
  function sairCaixao(z){ S.est = (S.est || []).filter(y => y !== z); const t = porRef(z.enterrado); if (t) { tirarEfs(t, e => e.enterrado); if (!t.elim && !t.pos) t.pos = z.cell; evento('⚰️ ' + CH[t.k].nome + ' saiu do Caixão'); } }
  function fimDoadora(s, cell, acertada){
    S.times[timeDe(s)].forEach(x => tirarEfs(x, e => e.doada && e.pecaDe === refDe(s)));
    tirarEfs(s, e => e.doadora); const cab = (S.est || []).find(z => z.tipo === 'Cabeça' && z.autor === refDe(s)); S.est = (S.est || []).filter(z => z !== cab);
    if (s.elim) return; let alvo = cell || (cab && cab.cell);
    if (acertada) { s.pv = Math.max(1, Math.floor(s.pv / 2)); if (alvo && ocupante(alvo)) alvo = vizinhas(alvo).find(id => livre(id) && !bloqueada(id)); }
    else { const al = S.times[timeDe(s)].filter(x => x !== s && !x.elim && x.pos).sort((a, b) => a.pv / a.max - b.pv / b.max)[0]; if (al) alvo = vizinhas(al.pos).find(id => livre(id) && !bloqueada(id)) || alvo; }
    if (alvo) s.pos = alvo; evento('🩺 A Sutura se remontou' + (alvo ? ' em ' + alvo : '') + (acertada ? ' com ' + s.pv + ' PV (a Cabeça foi acertada)' : ''));
  }
  // ── bônus de dano por alvo (habilidades e Ataque Básico) ──
  function maisPV(c, t){ const L = S.times[timeDe(t)].filter(x => !x.elim); return L.length && t.pv >= Math.max(...L.map(x => x.pv)); }
  function novDn(c, t, golpe){
    let v = 0; const nt = []; if (!c || !t || timeDe(c) === timeDe(t)) return { v, nt };
    if (kP(c) === 'coveiro' && !pOff(c, 'Quanto Maior, Melhor') && c.cvTk !== tk12() && maisPV(c, t)) { v += 2; nt.push('Quanto Maior, Melhor: +2 de dano'); }
    if (t.pos && estDe('Cova', timeDe(c)).some(z => dist(z.cell, t.pos) === 1) && maisPV(c, t)) { v += 1; nt.push('Cova: +1 de dano'); }
    if (kP(c) === 'cromo' && !pOff(c, 'Atualização') && c.atu) { v += c.atu; nt.push('Atualização: +' + c.atu + ' de dano'); }
    { const pe = (c.efs || []).find(e => e.patro); if (pe) { const pv = pe.patroV || 3; v += pv; nt.push('Patrocínio: +' + pv + ' de dano'); } }
    if ((c.efs || []).some(e => e.pega12)) { v += 2; nt.push('Pega!: +2 de dano'); }
    if (golpe && kP(c) === 'selvagem' && (c.bestia === 'garras' || temEf(c, 'besta12'))) { v += 2; nt.push('Garras de Lobisomem: +2 de dano'); }
    return { v, nt };
  }
  // ── modificadores (mod) ──
  function novMod(c, k){
    let v = 0; if (!c || !S.times) return 0; const im = kP(c) === 'escala' ? imens12(c) : null;
    if (kP(c) === 'escala' && !pOff(c, 'Tamanho')) { const tm = tamDe(c);
      if (tm === 'min') { if (k === 'df') v += im ? 2 : 1; if (k === 'ds') v += im ? 2 : 1; }
      if (tm === 'max' && k === 'dd') v += im ? 2 : 1; }
    if (kP(c) === 'selvagem' && k === 'ds' && (c.bestia === 'asas' || temEf(c, 'besta12'))) v += 1;
    if (kP(c) === 'colar' && k === 'dd' && temEf(c, 'heroi12')) v += 1;
    if (k === 'dd' || k === 'ds') (S.est || []).filter(z => z.tipo === 'Festa' && z.cell).forEach(z => { if (!c.pos || dist(z.cell, c.pos) > 3) return;
      if (timeDe(c) === z.dono) { if (k === 'ds') v += 1; } else if (k === 'dd') { const n = S.times[timeDe(c)].filter(x => x !== c && !x.elim && x.pos && dist(z.cell, x.pos) <= 3).length; v -= Math.min(2, n); } });
    return v;
  }
  function novApt(c, a){ if (kP(c) === 'escala' && !pOff(c, 'Tamanho')) return TAM12[tamDe(c)][2][a]; if (kP(c) === 'cromo' && c.efs) { let v = 0; const b = pnEf(c, 'braco'), m = pnEf(c, 'mira'); if (a === 0 && b && !b.pnAdia) v--; if (a === 3 && m && !m.pnAdia) v--; return v; } return 0; }
  const atr12 = c => !!c && ehAtivo(c) && (c.efs || []).some(e => e.apt4);
  // ── ataques (pasAtk): dados e Defesa ──
  function novPas(c, t, basico, o){
    const ini = timeDe(c) !== timeDe(t); if (!ini) return;
    if (kP(c) === 'coveiro' && !pOff(c, 'Quanto Maior, Melhor') && c.cvTk !== tk12() && maisPV(c, t)) { o.dd++; o.notas.push('Quanto Maior, Melhor: +1 dado (inimigo com mais PV)'); }
    if (t.pos && estDe('Cova', timeDe(c)).some(z => dist(z.cell, t.pos) === 1)) { o.df--; o.notas.push('Cova: −1 na Defesa do alvo'); }
    if (kP(t) === 'abissal' && c.pos && t.pos && dP(t.pos, c) === 1) { o.df++; o.notas.push('Abissal: +1 na Defesa (ataque de uma casa adjacente)'); }
    if ((t.efs || []).some(e => e.rolar12) && (basico ? !!(c.pos && t.pos && dP(c.pos, t) > 1) : /Projétil/.test(c.habAtual || ''))) { o.df += 2; o.notas.push('Rolar para a Cova: +2 na Defesa contra Projétil'); }
    { const du = (t.efs || []).find(e => e.duelo12 && e.contra === refDe(c)); if (du) { o.df++; o.notas.push('Duelo Marcado: +1 na Defesa'); } }
    if (kP(c) === 'selvagem' && (c.bestia === 'garras' || temEf(c, 'besta12')) && !pOff(c, 'Fome Incontrolável') && (basico ? !!(c.pos && t.pos && dP(c.pos, t) <= 1) : /Golpe/.test(c.habAtual || ''))) { o.dd++; o.notas.push('Garras de Lobisomem (Faminto): +1 dado em Golpes'); }
    if (!basico && kP(c) === 'cromo' && c.habN12 === 'Canhão de Ombro') { const b = Math.max(0, mod(t, 'df')) + Math.max(0, o.df); if (b) { o.df -= b; o.notas.push('Canhão de Ombro: ignora ' + b + ' de bônus de Defesa'); } }
    if ((t.efs || []).some(e => e.eco12 === timeDe(c))) { const b = Math.max(0, mod(t, 'df')) + Math.max(0, o.df); if (b) { o.df -= b; o.notas.push('Ecolocalização: ignora ' + b + ' de bônus de Defesa'); } }
  }
  // ── depois de montar a habilidade: bônus de dano por alvo ──
  function novPos(h, r, c, aj, linhasR){
    const golpe = /Golpe/.test(h.k || '');
    linhasR.forEach(l => { if (l.alvo[0] === aj || !l.ok) return; const t = S.times[l.alvo[0]][l.alvo[1]], b = novDn(c, t, golpe); if (!b.v) return;
      l.ef.forEach(e => { if (e.k === 'dano' && !e.n12) { e.v += b.v; e.n12 = 1; e.txt = e.v + (e.psi ? ' de Dano Psíquico' : ' de dano') + ' (' + b.nt.join(', ') + ')'; } }); });
  }
  // ── depois de aplicar ──
  function novApos(r, c, aj, msg){
    const L = (r.linhas || []).filter(l => l.alvo[0] !== aj && l.ok !== undefined), hit = L.filter(l => l.ok), atk = r.ataque || r.basico;
    if (atk && L.length) {
      if (kP(c) === 'coveiro') c.cvTk = tk12();
      if (kP(c) === 'cromo' && !pOff(c, 'Atualização') && r.usouDados) { if (hit.length) { c.atu = Math.min(2, (c.atu || 0) + 1); msg.push('⚙️ Atualização: +' + c.atu + ' de dano nos próximos ataques'); } else if (c.atu) { c.atu = 0; msg.push('⚙️ Atualização zerou (errou)'); } }
      if ((c.efs || []).some(e => e.patro)) { const pv = ((c.efs || []).find(e => e.patro) || {}).patroV || 3; tirarEfs(c, e => e.patro); if (hit.length) { const cv = cura12(c, pv); msg.push('Patrocínio: ' + CH[c.k].nome + ' +' + cv + ' PV'); } }
      if ((c.efs || []).some(e => e.pega12)) tirarEfs(c, e => e.pega12);
      if ((c.efs || []).some(e => e.prop12)) tirarEfs(c, e => e.prop12);
      L.forEach(l => { const t = S.times[l.alvo[0]][l.alvo[1]]; (c.efs || []).filter(e => e.ordem === 'costas' && e.contra12 === refDe(t)).forEach(e => { e.viol = true; }); });
      // Tentáculos de Kraken: Golpe que acerta puxa 1 casa
      if (kP(c) === 'selvagem' && (c.bestia === 'kraken' || temEf(c, 'besta12')) && (r.basico || /Golpe/.test((r.h && r.h.k) || '')) && r.nome !== 'Tentáculo do Kraken' && c.pos) hit.forEach(l => { const t = S.times[l.alvo[0]][l.alvo[1]]; if (!t.elim && t.pos && dist(t.pos, c.pos) > 1) msg.push('🐙 ' + puxar(t, c.pos, 1).join(', ')); });
      // Braço Auxiliar da Sutura
      const br = !SECO && hit.length && (c.efs || []).find(e => e.peca === 'braco' && porRef(e.pecaDe) && !porRef(e.pecaDe).elim);
      if (br) { const s = porRef(br.pecaDe), t = S.times[hit[0].alvo[0]][hit[0].alvo[1]];
        if (s !== c && t && !t.elim) { const n = Math.max(1, aptE(s, 3) + mod(s, 'dd') + dadosCen(s, 3)), v = rolarD10(n), def = clamp(defesas(t)[3] + adef(s), 2, 10), hh = v.filter(x => x >= def).length;
          regAuto({ q: s, t: 'Braço Auxiliar (Ataque Básico de Astúcia)', apt: 3, d: v, al: [{ t, def, ok: hh > 0 }], sim: hh + ' de dano', nao: 'errou' });
          if (hh) { const q = sofrerDano(t, Math.max(1, hh + mod(s, 'dn')), { ataque: true, atk: s, basico: true }); msg.push('🦾 Braço Auxiliar [' + v.join(',') + ' vs ' + def + ']: ' + CH[t.k].nome + ' −' + q.real + ' PV'); } else msg.push('🦾 Braço Auxiliar [' + v.join(',') + ' vs ' + def + ']: errou'); } }
      // Tô Contigo!: o aliado pode chamar o Colar
      const col = S.times[aj].find(x => kP(x) === 'colar' && !x.elim && x !== c);
      if (col && L.length) { const e = (c.efs || []).find(z => z.toCont === refDe(col)), he = temEf(col, 'heroi12') && (c.heroiN && c.heroiN.tk === S.tk ? c.heroiN.n : 0) < (S.times[aj].filter(x => x !== col && !x.elim).length === 1 ? 2 : 1);
        if (e || he) S.toPend = { a: refDe(c), t: L[0].alvo.join(','), tk: S.tk, heroi: !e }; }
    }
    if (r.nome && !r.basico && (c.efs || []).some(e => e.pirraca) && !r.pirrOk) { tirarEfs(c, e => e.pirraca); }
    if (r.nome === 'Segunda Opinião' && kP(c) === 'sutura' && temEf(c, 'doadora')) c.soTk = tk12();
    if (r.nome === 'Mini Invasão' && kP(c) === 'escala' && imens12(c)) c.miTk = tk12();
  }
  // ── início do turno ──
  function ini12(c, j, i){
    const o = []; if (c.elim) return o;
    c.posIni12 = c.pos; c.bgT = null; c.holoT = null; if (kP(c) === 'selvagem') { c.bestia = FOME12[fomeDe(c)][3]; c.danoT = 0; } c.tamT = null;
    if (kP(c) === 'cromo') { (c.efs || []).filter(e => e.pn12 && e.pnAdia).forEach(e => { e.pnAdia = false; e.faz = PN12[e.pn12][2]; if (e.pn12 === 'pernas') { c.pv = Math.max(1, c.pv - 5); o.push('🦿 Pernas Turbo cobra o preço: −5 PV'); } else o.push(PN12[e.pn12][1] + ' ' + PN12[e.pn12][0] + ' cobra o preço (−1 de ' + (e.pn12 === 'braco' ? 'Físico' : 'Astúcia') + ')'); });
      const ce = (c.efs || []).find(e => e.campeao); if (ce) { const t = porRef(ce.campeao.alvo); if (!t || t.elim || !t.pos) { ce.campeao.novo = true; ce.campeao.novoTk = null; o.push('🏆 Apenas um Campeão: o alvo caiu, escolha o novo alvo no painel'); } else o.push(campTiro(c, t, ce)); } }
    if (S.toPend && S.toPend.tk !== S.tk) S.toPend = null;
    // Mini Invasão: a Escala volta ao tabuleiro
    if (kP(c) === 'escala' && c.invade) { const t = porRef(c.invade); c.invade = null; tirarEfs(t || {}, e => e.invadido); const base = t && t.pos ? t.pos : c.posInv; const cs = base ? [base].concat(vizinhas(base)).filter(id => livre(id) && !bloqueada(id)) : []; c.pos = cs[0] || base || null; o.push('🐜 Mini Invasão: a Escala saiu' + (t ? ' de ' + CH[t.k].nome : '') + (c.pos ? ' em ' + c.pos : '')); }
    // Caixão
    { const cx = (S.est || []).find(z => z.tipo === 'Caixão' && z.enterrado === refDe(c)); if (cx) { cx.pv = Math.max(0, (cx.pv || 0) - 1); o.push('⚰️ O Caixão perdeu 1 PV (' + cx.pv + ')'); if (cx.pv <= 0) sairCaixao(cx); } }
    // Coração Sobressalente
    if (temPeca(c, 'coracao')) { const e = c.efs.find(z => z.peca === 'coracao'), s = porRef(e.pecaDe), cv = cura12(c, 3, s); let tx = '🫀 Coração Sobressalente: +' + cv + ' PV'; const pe = (c.efs || []).find(ehPen); if (pe) { tirarEfs(c, z => z === pe); tx += ', tirou ' + pe.nome; } else if (c.dcn) { c.dcn = 0; c.dcv = 0; tx += ', tirou o Dano Contínuo'; } else if (c.imo && !(c.efs || []).some(z => z.mods && z.mods.imo)) { c.imo = false; tx += ', tirou o Imóvel'; } o.push(tx); }
    // Cortina d'Água: aliado ao lado recupera 2
    if (c.pos && estDe('Cortina', j).some(z => dist(z.cell, c.pos) === 1)) { const cv = cura12(c, 2); if (cv) o.push('💧 Cortina d’Água: +' + cv + ' PV'); }
    // Domínio do Superior: aliado que começa o turno nele recupera 2
    if (c.pos && estDe('Domínio', j).some(z => z.cell === c.pos)) { const cv = cura12(c, 2); if (cv) o.push('🌌 Domínio: o peso sai das costas, +' + cv + ' PV'); }
    // casa de Umbra inimiga
    if (c.pos && (S.est || []).some(z => z.tipo === 'Umbra' && z.dono !== j && z.cell === c.pos)) { const n = Math.max(1, aptE(c, 0) + mod(c, 'dd') + dadosCen(c, 0)), v = rolarD10(n), ok = Math.max(...v) >= 8;
      regAuto({ q: c, t: 'Casa de Umbra (Físico contra Defesa 8)', apt: 0, d: v, al: [{ nome: 'Umbra', def: 8, ok }], sim: 'resistiu', nao: '2 de dano e −1 casa' });
      if (ok) o.push('🖤 Umbra: ' + CH[c.k].nome + ' resistiu [' + v.join(',') + ']');
      else { const q = sofrerDano(c, 2, { zona: true }); aplicarEf(c, { nome: 'Umbra', autor: 'Presságio', faz: '−1 casa de deslocamento', acaba: 'no fim deste turno', exp: { t: 'fim', ref: j + ',' + i, pula: 0 }, mods: { ds: -1 } }); o.push('🖤 Umbra [' + v.join(',') + ' vs 8]: ' + CH[c.k].nome + ' −' + q.real + ' PV e −1 casa'); } }
    // Presságio Fora de Controle: casas adjacentes viram Umbra
    if (kP(c) === 'pressagio' && temEf(c, 'foraC') && c.pos) { const nv = umbraPor(c, vizinhas(c.pos)); if (nv.length) o.push('🖤 Fora de Controle: ' + nv.length + ' casas viram Umbra'); }
    // Abissal: as Correntes arrastam
    if (kP(c) === 'abissal' && estDe('Corrente', j).length) { const n = S.ondaAte >= S.rodada ? 4 : 2, m2 = arrastarCorrentes(c, n, []); if (m2.length) o.push(m2.join('; ')); }
    // Fisgado: confere o cabo
    fisgDe(c);
    return o;
  }
  // ── fim do turno ──
  function fim12(c){
    if (!c || c.elim) return;
    fome12(c);
    if (c.elim) return;
    (c.efs || []).filter(e => e.ordem && e.exp && e.exp.t === 'fim' && e.exp.ref === refDe(c) && !(e.exp.pula > 0)).forEach(e => { const f = porRef(e.ordemDe); let viol = false;
      if (e.ordem === 'pe') viol = (c.andou || 0) > 2;
      if (e.ordem === 'costas') viol = !!e.viol;
      if (e.ordem === 'roda') viol = !!(c.pos && c.posIni12 && dist(c.pos, c.posIni12) < 3);
      if (e.ordem === 'quieto') viol = (c.usadas || []).length > 0;
      if (viol) { const q = sofrerDano(c, 5, { atk: f }); log('🎪 O Mestre Mandou: ' + CH[c.k].nome + ' desobedeceu (' + e.nome.replace('O Mestre Mandou: ', '') + ') e sofreu ' + q.real + ' de dano.'); evento('🎪 ' + CH[c.k].nome + ' desobedeceu o Fuzuê: −' + q.real + ' PV'); if (f && !f.elim && f.pos) { const y = maisFerido(f, 3); if (y) { const v = cura12(y, 2, f); log('🎪 A bagunça faz o time rir: ' + CH[y.k].nome + ' +' + v + ' PV.'); evento('🎪 ' + CH[y.k].nome + ' +' + v + ' PV (risada)'); } } }
      else log('🎪 O Mestre Mandou: ' + CH[c.k].nome + ' obedeceu.'); });
    if (temEf(c, 'ultT')) { c.ultFeito = true; tirarEfs(c, e => e.ultT); c.pv = 0; log('🩺 Última Consulta: ' + CH[c.k].nome + ' termina o último turno e cai de novo.'); const [a, b] = refDe(c).split(',').map(Number); eliminar(a, b); }
  }
  // ── dano: Sirene, Escala, Ninguém Fica, Última Consulta ──
  function dano12(t, real, o, nota){
    if (o.zona) { if (kP(t) === 'sirene' && !pOff(t, 'À Prova de Fogo')) { nota.push('À Prova de Fogo: não sofre dano de zona nem de cenário'); return 0; }
      if (t.pos && S.times[timeDe(t)].some(x => x !== t && kP(x) === 'sirene' && !x.elim && x.pos && !pOff(x, 'À Prova de Fogo') && dist(x.pos, t.pos) === 1)) { nota.push('À Prova de Fogo: metade'); real = Math.floor(real / 2); } }
    if (o.ataque && !o.psi && escMax(t) && real > 0) { const b = imens12(t) ? 2 : 1; real = Math.max(0, real - b); nota.push('Escala ' + (b > 1 ? 'Macroscópica' : 'Máxima') + ' −' + b); }
    if (temEf(t, 'naoCai') && real >= t.pv) { real = Math.max(0, t.pv - 1); nota.push('Ninguém Fica Para Trás: fica com 1 PV'); }
    return real;
  }
  function depoisDano12(t, v, o, q){
    if (!t || !q || !o) return;
    if (S.cen === 'estudio' && S.ce && q.real > 0 && !o.zona && S.ativo) { const a = o.atk || ativoC(); if (a && timeDe(a) !== timeDe(t)) { S.ce.danoR = S.ce.danoR || {}; const k = refDe(a); S.ce.danoR[k] = (S.ce.danoR[k] || 0) + q.real; } }
    if (q.real > 0 && o.ataque && !o.zona && S.ativo) { const a = o.atk || ativoC(); if (a && !a.elim && timeDe(a) !== timeDe(t) && marcadoPor(t) && a.bfTk !== turnoTk() && S.times[timeDe(a)].some(b => kP(b) === 'betterfly' && !b.elim)) { a.bfTk = turnoTk(); const cv = cura12(a, 2); if (cv) { log('🦋 Pó de Escamas: ' + CH[a.k].nome + ' acertou um Marcado e recuperou ' + cv + ' PV.'); evento('🦋 ' + CH[a.k].nome + ' +' + cv + ' PV (Marcado)'); } } }
    if (q.real > 0 && !o.zona && S.ativo) { const a = ativoC(); if (a && kP(a) === 'selvagem' && a !== t && timeDe(a) !== timeDe(t) && (!o.atk || o.atk === a)) a.danoT = (a.danoT || 0) + q.real; }
    // Mini Invasão: o ataque acerta a Escala também
    if (q.real > 0 && o.ataque && !o.desvio && !o.psi) (t.efs || []).filter(e => e.invadido).forEach(e => { const es = porRef(e.invadido); if (!es || es.elim) return; const q2 = sofrerDano(es, v, { ataque: true, desvio: true }); evento('🐜 O ataque em ' + CH[t.k].nome + ' acertou a Escala escondida: −' + q2.real + ' PV'); if (q2.real >= 5 && !es.elim) { es.invade = null; tirarEfs(t, z => z === e); const cs = t.pos ? vizinhas(t.pos).filter(id => livre(id) && !bloqueada(id)) : []; es.pos = cs[0] || t.pos; evento('🐜 A Escala saiu de ' + CH[t.k].nome + ' (5 ou mais de dano)' + (es.pos ? ' em ' + es.pos : '')); } });
    // Pânico da Presságio
    if (q.real > 0 && o.ataque && kP(t) === 'pressagio' && !t.elim && !pOff(t, 'Pânico') && t.pos && S.ativo && S.ativo[0] !== timeDe(t) && t.panTk !== tk12()) { const at = o.atk || ativoC();
      let cel = at && at.pos && dist(at.pos, t.pos) === 1 && !estEm('Umbra', at.pos) ? at.pos : vizinhas(t.pos).filter(id => !bloqueada(id) && !estEm('Umbra', id)).sort((a, b) => (at && at.pos ? dist(a, at.pos) - dist(b, at.pos) : 0))[0];
      if (cel) { t.panTk = tk12(); umbraPor(t, [cel]); evento('🖤 Pânico: ' + cel + ' virou casa de Umbra'); } }
  }
  // ── painel: escolhas do início do turno e botões ──
  const BG12 = { senta: ['Senta!', '🪑', '+1 de Defesa'], pega: ['Pega!', '🦴', '+2 de dano no primeiro ataque'], corre: ['Corre!', '🏃', '+2 casas de deslocamento'], fica: ['Fica!', '🧱', 'recupera 3 PV agora e não pode ser empurrado nem puxado'] };
  const MB12 = { asas: ['Asas de Dragão', '🐉', '+1 casa e atravessa personagens e Obstáculos ao se mover'], garras: ['Garras de Lobisomem', '🐺', '+2 de dano e +1 dado em Golpes'], kraken: ['Tentáculos de Kraken', '🐙', 'Golpes com +1 casa de alcance e quem ele acerta é puxado 1 casa'] };
  function linha12(tit, itens, sel, travado, nota){ return '<div class="ac-linha"><b>' + tit + '</b>' + itens.map(([k, ic, nm, info, dis]) => '<button class="tg' + (sel === k ? ' on' : '') + '"' + ((travado && sel !== k) || dis ? ' disabled' : '') + ' data-n12="' + k + '" title="' + (info || '').replace(/"/g, '&quot;') + '">' + ic + ' ' + nm + '</button>').join('') + '<small>' + nota + '</small></div>'; }
  function html12(c){
    let h = ''; const j = timeDe(c), tk = tk12();
    if (kP(c) === 'escala' && !pOff(c, 'Tamanho')) { const im = imens12(c), cur = tamDe(c), gr = c.tamT !== tk;
      if (im) h += linha12('🔭 IMENSURÁVEL:', [['tam:max', '🦍', 'MACROSCÓPICA', 'Raio 1 ocupado, +2 dados, −2 de dano de cada ataque, Pisão +3'], ['tam:min', '🔬', 'MICROSCÓPICA', '+2 casas, +2 na Defesa, Mini Invasão custa 0']], 'tam:' + cur, false, (gr ? 'troca grátis neste turno' : 'outra troca custa 1 ação'));
      else h += linha12('📏 TAMANHO:', ['min', 'nor', 'max'].map(k => ['tam:' + k, TAM12[k][1], TAM12[k][0].toUpperCase(), '']), 'tam:' + cur, false, 'agora ' + TAM12[cur][0] + ' · ' + (gr ? '1ª troca do turno é grátis' : 'cada troca custa 1 ação')); }
    if (kP(c) === 'selvagem' && !pOff(c, 'Fome Incontrolável')) { const f = fomeDe(c), bs = temEf(c, 'besta12'), cota = FOME12[f][2], dn = c.danoT || 0, pc = Math.min(100, Math.round(dn * 100 / cota)), prox = dn >= cota ? 'cota batida: fica Saciado no fim do turno' : f === 'fam' ? 'sem a cota: continua Faminto e perde 3 PV' : 'sem a cota: fica ' + FOME12[f === 'sac' ? 'inq' : 'fam'][0];
      h += linha12('🍖 FOME:', Object.keys(FOME12).map(k => ['fm:' + k, FOME12[k][1], FOME12[k][0].toUpperCase() + ' · ' + FOME12[k][2], MB12[FOME12[k][3]][0] + ': ' + MB12[FOME12[k][3]][2], true]), bs ? '' : 'fm:' + f, true, bs ? 'Besta Solta: conta como os três estágios (a Fome não sobe)' : MB12[FOME12[f][3]][0] + ' · dano causado: <b>' + dn + ' de ' + cota + '</b> <span style="display:inline-block;width:70px;height:7px;border-radius:4px;background:rgba(127,127,127,.3);vertical-align:middle;overflow:hidden"><i style="display:block;height:100%;width:' + pc + '%;background:' + (dn >= cota ? '#3fbf6f' : '#e2553b') + '"></i></span> · ' + prox); }
    if (kP(c) === 'cromo') { const on = Object.keys(PN12).filter(k => pnEf(c, k));
      if (on.length) h += linha12('🦾 PEÇAS NOVAS:', on.map(k => ['pn:' + k, PN12[k][1], 'DESLIGAR ' + PN12[k][0].toUpperCase(), PN12[k][2]]), '', false, 'desligar não gasta ação: a aptidão volta, os PV não' + (on.some(k => pnEf(c, k).pnAdia) ? ' · sem o preço até o próximo turno (Medidor)' : ''));
      const ce = (c.efs || []).find(e => e.campeao); if (ce && ce.campeao.novo) { if (ce.campeao.novoTk === tk) h += '<div class="ac-linha"><b>🏆 APENAS UM CAMPEÃO:</b><small>o alvo caiu; no próximo turno ele escolhe outro alvo a até 6 casas</small></div>'; else { const L = S.times[1 - j].filter(x => !x.elim && x.pos && c.pos && dP(c.pos, x) <= 6 && !temEf(x, 'intocavel'));
        h += linha12('🏆 APENAS UM CAMPEÃO:', L.map(x => ['cp:' + refDe(x), CH[x.k].icon, CH[x.k].nome, 'o tiro sai agora, de graça']), '', false, L.length ? 'o alvo caiu: toque no novo alvo (o tiro sai agora, de graça)' : 'nenhum inimigo a até 6 casas'); } } }
    if (kP(c) === 'fundadora' && !pOff(c, 'Tempo Guardado')) { const n = c.bolsao || 0, r = restam(c);
      if (c.tgInt) { const a = porRef(c.tgInt.volta.join(',')); h += '<div class="ac-linha"><b>⏳ TEMPO GUARDADO:</b><small>agindo no turno de ' + (a ? CH[a.k].nome : '?') + ' com as ações do Bolsão · toque em ENCERRAR TURNO para voltar (o que sobrar volta ao Bolsão)</small></div>'; }
      else h += linha12('⏳ BOLSÃO ' + '●'.repeat(n) + '○'.repeat(Math.max(0, 2 - n)) + ':', [['tg:g', '⏳', 'GUARDAR 1 AÇÃO', 'gasta 1 ação agora e guarda no Bolsão', n >= 2 || r < 1], ['tg:s1', '▶', 'SOLTAR 1', 'ganha 1 ação agora, sem custo', n < 1], ['tg:s2', '⏩', 'SOLTAR 2', 'ganha 2 ações agora, sem custo', n < 2]], '', false, n + ' de 2 ações guardadas · no turno do inimigo aparece o botão TEMPO GUARDADO'); }
    if (kP(c) === 'colar' && !pOff(c, 'Bom Garoto')) h += linha12('🐕 BOM GAROTO:', Object.keys(BG12).map(k => ['bg:' + k, BG12[k][1], BG12[k][0].toUpperCase(), BG12[k][2]]), c.bgT && c.bgT.tk === tk ? 'bg:' + c.bgT.k : '', !!(c.bgT && c.bgT.tk === tk), c.bgT && c.bgT.tk === tk ? 'vale para os aliados adjacentes até o fim do próximo turno de cada um' : 'truque para os aliados adjacentes');
    if (kP(c) === 'apresentador' && !pOff(c, 'Holofote')) { const al = S.times[j].map((x, i) => [x, i]).filter(([x]) => !x.elim); h += linha12('🔦 HOLOFOTE:', al.map(([x, i]) => ['holo:' + i, CH[x.k].icon, CH[x.k].nome, '+1 dado até o próximo turno do Apresentador']), c.holoT && c.holoT.tk === tk ? 'holo:' + c.holoT.i : '', !!(c.holoT && c.holoT.tk === tk), 'escolha o Astro: +1 dado até o próximo turno do Apresentador'); }
    return h;
  }
  function btns12(c, btn){
    let h = ''; const j = timeDe(c), tk = tk12(), r = restam(c);
    if (S.cen === 'quartel' && c.pos && HIDR.some(z => dist(z, c.pos) <= 1) && fogoPerto(c).length) h += btn('data-pasv="n12hid"', '🚒', 'APAGAR O FOGO', '1 ação · Hidrante · apaga ' + fogoPerto(c).join(' e '), r < 1 ? 'sem ações' : '');
    if (S.toPend && S.toPend.tk === S.tk && S.toPend.a === refDe(c)) { const t = porRef(S.toPend.t); if (t && !t.elim) h += btn('data-pasv="n12to"', '🐕', 'CHAMAR O COLAR', 'Tô Contigo!' + (S.toPend.heroi ? ' (Meu Herói)' : '') + ' · o Colar corre até ' + CH[t.k].nome + ' e morde (DES, +2 de dano)', ''); }
    if (kP(c) === 'pressagio' && temEf(c, 'foraC')) h += btn('data-pasv="n12maos"', '🖐️', 'MÃOS GIGANTES', 'sem ação · 1x por turno · AST · puxa um inimigo a até 4 casas para o lado dela', (c.usadas || []).includes('Mãos Gigantes') ? 'já usada neste turno' : '');
    if (kP(c) === 'selvagem' && temEf(c, 'besta12')) h += btn('data-pasv="n12krak"', '🐙', 'TENTÁCULO DO KRAKEN', '1 ação · Ataque Básico em Linha 10 · FÍS ' + aptE(c, 0) + ' dados · puxa cada acertado para o lado dele', r < 1 ? 'sem ações' : '');
    if (kP(c) === 'selvagem' && c.bestia === 'asas' && !temEf(c, 'besta12')) h += btn('data-pasv="n12asas"', '🐉', 'ASAS: MOVER 2', 'sem ação · antes da Baforada · 1x por turno', (c.usadas || []).includes('Baforada') ? 'só antes da Baforada' : (c.usadas || []).includes('Asas de Dragão') ? 'já usado neste turno' : c.imo ? 'Imóvel' : '');
    if (temEf(c, 'heroi12m')) h += btn('data-pasv="n12heroi"', '🦸', 'MOVER GRÁTIS (MEU HERÓI)', 'sem ação · a primeira ação de Mover do turno', (c.usadas || []).includes('Meu Herói') ? 'já usado neste turno' : c.imo ? 'Imóvel' : '');
    { const f = fisgDe(c); if (f && f.e.anc12) h += btn('data-pasv="n12solta"', '🪝', 'SOLTAR O CABO', '1 ação · sem teste · sai do Ancorar do Pescador', r < 1 ? 'sem ações' : ''); }
    S.times[1 - j].forEach((x, xi) => { if (x.elim || kP(x) !== 'fundadora' || pOff(x, 'Tempo Guardado') || !(x.bolsao > 0) || c.tgInt) return;
      [1, 2].filter(n => n <= x.bolsao).forEach(n => { h += btn('data-pasv="n12tg:' + xi + ':' + n + '"', '⏳', 'TEMPO GUARDADO: ' + n + (n > 1 ? ' AÇÕES' : ' AÇÃO') + ' (' + CH[x.k].nome.toUpperCase() + ')', 'fora do turno · ' + CH[x.k].nome + ' age agora com ' + n + (n > 1 ? ' ações' : ' ação') + ' do Bolsão; depois o turno de ' + CH[c.k].nome + ' continua', x.tgTk === S.tk ? 'já usado neste turno inimigo' : ''); }); });
    // fora do turno: Mini Invasão (teste da Escala) e Tô Contigo! do Colar
    { const e = (c.efs || []).find(z => z.invadido), es = e && porRef(e.invadido); if (es && !es.elim && timeDe(es) !== j) h += btn('data-pasv="n12mini"', '🐜', 'MINI INVASÃO (ESCALA)', 'fora do turno · gasta 1 ação do próximo turno da Escala · DES contra ' + CH[c.k].nome + ': se acertar, ele não faz a próxima ação', es.ab <= -2 ? 'a Escala já gastou 2 ações do próximo turno' : ''); }
    S.times[1 - j].forEach((x, xi) => { if (x.elim || kP(x) !== 'colar' || pOff(x, 'Tô Contigo!')) return; S.times[1 - j].forEach((y, yi) => { if (y === x || y.elim || !y.pos || !x.pos || dP(x.pos, y) > 3) return;
      h += btn('data-pasv="n12tofora:' + xi + ':' + yi + '"', '🐕', 'TÔ CONTIGO! → ' + CH[y.k].nome + ' (COLAR)', 'fora do turno · gasta 1 ação do próximo turno do Colar', x.ab <= -2 ? 'o Colar já gastou 2 ações do próximo turno' : x.toR === S.rodada ? 'já usada nesta rodada' : (y.efs || []).some(e => e.toCont) ? 'já está com o Tô Contigo!' : ''); }); });
    return h;
  }
  function clique12(c, b){
    const v = b.dataset.n12 || b.dataset.pasv, j = timeDe(c), tk = tk12(), nm = CH[c.k].nome;
    if (v === 'n12hid') { const L = fogoPerto(c); if (!L.length || restam(c) < 1) return; return mudar(() => { c.gastas += 1; S.ce.fogo = S.ce.fogo.filter(id => !L.includes(id)); }, '🚒 ' + nm + ' abriu o Hidrante e apagou ' + L.join(' e ') + ' (1 ação).'); }
    if (v.startsWith('tam:')) { const nv = v.slice(4); if (tamDe(c) === nv) return; const gr = c.tamT !== tk; if (!gr && restam(c) < 1) return toast('Sem ações para trocar de tamanho de novo', 1800);
      const ms = []; return mudar(() => { if (!gr) c.gastas += 1; c.tamT = tk; const im = imens12(c); if (im) { im.imens = nv === 'max' ? 'macro' : 'micro'; im.nome = 'Imensurável: ' + (nv === 'max' ? 'Macroscópica' : 'Microscópica'); } setTam(c, nv, ms); }, () => ms.join(', ') + (gr ? ' (troca grátis).' : ' (1 ação).')); }
    if (v.startsWith('fm:')) return;
    if (v.startsWith('pn:')) { const k = v.slice(3); return mudar(() => { tirarEfs(c, e => e.pn12 === k); }, '🦾 ' + nm + ' desligou ' + PN12[k][0] + ' (sem gastar ação).'); }
    if (v.startsWith('cp:')) { const t = porRef(v.slice(3)), ce = (c.efs || []).find(e => e.campeao); if (!t || !ce) return; const ms = []; return mudar(() => { ce.campeao.alvo = refDe(t); ce.campeao.novo = false; ms.push(campTiro(c, t, ce)); }, () => ms.join(' ') + '.'); }
    if (v === 'tg:g') { if (restam(c) < 1 || (c.bolsao || 0) >= 2) return; return mudar(() => { c.gastas += 1; c.bolsao = (c.bolsao || 0) + 1; }, '⏳ Tempo Guardado: ' + nm + ' guardou 1 ação no Bolsão (' + ((c.bolsao || 0) + 1) + ' de 2).'); }
    if (v === 'tg:s1' || v === 'tg:s2') { const n = v === 'tg:s2' ? 2 : 1; if ((c.bolsao || 0) < n) return; return mudar(() => { c.bolsao -= n; c.acts += n; }, '⏳ Tempo Guardado: ' + nm + ' soltou ' + n + (n > 1 ? ' ações' : ' ação') + ' do Bolsão (sem custo).'); }
    if (v.startsWith('n12tg:')) { const [, xi, n] = v.split(':'), f = S.times[1 - j][+xi]; return tempo12(f, c, +n); }
    if (v.startsWith('mb:')) { const k = v.slice(3); if (c.bestia) return; return mudar(() => { c.bestia = k; }, '🐾 Mil Bestas: ' + nm + ' escolheu ' + MB12[k][0] + ' (' + MB12[k][2] + ').'); }
    if (v.startsWith('bg:')) { const k = v.slice(3); if (c.bgT && c.bgT.tk === tk) return;
      const ms = []; return mudar(() => { c.bgT = { tk, k }; S.times[j].forEach(x => { if (x === c || x.elim || !x.pos || !c.pos || dP(c.pos, x) !== 1) return; const ex = { t: 'fim', ref: refDe(x), pula: 0 }, ac = 'no fim do próximo turno de ' + CH[x.k].nome, base = { nome: 'Bom Garoto: ' + BG12[k][0], autor: nm, faz: BG12[k][2], acaba: ac, exp: ex };
        tirarEfs(x, e => /^Bom Garoto/.test(e.nome || ''));
        if (k === 'senta') aplicarEf(x, Object.assign(base, { mods: { df: 1 } }));
        if (k === 'pega') novoEf(x, Object.assign(base, { mods: {}, pega12: true }));
        if (k === 'corre') aplicarEf(x, Object.assign(base, { mods: { ds: 2 } }));
        if (k === 'fica') { const cv = cura12(x, 3); novoEf(x, Object.assign(base, { mods: {}, ancorado: true })); ms.push(CH[x.k].nome + ' +' + cv + ' PV'); }
        ms.push(CH[x.k].nome); }); }, () => '🐕 Bom Garoto: ' + BG12[k][0] + ' para ' + (ms.join(', ') || 'ninguém (nenhum aliado adjacente)') + '.'); }
    if (v.startsWith('holo:')) { const i = +v.slice(5), x = S.times[j][i]; if (c.holoT && c.holoT.tk === tk) return;
      return mudar(() => { c.holoT = { tk, i }; S.times[j].forEach(y => tirarEfs(y, e => e.holo12 === refDe(c))); aplicarEf(x, { nome: 'Astro (Holofote)', autor: nm, faz: '+1 dado', acaba: 'no início do próximo turno de ' + nm, exp: { t: 'ini', ref: refDe(c) }, mods: { dd: 1 }, holo12: refDe(c) }); }, '🔦 Holofote: ' + CH[x.k].nome + ' é o Astro (+1 dado até o próximo turno do Apresentador).'); }
    if (v === 'n12to' && S.toPend) return colarMorde(c, S.toPend.t, S.toPend.heroi);
    if (v === 'n12maos') { const ai = alvosDe(H_MAOS, false); return iniciarModo({ t: 'hab', h: H_MAOS, sup: false, aprim: false, alvosInfo: ai, sel: [] }); }
    if (v === 'n12krak') { const ai = alvosDe(H_KRAKEN, false); return iniciarModo({ t: 'hab', h: H_KRAKEN, sup: false, aprim: false, alvosInfo: ai, sel: [] }); }
    if (v === 'n12asas') return iniciarModo({ t: 'mover', gratis: 'Asas de Dragão', desl: 2 });
    if (v === 'n12heroi') return iniciarModo({ t: 'mover', gratis: 'Meu Herói', desl: deslDe(c) });
    if (v === 'n12solta') { const f = fisgDe(c); if (!f || restam(c) < 1) return; return mudar(() => { c.gastas += 1; tirarEfs(c, e => e === f.e); }, '🪝 ' + nm + ' se soltou do cabo do Pescador (1 ação).'); }
    if (v === 'n12mini') { const e = (c.efs || []).find(z => z.invadido), es = e && porRef(e.invadido); if (!es) return;
      const n = Math.max(1, aptE(es, 1) + mod(es, 'dd') + dadosCen(es, 1) + (e.aprim ? 1 : 0)), vv = rolarD10(n), def = clamp(defesas(c)[1] + adef(es), 2, 10), ok = Math.max(...vv) >= def;
      regAuto({ q: es, t: 'Mini Invasão (teste de Destreza)', apt: 1, d: vv, al: [{ t: c, def, ok }], sim: 'ele não faz a próxima ação', nao: 'não deu certo' });
      return mudar(() => { es.ab = clamp((es.ab || 0) - 1, -4, 2); es.abPago = (es.abPago || 0) + 1; if (ok) c.gastas = Math.min(c.acts, c.gastas + 1); es.invade = null; tirarEfs(c, z => z === e); const cs = c.pos ? vizinhas(c.pos).filter(id => livre(id) && !bloqueada(id)) : []; es.pos = cs[0] || c.pos; },
        '🐜 Mini Invasão [' + vv.join(',') + ' vs ' + def + ']: ' + (ok ? CH[c.k].nome + ' perde a próxima ação' : 'não deu certo') + '; a Escala saiu ao lado dele.'); }
    if (v.startsWith('n12tofora:')) { const [, xi, yi] = v.split(':').map(Number), x = S.times[1 - j][xi], y = S.times[1 - j][yi];
      return mudar(() => { x.ab = clamp((x.ab || 0) - 1, -4, 2); x.abPago = (x.abPago || 0) + 1; x.toR = S.rodada; novoEf(y, { nome: 'Tô Contigo!', autor: CH[x.k].nome, faz: 'quando atacar, pode chamar o Colar para morder junto', acaba: 'no início do próximo turno de ' + CH[x.k].nome, exp: { t: 'ini', ref: refDe(x) }, mods: {}, toCont: refDe(x) }); }, '🐕 Tô Contigo! (fora do turno): o Colar fica a postos com ' + CH[y.k].nome + ' (gastou 1 ação do próximo turno).'); }
  }
  // ── alvos (alvosDe0) ──
  function alvos12(h0, ap, c, aj){
    const n = h0.n, raio = (p, R) => CELLS.filter(x => p && dist(p, x.id) <= R && !bloqueada(x.id)).map(x => x.id), ali = f => pecas((j, i, x) => j === aj && x.pos && f(x)), qq = f => pecas((j, i, x) => x.pos && !(j !== aj && temEf(x, 'intocavel')) && f(x));
    if (n === 'Carregar' && kP(c) === 'sirene') return { tipo: 'peca', alvos: ali(x => x !== c && c.pos && dP(c.pos, x) === 1) };
    if (n === 'Ninguém Fica Para Trás') return { tipo: 'peca', alvos: ali(x => x !== c) };
    if (n === 'Tô Contigo!') return { tipo: 'peca', alvos: ali(x => x !== c && (!c.pos || dP(c.pos, x) <= 3)) };
    if (n === 'Buscar!') return { tipo: 'peca', alvos: qq(x => x !== c && (!c.pos || dP(c.pos, x) <= (ap ? 6 : 4))) };
    if (n === 'Intervalo Comercial') return { tipo: 'peca', alvos: qq(x => x !== c && (!c.pos || dP(c.pos, x) <= 4)) };
    if (n === 'Segunda Opinião') { const cab = (S.est || []).find(z => z.tipo === 'Cabeça' && z.autor === refDe(c)), o = c.pos || (cab && cab.cell); return { tipo: 'peca', alvos: qq(x => x !== c && (!o || dist(o, x.pos) <= 3)) }; }
    if (n === 'Peça de Reposição') return { tipo: 'peca', alvos: ali(x => x !== c && (!c.pos || dP(c.pos, x) <= (ap ? 3 : 1))) };
    if (n === 'Ancorar') return { tipo: 'casa', casas: c.pos ? vizinhas(c.pos).filter(id => livre(id) && !obstaculo(id) && !estNa(id).length) : [] };
    if (n === 'Cavar a Cova') return { tipo: 'casa', casas: raio(c.pos, 6).filter(id => livre(id)) };
    if (n === 'Partilhar') return { tipo: 'casa', casas: raio(c.pos, 3 + alcMais12(c)).filter(id => !estEm('Umbra', id)), faixa: true, livreN: ap ? 5 : 3 };
    if (n === 'Cortina d’Água') return { tipo: 'casa', casas: raio(c.pos, 3).filter(id => livre(id) && id !== c.pos), faixa: true, fumN: ap ? 5 : 3 };
    if (n === 'Corrente Gélida') return { tipo: 'casa', casas: raio(c.pos, 2).filter(id => !bloqueada(id)), faixa: true, fumN: ap ? 7 : 5 };
    if (n === 'Sufocamento') return { tipo: 'casa', casas: estDe('Umbra', aj).filter(z => !c.pos || dist(c.pos, z.cell) <= 5 + alcMais12(c)).map(z => z.cell), raioS: 1 };
    if (n === 'Redemoinho') return { tipo: 'casa', casas: raio(c.pos, 4), raioS: ap ? 2 : 1 };
    return null;
  }
  const alcMais12 = c => (c.efs || []).reduce((v, e) => v + (e.alcMais || 0), 0);
  // ── motivo para não usar ──
  function motivo12(h, sup, c){
    if (temEf(c, 'enterrado') && !sup) return 'Enterrado: só pode atacar o Caixão (botão ATACAR ESTRUTURA)';
    if (kP(c) === 'escala' && h.n === 'Pisão' && !escMax(c)) return 'Só em Máxima (troque o tamanho no painel)';
    if (kP(c) === 'escala' && h.n === 'Mini Invasão' && !escMin(c)) return 'Só em Mínima (troque o tamanho no painel)';
    if (kP(c) === 'selvagem' && h.n === 'Baforada' && temEf(c, 'besta12')) return 'Besta Solta: o Kraken não usa Baforada';
    if (kP(c) === 'cromo' && h.n === 'Peça Nova' && pnN(c) >= 2) return 'já tem 2 Peças ligadas (desligue uma no painel)';
    if (h.base === 'Arsenal' && (c.usadas || []).some(n => ['Lâmina do Braço', 'Pistola de Pulso', 'Escopeta Biônica', 'Canhão de Ombro'].includes(n))) return 'o Arsenal já foi usado neste turno (uma arma por turno)';
    if (h.n === 'Recolher a Linha' && !fisgadoPor(c)) return 'ninguém está Fisgado';
    if (h.n === 'Ancorar') { if (!c.pos || !vizinhas(c.pos).some(id => livre(id) && !obstaculo(id) && !estNa(id).length)) return 'nenhuma casa vazia ao lado para a Âncora'; }
    if (h.n === 'Sufocamento' && !estDe('Umbra', timeDe(c)).length) return 'nenhuma casa de Umbra no tabuleiro';
    if (h.n === 'Ressaca' && !estDe('Corrente', timeDe(c)).length) return 'nenhuma Corrente Gélida no tabuleiro';
    if (h.n === 'Segunda Opinião' && !['ult12c', 'ult12r', 'ult12p'].some(k => S[k] && S[k].r === S.rodada)) return 'ninguém recebeu cura, Reforço ou Penalidade nesta rodada';
    return '';
  }
  // ── ajustes das habilidades (chamado dentro do ajustaSup) ──
  function ajusta12(h, r, c, ch, aj, alvos, linhasR, extras, bonusDn, H){
    const { T, ini, nm, cref, iniT, txtIni, fimP, txtFim, rod, txtRod, sem, fx } = H, m = r.m || {};
    const casasLinha = () => (m.alvosInfo && m.alvosInfo.casas || []).filter(([id, di]) => di === m.dir).map(([id]) => id);
    const defDe = l => +((/Defesa (\d+)/.exec(l.txt || '') || [])[1] || 0);
    const hitsDe = l => { const df = defDe(l); return df ? (r.dados || []).filter(x => x >= df).length : 0; };
    switch (h.n) {
      case 'Mangueira': { const L = casasLinha(), est = (S.est || []).filter(z => z.dono !== aj && L.includes(z.cell) && !(ESTI[z.tipo] && ESTI[z.tipo][2]));
        { const fg = S.cen === 'quartel' && S.ce ? (S.ce.fogo || []).filter(id => L.includes(id)) : []; if (fg.length) extras.push(supFx('💦 O jato apaga as chamas em ' + fg.join(', '), () => { S.ce.fogo = S.ce.fogo.filter(id => !fg.includes(id)); })); }
        if (est.length) extras.push(supFx('💦 O jato apaga ' + est.map(z => z.tipo + ' em ' + z.cell).join(', '), () => { const ids = est.map(z => z.id); S.est = S.est.filter(z => !ids.includes(z.id)); })); break; }
      case 'Carregar': linhasR.forEach(l => { l.ef = []; }); break;
      case 'Cortina d’Água': { r.semEst = true; linhasR.splice(0); const cs = (m.faixa || []).filter(id => livre(id));
        if (cs.length) extras.push(supFx('💧 Cortina d’Água em ' + cs.join(', ') + ' até o início do próximo turno de ' + nm + ' (Projéteis e Energia não atravessam; aliado que começa o turno ao lado recupera 2 PV)', () => { S.est = (S.est || []).filter(z => !(z.tipo === 'Cortina' && z.autor === cref)); cs.forEach(id => novaEst('Cortina', id, c, { hab: 'Cortina d’Água', exp: { t: 'ini', ref: cref }, acaba: txtIni, info: 'Parede de água: Projéteis e Energia não atravessam; Golpes passam. Aliado que começa o turno ao lado recupera 2 PV.' })); })); break; }
      case 'Ninguém Fica Para Trás': linhasR.forEach(l => { l.ef = []; if (ini(l)) return; const x = T(l.alvo);
        fx(l, 'não pode cair (fica com no mínimo 1 PV) e 3 de redução de dano até o início do próximo turno de ' + nm + '; ao chegar, +8 PV', t => { aplicarEf(t, { nome: 'Ninguém Fica Para Trás', autor: nm, faz: 'não cai (mínimo 1 PV) e 3 de redução de dano', acaba: txtIni, exp: iniT, mods: { red: 3 }, naoCai: true }); });
        extras.push(supFx(nm + ': 3 de redução de dano até o início do próximo turno dela', () => aplicarEf(c, { nome: 'Ninguém Fica Para Trás', autor: nm, faz: '3 de redução de dano', acaba: txtIni, exp: iniT, mods: { red: 3 } }))); });
        break;
      case 'Pisão': if (imens12(c)) linhasR.forEach(l => { if (!ini(l) || !l.ok) return; l.ef.forEach(e => { if (e.k === 'dano') { e.v += 3; e.txt = e.v + ' de dano (+3 Macroscópica)'; } }); });
        if (r.aprim) linhasR.forEach(l => { if (!ini(l) || !l.ok) return; sem(l, ['desl']); fx(l, '−1 casa de deslocamento no próximo turno', t => aplicarEf(t, { nome: 'Pisão', autor: nm, faz: '−1 casa de deslocamento', acaba: txtFim(t), exp: fimP(t), mods: { ds: -1 } })); });
        break;
      case 'Mini Invasão': linhasR.forEach(l => { if (!ini(l)) return; l.ef = []; if (!l.ok) return; fx(l, '🐜 A Escala se esconde nele até o início do próximo turno dela (sai do tabuleiro e anda junto)', t => { c.invade = refDe(t); c.posInv = c.pos; c.pos = null; novoEf(t, { nome: 'Mini Invasão', autor: nm, faz: 'a Escala está escondida nele: ataques que o acertam acertam ela também; ela pode testar para ele perder a próxima ação', acaba: txtIni, exp: iniT, mods: {}, invadido: cref, aprim: !!r.aprim }); }); }); break;
      case 'Fora de Proporção': { const cur = tamDe(c), outros = ['max', 'nor', 'min'].filter(k => k !== cur), o = ['min', 'nor', 'max'];
        outros.forEach((k, q) => extras.push({ k: 'fn', grpEx: 'fprop', on: q === 0, txt: '📏 No meio do golpe vira ' + TAM12[k][0] + (o.indexOf(k) > o.indexOf(cur) ? ' (cresceu: o alvo é empurrado 2 casas, +2 se bater)' : ' (encolheu: +2 de Defesa até o início do próximo turno dela)'), fn: msg => { setTam(c, k, msg, true); if (o.indexOf(k) < o.indexOf(cur)) aplicarEf(c, { nome: 'Fora de Proporção', autor: nm, faz: '+2 de Defesa', acaba: txtIni, exp: iniT, mods: { df: 2 } }); } }));
        const cresce = () => { const e = extras.find(x => x.grpEx === 'fprop' && x.on); return e && /cresceu/.test(e.txt); };
        linhasR.forEach(l => { if (!ini(l)) return; sem(l, ['empurra', 'puxa']); if (l.ok) fx(l, 'se ela crescer: empurrado 2 casas (+2 de dano se bater)', (t, msg) => { if (cresce() && c.pos) msg.push(...empurrar(t, c.pos, 2, { bloqueio: 2 })); }); });
        break; }
      case 'Imensurável': { const op = r.ops ? r.ops[r.opSel[0]].nome : 'Macroscópica', mac = /Macro/.test(op);
        linhasR.splice(0); extras.splice(0);
        extras.push(supFx('🔭 ' + op + ' durante 2 rodadas (no início de cada rodada pode trocar pelo painel)', msg => { tirarEfs(c, e => e.imens); novoEf(c, { nome: 'Imensurável: ' + op, autor: nm, faz: mac ? 'Raio 1 ocupado, +2 dados, −2 de dano de cada ataque, Pisão +3' : '+2 casas, +2 na Defesa, Mini Invasão custa 0', acaba: txtRod(2), exp: rod(2), mods: {}, imens: mac ? 'macro' : 'micro' }); setTam(c, mac ? 'max' : 'min', msg); }));
        break; }
      case 'Ecolocalização': linhasR.forEach(l => { if (!ini(l)) return; l.ef = []; fx(l, '🔊 mapeado: até o fim do turno, ataques do time de ' + nm + ' contra ele ignoram bônus de Defesa', t => novoEf(t, { nome: 'Ecolocalização', autor: nm, faz: 'ataques do time da Abissal ignoram bônus de Defesa, Invisível e Intangível', acaba: 'no fim deste turno', exp: { t: 'fim', ref: S.ativo.join(','), pula: 0 }, mods: {}, eco12: aj })); }); break;
      case 'Corrente Gélida': { r.semEst = true; linhasR.splice(0); const cs = (m.faixa || []).filter(id => CELL[id] && !bloqueada(id)), di = cs.length > 1 ? dirPara(cs[0], cs[1]) : 0;
        if (cs.length) extras.push(supFx('🌊 Corrente Gélida em ' + cs.join(' → ') + ' (sentido ' + DIRS[di] + '); no início de cada turno da Abissal arrasta 2 casas quem estiver em cima', () => { const lote = Date.now() + '' + d(999); cs.forEach(id => novaEst('Corrente', id, c, { hab: 'Corrente Gélida', di, lote, acaba: 'quando outra a substituir (máx. 2)', info: 'Corrente sentido ' + DIRS[di] + ': no início de cada turno da Abissal arrasta 2 casas quem está em cima (aliados recusam); quem bater sofre 2 de dano.' }));
          const lotes = [...new Set(estDe('Corrente', aj).filter(z => z.autor === cref).map(z => z.lote))]; while (lotes.length > 2) { const lo = lotes.shift(); S.est = S.est.filter(z => !(z.tipo === 'Corrente' && z.lote === lo)); } })); break; }
      case 'Mordida das Profundezas': linhasR.forEach(l => { if (!ini(l) || !l.ok) return; sem(l, ['imo']); const t = T(l.alvo);
        if (naCorrente(t) && c.congR !== S.rodada) fx(l, '🧊 Congelado: Imóvel até o fim do próximo turno dele (está numa Corrente)', x => { c.congR = S.rodada; aplicarEf(x, { nome: 'Congelado', autor: nm, faz: 'Imóvel', acaba: txtFim(x), exp: fimP(x), mods: { imo: true } }); }); }); break;
      case 'Ressaca': { linhasR.splice(0); const cs = estDe('Corrente', aj).map(z => z.cell), n = r.aprim ? 3 : 2;
        S.times[1 - aj].forEach((x, xi) => { if (x.elim || !x.pos || temEf(x, 'intocavel') || !cs.some(id => dist(id, x.pos) <= 2) || cs.includes(x.pos)) return; const pd = pasAtk(c, x, false, false), def = clamp(defesas(x)[2] + adef(c) + pd.df, 2, 10), ok = r.max >= def;
          linhasR.push({ alvo: [1 - aj, xi], ok, txt: (ok ? 'atingido' : 'escapou') + ' (Defesa ' + def + ')', ef: ok ? [supFx('puxado 1 casa para dentro da Corrente', (t, msg) => { const alvo = cs.filter(id => !ocupante(id)).sort((a, b) => dist(a, t.pos) - dist(b, t.pos))[0]; if (alvo && dist(alvo, t.pos) === 1 && !ancorado(t)) { moverPeca(t, alvo); msg.push(CH[t.k].nome + ' caiu na Corrente em ' + alvo); } else if (alvo) msg.push(...puxar(t, alvo, 1)); })] : [] }); });
        extras.push(supFx('🌊 Todas as Correntes arrastam ' + n + ' casas agora', msg => arrastarCorrentes(c, n, msg))); break; }
      case 'Mar de Esquecimento': {
        DIRS.forEach((nmD, di) => extras.push({ k: 'fn', grpEx: 'borda', on: di === 4, di: (di + 3) % 6, txt: '🌊 A onda vem do ' + nmD + ' (empurra para ' + DIRS[(di + 3) % 6] + ')', fn: () => {} }));
        const dir = () => { const e = extras.find(x => x.grpEx === 'borda' && x.on); return e ? e.di : 1; };
        linhasR.forEach(l => { if (!ini(l)) return; l.ef = l.ef.filter(e => e.k !== 'empurra' && e.k !== 'dano');
          fx(l, l.ok ? 'empurrado 3 casas para longe da borda; se bater: 4 de dano e Congelado' : 'escapou: empurrado 1 casa; se bater: 2 de dano', (t, msg) => { const m2 = empurrar(t, null, l.ok ? 3 : 1, { di: dir(), bloqueio: l.ok ? 4 : 2 }); msg.push(...m2); if (l.ok && !t.elim && m2.some(x => /colidiu|obstáculo/.test(x))) aplicarEf(t, { nome: 'Congelado', autor: nm, faz: 'Imóvel', acaba: txtFim(t), exp: fimP(t), mods: { imo: true } }); }); });
        extras.push(supFx('🌊 Por 1 rodada, as Correntes Gélidas arrastam 4 casas', () => { S.ondaAte = S.rodada + 1; })); break; }
      case 'Partilhar': { r.semEst = true; linhasR.splice(0); const cs = m.faixa || (m.cel ? [m.cel] : []);
        if (cs.length) extras.push(supFx('🖤 ' + cs.length + ' casas viram Umbra: ' + cs.join(', '), () => umbraPor(c, cs))); break; }
      case 'Mãos que Acolhem': linhasR.forEach(l => { if (!ini(l)) return; l.ef = []; if (!l.ok) return;
        fx(l, 'puxado 2 casas; se terminar numa casa de Umbra, fica Imóvel até o início do próximo turno dela', (t, msg) => { if (c.pos) msg.push(...puxar(t, c.pos, 2)); if (t.pos && estEm('Umbra', t.pos)) { aplicarEf(t, { nome: 'Mãos que Acolhem', autor: nm, faz: 'Imóvel', acaba: txtIni, exp: iniT, mods: { imo: true } }); msg.push(CH[t.k].nome + ' ficou Imóvel na Umbra'); } }); }); break;
      case 'Sufocamento': { const cel = m.cel, dn = 8 + bonusDn, dn2 = 3 + bonusDn;
        linhasR.forEach(l => { if (!ini(l)) return; const t = T(l.alvo); l.ef = l.ef.filter(e => e.k !== 'dano'); if (l.ok) l.ef.unshift({ k: 'dano', v: t.pos === cel ? dn : dn2, on: true, txt: (t.pos === cel ? dn + ' de dano (na casa)' : dn2 + ' de dano (adjacente)') }); });
        if (r.aprim) { const outra = estDe('Umbra', aj).filter(z => z.cell !== cel && (!c.pos || dist(c.pos, z.cell) <= 5 + alcMais12(c))).sort((a, b) => S.times[1 - aj].filter(x => !x.elim && x.pos && dist(x.pos, b.cell) <= 1).length - S.times[1 - aj].filter(x => !x.elim && x.pos && dist(x.pos, a.cell) <= 1).length)[0];
          if (outra) S.times[1 - aj].forEach((x, xi) => { if (x.elim || !x.pos || dist(x.pos, outra.cell) > 1 || temEf(x, 'intocavel')) return; const pd = pasAtk(c, x, false, false), def = clamp(defesas(x)[3] + adef(c) + pd.df, 2, 10), ok = r.max >= def, v = x.pos === outra.cell ? dn : dn2;
            extras.push(supFx('⚡ 2ª casa de Umbra (' + outra.cell + '): ' + CH[x.k].nome + (ok ? ' atingido (Defesa ' + def + '): ' + v + ' de dano' : ' escapou (Defesa ' + def + ')'), msg => { if (!ok || x.elim) return; const q = sofrerDano(x, v, { ataque: true, atk: c }); msg.push(CH[x.k].nome + ' −' + q.real + ' PV'); })); });
          if (outra) extras.push(supFx('a 2ª casa de Umbra (' + outra.cell + ') some', () => { S.est = S.est.filter(z => z.id !== outra.id); })); }
        if (cel) extras.push(supFx('a casa de Umbra em ' + cel + ' some', () => { S.est = (S.est || []).filter(z => !(z.tipo === 'Umbra' && z.cell === cel)); }));
        break; }
      case 'Fora de Controle': linhasR.splice(0); extras.push(supFx('🖤 Por 2 rodadas: +2 casas de alcance, +2 de dano, Mãos Gigantes (botão no painel) e casas adjacentes viram Umbra no início de cada turno dela', () => aplicarEf(c, { nome: 'Fora de Controle', autor: nm, faz: '+2 casas de alcance, +2 de dano; Mãos Gigantes 1x por turno; casas adjacentes viram Umbra no início do turno', acaba: txtRod(2), exp: rod(2), mods: { dn: 2 }, alcMais: 2, foraC: true }))); break;
      case 'Mãos Gigantes': linhasR.forEach(l => { if (!ini(l)) return; l.ef = []; if (!l.ok) return; fx(l, 'puxado para uma casa adjacente à Presságio', (t, msg) => { if (c.pos) msg.push(...puxar(t, c.pos, 99)); }); }); break;
      case 'Peça Nova': { linhasR.splice(0); const livres = Object.keys(PN12).filter(k => !pnEf(c, k)), vagas = 2 - pnN(c);
        livres.forEach((k, q) => extras.push({ k: 'fn', on: q < Math.min(1, vagas), txt: PN12[k][1] + ' Liga ' + PN12[k][0] + ': ' + PN12[k][2] + (r.aprim ? ' (sem o preço até o próximo turno dele)' : ''), fn: msg => ligarPeca(c, k, !!r.aprim, msg) }));
        extras.push(supFx('no máximo 2 Peças ligadas ao mesmo tempo; desligar é pelo painel, sem gastar ação', () => {})); break; }
      case 'Engenharia Reversa': linhasR.forEach(l => { const t = T(l.alvo); l.ef = []; if (t === c) return; if (ini(l) && !l.ok) return;
          fx(l, '🪞 ' + nm + ' espelha ' + CH[t.k].nome + ' até o início do próximo turno dele: copia agora os Reforços dele e recebe todo Reforço e cura que ele receber', x => espelhar12(c, x, iniT, txtIni)); }); break;
      case 'Apenas um Campeão': linhasR.forEach(l => { if (!ini(l) || !l.ok) return; l.ef = l.ef.filter(e => e.k !== 'cura');
          fx(l, '🏆 ' + nm + ' recupera 4 PV e trava a mira: o tiro se repete no início de cada turno dele (−1 dado a cada repetição) até errar', t => { cura12(c, 4); tirarEfs(c, e => e.campeao); novoEf(c, { nome: 'Apenas um Campeão', autor: nm, faz: 'no início de cada turno repete o tiro (8 de dano, +4 PV) contra ' + CH[t.k].nome + ', com −1 dado por repetição, até errar', acaba: 'quando errar', exp: { t: 'man' }, mods: {}, campeao: { alvo: refDe(t), rep: 0 } }); }); }); break;
      case 'Mordida Faminta': if (faminto12(c)) linhasR.forEach(l => { if (!ini(l) || !l.ok) return; l.ef.forEach(e => { if (e.k === 'dano') { e.v += 3; e.txt = e.v + ' de dano (+3 Faminto)'; } }); l.ef = l.ef.filter(e => e.k !== 'cura'); fx(l, '🍖 Faminto: ' + nm + ' recupera 3 PV', () => { cura12(c, 3); }); });
        else linhasR.forEach(l => { l.ef = l.ef.filter(e => e.k !== 'cura'); }); break;
      case 'Rifle de Precisão': linhasR.forEach(l => { if (!ini(l) || !l.ok) return; const t = T(l.alvo); if (c.pos && t.pos && dP(c.pos, t) >= 5) l.ef.forEach(e => { if (e.k === 'dano') { e.v += 2; e.txt = e.v + ' de dano (+2: alvo a 5 casas ou mais)'; } }); }); break;
      case 'Revanche': linhasR.forEach(l => { if (!ini(l) || !l.ok) return; l.ef.forEach(e => { if (e.k === 'dano') { e.semRed = true; e.txt += ' (ignora redução)'; } }); }); break;
      case 'Arpão': linhasR.forEach(l => { if (!ini(l) || !l.ok) return; fx(l, '🪝 Fisgado: não termina movimento a mais de 4 casas do Pescador', t => fisgar(t, c)); }); break;
      case 'Recolher a Linha': { linhasR.splice(0); const f = fisgadoPor(c), n = r.aprim ? 5 : 3;
        if (f) extras.push(supFx('🪝 Puxa ' + CH[f.k].nome + ' até ' + n + ' casas na direção do Pescador (3 de dano se bater no caminho)', msg => { const p0 = f.pos; msg.push(...puxar(f, c.pos, n)); const fic = f.pos && dist(f.pos, c.pos) > 1 && (dist(p0, c.pos) - dist(f.pos, c.pos)) < Math.min(n, dist(p0, c.pos) - 1); if (fic && !ancorado(f)) { const q = sofrerDano(f, 3, {}); msg.push(CH[f.k].nome + ' bateu no caminho: −' + q.real + ' PV'); } })); break; }
      case 'Ancorar': { linhasR.splice(0); r.semEst = true; const f = fisgadoPor(c), celA = m.cel;
        if (celA) extras.push(supFx('⚓ Âncora (Obstáculo) em ' + celA + ' até ' + nm + ' usar Ancorar de novo', () => { S.est = (S.est || []).filter(z => !(z.tipo === 'Âncora' && z.autor === cref)); novaEst('Âncora', celA, c, { hab: 'Ancorar', exp: null, acaba: 'quando ' + nm + ' usar Ancorar de novo', info: 'Obstáculo: bloqueia deslocamento. O cabo do Fisgado fica preso nela.' }); }));
        if (f) extras.push(supFx('⚓ ' + CH[f.k].nome + ' fica Imóvel até gastar 1 ação para se soltar (botão no painel dele)', () => { const e = (f.efs || []).find(z => z.fisg === cref); if (e) { e.anc12 = true; e.mods = Object.assign({}, e.mods, { imo: true }); f.imo = true; e.faz = 'Ancorado: Imóvel até gastar 1 ação para se soltar'; e.nome = 'Fisgado e Ancorado'; } })); if (f && r.aprim) extras.push(supFx('⚡ ' + CH[f.k].nome + ' sofre 3 de dano (Medidor)', msg => { const q = sofrerDano(f, 3, { atk: c }); msg.push(CH[f.k].nome + ' −' + q.real + ' PV'); })); break; }
      case 'Caça ao Leviatã': linhasR.forEach(l => { if (!ini(l)) return;
        if (l.ok) fx(l, '🐋 Cabo de Aço até o fim do próximo turno do Pescador: não se move sozinho, +2 de dano de todo ataque, arrastado quando o Pescador se move', t => { fisgar(t, c); aplicarEf(t, { nome: 'Cabo de Aço', autor: nm, faz: 'não se move por conta própria; +2 de dano de todo ataque; é arrastado atrás do Pescador', acaba: 'no fim do próximo turno de ' + nm, exp: { t: 'fim', ref: cref, pula: 1 }, mods: { imo: true, dr: 2 }, leviata: cref }); });
        else fx(l, '🪝 Fisgado (errou)', t => fisgar(t, c)); }); break;
      case 'Cavar a Cova': { r.semEst = true; linhasR.splice(0); const cel = m.cel;
        if (cel) extras.push(supFx('⚰️ Cova em ' + cel + ' até o fim do próximo turno de ' + nm + ' (alvos ao lado: −1 de Defesa; o inimigo com mais PV ao lado sofre +1 de dano)', () => { S.est = (S.est || []).filter(z => !(z.tipo === 'Cova' && z.autor === cref)); novaEst('Cova', cel, c, { hab: 'Cavar a Cova', exp: { t: 'fim', ref: cref, pula: r.aprim ? 2 : 1 }, acaba: r.aprim ? 'no fim do segundo turno de ' + nm : 'no fim do próximo turno de ' + nm, info: 'Todo alvo adjacente tem −1 de Defesa; o inimigo com mais PV, se estiver adjacente, sofre +1 de dano de cada ataque.' }); })); break; }
      case 'Seis Tiros': linhasR.forEach(l => { if (!ini(l) || !l.ok) return; const df = defDe(l); if (!df) return; const k = (r.dados || []).join(',') + '|' + l.alvo.join(',');
        if (!r.seis) r.seis = {}; if (!r.seis[k]) { const ex = []; let dez = (r.dados || []).filter(x => x === 10).length; while (dez > 0 && ex.length < 20) { const v = d(10); ex.push(v); dez--; if (v === 10) dez++; } r.seis[k] = ex; }
        const ex = r.seis[k], hh = (r.dados || []).filter(x => x >= df).length + ex.filter(x => x >= df).length, dv = hh * 3 + bonusDn + contraAlvo(c, T(l.alvo), 'dn');
        l.ef = l.ef.filter(e => e.k !== 'dano'); l.ef.unshift({ k: 'dano', v: dv, on: true, txt: dv + ' de dano (' + hh + ' × 3' + (ex.length ? '; os 10 rolaram mais: ' + ex.join(', ') : '') + ')' }); }); break;
      case 'Rolar para a Cova': linhasR.forEach(l => { l.ef = []; }); extras.push(supFx('+2 de Defesa contra Projéteis até o início do próximo turno de ' + nm, () => novoEf(c, { nome: 'Rolar para a Cova', autor: nm, faz: '+2 de Defesa contra Projéteis', acaba: txtIni, exp: iniT, mods: {}, rolar12: true }))); break;
      case 'Enterrando Vivo': linhasR.forEach(l => { if (!ini(l)) return;
        if (l.ok) { l.ef = []; fx(l, '⚰️ Enterrado num Caixão (10 PV, Defesa 7): não se move e só ataca o Caixão; metade do dano no Caixão passa para ele', t => { const cell = t.pos; novaEst('Caixão', cell, c, { hab: 'Enterrando Vivo', pv: 10, enterrado: refDe(t), acaba: 'quando chegar a 0 PV', info: 'Caixão com 10 PV e Defesa 7. Metade do dano passa para quem está dentro (a parte ímpar fica no Caixão). Perde 1 PV no início de cada turno do enterrado.' }); novoEf(t, { nome: 'Enterrado', autor: nm, faz: 'dentro do Caixão: não se move e só pode atacar o Caixão', acaba: 'quando o Caixão quebrar', exp: { t: 'man' }, mods: { imo: true }, enterrado: true, intocavel: true }); t.imo = true; }); } }); break;
      case 'Rasgar': if (c.bestia === 'garras' || temEf(c, 'besta12')) { const t0 = linhasR.find(l => ini(l)), al0 = t0 && T(t0.alvo);
          if (al0 && c.pos) { const o2 = S.times[1 - aj].map((x, xi) => [x, xi]).filter(([x]) => x !== al0 && !x.elim && x.pos && dP(c.pos, x) === 1 && !temEf(x, 'intocavel'));
            o2.forEach(([x], q) => { const pd = pasAtk(c, x, false, false), def = clamp(defesas(x)[0] + adef(c) + pd.df, 2, 10), ok = r.max >= def, dv = (r.aprim ? 6 : 4) + bonusDn + novDn(c, x, true).v;
              extras.push({ k: 'fn', grpEx: 'rasgar2', on: q === 0, txt: '🐺 Garras: também acerta ' + CH[x.k].nome + (ok ? ' (Defesa ' + def + '): ' + dv + ' de dano' : ' — escapou (Defesa ' + def + ')'), fn: msg => { if (!ok || x.elim) return; const qq = sofrerDano(x, dv, { ataque: true, golpe: true, atk: c }); msg.push(CH[x.k].nome + ' −' + qq.real + ' PV'); } }); }); } }
        break;
      case 'Baforada': break;
      case 'Abraço do Kraken': linhasR.forEach(l => { if (!ini(l) || !l.ok) return; sem(l, ['imo']); fx(l, 'Imóvel até o início do próximo turno de ' + nm, t => aplicarEf(t, { nome: 'Abraço do Kraken', autor: nm, faz: 'Imóvel', acaba: txtIni, exp: iniT, mods: { imo: true } })); }); break;
      case 'Besta Solta': linhasR.splice(0); extras.push(supFx('🐙 Kraken gigante por 2 rodadas: ocupa o Raio 1, Imóvel, ninguém o move; Ataque Básico vira o TENTÁCULO (Linha 10, puxa); conta como os três estágios da Fome (Tentáculos, Asas e Garras) e a Fome não sobe; sem Baforada', msg => {
          if (c.pos) S.times.forEach(tm => tm.forEach(x => { if (x !== c && !x.elim && x.pos && dist(x.pos, c.pos) === 1) msg.push(...empurrar(x, c.pos, 1)); }));
          aplicarEf(c, { nome: 'Besta Solta', autor: nm, faz: 'Kraken gigante: ocupa o Raio 1, Imóvel, não pode ser empurrado, puxado nem arrastado; Ataque Básico = Tentáculo (Linha 10); Asas + Garras + Tentáculos', acaba: txtRod(2), exp: rod(2), mods: { imo: true }, gigE: true, ancorado: true, besta12: true }); evento('🐙 SELVAGEM VIROU UM KRAKEN GIGANTE'); })); break;
      case 'Tentáculo do Kraken': linhasR.forEach(l => { if (!ini(l)) return; l.ef = []; if (!l.ok) return; const t = T(l.alvo), hh = hitsDe(l), dv = Math.max(1, hh * 2 + bonusDn + contraAlvo(c, t, 'dn'));
          l.ef.push({ k: 'dano', v: dv, on: true, txt: dv + ' de dano (' + hh + ' × 2)' }); fx(l, 'puxado até ficar adjacente ao Kraken', (x, msg) => { if (c.pos && x.pos) msg.push(...puxar(x, c.pos, 99)); }); }); r.basico = true; break;
      case 'Peça de Reposição': { const ops = r.ops ? r.opSel.map(i => r.ops[i].nome) : ['Olho Cirúrgico'], k = /Olho/.test(ops[0]) ? 'olho' : /Braço/.test(ops[0]) ? 'braco' : 'coracao';
        linhasR.forEach(l => { l.ef = []; if (ini(l)) return; fx(l, PECAS[k][1] + ' Peça ' + PECAS[k][0] + ': ' + PECAS[k][2] + ' (sai de quem estava com ela)', t => instalarPeca(c, t, k)); }); break; }
      case 'Segunda Opinião': { const so = [];
        if (S.ult12c && S.ult12c.r === S.rodada) so.push(['cura', '💚 Copiar a última cura (' + S.ult12c.v + ' PV → ' + (r.aprim ? S.ult12c.v : Math.floor(S.ult12c.v / 2)) + ')', false]);
        if (S.ult12r && S.ult12r.r === S.rodada) so.push(['ref', '✨ Copiar o último Reforço: ' + S.ult12r.e.nome + ' (' + S.ult12r.e.faz + ', de ' + S.ult12r.quem + ')', false]);
        if (S.ult12p && S.ult12p.r === S.rodada) so.push(['pen', '☠️ Copiar a última Penalidade: ' + S.ult12p.e.nome + ' (' + S.ult12p.e.faz + ', de ' + S.ult12p.quem + ')', true]);
        linhasR.forEach(l => { const inim = ini(l), t = T(l.alvo); l.ef = [];
          so.filter(s => s[2] === inim).forEach((s, q) => l.ef.push({ k: 'fn', on: q === 0, txt: s[1], fn: x => {
            if (s[0] === 'cura') cura12(x, r.aprim ? S.ult12c.v : Math.floor(S.ult12c.v / 2), c);
            else { const e = JSON.parse(JSON.stringify(s[0] === 'ref' ? S.ult12r.e : S.ult12p.e)); delete e.exp; Object.keys(e).forEach(k2 => { if (['fn', 'contra', 'cmods', 'hipnoA', 'casal', 'guarda'].includes(k2)) delete e[k2]; }); aplicarEf(x, Object.assign(e, { autor: nm, nome: e.nome + ' (cópia)', acaba: txtFim(x), exp: fimP(x) })); } } }));
          if (!l.ef.length) l.txt += ' · nada para copiar neste lado'; });
        break; }
      case 'Doadora Universal': linhasR.splice(0); extras.push(supFx('🩺 Por 2 rodadas: a Sutura sai do tabuleiro, todo aliado recebe as 3 Peças; a Cabeça fica como Estrutura em ' + (c.pos || '?') + ' (Segunda Opinião de graça 1x por turno, a partir dela)', () => {
          const cel = c.pos; S.times[aj].forEach(x => { if (x === c || x.elim) return; Object.keys(PECAS).forEach(k => instalarPeca(c, x, k, true)); });
          novoEf(c, { nome: 'Doadora Universal', autor: nm, faz: 'fora do tabuleiro; aliados com as 3 Peças; Segunda Opinião de graça 1x por turno a partir da Cabeça', acaba: txtRod(2), exp: rod(2), mods: {}, doadora: true, fim: { doadora: true } });
          if (cel) novaEst('Cabeça', cel, c, { hab: 'Doadora Universal', acaba: 'no fim da Doadora Universal', info: 'Cabeça da Sutura: pode ser atacada (Defesa dela). Se for acertada, a Suprema acaba e ela se remonta aqui com metade dos PV.' });
          c.pos = null; evento('🩺 A SUTURA SE DOOU INTEIRA'); })); break;
      case 'Buscar!': linhasR.forEach(l => { if (!ini(l)) l.ef = []; }); break;
      case 'Tô Contigo!': linhasR.forEach(l => { l.ef = []; if (ini(l)) return; fx(l, '🐕 Colar a postos: quando atacar, pode chamar o Colar (corre até ' + (r.aprim ? 5 : 3) + ' casas e morde, DES +2 de dano)', t => { tirarEfs(t, e => e.toCont === cref); novoEf(t, { nome: 'Tô Contigo!', autor: nm, faz: 'quando atacar, pode chamar o Colar para morder junto', acaba: txtIni, exp: iniT, mods: {}, toCont: cref, aprim: !!r.aprim }); }); }); break;
      case 'Meu Herói': linhasR.forEach(l => { l.ef = []; }); linhasR.splice(0); extras.push(supFx('🦸 Por 2 rodadas: aliados usam o Tô Contigo! 1x por turno sem custo, a 1ª ação de Mover do turno é grátis, nenhum aliado sofre Penalidades e o Colar tem +1 dado', () => {
          S.times[aj].forEach(x => { if (x.elim) return; novoEf(x, { nome: 'Meu Herói', autor: nm, faz: (x === c ? '+1 dado em todos os testes; ' : 'Tô Contigo! 1x por turno sem custo; ') + '1ª ação de Mover grátis; imune a Penalidades', acaba: txtRod(2), exp: rod(2), mods: {}, imuPen: true, heroi12m: true, heroi12: x === c }); }); })); break;
      case 'Duelo Marcado': { const als = S.times[aj].map((x, xi) => [x, xi]).filter(([x]) => !x.elim);
        linhasR.forEach(l => { if (!ini(l)) return; l.ef = []; if (!l.ok) return; const t = T(l.alvo);
          als.forEach(([x], q) => l.ef.push({ k: 'fn', grpEx: 'duelo', on: q === 0, txt: '⚔️ só pode mirar ' + CH[x.k].nome + ' até o fim do próximo turno dele; ' + CH[x.k].nome + ' tem +1 de Defesa contra ele', fn: y => { tirarEfs(y, e => e.duelo12a); novoEf(y, { nome: 'Duelo Marcado', autor: nm, faz: 'só pode mirar ' + CH[x.k].nome, acaba: txtFim(y), exp: fimP(y), mods: {}, hipnoA: refDe(x), duelo12a: true }); novoEf(x, { nome: 'Duelo Marcado: contra ' + CH[y.k].nome, autor: nm, faz: '+1 de Defesa contra ' + CH[y.k].nome, acaba: txtFim(y), exp: fimP(y), mods: {}, contra: refDe(y), duelo12: true }); } })); }); break; }
      case 'Intervalo Comercial': linhasR.forEach(l => { if (ini(l)) { if (r.aprim) l.ef.forEach(e => { if (e.k === 'empurra') { e.v = 5; e.txt = (e.txt || '').replace(/\d+ casas/, '5 casas'); } }); return; } l.ef = []; const a = T(l.alvo);
          S.times[aj].forEach((x, q) => { if (x === a || x.elim || !x.pos || (c.pos && dP(c.pos, x) > 4)) return; l.ef.push({ k: 'fn', grpEx: 'intervalo', on: !l.ef.length, txt: '🔁 troca de lugar com ' + CH[x.k].nome, fn: y => { const p1 = y.pos, p2 = x.pos; if (!p1 || !p2) return; y.pos = p2; x.pos = p1; } }); });
          if (!l.ef.length) l.txt += ' · nenhum outro aliado a até 4 casas para trocar'; }); break;
      case 'Patrocínio': linhasR.forEach(l => { l.ef = []; if (ini(l)) return; const pv = r.aprim ? 5 : 3; fx(l, '💰 próximo ataque com +' + pv + ' de dano e +' + pv + ' PV se acertar', t => { tirarEfs(t, e => e.patro); novoEf(t, { nome: 'Patrocínio', autor: nm, faz: 'próximo ataque: +' + pv + ' de dano e +' + pv + ' PV se acertar', patroV: pv, acaba: 'depois do próximo ataque', exp: { t: 'man' }, mods: {}, patro: true }); }); }); break;
      case 'Atração Principal': linhasR.forEach(l => { l.ef = []; if (ini(l)) return; fx(l, '🌟 durante o próximo turno dele, todas as aptidões ficam em 4', t => { tirarEfs(t, e => e.apt4); novoEf(t, { nome: 'Atração Principal', autor: nm, faz: 'todas as aptidões em 4 durante o próximo turno dele', acaba: txtFim(t), exp: fimP(t), mods: {}, apt4: true }); }); }); break;
      case 'O Mestre Mandou': { const ops = r.ops ? r.opSel.map(i => r.ops[i].nome) : [], OK = { 'Pular num pé só': 'pe', 'Ficar de costas': 'costas', 'Sair da roda': 'roda', 'Ficar quieto': 'quieto' };
        linhasR.forEach((l, q) => { if (!ini(l)) return; l.ef = []; if (!l.ok) return; const on = ops[Math.min(q, ops.length - 1)] || 'Ficar quieto', kk = OK[on] || 'quieto';
          fx(l, '🎪 Ordem "' + on + '" no próximo turno dele (se desobedecer, 5 de dano)', t => novoEf(t, { nome: 'O Mestre Mandou: ' + on, autor: nm, faz: { pe: 'no máximo 2 casas de deslocamento', costas: 'não atacar o Fuzuê', roda: 'terminar o turno a 3 ou mais casas de onde começou', quieto: 'não usar habilidades' }[kk] + ' (se desobedecer, sofre 5 de dano)', acaba: txtFim(t), exp: fimP(t), mods: {}, ordem: kk, ordemDe: cref, contra12: cref })); });
        break; }
      case 'Pirraça': linhasR.forEach(l => { if (!ini(l)) return; l.ef = []; if (!l.ok) return; fx(l, '😜 a primeira habilidade do próximo turno custa +1 ação', t => novoEf(t, { nome: 'Pirraça', autor: nm, faz: 'a primeira habilidade do turno custa +1 ação (fica com no mínimo 1)', acaba: txtFim(t), exp: fimP(t), mods: {}, pirraca: true })); }); break;
      case 'Redemoinho': { const hs = linhasR.filter(l => ini(l) && l.ok).map(l => T(l.alvo));
        for (let a = 0; a < hs.length; a++) for (let b = a + 1; b < hs.length; b++) { const x = hs[a], y = hs[b]; extras.push({ k: 'fn', grpEx: 'rede', on: a === 0 && b === 1, txt: '🌪️ ' + CH[x.k].nome + ' e ' + CH[y.k].nome + ' trocam de lugar', fn: msg => { if (x.elim || y.elim || !x.pos || !y.pos) return; const p = x.pos; x.pos = y.pos; y.pos = p; msg.push(CH[x.k].nome + ' ⇄ ' + CH[y.k].nome); } }); }
        break; }
      case 'Algazarra': { r.semEst = true; linhasR.forEach(l => { if (!ini(l)) return; sem(l, ['puxa', 'empurra']); if (l.ok) fx(l, 'puxado 2 casas para dentro da festa', (t, msg) => { if (c.pos) msg.push(...puxar(t, c.pos, 2)); }); });
        if (c.pos) extras.push(supFx('🎉 Festa no Raio 3 de ' + c.pos + ' até o fim do próximo turno de ' + nm + ': inimigos dentro têm −1 dado por outro inimigo dentro (máx. −2); aliados +1 casa', () => { S.est = (S.est || []).filter(z => !(z.tipo === 'Festa' && z.autor === cref)); novaEst('Festa', c.pos, c, { hab: 'Algazarra', exp: { t: 'fim', ref: cref, pula: 1 }, acaba: 'no fim do próximo turno de ' + nm, info: 'Festa no Raio 3: inimigos dentro têm −1 dado em cada teste para cada outro inimigo dentro (máx. −2); aliados têm +1 casa de deslocamento.' }); }));
        break; }
    }
  }
  // passos depois de aplicar (montarPos)
  function pos12(r, c, aj, Q, mv){
    const nm = r.nome, L = r.linhas || [], T = a => S.times[a[0]][a[1]], nmC = a => CH[T(a).k].nome, me = refDe(c).split(',').map(Number);
    if (nm === 'Carregar' && kP(c) === 'sirene') { const al = L.find(l => l.alvo[0] === aj && T(l.alvo) !== c); if (al) { mv(r.aprim ? 5 : 3, 'Carregar'); Q.push({ t: 'teleporte', alvo: al.alvo, centro: refDe(c), alc: 1, tit: '🧯 ' + nmC(al.alvo) + ' desce numa casa ao lado da Sirene' }); } }
    if (nm === 'Ninguém Fica Para Trás') { const al = L.find(l => l.alvo[0] === aj && T(l.alvo) !== c); if (al) { Q.push({ t: 'teleporte', alvo: me, centro: refDe(T(al.alvo)), alc: 1, tit: '🧯 A Sirene vai para uma casa ao lado de ' + nmC(al.alvo) + ' (atravessando tudo)' }); mv(5, 'Ninguém Fica Para Trás'); Q.push({ t: 'teleporte', alvo: al.alvo, centro: refDe(c), alc: 1, tit: '🧯 ' + nmC(al.alvo) + ' desce ao lado da Sirene (ou cancele)' }); Q.push({ t: 'auto', fn: m => { const x = T(al.alvo); const cv = cura12(x, 8); m.push(CH[x.k].nome + ' +' + cv + ' PV'); }, log: '🧯 Ninguém Fica Para Trás: chegou' }); } }
    if (nm === 'Propulsores') { mv(r.aprim ? 5 : 3, 'Propulsores'); Q.push({ t: 'auto', fn: m => { if (c.pos && !S.times[1 - aj].some(x => !x.elim && x.pos && dP(c.pos, x) < 4)) { aplicarEf(c, { nome: 'Propulsores', autor: CH[c.k].nome, faz: '+1 dado no próximo ataque', acaba: 'depois do próximo ataque', exp: { t: 'man' }, mods: { dd: 1 }, prop12: true }); m.push('+1 dado no próximo ataque (a 4+ casas de todo inimigo)'); } else m.push('terminou a menos de 4 casas de um inimigo: sem bônus'); }, log: '🦾 Propulsores' }); }
    if (nm === 'Rolar para a Cova') mv(r.aprim ? 4 : 2, 'Rolar para a Cova');
    if (nm === 'Buscar!') L.filter(l => l.alvo[0] === aj).forEach(l => Q.push({ t: 'teleporte', alvo: l.alvo, centro: refDe(c), alc: 1, tit: '🐕 ' + nmC(l.alvo) + ' vem para uma casa ao lado do Colar' }));
  }
