# Cenários em grade de círculos + banimento e votação opcionais (2026-11-30)
import sys, re
f = sys.argv[1]
s = open(f, encoding='utf8').read()
assert 'cz-grid' not in s, 'já aplicado'

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (a[:80], c)
    s = s.replace(a, b)

# ── HTML ──
rep('''    <p class="cb-sub">Cada cenário muda uma regra para os dois lados.</p>
    <div class="cen-acoes"><button class="btn-ghost" id="cenSortear">🎲 SORTEAR</button><button class="btn-ghost" id="cenComum">⬡ ARENA COMUM</button></div>
    <div class="cen-grid" id="cenGrid"></div>''',
'''    <p class="cb-sub">Cada cenário muda uma regra para os dois lados. Toque no <b>i</b> para ver o que ele faz.</p>
    <div class="cz-topo">
      <div class="cz-opc"><button type="button" class="cz-tog" id="czBan" aria-pressed="false">⛔ BANIMENTO</button><button type="button" class="cz-tog" id="czVoto" aria-pressed="false">🗳️ VOTAÇÃO</button><button type="button" class="cz-tog cz-acao" id="cenSortear">🎲 SORTEAR</button></div>
      <div class="cz-vez" id="czVez"></div>
      <div class="cz-bts"><button type="button" class="cz-tog cz-acao" id="czPular" hidden>⏭ PULAR BANIMENTO</button><button type="button" class="cz-tog cz-acao" id="czDesf" hidden>↶ DESFAZER</button><button type="button" class="cz-tog cz-acao" id="czRec" hidden>↻ RECOMEÇAR</button></div>
    </div>
    <div class="cz-grid" id="cenGrid"></div>''')

