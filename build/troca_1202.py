# 2026-12-02 (Derec aprovou): Reator Morto vira DEFENSOR · CONTROLADOR (45 PV), Ignifrost vira COMBATENTE · DEVASTADOR (30 PV),
# Carvão com Calor Radiante em formas (Anel/Leque/Labareda) e 40 PV. Parte 1: textos, fichas, listas e equipes.
# Uso: python3 troca_1202.py app index.html jogar.html ; python3 troca_1202.py man Versus_Manual_1a_Edicao.html
import json, re, sys

def S(x): return '<strong>' + x + '</strong>'

REATOR_HABS = [
    {"t": ["REFORÇO", "ATAQUE"], "n": "Núcleo Instável", "a": "", "c": 0, "x": -1,
     "d": "O meteorito que um dia foi o coração do Cavalo virou um reator instável, e cada golpe que ele leva vira combustível. Sempre que sofre dano de um ataque inimigo, Reator Morto ganha " + S("1 Carga") + " (máximo 5, mantidas entre turnos). Se terminar o próprio turno com " + S("5 Cargas") + ", o núcleo explode: inimigos adjacentes sofrem " + S("8 de dano") + " e as Cargas zeram.",
     "p": None, "k": "", "m": ""},
    {"t": ["PENALIDADE"], "n": "Pulso Radioativo", "a": "RAIO 2", "c": 2, "x": -1,
     "d": "O núcleo solta um pulso esverdeado de uma vez, e a radiação fica no corpo de quem estava perto. Todo inimigo no Raio 2 fica " + S("Irradiado") + " até o fim do próximo turno de cada um: " + S("−2 casas de deslocamento") + ", " + S("−1 na Defesa") + " e sofre " + S("+1 de dano") + " de todo ataque.",
     "p": "Os Irradiados também perdem 1 ação no próximo turno.", "k": "⚡ Energia", "m": ""},
    {"t": ["ATAQUE"], "n": "Compressão Atômica", "a": "LINHA 3", "c": 2, "x": 0,
     "d": "Reator Morto comprime toda a energia do núcleo num feixe e a descarrega de uma vez. Gasta todas as Cargas: " + S("5 de dano +2 por Carga gasta") + " em todos os inimigos na Linha 3, que são empurrados " + S("2 casas") + ".",
     "p": "+2 de dano e os atingidos perdem 1 ação no próximo turno.", "k": "⚡ Energia", "m": "<b>Empurra</b> só se acertar."},
    {"t": ["REFORÇO"], "n": "Blindagem Nuclear", "a": "PESSOAL", "c": 1, "x": -1,
     "d": "Reator Morto converte a energia acumulada numa casca de radiação que endurece em volta do corpo. Gasta até 2 Cargas e recebe " + S("+1 na Defesa por Carga") + " até o início do seu próximo turno. Sem Cargas, o dano que sofrer é reduzido em " + S("1") + " até o início do seu próximo turno.",
     "p": "Aliados adjacentes também recebem +1 na Defesa.", "k": "", "m": ""},
]
REATOR_SUP_D = "O núcleo rompe todas as contenções. Todos os inimigos no Raio 2 sofrem " + S("6 de dano +2 por Carga") + " acumulada, que são consumidas. Os atingidos causam " + S("−2 de dano") + " em seus ataques até o início do próximo turno de Reator Morto."
SUP_ERRO_R = "Os inimigos que ele não acertar sofrem metade do dano."
REATOR_EST = "Fique no meio da luta e deixe o inimigo bater. Cada golpe enche o núcleo, e com 5 Cargas ele explode em quem estiver colado. Use o Pulso para enfraquecer quem chega perto e solte a Compressão quando o núcleo estiver cheio."
IGNI_EST = "Prepara o alvo e detona. Deixe o inimigo Aquecido ou Resfriado num turno e troque de elemento no seguinte para causar o Choque. Use a Muralha para fechar a fuga de quem você vai detonar."
CALOR_D = ("O corpo de Carvão irradia um calor insuportável, e ele aprendeu a levar esse calor para onde quer, como quem abre a porta de uma fornalha. "
           "O Calor ocupa " + S("6 casas") + " ligadas a Carvão, e todo inimigo que começar o turno numa delas sofre " + S("2 de dano") + ". Durante o seu turno, Carvão escolhe a forma e a direção, de graça:"
           "<br>• " + S("Anel:") + " as 6 casas em volta dele."
           "<br>• " + S("Leque:") + " 3 casas vizinhas viradas para um lado e as 3 casas logo atrás delas."
           "<br>• " + S("Labareda:") + " uma linha reta de 6 casas saindo dele."
           "<br>As casas andam junto com ele e mantêm a direção até ele escolher de novo.")
