# 2026-11-28: nomes reais que faltavam, histórias de 51 personagens (hist_1128a/b/c.py) e Sobre revisados.
# Pedido do Derec: "coloque uma história e nome para os personagens que não tem e melhore quaisquer sobre".
# Andarilho, Peste e Colar ficam sem nome (decisão do Derec).
import os, sys, json, re, shutil
B = '/mnt/project-files/versus/'; os.chdir(B)
sys.path.insert(0, B + 'contracapas/build')
BK = B + 'backups_2026-11-05/antes_1128hist/'; os.makedirs(BK, exist_ok=True)
for f in ('Versus_Jogo.html', 'Versus_Manual_1a_Edicao.html'): shutil.copy(B + f, BK + f)
NOMES = dict(sirene='Helena Cardoso', escala='Nadia Kowalski', abissal='Oshúa-Nerim', reator='Nicolas Henshaw', profanacao='Vhel-Gtora',
             cromo='Dante Kovac', pescador='Silas Grindell', coveiro='Ezra Holloway', selvagem='Dorian Kask', maligno='Ozrael', sutura='M-02', fuzue='Tumbá-Lelê')
SOBRE = dict(
 sirene='Helena Cardoso é bombeira do Vale Cheio. Na noite do incêndio da casa da família Lin, entrou nas chamas quando ninguém mais entrava, tirou a pequena Emily de lá e saiu sem uma queimadura: a Energia Zero despertou naquela noite. Hoje trabalha de dia no quartel e à noite com os vigilantes do Vale Cheio, ao lado do Fantasma, da Saltadora e da Ceifadora. Carrega quem cai, apaga o que queima e não deixa ninguém para trás.',
 escala='Nadia Kowalski encolhia carga para transporte no Projeto Escala da Corporação Chess, no porto de Gale Point, e ninguém nunca lembrava o nome dela. Um teste deu errado com ela dentro da câmara, e o corpo dela aprendeu a mudar de tamanho. Agora ela cresce no meio de Gale Point para que todo mundo finalmente a veja, e o Dínamo já precisou de três quarteirões para pará-la.',
 abissal='Oshúa-Nerim é a Titã das Profundezas, do Frio e do Silêncio, da nova trindade de titãs com Axioma e a Parlenda. Uma boto gigante, branco-rosada e quase cega, que enxerga pelo som e governa o fundo dos mares desde a Era Secreta. É o mar que responde à fúria da Azeitona, e o Pescador, arpoeiro do navio do Almirante, quer a cabeça dela.',
 pressagio='Daisy Grey, irmã do William, foi pega por azar pelo mercado do Umbra, a droga feita com pedaços do Xinit, e a substância viva grudou nela de vez. Quando ela tem medo, o Umbra reage sozinho e toma o chão em volta. O mundo vê um monstro, e os heróis correm para deter o Cobrador e salvá-la. O Colar é o único que não sai do lado dela.',
 cromo='Dante Kovac foi o campeão Biônico das Lutas do Poder na Era do Além, até ser derrubado por um garoto sem dons e sem implantes: o Invicto. Desde então troca mais uma parte do corpo a cada derrota, e cada peça nova aprende com os próprios tiros. É o contrário exato do Invicto e só pensa na revanche.',
 pescador='Silas Grindell foi arpoeiro do navio do Almirante Reginald Thorpe na Era Secreta e estava a bordo na noite em que a pequena Azeitona foi levada dos pais. Depois virou caçador de monstros marinhos e quer o maior troféu de todos: a cabeça da Abissal. Nenhuma presa até hoje escapou do anzol dele.',
 coveiro='Ezra Holloway era um pistoleiro do Velho Oeste que nunca perdia um duelo, até uma gangue enterrá-lo vivo. Acordou dentro da cova com a Energia Zero desperta e, desde então, tira a medida do caixão do adversário antes de cada duelo e só aceita contratos contra os maiores. O Andarilho cruzou com ele numa cidade da fronteira, e nenhum dos dois conta o que aconteceu ali.',
 selvagem='Dorian Kask chefiava rinhas e contrabando de animais exóticos no Vale Cheio, até os sócios o largarem no meio das feras. A Energia Zero despertou ali, e ele saiu virando todas elas: asas de dragão, garras de lobisomem e tentáculos de Kraken. No Protocolo Zero, é o argumento do Gênio para a cidade: é isso que um Despertado vira.',
 sutura='M-02 é uma androide montada no século 22 com uma cópia corrompida da mente da Mira. Acordou certa de que é Mira Petrov, a verdadeira, e veio para a Era Dourada eliminar a original para provar. Onde a Mira usa drones e nanobots, a Sutura usa o próprio corpo: desmonta as peças e instala em quem luta com ela.',
 colar='Um vira-lata caramelo que fala e tem poderes. Quando acordou falando, só tinha uma coleira com a plaquinha em branco, e assim ganhou o nome. Enquanto o mundo olha a Daisy com medo, o Colar é o único que não sai do lado dela, e foi seguindo o faro dele que o Fantasma encontrou a irmã mais de uma vez.',
 apresentador='Julius Maurélios é o dono e apresentador das Lutas do Poder na Era do Além, e marido da Tatuadora. Não luta: monta a luta dos outros. Fez do Cromo um campeão e do Invicto um fenômeno e, quando o Invicto quis parar, mandou a esposa atrás dele. A Energia Zero dele obedece ao público, e quem ele põe sob o holofote vira a estrela da noite.',
 fuzue='Tumbá-Lelê é o Titã da Bagunça, da Algazarra e da Pirraça. Pequeno, de uma perna só, gorro vermelho e cachimbo, viaja dentro dos redemoinhos e aparece em todo lugar onde tem festa. Não governa região nenhuma e não obedece a ninguém, a não ser a quem pegar o gorro dele. Com a Parlenda, é primo que se ama e se odeia: ela organiza a roda, ele desamarra os cadarços de todo mundo no meio da dança.',
)
TROCA = [  # (chave, trecho antigo, trecho novo) nos Sobre antigos
 ('maligno', 'Maligno encontra sentido na dor,', 'Ozrael, o Maligno, encontra sentido na dor,'),
 ('profanacao', 'e do casulo nasceu algo que nenhum dos dois quis reconhecer.', 'e do casulo nasceu Vhel-Gtora, algo que nenhum dos dois quis reconhecer.'),
 ('contrabandista', 'Na luta, não fica na frente: abre o casaco, arma o próprio time e anota no caderninho quanto cada um ficou devendo.', 'Com o Cobrador e o Âncora, comanda boa parte do crime organizado e anota no caderninho quanto cada um ficou devendo.'),
 ('tatuadora', 'Ela não luta bem, mas ninguém do time dela entra na briga sem uma marca dela no braço.', 'Ninguém entra no ringue de Julius sem uma marca dela.'),
]
import temas, hist_1128a as A, hist_1128b as Bb, hist_1128c as Cc, textos_derec as TD
s = open('Versus_Jogo.html', encoding='utf-8').read(); m = open('Versus_Manual_1a_Edicao.html', encoding='utf-8').read()
j = s.find('const DATA = ') + 13; D, end = json.JSONDecoder().raw_decode(s, j)
# 1) Sobre
for c in D['chars']:
    k = c['key']
    if k in SOBRE: c['desc'] = SOBRE[k]
    for kk, a, b in TROCA:
        if kk == k: assert a in c['desc'], (k, a); c['desc'] = c['desc'].replace(a, b)