# ── CSS ──
css = '''<style id="css-cz">
#f-cenario .cb-sub{margin:2px 0 8px}
.cz-topo{display:flex; flex-direction:column; align-items:center; gap:6px; margin:0 auto 10px; max-width:900px}
.cz-opc,.cz-bts{display:flex; justify-content:center; gap:8px; flex-wrap:wrap}
.cz-bts:not(:has(button:not([hidden]))){display:none}
.cz-tog{font-family:'Bangers',cursive; letter-spacing:1.5px; font-size:15px; color:#aaa; background:#1d1d1d; border:2px solid #444; border-radius:20px; padding:4px 14px; cursor:pointer}
.cz-tog[aria-pressed="true"]{color:var(--dark); background:var(--yellow); border-color:#000; box-shadow:2px 2px 0 #000}
.cz-tog.cz-acao{color:var(--yellow); border-color:#665a00}
.cz-tog:hover{border-color:var(--yellow)}
.cz-vez{font-family:'Bangers',cursive; letter-spacing:1.5px; font-size:20px; color:#fff; text-align:center; line-height:1.1; min-height:22px}
.cz-vez small{display:block; font-family:'Comic Neue',sans-serif; font-weight:700; font-size:12.5px; letter-spacing:0; color:#aaa; margin-top:2px}
.cz-grid{display:flex; flex-wrap:wrap; justify-content:center; gap:var(--gy,8px) var(--gx,8px); margin:0 auto; --cz:72px; --cw:96px; --fn:12px}
.cz{position:relative; flex:0 0 var(--cw); width:var(--cw); display:flex; flex-direction:column; align-items:center; background:none; border:0; box-shadow:none; padding:3px 0 0; margin:0; font:inherit; color:#fff; cursor:pointer; overflow:visible; -webkit-tap-highlight-color:transparent}
.cz-c{width:var(--cz); height:var(--cz); border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:calc(var(--cz) * .5); line-height:1; background:radial-gradient(circle at 50% 35%, var(--c), #000 125%); border:3px solid var(--c); box-shadow:0 0 0 3px #000, 3px 4px 0 3px #000; transition:transform .12s, box-shadow .12s; filter:drop-shadow(0 0 0 transparent)}
.cz-c span{filter:drop-shadow(2px 2px 0 rgba(0,0,0,.55))}
.cz:hover:not(.off) .cz-c{transform:translateY(-3px); box-shadow:0 0 0 3px var(--yellow), 3px 4px 0 3px #000}
.cz-n{font-family:'Bangers',cursive; font-size:var(--fn); letter-spacing:.5px; line-height:1.05; text-align:center; text-shadow:2px 2px 0 #000; margin-top:7px; overflow-wrap:anywhere; display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical; overflow:hidden; padding:0 1px}
.cz .cz-i{position:absolute; top:0; left:calc(50% - var(--cz) / 2 - 6px); width:22px; height:22px; border-radius:50%; background:#000; color:var(--yellow); border:2px solid var(--yellow); font:700 12px/1 'Comic Neue',sans-serif; display:flex; align-items:center; justify-content:center; padding:0; cursor:pointer; z-index:3}
.cz.sel .cz-c{box-shadow:0 0 0 4px var(--yellow), 0 0 18px 6px rgba(255,210,31,.55)}
.cz.sel .cz-n{color:var(--yellow)}
.cz-grid.sem-nome .cz-n{display:none}
.cz-grid.sem-nome .cz-voto i{font-size:10px; padding:0 3px}
.cz.kb-foco .cz-c{transform:translateY(-3px) scale(1.06); box-shadow:0 0 0 4px var(--yellow), 3px 4px 0 3px #000}
.cz.off{cursor:default}
.cz.ban .cz-c{filter:grayscale(1) brightness(.45)}
.cz.ban .cz-n{opacity:.45; text-decoration:line-through}
.cz .cz-tban{position:absolute; top:calc(var(--cz) / 2 - 6px); left:50%; transform:translateX(-50%) rotate(-12deg); background:#d42a2a; color:#fff; font:400 calc(var(--fn) + 2px)/1.2 'Bangers',cursive; letter-spacing:1.5px; padding:0 6px; border:2px solid #000; z-index:2; pointer-events:none; white-space:nowrap}
.cz-grid.banindo .cz:not(.ban):hover .cz-c{box-shadow:0 0 0 3px #d42a2a, 3px 4px 0 3px #000}
.cz .cz-voto{position:absolute; top:-2px; right:calc(50% - var(--cz) / 2 - 10px); display:flex; flex-direction:column; gap:2px; z-index:3; pointer-events:none}
.cz .cz-voto i{font:400 12px/1.2 'Bangers',cursive; font-style:normal; letter-spacing:1px; color:#fff; padding:0 6px; border:2px solid #000; transform:rotate(8deg)}
.cz.rol .cz-c{box-shadow:0 0 0 5px #fff, 0 0 22px 8px rgba(255,255,255,.6); transform:scale(1.08)}
.cz-grid.sorteando .cz{pointer-events:none}
.perg-corpo .cz-dica{font-size:13.5px; background:#f3efe0; border-left:4px solid var(--c,#b00010); padding:6px 10px; margin-top:6px}
.perg-corpo .cz-dica b{font-family:'Bangers',cursive; letter-spacing:1px; font-weight:400}
@media (max-width:600px){
  #f-cenario .cb-titulo{font-size:30px; margin-top:0}
  #f-cenario .cb-sub{display:none}
  .cz-topo{gap:4px; margin-bottom:8px}
  .cz-vez small{font-size:11.5px}
  .cz-vez small.cz-dica-m{display:none}
}
@media (max-width:600px) and (max-height:780px){
  #f-cenario .cb-titulo{display:none}
  .cz-tog{font-size:13px; padding:3px 10px}
  .cz-vez{font-size:17px}
  .cz .cz-i{width:18px; height:18px; font-size:10px; left:calc(50% - var(--cz) / 2 - 7px)}
}
</style>
</head>'''
rep('</head>', css)