COMB_D = "Carvão deixa o fogo consumir o próprio corpo. Durante 2 rodadas, todo inimigo que entrar nas casas do Calor Radiante ou começar o turno nelas sofre " + S("6 de dano") + " (no máximo uma vez por turno de cada inimigo). Enquanto durar, o dano normal do Calor Radiante não se aplica."
CARVAO_EST = "Queima tudo em volta. Escolha a forma do Calor Radiante todo turno para pegar o maior número de inimigos, marque quem tenta fugir e feche o caminho com a fumaça. Quanto mais o outro time hesita, mais forte ele fica."

PILL = {'ATAQUE': 't-atq', 'PENALIDADE': 't-pen', 'REFORÇO': 't-ref', 'MOBILIDADE': 't-mob', 'RESTAURAÇÃO': 't-res', 'ESTRUTURA': 't-est', 'INDEFINIDO': 't-esp'}
CAT = {'⚡ Energia': ('cat-ener', '⚡ ENERGIA'), '🥊 Golpe': ('cat-golpe', '🥊 GOLPE'), '🎯 Projétil': ('cat-proj', '🎯 PROJÉTIL'), '🧠 Mental': ('cat-ment', '🧠 MENTAL')}
APT = ['FÍSICO', 'DESTREZA', 'VISÃO', 'ASTÚCIA']
def hab_html(h, sup=False, erro=None):
    pills = '<div class="pills">' + ''.join('<span class="pill ' + PILL[x] + '">' + x + '</span>' for x in h['t']) + '</div>'
    tags = []
    if sup: tags.append('<span class="tag tag-med">3 MEDIDOR</span>')
    if not sup and h['c'] == 0 and not h['a']: tags.append('<span class="tag tag-pas">PASSIVA</span>')
    else:
        tags.append('<span class="tag">' + h['a'] + '</span>')
        tags.append('<span class="tag tag-cost">' + (str(h['c']) + ' AÇÕES' if h['c'] > 1 else '1 AÇÃO') + '</span>')
        tags.append('<span class="tag tag-apt">' + APT[h['x']] + '</span>' if h['x'] >= 0 else '<span class="tag tag-free">SEM TESTE</span>')
    if h['k']: c, l = CAT[h['k']]; tags.append('<span class="tag tag-cat ' + c + '">' + l + '</span>')
    pas = not sup and h['c'] == 0 and not h['a']
    o = '<div class="hab' + (' sup' if sup else ' pas' if pas else '') + '">' + ('<div class="sup-lbl">TÉCNICA SUPREMA · 1× POR PARTIDA</div>' if sup else '')
    o += '<div class="hab-top"><h4>' + h['n'] + '</h4>' + pills + '</div><div class="tags">' + ''.join(tags) + '</div><p>' + h['d'] + '</p>'
    if h.get('m'): o += '<div class="hab-mov">↪ ' + h['m'] + '</div>'
    if h.get('p'): o += '<div class="hab-med"><span class="pill t-med">+1 MEDIDOR</span> ' + h['p'] + '</div>'
    if erro: o += '<div class="sup-erro"><b>SE ERRAR</b> ' + erro + '</div>'
    return o + '</div>'

def rep(s, a, b, n=1, tag=''):
    assert s.count(a) == n, (tag, s.count(a), a[:90]); return s.replace(a, b)

