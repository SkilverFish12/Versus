# 2026-11-28 (Derec: "aplique os times no site"): 48 equipes com os 72 personagens, cada um em exatamente 2.
# Saem 6 antigas e entram 14 novas (equipes_1128_proposta.py). Reescreve equipes.py, as páginas cap08b/c/d e a const EQUIPES.
import json, re, os, sys
D = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/versus/'
B = sys.argv[2] if len(sys.argv) > 2 else D + 'contracapas/build/'
sys.path.insert(0, B)
from equipes import EQUIPES
from equipes_1128_proposta import SAEM, ENTRAM
L = [list(e) for e in EQUIPES if e[0] not in SAEM] + [list(e) for e in ENTRAM]
from collections import Counter
cnt = Counter(k for e in L for k in e[1:4]); assert len(L) == 48 and len(cnt) == 72 and set(cnt.values()) == {2}, cnt
assert len({e[0] for e in L}) == 48
p = B + 'equipes.py'; src = open(p).read(); a = src.find('EQUIPES = ['); b = src.find('\n]\n', a) + 3
src = src[:a] + 'EQUIPES = [\n' + ''.join(' (%s),\n' % ', '.join(json.dumps(x, ensure_ascii=False) for x in e) for e in L) + ']\n' + src[b:]
src = re.sub(r'^# Equipes sugeridas.*$', '# Equipes sugeridas (2026-11-08, revistas em 2026-11-14 e 2026-11-28 com os 12 novos): 48 trios, cada personagem aparece em exatamente 2.', src, count=1, flags=re.M)
open(p, 'w').write(src)
for f in ['Versus_Jogo.html', 'Versus_Manual_1a_Edicao.html']:
    s = open(D + f, encoding='utf-8').read()
    AC = dict(re.findall(r'<a class="roster-card" href="#f-([a-z_]+)" style="--ac:(#[0-9a-fA-F]+)"', s)); NM = dict(re.findall(r'<a class="roster-card" href="#f-([a-z_]+)"[^>]*>.*?<span class="rn">([^<]+)</span>', s))
    assert all(k in AC and k in NM for k in cnt), [k for k in cnt if k not in AC or k not in NM]
    def card(n, e):
        nm, a, b, c, t = e
        return '<div class="eq-card"><h4><span>%02d</span>%s</h4><div class="eq-m">%s</div><p>%s</p></div>' % (n, nm, ''.join('<span style="--ac:%s"><i class="emb em-%s"></i>%s</span>' % (AC[x], x, NM[x]) for x in (a, b, c)), t)
    for sid, ini, fim in [('cap08b', 0, 18), ('cap08c', 18, 36), ('cap08d', 36, 48)]:
        i = s.find('<section class="folha" id="%s"' % sid); g = s.find('<div class="eq-grid', i); g = s.find('>', g) + 1; e = s.find('</div></div>\n</section>', g)
        assert i > 0 and e > g and e < s.find('</section>', i) + 12, (f, sid)
        s = s[:g] + ''.join(card(n + 1, L[n]) for n in range(ini, fim)) + s[e:]
    if 'const EQUIPES = ' in s:
        k = s.find('const EQUIPES = ') + len('const EQUIPES = '); _, e2 = json.JSONDecoder().raw_decode(s, k)
        s = s[:k] + json.dumps([{'n': n, 'k': [a, b, c], 'i': t} for n, a, b, c, t in L], ensure_ascii=False).replace('</', '<\\/') + s[e2:]
    open(D + f, 'w', encoding='utf-8').write(s); print(f, 'ok')
