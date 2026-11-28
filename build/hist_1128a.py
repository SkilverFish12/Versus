# 2026-11-28: histórias escritas por Claude a pedido do Derec ("coloque uma história e nome para os personagens que não têm").
# Base: Sobre de cada um + cânone das memórias. Defensores.
def T(txt, slug): return f'<a class="hs-termo" href="#mundo-{slug}">{txt}</a>'
H = {}; BIO = {}

H['relicario'] = dict(n=None, q='', qq='', s=[
 ('O CONVENTO ESQUECIDO', [f"Na {T('Era Secreta','era-secreta')}, Celeste Amaral entrou para um convento pequeno, escondido entre montanhas que nenhum mapa lembrava. Coube a ela cuidar do relicário, uma caixa de prata e vidro que as irmãs mais velhas diziam guardar algo vindo de antes dos homens. Por quarenta anos, Irmã Celeste limpou o vidro, trocou as velas e rezou ao lado dele sem nunca abri-lo. Aprendeu a ouvir quem chegava ao convento com dor, e ninguém saía de lá sem ser escutado.",
   "Ela não sabia, mas o convento estava em cima de um caminho antigo do Maligno, e a relíquia era um pedaço da prisão que os titãs tinham erguido contra ele."]),
 ('A NOITE DO ATAQUE', [f"Numa noite de inverno, o Maligno veio buscar o que era dele. As paredes racharam, as irmãs gritaram de uma dor que não era delas, e Celeste correu para o altar. Abraçou o relicário com o corpo inteiro para que ele não o levasse. O vidro se partiu contra o peito dela, e a relíquia se abriu por dentro: a Energia Zero despertou ali, e a pele de Celeste se cobriu de vitrais coloridos que brilhavam mais forte quanto mais as irmãs sofriam.",
   "O Maligno sentiu a própria dor ser dividida com ela, e pela primeira vez recuou. Desde então ele volta de tempos em tempos, e ela sempre está no caminho."]),
 ('HOJE', [f"Irmã Celeste é o Relicário, uma guardiã silenciosa que atravessa as {T('Eras','eras')} protegendo os lugares que o Maligno tenta corromper. Os vitrais acendem quando alguém sofre por perto, e ela vai até lá. Não procura briga. Só não deixa ninguém sentir dor sozinho."]),
], af=[('Convento das Montanhas', 'guardiã')], al=[('Vale', ''), ('Guardião', '')], ini=[('Maligno', 'inimigo eterno')])
BIO['relicario'] = 'Irmã Celeste Amaral guardou por quarenta anos o relicário de um convento esquecido. Quando o Maligno atacou, abraçou a relíquia, que se abriu dentro dela. Hoje é a guardiã de vitrais que enfrenta o Maligno sempre que ele volta.'

H['peste'] = dict(n=None, q='', qq='', s=[
 ('A PRIMEIRA HOSPEDEIRA', [f"Ninguém sabe de onde veio a Peste, e ela não tem nome: os poucos registros que sobraram a chamam só de a que vem no fim. A primeira vez que ela tocou o mundo foi pela pequena Zoe, uma menina de vila que adoeceu numa noite fria. Todo mundo da vila sentiu um arrepio ao mesmo tempo, e quando Zoe abriu os olhos de novo, já não era só ela. A pele começou a apodrecer, as flores murchavam no caminho dela, e a família teve de cobri-la com panos dos pés à cabeça.",
   "A Peste é a entidade da Morte, do Fim e da Podridão. Não odeia ninguém. Só cumpre o que precisa ser cumprido."]),
 ('DE HOSPEDEIRO EM HOSPEDEIRO', [f"Desde Zoe, a Peste pula de corpo em corpo, sempre coberta por um manto preto. Em 1734 ela chegou à Espanha, e o país inteiro sentiu a Aura da Morte de uma vez. Um dos hospedeiros mais recentes foi Richard Gomes, que deveria ter tido o Despertar mais bonito de todos e ficou com um poder corrompido quando ela saiu dele: hoje ele é o Medonho.",
   f"Os {T('Protetores','protetores')} tentaram prendê-la mais de uma vez. Nunca conseguiram, porque não se prende o fim."]),
 ('HOJE', [f"A Peste anda pelo mundo da {T('Era Dourada e Atual','eras')} num hospedeiro novo, sempre coberto, sempre em silêncio. Aparece onde algo precisa acabar. Quem deve morrer, morre. O que deve apodrecer, apodrece."]),
], af=[('Nenhuma', '')], al=[('Ninguém', '')], ini=[('Ordem dos Protetores', ''), ('Medonho', 'ex-hospedeiro')])
BIO['peste'] = 'A entidade da Morte, do Fim e da Podridão, sem nome nem rosto. Pula de hospedeiro em hospedeiro desde a pequena Zoe, e um deles foi Richard Gomes, o Medonho.'