def apt_html(apt, atk):
    nm = ['FÍS', 'DES', 'VIS', 'AST']; contra = ['DES', 'VIS', 'AST', 'FÍS']
    return '<div class="apt-demo">' + ''.join('<div class="apt"><div class="dia"><b>' + str(v) + '</b><span>' + nm[i] + '</span></div>' + ('<em class="atk">ATK</em>' if i == atk else '') + '<div class="def"><b>' + str(v + 5) + '</b><span>DEF</span></div><small>contra ' + contra[i] + '</small></div>' for i, v in enumerate(apt)) + '</div>'

def sec(s, k):
    i = s.find('<section class="folha" id="f-' + k + '"'); j = s.find('</section>', i) + len('</section>'); assert i > 0 and j > i, k
    return i, j

def fichas(s):
    # ---- Reator
    i, j = sec(s, 'reator'); f = s[i:j]
    f = rep(f, '--cls:var(--combatente)', '--cls:var(--vanguarda)', tag='r cls')
    f = rep(f, '⚔️ COMBATENTE · DEVASTADOR', '🛡️ DEFENSOR · CONTROLADOR', tag='r lbl')
    f = rep(f, '<span>PV</span><b>35</b>', '<span>PV</span><b>45</b>', tag='r pv')
    a0 = f.find('<div class="apt-demo">'); a1 = f.find('</div></div>\n </div>', a0); assert a0 > 0 and a1 > a0, 'r apt'
    f = f[:a0] + apt_html([3, 1, 1, 3], 0) + f[a1 + 6:]
    r0 = f.find('<div class="f2-r">') + len('<div class="f2-r">'); r1 = f.find('<p class="ficha-est">'); assert r0 > 20 and r1 > r0
    sup = {"t": ["ATAQUE", "PENALIDADE"], "n": "Fissão Descontrolada", "a": "RAIO 2", "c": 3, "x": 0, "d": REATOR_SUP_D, "p": None, "k": "⚡ Energia", "m": ""}
    f = f[:r0] + ''.join(hab_html(h) for h in REATOR_HABS) + hab_html(sup, True, SUP_ERRO_R) + f[r1:]
    e0 = f.find('<p class="ficha-est"><b>ESTILO DE JOGO</b> ') + len('<p class="ficha-est"><b>ESTILO DE JOGO</b> '); e1 = f.find('</p>', e0)
    f = f[:e0] + REATOR_EST + f[e1:]
    reator = f; s = s[:i] + s[j:]
    # ---- Ignifrost
    i, j = sec(s, 'ignifrost'); f = s[i:j]
    f = rep(f, '--cls:var(--vanguarda)', '--cls:var(--combatente)', tag='i cls')
    f = rep(f, '🛡️ DEFENSOR · CONTROLADOR', '⚔️ COMBATENTE · DEVASTADOR', tag='i lbl')
    f = rep(f, '<span>PV</span><b>40</b>', '<span>PV</span><b>30</b>', tag='i pv')
    e0 = f.find('<p class="ficha-est"><b>ESTILO DE JOGO</b> ') + len('<p class="ficha-est"><b>ESTILO DE JOGO</b> '); e1 = f.find('</p>', e0)
    f = f[:e0] + IGNI_EST + f[e1:]
    igni = f; s = s[:i] + s[j:]
    # ---- Carvão
    i, j = sec(s, 'carvao'); f = s[i:j]
    f = rep(f, '<span>PV</span><b>45</b>', '<span>PV</span><b>40</b>', tag='c pv')
    f = rep(f, 'O corpo de Carvão irradia um calor insuportável. Todo inimigo que começar o turno no Raio 1 de Carvão sofre <strong>2 de dano</strong>.', CALOR_D, tag='c calor')
    f = rep(f, 'Carvão deixa o fogo consumir o próprio corpo. Durante 2 rodadas, todo inimigo que entrar no Raio 1 de Carvão ou começar o turno nele sofre <strong>6 de dano</strong> (no máximo uma vez por turno de cada inimigo). Enquanto durar, Calor Radiante não se aplica.', COMB_D, tag='c comb')
    f = rep(f, '<span class="tag">RAIO 1</span><span class="tag tag-cost">3 AÇÕES</span>', '<span class="tag">CALOR RADIANTE</span><span class="tag tag-cost">3 AÇÕES</span>', tag='c comb tag')
    e0 = f.find('<p class="ficha-est"><b>ESTILO DE JOGO</b> ') + len('<p class="ficha-est"><b>ESTILO DE JOGO</b> '); e1 = f.find('</p>', e0)
    f = f[:e0] + CARVAO_EST + f[e1:]
    s = s[:i] + f + s[j:]
    # reposiciona: Reator no fim dos Defensores (depois da Presságio), Ignifrost no fim dos Combatentes (depois do Selvagem)
    def ultima(cls):
        ks = [c['key'] for c in ORIG if c['classe'] == cls and ('id="f-' + c['key'] + '"') in s and c['key'] not in ('reator', 'ignifrost')]
        return sec(s, ks[-1])[1]
    j = ultima('DEFENSOR'); s = s[:j] + '\n' + reator + s[j:]
    j = ultima('COMBATENTE'); s = s[:j] + '\n' + igni + s[j:]
    return s