# ── JS: tela do cenário ──
i0 = s.index('  // ═════════ 1 · CENÁRIO ═════════')
i1 = s.index('  // ═════════ 2 · INICIATIVA ═════════')
old = s[i0:i1]
assert 'function rCenario(){' in old and "$('#cenSortear')" in old
novo_js = r'''  // ═════════ 1 · CENÁRIO ═════════
  // Grade de círculos (cabe na tela sem rolar), banimento e votação opcionais
  const NBANC = 4;
  const czBanOn = () => !window.TUT_ON && store.get('versus-cen-ban') === 1;
  const czVotoOn = () => !window.TUT_ON && store.get('versus-cen-voto') === 1;
  const czBans = () => S.cenBans || (S.cenBans = []);
  const czVotos = () => S.cenVotos || (S.cenVotos = []);
  const czLista = () => DATA.cen.map(c => c.key).concat('comum');
  const czDe = k => k === 'comum' ? { key: 'comum', icon: '⬡', nome: 'ARENA COMUM', cor: '#8a8a8a' } : CEN[k];
  const czBanido = k => czBans().some(b => b.key === k);
  const czEmBan = () => czBanOn() && !S.cenOk && !S.cenSemBan && czBans().length < NBANC && !czSort;
  const czVezBan = () => czEmBan() ? [0, 1, 0, 1][czBans().length] : null;
  const czEmVoto = () => czVotoOn() && !S.cenOk && !czEmBan() && czVotos().length < 2 && !czSort;
  const czVezVoto = () => czEmVoto() ? czVotos().length : null;
  const czLivre = () => !S.cenOk && !czSort && !czEmBan() && !czVotoOn();
  let czSort = false, czPrev = null;
  function czItem(k){
    const c = czDe(k), bn = czBanido(k), vs = czVotos(), ver = vs.length >= 2 || S.cenOk;
    const sel = S.cenOk && ((S.cen || 'comum') === k);
    const vot = ver ? vs.filter(v => v.key === k) : [];
    const n = k === 'comum' ? '' : 'CENÁRIO ' + String(DATA.cen.indexOf(c) + 1).padStart(2, '0') + ' · ';
    return '<button type="button" class="cz' + (sel ? ' sel' : '') + (bn ? ' ban off' : '') + '" data-cen="' + k + '" style="--c:' + c.cor + '" title="' + n + c.nome + '">' +
      '<span class="cz-i" role="button" data-czinfo="' + k + '" aria-label="Ver ' + c.nome + '">i</span>' +
      (bn ? '<span class="cz-tban">BANIDA</span>' : '') +
      (vot.length ? '<span class="cz-voto">' + vot.map(v => '<i style="background:' + corJ(v.j) + '">' + nomeJ(v.j).slice(0, 10) + '</i>').join('') + '</span>' : '') +
      '<span class="cz-c"><span>' + c.icon + '</span></span><span class="cz-n">' + c.nome + '</span></button>';
  }
  function czStatus(){
    const vz = $('#czVez'); if (!vz) return;
    const bb = czBans().length, vv = czVotos().length, eb = czEmBan(), ev = czEmVoto();
    $('#czBan').setAttribute('aria-pressed', czBanOn()); $('#czVoto').setAttribute('aria-pressed', czVotoOn());
    let h;
    if (czSort) h = '🎲 SORTEANDO...<small>' + (czVotoOn() ? 'Votos diferentes: a arena sai no sorteio entre os votados' : 'Sorteando entre as arenas liberadas') + '</small>';
    else if (S.cenOk) { const c = czDe(S.cen || 'comum'); h = 'ARENA: <span style="color:var(--yellow)">' + c.icon + ' ' + c.nome + '</span><small>' + (czVotoOn() ? 'Escolhida na votação. Toque em RECOMEÇAR para votar de novo.' : 'Toque em outra arena para trocar.') + '</small>'; }
    else if (eb) { const j = czVezBan(); h = '<span style="color:' + corJ(j) + '">' + nomeJ(j).toUpperCase() + '</span>, BANA 1 ARENA<small>Banimento: cada jogador bane 2 (' + (bb + 1) + 'º de ' + NBANC + '). Arena banida não pode ser escolhida nem votada.</small>'; }
    else if (ev) { const j = czVezVoto(); h = '<span style="color:' + corJ(j) + '">' + nomeJ(j).toUpperCase() + '</span>, VOTE NUMA ARENA<small>' + (vv ? nomeJ(0) + ' já votou (o voto fica escondido). ' : 'O voto fica escondido até os dois votarem. ') + 'Mesmo voto: ela vence. Votos diferentes: sorteio entre as duas.</small>'; }
    else if (czVotoOn() && vv >= 2) h = 'VOTOS REVELADOS!<small>' + (czVotos()[0].key === czVotos()[1].key ? 'Os dois votaram na mesma arena.' : 'Votos diferentes: sorteio entre as duas.') + '</small>';
    else h = 'ESCOLHAM UMA ARENA<small class="cz-dica-m">' + (bb ? 'Toque numa arena liberada ou em SORTEAR.' : 'Toque numa arena ou em SORTEAR. BANIMENTO e VOTAÇÃO são opcionais.') + '</small>';
    vz.innerHTML = h;
    $('#czPular').hidden = !eb;
    $('#czDesf').hidden = czSort || S.cenOk || vv >= 2 || !(bb || vv || S.cenSemBan);
    $('#czRec').hidden = czSort || !S.cenOk || !(czBanOn() || czVotoOn());
    $('#cenSortear').hidden = czVotoOn();
    $('#cenSortear').disabled = czSort || eb;
  }
  function czFit(){
    const g = $('#cenGrid'); if (!g || !g.offsetParent) return;
    const n = g.children.length; if (!n) return;
    g.style.maxWidth = ''; g.classList.remove('sem-nome');
    const pcs = getComputedStyle(g.parentNode), W = g.parentNode.clientWidth - parseFloat(pcs.paddingLeft) - parseFloat(pcs.paddingRight) - 2, top = g.getBoundingClientRect().top + window.scrollY;
    const H = Math.max(160, window.innerHeight - top - 10), peq = window.innerWidth < 600, gx = peq ? 4 : 8, gy = peq ? 6 : 10;
    // primeiro tenta com o nome embaixo do símbolo; se não couber, só o símbolo (o nome aparece no i)
    const medidas = (cz, nm) => { const fn = Math.max(9.5, Math.min(14, Math.round(cz * .17 * 2) / 2)), k = nm ? (peq ? 1.18 : 1.3) : 1.12; return { cz, fn, nm, cw: Math.round(cz * k + (nm ? 8 : 6)), ch: 3 + cz + 6 + (nm ? 7 + fn * 2.1 : 2) }; };
    let best = null;
    for (const [nm, min] of [[true, 40], [false, 30]]) {
      for (let cols = 1; cols <= n; cols++) {
        const rows = Math.ceil(n / cols), m0 = medidas(60, nm), cwMax = Math.floor((W - (cols - 1) * gx) / cols);
        let cz = Math.min(96, Math.floor((cwMax - (nm ? 8 : 6)) / (m0.cw - (nm ? 8 : 6)) * 60));
        while (cz >= min && rows * medidas(cz, nm).ch + (rows - 1) * gy > H) cz--;
        if (cz >= min && (!best || cz > best.cz)) best = Object.assign(medidas(cz, nm), { rows });
      }
      if (best) break;
    }
    if (!best) { const m = medidas(30, false), cols = Math.max(1, Math.floor((W + gx) / (m.cw + gx))); best = Object.assign(m, { rows: Math.ceil(n / cols) }); }
    const aplicar = b => { const cols = Math.ceil(n / b.rows);
      g.classList.toggle('sem-nome', !b.nm);
      g.style.setProperty('--cz', b.cz + 'px'); g.style.setProperty('--cw', b.cw + 'px'); g.style.setProperty('--fn', b.fn + 'px');
      g.style.setProperty('--gx', gx + 'px'); g.style.setProperty('--gy', gy + 'px');
      g.style.maxWidth = (cols * b.cw + (cols - 1) * gx + 2) + 'px'; };
    aplicar(best);
    // confere na tela: se ainda passar da borda de baixo, diminui um pouco
    for (let t = 0; t < 20 && best.cz > 30 && g.getBoundingClientRect().bottom + window.scrollY > top + H + 4; t++) {
      const m = medidas(best.cz - 2, best.nm), cols = Math.max(1, Math.floor((W + gx) / (m.cw + gx)));
      best = Object.assign(m, { rows: Math.max(best.rows, Math.ceil(n / cols)) }); aplicar(best);
    }
  }
  function rCenario(){
    const g = $('#cenGrid');
    g.innerHTML = czLista().map(czItem).join('');
    g.classList.toggle('banindo', czEmBan());
    czStatus();
    requestAnimationFrame(czFit);
  }
  window.addEventListener('resize', () => { if (S.fase === 'cenario') czFit(); });
  { const fc = document.getElementById('f-cenario'); if (fc && window.ResizeObserver) { let w0 = -1; new ResizeObserver(() => { const w = fc.clientWidth; if (w && w !== w0 && S.fase === 'cenario') { w0 = w; czFit(); } }).observe(fc); } }
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { if (S.fase === 'cenario') czFit(); });
  { let cenHov = null; const fc = document.getElementById('f-cenario'); if (fc) fc.addEventListener('mouseover', e => { const t = e.target.closest && e.target.closest('[data-cen], #cenSortear, .cz-tog'); if (t === cenHov) return; cenHov = t; if (t && window.SFX) SFX.p('clique'); }); }
  function escolherCen(k){
    k = k === 'comum' ? null : k;
    S.cen = k; S.cenOk = true; salvar();
    $$('#cenGrid .cz').forEach(c => c.classList.toggle('sel', c.dataset.cen === (k || 'comum')));
    czStatus();
    setTimeout(() => { S.fase = 'iniciativa'; salvar(); render(); window.scrollTo(0, 0); }, czVotoOn() ? 1300 : 420);
  }
  function czBanir(k){
    if (!czEmBan() || czBanido(k)) return;
    const j = czVezBan(); czBans().push({ j, key: k }); if (window.SFX) SFX.p('voltar'); salvar(); rCenario();
    toast('<span style="color:' + corJ(j) + '">' + nomeJ(j) + '</span> baniu ' + czDe(k).icon + ' ' + czDe(k).nome, 1500);
  }
  function czVotar(k){
    if (!czEmVoto() || czBanido(k)) return;
    const j = czVezVoto(); czVotos().push({ j, key: k }); if (window.SFX) SFX.p('confirmar'); salvar();
    if (czVotos().length < 2) { rCenario(); toast('<span style="color:' + corJ(j) + '">' + nomeJ(j) + '</span> votou! Agora é a vez de <span style="color:' + corJ(1 - j) + '">' + nomeJ(1 - j) + '</span>', 1600); return; }
    rCenario();
    const [a, b] = czVotos().map(v => v.key);
    if (a === b) { toast('Os dois votaram em ' + czDe(a).icon + ' ' + czDe(a).nome + '!', 1600); setTimeout(() => escolherCen(a), 500); return; }
    toast('Votos diferentes: ' + czDe(a).icon + ' ' + czDe(a).nome + ' × ' + czDe(b).icon + ' ' + czDe(b).nome + '. Sorteio!', 1600);
    setTimeout(() => czRoleta([a, b]), 900);
  }
  function czRoleta(ks){
    if (!ks.length) return;
    czSort = true; czStatus();
    const g = $('#cenGrid'); g.classList.add('sorteando');
    const el = k => g.querySelector('[data-cen="' + k + '"]');
    const total = (ks.length === 2 ? 9 : 14) + d(ks.length === 2 ? 2 : 8), alvo = Math.floor(Math.random() * ks.length);
    let n = 0;
    (function passo(){
      g.querySelectorAll('.cz.rol').forEach(c => c.classList.remove('rol'));
      const i = n < total ? n % ks.length : alvo, c = el(ks[i]);
      if (c) c.classList.add('rol');
      if (window.SFX && n < total) SFX.p('clique');
      if (n++ < total) setTimeout(passo, (ks.length === 2 ? 150 : 60) + n * (ks.length === 2 ? 18 : 6));
      else setTimeout(() => { czSort = false; g.classList.remove('sorteando'); if (c) c.classList.remove('rol'); escolherCen(ks[i]); }, 650);
    })();
  }
  function czAcao(k){
    if (czSort) return;
    if (czEmBan()) return czBanir(k);
    if (czBanido(k)) return verCenario(k);
    if (czEmVoto()) return czVotar(k);
    if (czVotoOn()) return verCenario(k);
    escolherCen(k);
  }
  const czToque = e => e && (e.pointerType === 'touch' || (e.sourceCapabilities && e.sourceCapabilities.firesTouchEvents));
  $('#cenGrid').addEventListener('click', e => {
    const inf = e.target.closest('[data-czinfo]'); if (inf) { e.stopPropagation(); verCenario(inf.dataset.czinfo); return; }
    const c = e.target.closest('[data-cen]'); if (!c || czSort) return;
    const k = c.dataset.cen;
    if (czBanido(k)) { verCenario(k); return; }
    if (czToque(e) && !window.TUT_ON && !(S.cenOk && czVotoOn())) {
      if (czPrev !== k) { czPrev = k; $$('#cenGrid .cz').forEach(x => x.classList.toggle('rol', x.dataset.cen === k));
        const v = czEmBan() ? 'banir' : czEmVoto() ? 'votar em' : 'escolher'; toast('Toque de novo em ' + czDe(k).nome + ' para ' + v, 1500); return; }
    }
    czPrev = null; czAcao(k);
  });
  window.CZ_ACAO = czAcao; window.CZ_ROTULO = k => czSort ? '' : czEmBan() ? (czBanido(k) ? '' : '⛔ BANIR') : czBanido(k) ? '' : czEmVoto() ? '🗳️ VOTAR' : czVotoOn() ? '' : (S.cenOk && (S.cen || 'comum') === k) ? '' : '✔ ESCOLHER';
  function czReset(){ S.cenBans = []; S.cenVotos = []; S.cenSemBan = false; S.cenOk = false; czPrev = null; salvar(); rCenario(); }
  $('#czBan').addEventListener('click', () => { if (czSort) return; store.set('versus-cen-ban', czBanOn() ? 0 : 1); czReset(); });
  $('#czVoto').addEventListener('click', () => { if (czSort) return; store.set('versus-cen-voto', czVotoOn() ? 0 : 1); czReset(); });
  $('#czPular').addEventListener('click', () => { if (!czEmBan()) return; S.cenSemBan = true; salvar(); rCenario(); });
  $('#czDesf').addEventListener('click', () => { if (czSort || S.cenOk) return; if (czVotos().length) czVotos().pop(); else if (S.cenSemBan) S.cenSemBan = false; else czBans().pop(); czPrev = null; salvar(); rCenario(); });
  $('#czRec').addEventListener('click', () => { if (!czSort) czReset(); });
  $('#cenSortear').addEventListener('click', () => {
    if (czSort || czEmBan() || czVotoOn()) return;
    const ks = czLista().filter(k => !czBanido(k)); S.cenOk = false; czPrev = null;
    rCenario(); czRoleta(ks);
  });

'''
s = s[:i0] + novo_js + s[i1:]

