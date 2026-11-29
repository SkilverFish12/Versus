const { chromium } = require('playwright');
(async () => {
  const [lic, w, h, shots] = [process.argv[2], +process.argv[3] || 1280, +process.argv[4] || 860, process.argv[5] || ''];
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: w, height: h } });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('dialog', d => d.dismiss());
  await p.goto('file:///home/user/work/_teste.html', { timeout: 120000 }); await p.waitForTimeout(2500);
  await p.evaluate(() => { const x = document.getElementById('preCapa'); if (x) x.remove(); });
  await p.evaluate(id => TUT.iniciar(id), lic); await p.waitForTimeout(800);
  let last = '', same = 0, n = 0, prevT = ''; const RES = { lock: [], vazio: [], trav: '' };
  while (n++ < 200) {
    const st = await p.evaluate(() => { const bl = document.querySelector('.tut-balao'); const l = document.querySelector('.tut-luz'); const r = l.getBoundingClientRect();
      return { t: (bl.querySelector('h4') || {}).textContent, n: (bl.querySelector('.tut-n') || {}).textContent, ok: !!bl.querySelector('[data-tut="ok"]:not(.sec)'), fim: !!bl.querySelector('[data-tut="menu"]'), luz: l.classList.contains('on') ? [r.left + r.width / 2, r.top + r.height / 2, r.width, r.height] : null }; });
    const key = st.n + st.t;
    if (key !== last) { const tx = await p.evaluate(() => (document.querySelector('.tut-balao .tut-tx')||{}).innerText || ''); if (tx.includes('🔒')) RES.lock.push(st.t); if (/O que mudou/.test(st.t) && /Nada mudou/.test(tx)) RES.vazio.push(prevT); prevT = st.t; console.log(st.n, st.t, await p.evaluate(() => window.__ev("S.times.flat().map(c=>c.k.slice(0,4)+':'+c.pv+':'+(c.pos||'-')+(c.fome?':'+c.fome:'')+(c.imo?':I':'')).join(' ')"))); last = key; same = 0;
      if (shots.split(',').includes(String(st.n).split(' ')[0])) await p.screenshot({ path: '/tmp/claude-0/t/tr_' + lic + '_' + w + '_' + String(st.n).split(' ')[0] + '.png' }); await p.waitForTimeout(4500); await p.screenshot({ path: '/tmp/claude-0/t/tr_' + lic + '_' + w + '_' + String(st.n).split(' ')[0] + 'b.png' }); }
    else if (++same > 24) { await p.screenshot({path:'/tmp/claude-0/t/trav.png'}); console.log(await p.evaluate(()=>[...document.querySelectorAll('#ptAcao [data-hab]')].map(x=>x.innerText.replace(/\s+/g,' ')+(x.disabled?' [D]':'')).join(' | '))); RES.trav = st.n + ' ' + st.t; console.log('TRAVOU em', st.n, st.t, JSON.stringify(st.luz)); console.log(await p.evaluate(() => (document.querySelector('.ac-modo')||{}).innerText)); break; }
    if (/^Use /.test(st.t)) console.log('     dbg', same, await p.evaluate(() => window.__ev("JSON.stringify({m:!document.getElementById('mAcao').hidden, modo: modo && modo.t, g: S.times[0][0].gastas, L: S.log.length})")));
    if (st.fim) { console.log('FIM OK'); break; }
    if (st.ok) { await p.click('.tut-balao [data-tut="ok"]:not(.sec)'); await p.waitForTimeout(250); continue; }
    if (/Sua vez|Desafio/.test(st.t)) { const pb = await p.$('.tut-balao [data-tut="ok"]'); if (pb) { await pb.click(); await p.waitForTimeout(300); continue; } }
    if (/^Use /.test(st.t) && same >= 2) { const acted = await p.evaluate(() => { const vis = e => e && e.offsetParent !== null; const q = s => [...document.querySelectorAll(s)].filter(vis); let b;
        if ((b = q('.grp-quadro [data-hab]:not([disabled])')[0])) { b.click(); return 'grp'; }
        if ((b = q('#mAcao #rsRolar')[0])) { b.click(); return 'rolar'; }
        if ((b = q('#mAcao [data-op]:not(.on)')[0]) && !q('#mAcao [data-op].on').length) { b.click(); return 'op'; }
        if ((b = q('#mAcao #rsAplicar')[0])) { b.click(); return 'aplicar'; }
        if ((b = q('#ptAcao [data-confirmar]')[0])) { b.click(); return 'usar'; }
        if ((b = q('#ptAcao [data-alvotk]')[0])) { b.click(); return 'alvo'; }
        window.__nc = (window.__nc || 0) + 1; const pr = [...document.querySelectorAll('.ac-modo button')].find(x => /PRONTO/.test(x.innerText)); if (pr && window.__nc % 3 === 0) { pr.click(); return 'pronto'; } const occ = new Set(window.__ev('S.times.flat().map(c=>c.pos).filter(Boolean)')); const all = [...document.querySelectorAll('#ptBoard g.hx.mv')]; const cs = all.filter(g => !occ.has(g.getAttribute('data-cell'))); const L2 = cs.length ? cs : all; if (L2.length) { const g = L2[window.__nc % L2.length]; g.dispatchEvent(new MouseEvent('click', {bubbles:true})); return 'casa ' + g.getAttribute('data-cell'); }
        return ''; }); if (acted) { console.log('   ->', acted); await p.waitForTimeout(500); continue; } }
    if (/Sua vez/.test(st.t)) { await p.evaluate(() => window.__ev("(()=>{const r=TUT_ref('mira'); eliminar(r[0],r[1]); render();})()")); await p.waitForTimeout(600); continue; }
    if (st.luz && [2, 5, 8].includes(same)) { const r2 = await p.evaluate(() => { const r = document.querySelector('.tut-luz').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }); await p.mouse.click(r2[0], r2[1]); }
    await p.waitForTimeout(500);
  }
  const done = await p.evaluate(() => JSON.stringify(localStorage.getItem('versus-tutorial')));
  console.log('RESUMO ' + lic + ' | ' + (RES.trav ? 'TRAVOU ' + RES.trav : (done && done.includes(lic) ? 'OK' : 'INCOMPLETO')) + ' | travadas: ' + RES.lock.join('; ') + ' | sem mudança: ' + RES.vazio.join('; ') + ' | erros: ' + errs.length);
  console.log('feitos', done, 'ERROS', errs.join(' ; ').slice(0, 600));
  await b.close();
})();