def roster(s):
    def card(k):
        i = s.find('<a class="roster-card" href="#f-' + k + '"'); j = s.find('</a>', i) + 4; assert i > 0; return i, j
    i, j = card('reator'); c = s[i:j].replace('<span class="rp">35 PV</span>', '<span class="rp">45 PV</span>'); assert '45 PV' in c; s = s[:i] + s[j:]
    ks = [x['key'] for x in ORIG if x['classe'] == 'DEFENSOR' and x['key'] not in ('reator', 'ignifrost') and ('href="#f-' + x['key'] + '"') in s]; _, j = card(ks[-1]); s = s[:j] + c + s[j:]
    i, j = card('ignifrost'); c = s[i:j].replace('<span class="rp">40 PV</span>', '<span class="rp">30 PV</span>'); assert '30 PV' in c; s = s[:i] + s[j:]
    ks = [x['key'] for x in ORIG if x['classe'] == 'COMBATENTE' and x['key'] not in ('reator', 'ignifrost') and ('href="#f-' + x['key'] + '"') in s]; _, j = card(ks[-1]); s = s[:j] + c + s[j:]
    i, j = card('carvao'); c = s[i:j].replace('<span class="rp">45 PV</span>', '<span class="rp">40 PV</span>'); assert '40 PV' in c; s = s[:i] + c + s[j:]
    return s

def ref36(s):
    def row(nm):
        i = s.find('<tr><td>' + nm + '</td>'); j = s.find('</tr>', i) + 5; assert i > 0, nm; return i, j
    i, j = row('Reator Morto'); r = s[i:j].replace('<td class="num">35</td>', '<td class="num">45</td>', 1); s = s[:i] + s[j:]
    t0 = s.find('<table class="ref36"><tr><th>Defensor</th>'); assert t0 > 0; t1 = s.find('</table>', t0); s = s[:t1] + r + s[t1:]
    i, j = row('Ignifrost'); r = s[i:j].replace('<td class="num">40</td>', '<td class="num">30</td>', 1); s = s[:i] + s[j:]
    t0 = s.find('<table class="ref36"><tr><th>Combatente</th>'); assert t0 > 0; t1 = s.find('</table>', t0); s = s[:t1] + r + s[t1:]
    i, j = row('Carvão'); r = s[i:j].replace('<td class="num">45</td>', '<td class="num">40</td>', 1); s = s[:i] + r + s[j:]
    return s