# ── janela "ver o cenário" com o que ele faz e o botão da etapa atual ──
i0 = s.index('  function verCenario(){')
i1 = s.index("  { const bt = $('#drCen'); if (bt) bt.addEventListener('click', verCenario); }")
s = s[:i0] + r'''  function verCenario(k){
    if (pergFim) pergFim(false);
    const key = typeof k === 'string' ? (k === 'comum' ? null : k) : S.cen;
    const cz = key ? CEN[key] : null, ac = typeof k === 'string' && window.CZ_ROTULO ? window.CZ_ROTULO(k) : '';
    $('#mPergCaixa').innerHTML = '<div class="modal-h"><h3>' + (cz ? cz.icon + ' ' + esc(cz.nome) : '⬡ ARENA COMUM') + '</h3></div><div class="perg-corpo">' +
      (cz ? '<p class="cen-lore">' + cz.lore + '</p><p class="cen-regra">' + cz.regra + '</p>' + (cz.dica ? '<p class="cz-dica" style="--c:' + cz.cor + '"><b>' + (cz.dl || 'DICA') + ':</b> ' + cz.dica + '</p>' : '') : '<p>O tabuleiro comum, sem regras de cenário.</p>') +
      '<div class="perg-bts">' + (ac ? '<button class="btn-amarelo" data-czac="' + k + '">' + ac + '</button><button class="btn-ghost" data-perg="0">FECHAR</button>' : '<button class="btn-amarelo" data-perg="0">FECHAR</button>') + '</div></div>';
    pergFim = () => { pergFim = null; fechar('mPerg'); }; abrir('mPerg');
  }
  $('#mPergCaixa').addEventListener('click', e => { const b = e.target.closest('[data-czac]'); if (!b) return; e.stopPropagation(); const k = b.dataset.czac; if (pergFim) pergFim(false); if (window.CZ_ACAO) window.CZ_ACAO(k); });
''' + s[i1:]

