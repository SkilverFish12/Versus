# 2026-11-29, pedido do Derec: tirar todas as histórias escritas pelo Claude (51), manter só as dele (21) e os Sobre.
# Profanação sem nome real; nome do Maligno = Conde Velaz.
import re, sys
DEREC = ['kael', 'cavalo', 'carvao', 'gatoxadrez', 'ancora', 'drive', 'vale', 'ignifrost', 'genio', 'oliva', 'invicto', 'fantasma',
         'ceifadora', 'saltadora', 'torre', 'bispo', 'cambiante', 'sonhadora', 'betterfly', 'assobio', 'bigorna']

def proc(path, app):
    s = open(path, encoding='utf-8').read()
    ks = re.findall(r'<section class="folha" id="h-([a-z_0-9]+)"', s)
    fora = [k for k in ks if k not in DEREC]
    assert len(fora) == 51, (path, len(fora))
    for k in fora:
        # página de história
        i = s.find(f'<section class="folha" id="h-{k}"'); j = s.find('</section>', i) + len('</section>')
        while s[j:j + 1] == '\n' and s[i - 1:i] == '\n': j += 1; break
        s = s[:i] + s[j:]
        # botão LER A HISTÓRIA da ficha
        s, n = re.subn(r'<a class="f2-hist" href="#h-' + k + r'">[^<]*</a>', '', s)
        # cartão do elenco volta a ser só cartão (sem link)
        s = re.sub(r'<a class="bio" href="#h-' + k + r'" style="([^"]*?);text-decoration:none;color:inherit;display:block">(.*?)</a>(?=<a class="bio"|<div class="bio|</div>)',
                   lambda m: '<div class="bio" style="' + m.group(1) + '">' + m.group(2) + '</div>', s, flags=re.S)
        assert f'href="#h-{k}"' not in s, (path, k)
    # nomes
    s = s.replace('<div class="f2-real">Vhel-Gtora</div>', '')
    s = s.replace('<p>Vhel-Gtora, o titã criado', '<p>O titã criado')
    s = s.replace('e do casulo nasceu Vhel-Gtora, algo que nenhum dos dois quis reconhecer', 'e do casulo nasceu algo que nenhum dos dois quis reconhecer')
    s = s.replace('Ozrael', 'Conde Velaz')
    assert 'Vhel-Gtora' not in s, path
    if app:
        a = "TUT.LICOES.filter(x => x.key).forEach(x => $$('#f-' + x.key + ' .f2-hist').forEach(a => { if (!a.parentNode.querySelector('[data-treinar]')) a.insertAdjacentHTML('afterend', '<a class=\"f2-hist f2-treino\" href=\"#\" data-treinar=\"' + x.id + '\">🎓 TREINAR</a>'); }));"
        b = "TUT.LICOES.filter(x => x.key).forEach(x => $$('#f-' + x.key).forEach(f => { const a = f.querySelector('.f2-hist') || [...f.querySelectorAll('.ficha-est')].pop(); if (a && !a.parentNode.querySelector('[data-treinar]')) a.insertAdjacentHTML('afterend', '<a class=\"f2-hist f2-treino\" href=\"#\" data-treinar=\"' + x.id + '\">🎓 TREINAR</a>'); }));"
        assert s.count(a) == 1
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)
    print(path, 'fora', len(fora), 'ficam', len(re.findall(r'<section class="folha" id="h-', s)))

proc('/home/user/work/Versus_Jogo.html', True)
proc('/home/user/work/Versus_Manual_1a_Edicao.html', False)
s = open('/home/user/work/Versus_Jogo.html', encoding='utf-8').read()
x = "const CH = Object.fromEntries(DATA.chars.map(c => [c.key, c]));"
open('/home/user/work/_teste.html', 'w', encoding='utf-8').write(s.replace(x, x + " window.__ev = c => eval(c); window.TUT_ref = k => { for (let j=0;j<2;j++){ const i=S.times[j].findIndex(x=>x.k===k); if(i>=0) return [j,i]; } };"))
