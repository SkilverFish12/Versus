# 2026-12-05: Fora de Proporção (e outros efeitos) ficavam sem fim.
# Causa: a prévia "O QUE VAI ACONTECER AO APLICAR" roda o Aplicar de mentira e depois
# restaura S por fusão no lugar; objetos NOVOS criados na prévia (ex.: o efeito com exp = iniT,
# compartilhado com a closure) eram sobrescritos com dados antigos (exp {t:'man'}).
import sys
def patch(path):
    s=open(path,encoding='utf-8').read(); n0=len(s)
    rep=[
     ("function fundir(a, b){ if (plano(a) && plano(b) && Array.isArray(a) === Array.isArray(b)) { restaurar(a, b); return a; } return clonar(b); }",
      "let PRE_OBJ = null;   // objetos que já existiam antes da prévia: só esses são restaurados no lugar\n  const marcarPre = (o, W) => { if (!plano(o) || W.has(o)) return; W.add(o); (Array.isArray(o) ? o : Object.values(o)).forEach(v => marcarPre(v, W)); };\n  function fundir(a, b){ if (plano(a) && plano(b) && Array.isArray(a) === Array.isArray(b)) { if (PRE_OBJ && !PRE_OBJ.has(a)) { const n = Array.isArray(a) ? a.slice() : Object.assign({}, a); restaurar(n, b); return n; } restaurar(a, b); return a; } return clonar(b); }"),
     ("const msg = [], cap = [], depois = []; SECO = cap;\n    const st = window.setTimeout;",
      "const msg = [], cap = [], depois = []; SECO = cap; const pre = new WeakSet(); marcarPre(S, pre); marcarPre(r, pre);\n    const st = window.setTimeout;"),
     ("const rng = r._rng; restaurar(S, snapS); restaurar(r, snapR); r._rng = rng;",
      "const rng = r._rng; PRE_OBJ = pre; try { restaurar(S, snapS); restaurar(r, snapR); } finally { PRE_OBJ = null; } r._rng = rng;"),
     ("alvo.efs.push(Object.assign({ id: Date.now() + '' + d(9999), r: S.rodada }, e));",
      "alvo.efs.push(Object.assign({ id: Date.now() + '' + d(9999), r: S.rodada }, e, e && e.exp ? { exp: Object.assign({}, e.exp) } : {}));"),
    ]
    for a,b in rep:
        c=s.count(a)
        if c!=1: sys.exit(f'{path}: {c}x {a[:60]}')
        s=s.replace(a,b)
    a="<h3>VERSÃO ATUAL · 03/12/2026</h3><ul>"
    if s.count(a)!=1: sys.exit(path+': versoes')
    s=s.replace(a,"<h3>VERSÃO ATUAL · 05/12/2026</h3><ul><li>📏 Fora de Proporção: o +2 de Defesa de quando a Escala encolhe agora acaba no início do próximo turno dela, mesmo quando ela estava na Máxima. O mesmo erro (efeito que nunca acabava depois de aparecer o quadro O QUE VAI ACONTECER) foi corrigido para todas as habilidades.</li></ul><h3>VERSÃO 03/12/2026</h3><ul>")
    open(path,'w',encoding='utf-8').write(s); print(path,n0,'->',len(s))
for p in sys.argv[1:]: patch(p)