s = s[:j] + json.dumps(D, ensure_ascii=False).replace('</', '<\\/') + s[end:]
# 2) nomes reais nas fichas (app e manual) e em temas.REAL
def real_ficha(doc, k, nome):
    i = doc.find(f'<section class="folha" id="f-{k}"'); jj = doc.find('</section>', i); t = doc[i:jj]
    if 'class="f2-real">' in t: t2 = re.sub(r'<div class="f2-real">[^<]*</div>', f'<div class="f2-real">{nome}</div>', t, count=1)
    else: t2 = re.sub(r'(<h2 class="nm">[^<]*</h2>)', r'\1' + f'<div class="f2-real">{nome}</div>', t, count=1)
    assert t2 != t or nome in t, k
    return doc[:i] + t2 + doc[jj:]
for k, nome in NOMES.items(): s = real_ficha(s, k, nome); m = real_ficha(m, k, nome)
for c in D['chars']:
    k = c['key']; i = s.find(f'<section class="folha" id="f-{k}"'); jj = s.find('</section>', i)
    r = re.search(r'class="f2-real">([^<]*)<', s[i:jj]); temas.REAL[k] = (r.group(1) if r else '') or '?'
open('Versus_Jogo.html', 'w', encoding='utf-8').write(s); open('Versus_Manual_1a_Edicao.html', 'w', encoding='utf-8').write(m)
# 3) histórias: junta as novas no H/BIO e roda o aplicar_hist (que refaz todas as páginas)
for mod in (A, Bb, Cc):
    for k, h in mod.H.items(): assert k not in TD.H, k; TD.H[k] = h
    TD.BIO.update(mod.BIO)
import aplicar_hist  # noqa: aplica ao importar
print('histórias', len(TD.H))
