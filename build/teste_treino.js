const { chromium } = require('playwright');
(async () => {
  const [lic, w, h, shots] = [process.argv[2], +process.argv[3] || 1280, +process.argv[4] || 860, process.argv[5] || ''];
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: w, height: h } });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('dialog', d => d.dismiss());
  await p.goto('file:///home/user/work/_teste.html', { timeout: 120000 }); await p.waitForTimeout(2500);
  await p.evaluate(() => { const x = document.getElementById('preCapa'); if (x) x.remove(); });
  await p.evaluate(id => TUT.iniciar(id), lic); await p.waitForTimeout(800);
  let last = '', same = 0, n = 0;
  while (n++ < 200) {
    const st = await p.evaluate(() => { const bl = document.querySelector('.tut-balao'); const l = document.querySelector('.tut-luz'); const r = l.getBoundingClientRect();
      return { t: (bl.querySelector('h4') || {}).textContent, n: (bl.querySelector('.tut-n') || {}).textContent, ok: !!bl.querySelector('[data-tut="ok"]'), fim: !!bl.querySelector('[data-tut="menu"]'), luz: l.classList.contains('on') ? [r.left + r.width / 2, r.top + r.height / 2, r.width, r.height] : null }; });
    const key = st.n + st.t;
    if (key !== last) { console.log(st.n, st.t, await p.evaluate(() => window.__ev("S.times.flat().map(c=>c.k.slice(0,4)+':'+c.pv+':'+(c.pos||'-')+(c.fome?':'+c.fome:'')+(c.imo?':I':'')).join(' ')"))); last = key; same = 0;
      if (shots.split(',').includes(String(st.n).split(' ')[0])) await p.screenshot({ path: '/tmp/claude-0/t/tr_' + lic + '_' + w + '_' + String(st.n).split(' ')[0] + '.png' }); }
    else if (++same > 11) { await p.screenshot({path:'/tmp/claude-0/t/trav.png'}); console.log(await p.evaluate(()=>[...document.querySelectorAll('#ptAcao [data-hab]')].map(x=>x.innerText.replace(/\s+/g,' ')+(x.disabled?' [D]':'')).join(' | '))); console.log('TRAVOU em', st.n, st.t, JSON.stringify(st.luz)); console.log(await p.evaluate(() => (document.querySelector('.ac-modo')||{}).innerText)); break; }
    if (st.fim) { console.log('FIM OK'); break; }
    if (st.ok) { await p.click('.tut-balao [data-tut="ok"]'); await p.waitForTimeout(250); continue; }
    if (/Sua vez/.test(st.t)) { await p.evaluate(() => window.__ev("(()=>{const r=TUT_ref('mira'); eliminar(r[0],r[1]); render();})()")); await p.waitForTimeout(600); continue; }
    if (st.luz && [2, 5, 8].includes(same)) { const r2 = await p.evaluate(() => { const r = document.querySelector('.tut-luz').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }); await p.mouse.click(r2[0], r2[1]); }
    await p.waitForTimeout(500);
  }
  const done = await p.evaluate(() => JSON.stringify(localStorage.getItem('versus-tutorial')));
  console.log('feitos', done, 'ERROS', errs.join(' ; ').slice(0, 600));
  await b.close();
})();
