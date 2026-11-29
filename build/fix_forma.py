F = '/home/user/work/Versus_Jogo.html'
s = open(F, encoding='utf-8').read()
a = """          for (const t of tries) { const tm = montar(K, t); const b = bt(); if (b && !b.disabled) return { ok: true, tm, tpl: t }; }"""
b = """          for (const t of tries) { const tm = montar(K, t); const b = bt(); if (b && !b.disabled) return { ok: true, tm, tpl: t };
            if (b && /forma|tamanho|painel/i.test(b.innerText)) { const tg = [...$$('#ptAcao .ac-linha button:not([disabled]), #ptAcao [data-forma]:not([disabled])')];
              for (const g of tg) { const nmg = limpa(g.innerText).trim(); g.click(); render(); const b2 = bt(); if (b2 && !b2.disabled) return { ok: true, tm, tpl: t, nota: nmg }; } } }"""
assert s.count(a) == 1
s = s.replace(a, b)
a2 = """(h.p && !sup ? '<br><br><b>⚡ Aprimorada:</b> ' + h.p : '') + (ctx.ok ? '' :"""
b2 = """(h.p && !sup ? '<br><br><b>⚡ Aprimorada:</b> ' + h.p : '') + (ctx.nota ? '<br><br>🔁 No treino já trocamos para <b>' + ctx.nota + '</b> na linha do painel, porque ela só funciona assim.' : '') + (ctx.ok ? '' :"""
assert s.count(a2) == 1
s = s.replace(a2, b2)
open(F, 'w', encoding='utf-8').write(s)
x = "const CH = Object.fromEntries(DATA.chars.map(c => [c.key, c]));"
open('/home/user/work/_teste.html', 'w', encoding='utf-8').write(s.replace(x, x + " window.__ev = c => eval(c); window.TUT_ref = k => { for (let j=0;j<2;j++){ const i=S.times[j].findIndex(x=>x.k===k); if(i>=0) return [j,i]; } };"))
print('ok')