H['promessa'] = dict(n=None, q='', qq='', s=[
 ('A LÂMINA QUE NINGUÉM VIA', [f"Ilsa Brandt foi entregue aos {T('Protetores','protetores')} ainda menina e treinada para ser a mão que ninguém via. Enquanto os outros Protetores carregavam escudos, ela aprendia a resolver o que os escudos não resolviam. Ficou tão boa nisso que herdou o manto da Ceifadora, o título da melhor e mais temida de todos os Protetores do seu tempo.",
   f"Lutou contra o {T('Culto da Dor','culto-dor')} no {T('Reino de Belrose','belrose')}, onde conheceu um cavaleiro chamado Reginald Thorpe. Anos depois, quando a Ordem decidiu que Thorpe era uma ameaça, foi ela quem a Ordem mandou atrás dele. Nenhum dos dois conseguiu terminar a luta, e dali nasceu a história dos dois."]),
 ('A MESTRA E A PROMESSA', [f"Ilsa treinou Marília Quick, que anos depois ensinaria tudo o que aprendeu a uma garota chamada Emily Lin. Também foi ela quem enfrentou a Azeitona no fim da {T('Busca por Destino','busca-destino')}. Depois de uma missão que nunca conta, enterrou as armas de Ceifadora e fez uma promessa a si mesma: nunca mais derramar sangue."]),
 ('NO SEU TEMPO', [f"Hoje Ilsa luta só com um par de braçadeiras de aço e diz que não ataca ninguém, só responde. Vive ao lado de Reginald, o Bigorna, e é a única pessoa do mundo que ele escuta. Quando a {T('Guerra de Cinésia','cinesia')} se aproxima, ela sabe que a promessa vai ser testada."]),
], af=[('Ordem dos Protetores', 'ex-Ceifadora')], al=[('Bigorna', 'companheiro'), ('Marília Quick', 'aprendiz')], ini=[('Culto da Dor', ''), ('Capitã Azeitona', '')])
BIO['promessa'] = 'Ilsa Brandt foi a Ceifadora dos Protetores, mestra de Marília Quick e companheira de Reginald Thorpe. Depois de uma missão que nunca conta, enterrou as armas e jurou não derramar mais sangue.'

H['andarilho'] = dict(n=None, q='', qq='', s=[
 ('O HOMEM DA MOCHILA', [f"Ninguém sabe o nome dele, e ele nunca disse. O Andarilho aparece em registros da {T('Era Antiga','era-antiga')}, em diários de navegadores da {T('Era Secreta','era-secreta')} e em fotos de beira de estrada da {T('Era Dourada e Atual','eras')}, sempre igual: chapéu gasto, banjo e uma mochila gigante que nunca abre.",
   f"É dentro da mochila que mora a {T('Energia Zero','energia-zero')} dele. Quanto mais ele anda, mais vivo fica, e por isso ele nunca para."]),
 ('NO CAMINHO DE TODO MUNDO', [f"O Andarilho ajuda quem cruza o caminho dele. Foi ele quem entregou ao Cupido o frasco de líquido rosado, numa noite em que Cosimo não tinha mais ninguém. Tocou banjo para a tripulação da Azeitona durante a {T('Busca por Destino','busca-destino')} e cruzou com o Coveiro numa cidade da fronteira do Velho Oeste, sem nunca contar o que aconteceu ali.",
   "O Tecelão diz que o Andarilho veio de Entogo e procura por ele há eras. O Andarilho nunca confirmou nem negou."]),
 ('HOJE', ["Ele continua andando. Se alguém pergunta para onde vai, responde só: \"pra frente\"."]),
], af=[('Nenhuma', '')], al=[('Cupido', ''), ('Capitã Azeitona', ''), ('Tecelão', '')], ini=[('Coveiro', '')])
BIO['andarilho'] = 'Aparece em todas as Eras desde a Era Antiga, com uma mochila gigante que guarda a sua Energia Zero. Entregou ao Cupido o frasco rosado, e o Tecelão o procura desde Entogo.'