EQ_OLD = {
 'Reação Nuclear': ("Reação Nuclear", ['reator', 'ignifrost', 'neo'], "O Reator apanha na frente e enche o núcleo enquanto Ignifrost prepara o alvo. Aquecido e com o Campo Potencial do Neodímio, o Choque e a Compressão explodem juntos."),
 'Fogo Cruzado': ("Fogo Cruzado", ['reator', 'kazan', 'bispo'], "O Reator segura a frente e enche o núcleo apanhando, enquanto Kazan queima de longe. Lady Bispo corre a arena revertendo os ferimentos."),
 'Escala Nuclear': ("Choque Gigante", ['escala', 'ignifrost', 'aquarela'], "Escala cresce na frente e segura os inimigos colados nela, Ignifrost deixa todos Aquecidos ou Resfriados, e a tinta vermelha da Aquarela faz o Choque doer ainda mais."),
}
def equipes_html(s, D):
    by = {c['key']: c for c in D}
    for old, (n, ks, txt) in EQ_OLD.items():
        a = '</span>' + old + '</h4>'; i = s.find(a); assert s.count(a) <= 1, old
        if i < 0: print('  (sem a equipe ' + old + ' neste arquivo)'); continue
        i0 = s.rfind('<div class="eq-card">', 0, i); j = s.find('</p></div>', i) + len('</p></div>')
        num = re.search(r'<h4><span>(\d+)</span>', s[i0:i + len(a)]).group(1)
        card = '<div class="eq-card"><h4><span>' + num + '</span>' + n + '</h4><div class="eq-m">' + ''.join('<span style="--ac:' + by[k]['ac'] + '"><i class="emb em-' + k + '"></i>' + by[k]['nome'] + '</span>' for k in ks) + '</div><p>' + txt + '</p></div>'
        s = s[:i0] + card + s[j:]
    return s

def glossario(s):
    if '<dt>Cobaia</dt>' not in s:
        a = '<dt>Monstro de Sangue</dt>'; i = s.find(a); assert i > 0; return s[:i] + '<dt>Irradiado</dt>\n        <dd>Estado criado pelo Pulso Radioativo do Reator Morto. Os efeitos estão na ficha dele.</dd>\n        ' + s[i:]
    a = '<dt>Cobaia</dt>\n        <dd>Estado criado pelo Soro Experimental do Duque. Os efeitos estão na ficha dele.</dd>'
    return rep(s, a, a + '\n        <dt>Irradiado</dt>\n         <dd>Estado criado pelo Pulso Radioativo do Reator Morto. Os efeitos estão na ficha dele.</dd>', tag='glos')

def dados(s):
    i = s.find('const DATA = ') + 13; D, e = json.JSONDecoder().raw_decode(s, i); C = D['chars']
    by = {c['key']: c for c in C}
    r = by['reator']; r.update(classe='DEFENSOR', sub='CONTROLADOR', pv=45, apt=[3, 1, 1, 3], atk='FIS', estilo=REATOR_EST, habs=[dict(h) for h in REATOR_HABS])
    r['supH'] = dict(r['supH'], d=REATOR_SUP_D + ' ' + SUP_ERRO_R)
    g = by['ignifrost']; g.update(classe='COMBATENTE', sub='DEVASTADOR', pv=30, estilo=IGNI_EST)
    c = by['carvao']; c.update(pv=40, estilo=CARVAO_EST)
    h = next(h for h in c['habs'] if h['n'] == 'Calor Radiante'); h['d'] = CALOR_D
    c['supH'] = dict(c['supH'], d=COMB_D, a='PESSOAL')
    C.remove(r); C.insert(C.index(by['pressagio']) + 1, r)
    C.remove(g); C.insert(C.index(by['selvagem']) + 1, g)
    s = s[:i] + json.dumps(D, ensure_ascii=False).replace('</', '<\\/') + s[e:]
    # equipes no app
    i = s.find('const EQUIPES = ') + 16; E, e = json.JSONDecoder().raw_decode(s, i)
    for x in E:
        if x['n'] in EQ_OLD: n, ks, txt = EQ_OLD[x['n']]; x.update(n=n, k=ks, i=txt)
    s = s[:i] + json.dumps(E, ensure_ascii=False) + s[e:]
    return s, C

def livro(s, C):
    global ORIG
    ORIG = C
    s = fichas(s); s = roster(s); s = ref36(s); s = equipes_html(s, C); s = glossario(s)
    return s

if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'app':
        for p in sys.argv[2:]:
            s = open(p, encoding='utf-8').read(); s, C = dados(s); s = livro(s, C)
            open(p, 'w', encoding='utf-8').write(s); print('ok', p)
    else:
        ap = open(sys.argv[3], encoding='utf-8').read(); i = ap.find('const DATA = ') + 13; C = json.JSONDecoder().raw_decode(ap, i)[0]['chars']
        p = sys.argv[2]; s = open(p, encoding='utf-8').read(); s = livro(s, C)
        open(p, 'w', encoding='utf-8').write(s); print('ok', p)