# tutorial e navegação por teclado/controle
rep("""{ alvo: '#cenComum', permite: '#cenComum', ok: () => S.fase === 'iniciativa', t: 'Arena comum', x: 'Para aprender, toque em <b>⬡ ARENA COMUM</b>, sem regra extra.' }""",
    """{ alvo: '#cenGrid [data-cen="comum"]', permite: '#cenGrid [data-cen="comum"]', ok: () => S.fase === 'iniciativa', t: 'Arena comum', x: 'Para aprender, toque em <b>⬡ ARENA COMUM</b>, sem regra extra.' }""")
rep("const ORD = ['.cen-card', '.tile:not(.off)',", "const ORD = ['#cenGrid .cz:not(.off)', '.tile:not(.off)',")

# menu VERSÕES
rep("s: 'ATUAL: 28/11'", "s: 'ATUAL: 30/11'")
rep("painel: '<h3>VERSÃO ATUAL · 28/11/2026</h3><ul>", "painel: '<h3>VERSÃO ATUAL · 30/11/2026</h3><ul><li>🗺️ Escolha da arena nova: todos os cenários aparecem de uma vez como símbolos, sem rolar a tela, com um i para ver o que cada um faz.</li><li>⛔ Banimento de arenas (opcional): cada jogador bane 2, alternando, com PULAR e DESFAZER.</li><li>🗳️ Votação de arenas (opcional): cada jogador vota numa arena com o voto escondido. Mesmo voto, ela vence; votos diferentes, sorteio entre as duas.</li></ul><h3>VERSÃO 28/11/2026</h3><ul>")

open(f, 'w', encoding='utf8').write(s)
print('ok', f)