H['duque'] = dict(n=None, q='', qq='', s=[
 ('A FOME', [f"Constantine Belrose não nasceu Constantine Belrose. Era um plebeu no começo da {T('Era Secreta','era-secreta')}, um homem magro numa vila que passava fome. Num inverno sem comida, deitado no chão à beira da morte, ele segurou o braço de quem tentava ajudá-lo, e a vida da pessoa passou para ele. A {T('Energia Zero','energia-zero')} tinha despertado: ele absorve a vitalidade dos outros para rejuvenescer e viver mais.",
   "Naquela noite ele esqueceu o próprio nome e decidiu que nunca mais teria fome."]),
 ('O REINO DE BELROSE', [f"Com o tempo, o plebeu virou nobre. Criou a própria casa, os Belrose, e um reino de terror que ficou tão grande que até Reginald Thorpe, o futuro Bigorna, serviu nele como cavaleiro. Foi um dos homens mais influentes da {T('Era Secreta','era-secreta')}, e os salões da sua mansão viraram o lugar onde todo jantar termina em sangue.",
   f"O {T('Culto da Dor','culto-dor')} cresceu à sombra do seu reino, e Constantine nunca fez muita questão de pará-lo. A Azeitona passou pelo castelo dele na {T('Busca por Destino','busca-destino')} e saiu de lá com pressa."]),
 ('HOJE', ["O Duque ainda está vivo, fino, cruel e obcecado pelos próprios experimentos. Os retratos da Mansão Belrose são dos convidados que nunca saíram."]),
], af=[('Casa Belrose', 'fundador')], al=[('Culto da Dor', '')], ini=[('Bigorna', 'ex-cavaleiro'), ('Capitã Azeitona', '')])
BIO['duque'] = 'Constantine Belrose era um plebeu que despertou à beira da morte por fome e passou a viver da vitalidade dos outros. Criou o Reino de Belrose, onde até o Bigorna serviu como cavaleiro.'

H['manilhas'] = dict(n=None, q='', qq='', s=[
 ('QUATRO MÁQUINAS', [f"O Gênio construiu quatro robôs com um único objetivo: arrancar {T('Energia Zero','energia-zero')} de quem a tivesse. Fez os quatro na Oficina, em cima das esteiras que nunca param, e ligou todos à mesma fonte de energia. Nunca se deu ao trabalho de dar nomes a eles. Eram só ferramentas do {T('Protocolo Zero','protocolo-zero')}."]),
 ('OS NOMES DO CAOS', [f"Quem deu os nomes foi o Agente do Caos, durante a {T('Palavra do Caos','palavra-caos')}. Viu os quatro lutando e riu como quem joga truco: Copas, o maior, que bate com as mãos; Espadilha, que corta; Pica-Fumo, que atira; e o pequeno Zap, que dispara o raio do visor e é o mais perigoso de todos. Os nomes pegaram, e até o Gênio passou a usá-los, irritado.",
   "Como dividem a mesma fonte, quando um apaga, os outros seguem jogando."]),
 ('HOJE', ["Os Manilhas trabalham para o Gênio e caçam Despertados no Vale Cheio. Não pensam, não cansam e não esquecem um alvo."]),
], af=[('Protocolo Zero', '')], al=[('Gênio', 'criador')], ini=[('Fantasma', ''), ('Luminares', '')])
BIO['manilhas'] = 'Quatro robôs do Gênio feitos para arrancar Energia Zero. Os nomes de truco vieram do Agente do Caos na Palavra do Caos: Copas, Espadilha, Pica-Fumo e Zap.'

H['medonho'] = dict(n=None, q='', qq='', s=[
 ('O DESPERTAR QUE NÃO VEIO', [f"Richard Gomes era o tipo de pessoa que todo mundo da rua conhecia: consertava bicicleta de graça, ajudava a carregar compra e sempre tinha um sorriso. O Despertar dele deveria ter sido o mais bonito de todos. Quem olhasse para Richard sentiria a melhor coisa do mundo.",
   f"Mas, antes disso, a Peste escolheu Richard como hospedeiro. Por um tempo ele viveu coberto, apodrecendo por dentro, com a Morte olhando pelos olhos dele. Quando a Peste foi embora, a {T('Energia Zero','energia-zero')} de Richard já tinha nascido corrompida."]),
 ('O ROSTO', ["Hoje, quem vê o rosto dele sente um medo que não consegue explicar. Crianças choram, cachorros fogem e adultos atravessam a rua. Richard passou a enrolar faixas no rosto para poder continuar vivendo onde sempre viveu, e só tira as faixas quando precisa que todo mundo se afaste."]),
 ('HOJE', ["Como a Juíza, o Medonho não se mete em coisas de heróis. Cuida dos problemas do dia a dia de quem está perto: o vizinho ameaçado, a loja assaltada, a briga na esquina. Os vizinhos fecham as janelas antes de escurecer, mas sabem que, se gritarem, ele vem."]),
], af=[('Nenhuma', '')], al=[('Juíza', '')], ini=[('Peste', 'ex-hospedeira')])
BIO['medonho'] = 'Richard Gomes deveria ter tido o Despertar mais bonito de todos, mas foi hospedeiro da Peste antes. Hoje, quem vê o rosto dele sente medo, e ele cuida da própria rua com faixas no rosto.'

H['sirene'] = dict(n=None, q='', qq='', s=[
 ('A BOMBEIRA', [f"Helena Cardoso entrou para o corpo de bombeiros do {T('Vale Cheio','vale-cheio')} porque não sabia ficar parada olhando. Era a primeira a chegar e a última a sair, e os colegas brincavam que a sirene do caminhão tocava antes dela entrar no carro."]),
 ('O INCÊNDIO', ["Na noite em que a casa da família Lin pegou fogo, os bombeiros chegaram e o prédio já estava perdido. Ninguém mais entrava. Helena ouviu uma criança e entrou mesmo assim. Andou pelo meio das chamas, achou a pequena Emily e saiu com ela nos braços sem uma única queimadura. A Energia Zero tinha despertado ali, no meio do fogo: as chamas não queimam Helena, e a coragem dela protege quem estiver ao lado.",
   "Ela nunca esqueceu aquela noite, nem a silhueta que viu na janela antes de entrar."]),
 ('HOJE', ["Helena trabalha de dia no quartel e à noite com os vigilantes do Vale Cheio. Fantasma, Saltadora e Ceifadora tinham agilidade de sobra e ninguém para segurar a linha, e agora têm a Sirene. Ela carrega quem cai, apaga o que queima e não deixa ninguém para trás."]),
], af=[('Corpo de Bombeiros do Vale Cheio', ''), ('Vigilantes do Vale Cheio', '')], al=[('Ceifadora', ''), ('Fantasma', ''), ('Saltadora', '')], ini=[('Agente do Caos', '')])
BIO['sirene'] = 'Helena Cardoso é bombeira do Vale Cheio. Entrou no incêndio da casa da Emily quando ninguém mais entrava e saiu sem uma queimadura. Hoje segura a linha dos vigilantes da cidade.'

H['escala'] = dict(n=None, q='', qq='', s=[
 ('A FUNCIONÁRIA QUE NINGUÉM VIA', [f"Nadia Kowalski trabalhava no Projeto Escala da {T('Corporação Chess','chess')}, no porto de Gale Point. O trabalho era simples: encolher carga para transporte dentro de uma câmara experimental. Ela fazia isso melhor que qualquer um, chegava antes de todo mundo e saía depois, e mesmo assim ninguém sabia o nome dela. Os chefes trocavam de nome toda semana, e Nadia continuava invisível."]),
 ('A CÂMARA', [f"Num teste que deu errado, a câmara fechou com ela dentro. A máquina encolheu e esticou o corpo dela mil vezes em poucos segundos, e quando a porta abriu, a {T('Energia Zero','energia-zero')} de Nadia tinha despertado: o corpo aprendeu a mudar de tamanho. Pode ficar do tamanho de um inseto ou de um prédio.",
   "A Chess abafou o acidente e mandou Nadia para casa sem nem um pedido de desculpas."]),
 ('HOJE', ["Agora Nadia cresce no meio de Gale Point para que todo mundo finalmente a veja. Já enfrentou o Dínamo no centro da cidade, que precisou de três quarteirões para derrubá-la, e a BetterFly vigia o porto desde então."]),
], af=[('Corporação Chess', 'ex-funcionária')], al=[('Contrabandista', '')], ini=[('Dínamo', ''), ('BetterFly', '')])
BIO['escala'] = 'Nadia Kowalski encolhia carga no Projeto Escala da Chess, em Gale Point, e ninguém sabia o nome dela. Um teste errado a ensinou a mudar de tamanho, e agora ela cresce para que todos a vejam.'

H['abissal'] = dict(n=None, q='', qq='', s=[
 ('A TITÃ DAS PROFUNDEZAS', [f"Oshúa-Nerim é a Titã das Profundezas, do Frio e do Silêncio. Faz parte da nova trindade de {T('titãs','titas')}, ao lado de Axioma e da Parlenda, que cuida do mundo na {T('Era Secreta','era-secreta')}. Ela é uma boto gigante, branco-rosada e quase cega, que enxerga pelo som e governa o fundo dos mares.",
   "Os pescadores contam que, nas festas ribeirinhas, ela sobe à superfície em forma humana, dança a noite inteira e some antes do sol nascer."]),
 ('O MAR DA AZEITONA', [f"É Oshúa-Nerim quem responde quando a Azeitona fica furiosa: as ondas que a capitã levanta vêm das profundezas da titã. Ela acompanhou de longe a {T('Busca por Destino','busca-destino')} e protegeu o navio da Azeitona mais de uma vez. Por isso também tem inimigos: o Pescador, arpoeiro do navio do Almirante, quer a cabeça dela."]),
 ('HOJE', ["A Abissal dorme no fundo do mar e só aparece quando alguém mexe demais com as águas. Quem ouve o canto grave dela no meio de uma tempestade sabe que o mar está do lado de alguém."]),
], af=[('Titãs', 'nova trindade')], al=[('Capitã Azeitona', ''), ('Axioma', ''), ('Parlenda', '')], ini=[('Pescador', '')])
BIO['abissal'] = 'Oshúa-Nerim é a Titã das Profundezas, uma boto gigante que enxerga pelo som. É o mar que responde à fúria da Azeitona, e o Pescador quer a cabeça dela.'

H['pressagio'] = dict(n=None, q='', qq='', s=[
 ('A IRMÃ DO WILLIAM', [f"Daisy Grey cresceu cuidada pelo irmão, William, que trabalhava numa lanchonete para sustentar os dois no {T('Vale Cheio','vale-cheio')}. Foi ela quem costurou o traje que transformou o Vulto no Fantasma, e quem deu apelidos a meio mundo, até ao Gato Xadrez."]),
 ('O UMBRA', [f"Depois da queda da {T('Corporação Chess','chess')}, o crime passou a traficar o Umbra, pedaços do próprio Xinit que ele usava para estudar a si mesmo. Virou uma droga que amplia as capacidades humanas por pouco tempo e destrói o corpo e a cabeça de quem usa. Daisy recebeu o Umbra por azar, numa confusão em que não tinha culpa nenhuma. A {T('Energia Zero','energia-zero')} dela despertou ali, e o Umbra ganhou uma espécie de consciência e se agarrou a ela para sempre.",
   "Quando Daisy tem medo, o Umbra reage sozinho e toma o chão em volta."]),
 ('HOJE', ["O mundo vê um monstro, e a imprensa a chama de Presságio. Daisy só quer que todo mundo se afaste antes de alguém se machucar. O Colar é o único que não sai do lado dela, enquanto William, a Juíza e os heróis correm para deter o Cobrador, que domina o mercado do Umbra, e salvar a Daisy antes que o Umbra a tome por inteiro."]),
], af=[('Nenhuma', '')], al=[('Colar', ''), ('Fantasma', 'irmão'), ('Juíza', '')], ini=[('Cobrador', '')])
BIO['pressagio'] = 'Daisy Grey, irmã do William, recebeu o Umbra por azar, e a substância viva se agarrou a ela. Quando ela tem medo, o Umbra toma o chão. O Colar nunca sai do lado dela.'
