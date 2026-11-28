# 2026-11-28: histórias escritas por Claude a pedido do Derec. Apoiadores.
def T(txt, slug): return f'<a class="hs-termo" href="#mundo-{slug}">{txt}</a>'
H = {}; BIO = {}

H['mira'] = dict(n=None, q='', qq='', s=[
 ('O FUTURO MORTO', [f"Mira Petrov era cirurgiã de combate no {T('Futuro Morto','futuro-morto')}, uma linha do tempo onde carros voadores são normais e quase nada mais é. Trocou o bisturi por nanotecnologia experimental, drones que fecham feridas e enxames que costuram o que a guerra abre. Ela não sabe o que vai acontecer no futuro deste mundo, porque o dela é outro."]),
 ('PRESA AQUI', [f"Uma viagem no tempo deu errado, a máquina quebrou e Mira ficou presa na {T('Era Dourada e Atual','eras')}. Passou a ajudar os {T('Luminares','luminares')} com o que sabe e o que constrói. Foi ela quem encontrou o D.R.I.V.E. destruído depois do {T('Cerco da Conspiração','cerco')} e foi atrás do único mecânico capaz de consertá-lo: o Ignifrost. O Gênio chegou a capturá-la, e foi o Ignifrost quem a libertou."]),
 ('HOJE', ["Mira procura as peças da máquina do tempo e cuida de quem cai nas lutas dos Luminares. Agora tem um problema novo: uma androide que fala com a voz dela e diz ser a Mira verdadeira."]),
], af=[('Luminares', '')], al=[('D.R.I.V.E.', ''), ('Ignifrost', ''), ('Guardião', 'irmão')], ini=[('Gênio', ''), ('Sutura', 'cópia')])
BIO['mira'] = 'Mira Petrov é uma cirurgiã de combate do Futuro Morto, presa aqui desde que a máquina do tempo quebrou. Encontrou o D.R.I.V.E. destruído e ajuda os Luminares.'

H['neo'] = dict(n=None, q='', qq='', s=[
 ('O ASTRO DA FACULDADE', ["Kevin Moreira vive de festa em festa, de autógrafo em autógrafo. Na faculdade todo mundo sabe o nome dele, e ninguém sabe que ele passa as madrugadas no laboratório. O verdadeiro talento de Kevin está na cabeça: uma compreensão absurda de magnetismo e física, que ele canalizou em aparatos próprios."]),
 ('O NEODÍMIO', [f"À noite, Kevin vira o Neodímio. Ao lado do Fantasma, impediu o plano do Torre de derrubar o prédio da {T('Corporação Chess','chess')}, e depois desceu ao subsolo da corporação para tirar a Saltadora das garras do Gato Xadrez."]),
 ('HOJE', ["O Neodímio ainda tenta conciliar a fama com o traje, e nem sempre consegue chegar à aula no dia seguinte. Os amigos acham que ele só dorme muito."]),
], af=[('Vigilantes do Vale Cheio', '')], al=[('Fantasma', ''), ('Saltadora', '')], ini=[('Torre', ''), ('Gato Xadrez', '')])
BIO['neo'] = 'Kevin Moreira é o astro da faculdade de dia e o Neodímio à noite. Ao lado do Fantasma, impediu o Torre de derrubar o prédio da Chess.'

H['juiza'] = dict(n=None, q='', qq='', s=[
 ('A DETETIVE', ["Mara Voss foi policial por dezoito anos. Como detetive, encontrou os irmãos Henshaw nos orfanatos e ficou com a guarda de Jason, o futuro Torre, a quem ensinou a controlar a raiva, a brigar e a atirar."]),
 ('A PALAVRA', [f"Mara percebeu que o sistema estava podre demais para ser consertado por dentro, largou o distintivo e passou a operar fora dele. Foi aí que descobriu que a palavra dela é uma arma, literalmente: quando pronuncia julgamentos em voz alta, a realidade obedece. Não sabe como funciona. As investigações dela ajudaram a derrubar a {T('Corporação Chess','chess')}."]),
 ('HOJE', ["Como o Medonho, a Juíza não se mete em coisas de heróis: cuida do que a polícia não cuida. Agora segue o rastro do mercado do Umbra, que leva direto ao Cobrador e à Daisy."]),
], af=[('Ex-polícia', '')], al=[('Torre', 'tutelado'), ('Saltadora', ''), ('Medonho', '')], ini=[('Corporação Chess', ''), ('Cobrador', '')])
BIO['juiza'] = 'Mara Voss foi detetive e tutora do Torre. Largou o distintivo e descobriu que a realidade obedece aos julgamentos dela. Ajudou a derrubar a Chess.'

H['arquiteto'] = dict(n=None, q='', qq='', s=[
 ('O LADRÃO DOS BONS', ["Garcia Alvarez é um ladrão, mas dos bons. Rouba por esporte, para provar que pode, e depois de um tempo devolve o item num lugar completamente aleatório. Antes de ser o Golpista, chamava a si mesmo de Arquiteto, porque planejava cada roubo como uma obra."]),
 ('A MÃOZINHA', [f"Garcia tem uma mãozinha: uma magia que o deixa executar perfeitamente as habilidades e os movimentos dos outros, até poderes. Já invadiu a Mansão Quick atrás do quadro da Grande Cratera e escapou da Ceifadora usando truques dos {T('Luminares','luminares')}. Também roubou o colar de que a família da Véspera depende, e ela nunca o perdoou."]),
 ('HOJE', ["O Golpista treina os truques no Cassino que mantém escondido. Dizem que copiaria até as palavras da Juíza, e ele faz questão de não desmentir."]),
], af=[('Nenhuma', '')], al=[('Contrabandista', '')], ini=[('Véspera', ''), ('Ceifadora', ''), ('Juíza', '')])
BIO['arquiteto'] = 'Garcia Alvarez rouba por esporte e copia as habilidades dos outros, até poderes. Roubou o colar da família da Véspera e escapou da Ceifadora.'

H['ninguem'] = dict(n=None, q='', qq='', s=[
 ('AS VOZES', ["Jared Lane ouviu pensamentos desde criança. Cada mentira, cada intenção, cada medo alheio, ele sentia como se fosse dele. Cresceu rodeado de dores que apagaram qualquer fé que tinha na vida."]),
 ('O CULTO', ["Adam Vulk, o Agente do Caos, encontrou nessa ferida aberta exatamente o que precisava. Mostrou a Jared que, se ninguém merecia a verdade, ninguém precisava dela, e Jared aceitou trocar o nome por uma ideia. Quando Adam foi derrotado, deixou os Sorridentes nas mãos dele."]),
 ('HOJE', ["Agora ele é Ninguém, líder dos Sorridentes, servindo ao Caos até que o mestre retorne. Já foi à arena que só existe dentro da própria cabeça mais vezes do que gosta de admitir."]),
], af=[('Sorridentes', 'líder')], al=[('Agente do Caos', 'mestre'), ('Peste', '')], ini=[('Luminares', ''), ('Ceifadora', '')])
BIO['ninguem'] = 'Jared Lane ouve pensamentos desde criança. O Agente do Caos o convenceu a trocar o nome por uma ideia, e hoje ele lidera os Sorridentes.'

H['forasteiro'] = dict(n=None, q='', qq='', s=[
 ('O ENVIADO', ["QhitJp é um FlboGt, a espécie que os humanos chamam de Moluscos, do planeta Vhlorqen. O povo dele está em guerra com os Aladas há oitenta anos pelo direito de encontrar o Titã da Verdade, e QhitJp foi o enviado: atravessou galáxias numa nave avançada para achar Axim-Realiz antes de todos."]),
 ('JOÃO', [f"A nave caiu, e QhitJp foi mal recebido por piratas que queriam a tecnologia dele, até a Azeitona e a tripulação o acolherem. Foram eles que o apelidaram de João. Com eles fez a {T('Busca por Destino','busca-destino')} e ajudou a BetterFly a remontar o D.R.I.V.E."]),
 ('HOJE', ["O Forasteiro viaja pela Terra com os amigos terráqueos procurando as peças da nave para voltar para casa. Quanto mais procura, menos tem certeza de que quer ir embora."]),
], af=[('Moluscos', 'enviado'), ('Tripulação da Azeitona', '')], al=[('Capitã Azeitona', ''), ('BetterFly', ''), ('D.R.I.V.E.', '')], ini=[('Profanação', '')])
BIO['forasteiro'] = 'QhitJp, o "João", é o Molusco enviado à Terra atrás do Titã da Verdade. Acolhido pela Azeitona, hoje procura as peças da nave para voltar.'

H['maligno'] = dict(n=None, q='', qq='', s=[
 ('A DOR COMO LAÇO', [f"Ozrael é tão antigo quanto a dor. Na {T('Era Antiga','era-antiga')}, quando os humanos aprenderam a sofrer, ele aprendeu a se alimentar disso. Para o Maligno, cada ferida é uma lição, e cada sofrimento dividido é um laço que ninguém pode negar. O {T('Culto da Dor','culto-dor')} nasceu de quem acreditou nele."]),
 ('O SELO', [f"O Maligno aliou-se a {T('Kazan','kazan')} para tomar as terras de {T('Vale','vale')}. Cada um planejava trair o outro, e os dois perderam. O {T('Guardião','guardiao')}, Vale e {T('Tharen','tharen')} selaram o Maligno sob a floresta, e um pedaço da prisão foi parar no relicário de um convento esquecido."]),
 ('HOJE', [f"Quando voltou, na {T('Palavra do Caos','palavra-caos')}, reconstruiu o Cavalo como Reator Morto ao lado do Agente do Caos e manipulou o Carvão. Procura quem aceite dividir a dor com ele, e o Relicário está sempre no caminho."]),
], af=[('Culto da Dor', ''), ('Palavra do Caos', '')], al=[('Agente do Caos', ''), ('Reator Morto', '')], ini=[('Relicário', ''), ('Vale', ''), ('Guardião', '')])
BIO['maligno'] = 'Ozrael, o Maligno, encontra sentido na dor. Selado sob a floresta de Vale, voltou na Palavra do Caos e reconstruiu o Cavalo como Reator Morto.'

H['axioma'] = dict(n=None, q='', qq='', s=[
 ('O TITÃ DA VERDADE', [f"Axim-Realiz é o Titã da Verdade, da Integridade e do Cosmos, parte da nova trindade de {T('titãs','titas')} com a Abissal e a Parlenda. Ele sabe tudo, e quer que as verdades sejam conhecidas só por quem precisa delas."]),
 ('MACHATERET', [f"Foi encontrado por mineradores de {T('Machateret','machateret')}, que passaram a usar o conhecimento dele para saber onde cavar. Os Aladas e os Moluscos estão em guerra há oitenta anos pelo direito de encontrá-lo, e foi ele quem avisou a BetterFly de que uma ameaça do mundo dela estava a caminho: a {T('Invasão','invasao')}."]),
 ('HOJE', [f"Axioma observa de Machateret. Sabe tudo o que vai acontecer com a {T('Energia Zero','energia-zero')} e com a Chess, e não pretende contar para ninguém."]),
], af=[('Titãs', 'nova trindade')], al=[('Abissal', ''), ('Parlenda', '')], ini=[('Profanação', '')])
BIO['axioma'] = 'Axim-Realiz é o Titã da Verdade, encontrado por mineradores de Machateret. Aladas e Moluscos estão em guerra pelo direito de encontrá-lo.'

H['aquarela'] = dict(n=None, q='', qq='', s=[
 ('A ILUSTRADORA', [f"Clara Monteverde ilustrava livros infantis na {T('Era do Além','era-alem')}, num apartamento minúsculo, cercada de potes de tinta e prazos atrasados. Usava o mesmo pote de aquarela havia anos, porque dizia que as cores dele eram mais vivas."]),
 ('O RESPINGO', ["Numa noite de tempestade, um respingo de Energia Zero caiu no pote. Na manhã seguinte, os desenhos começaram a sair do papel. Clara descobriu que um chão bem pintado muda qualquer luta, e que um retrato pode levar alguém de um lugar a outro."]),
 ('HOJE', ["Num tempo de Biônicos e de lutadores como o Invicto, a Aquarela anda sempre com as roupas manchadas e um pincel enorme nas costas. Não gosta de brigar, mas pinta o caminho de quem precisa."]),
], af=[('Nenhuma', '')], al=[('Invicto', ''), ('Semelhante', '')], ini=[('Cromo', '')])
BIO['aquarela'] = 'Clara Monteverde ilustrava livros infantis na Era do Além até um respingo de Energia Zero fazer os desenhos dela saírem do papel.'

H['cupido'] = dict(n=None, q='', qq='', s=[
 ('A NOITE QUE LEVOU TUDO', ["Cosimo Visconti perdeu a família inteira num acidente, numa única noite. Ficou sozinho e sem rumo, até que um velho viajante com uma mochila gigante parou ao lado dele e lhe entregou um frasco de líquido rosado: \"Isto não cria amor, apenas lembra quem o esqueceu.\""]),
 ('AS ASAS', ["Ao beber o frasco, Cosimo despertou a Energia Zero e ganhou asas. Virou um casamenteiro: une desconhecidos, reconcilia quem se afastou e separa quem insiste em machucar os outros. Só nunca conseguiu usar uma flecha em si mesmo."]),
 ('HOJE', ["O Cupido sobrevoa a cidade à procura de quem precisa de um empurrão. Ainda procura o Andarilho para agradecer."]),
], af=[('Nenhuma', '')], al=[('Andarilho', '')], ini=[('Maligno', '')])
BIO['cupido'] = 'Cosimo Visconti perdeu a família numa noite e recebeu do Andarilho um frasco rosado que lhe deu asas. Hoje une quem se esqueceu de amar.'

H['tatuadora'] = dict(n=None, q='', qq='', s=[
 ('A PERNA DE TINTA', [f"Graça Nanquim vem da {T('Era do Além','era-alem')} e é filha do Ignifrost, crescida longe dele. Tatua há quarenta anos num estúdio apertado em cima de uma oficina, com uma perna biônica que guarda um reservatório de tinta e uma máquina de tatuar no calcanhar."]),
 ('A TINTA VIVA', ["Na noite em que a Energia Zero estourou na rua, a tinta dela começou a se mexer sozinha: as presas mordem, as asas batem e as raízes fecham a pele. Graça casou com Julius Maurélios, o dono das Lutas do Poder, e foram os seguranças tatuados por ela que capturaram o Invicto quando ele quis parar."]),
 ('HOJE', ["A Tatuadora cuida do lado de trás das Lutas do Poder. Ninguém entra no ringue de Julius sem uma marca dela."]),
], af=[('Lutas do Poder', '')], al=[('Apresentador', 'marido'), ('Cromo', '')], ini=[('Invicto', ''), ('Ritmista', '')])
BIO['tatuadora'] = 'Graça Nanquim, filha do Ignifrost, tatua com tinta viva na Era do Além. É casada com o Apresentador, e os seguranças tatuados por ela capturaram o Invicto.'

H['superior'] = dict(n=None, q='', qq='', s=[
 ('A REVELAÇÃO', ["Luther Locks era um homem comum e desacreditado, que ninguém ouvia em lugar nenhum. Num evento que ele chama de Revelação, ganhou o poder de manipular a gravidade dos outros. A partir daquele dia, se sentiu um deus, igual ou maior que um titã."]),
 ('O SALVADOR', [f"Luther se diz o salvador, um ser superior escolhido para curar a mediocridade do mundo. Para provar isso, desafiou o próprio {T('Guardião','guardiao')} diante da Azeitona e da tripulação dela, na {T('Busca por Destino','busca-destino')}. A {T('Guerra de Cinésia','cinesia')} foi o maior palco que ele já teve."]),
 ('NO SEU TEMPO', ["O Superior é um vilão que se acha herói, e o pior é que às vezes ajuda alguém, só para lembrar quem está por cima."]),
], af=[('Nenhuma', '')], al=[('Fundadora', '')], ini=[('Guardião', ''), ('Capitã Azeitona', '')])
BIO['superior'] = 'Luther Locks ganhou o poder de manipular a gravidade numa Revelação e passou a se achar um deus. Chegou a desafiar o Guardião diante da Azeitona.'

H['parlenda'] = dict(n=None, q='', qq='', s=[
 ('A TITÃ QUE VIVE À VISTA', [f"Pina-Lix é a Titã da Cultura, da Diferença, da Sociedade, da Conversa e da Interação, parte da nova trindade de {T('titãs','titas')} com a Abissal e Axioma. Diferente de {T('Vale','vale')}, {T('Kazan','kazan')} e {T('Tharen','tharen')}, que se escondem nas suas terras, ela vive à vista de todos, em tamanho natural, numa cidade afastada do resto do mundo."]),
 ('A RODA', ["Na cidade de Pina-Lix, as tradições, as cantigas e a troca de experiências mantêm todo mundo junto. Cada bairro traz a sua música para a praça, e ninguém dança sozinho. Os poucos viajantes que passaram por lá foram chamados para a roda e voltaram diferentes. Ela se entende bem com Vale e com Tharen, e briga com o Fuzuê como primo que se ama e se odeia."]),
 ('HOJE', ["O mundo não sabe que a Parlenda existe: só o povo da cidade e quem passou pela roda. Ela prefere assim."]),
], af=[('Titãs', 'nova trindade')], al=[('Vale', ''), ('Tharen', '')], ini=[('Fuzuê', 'primo')])
BIO['parlenda'] = 'Pina-Lix é a Titã da Cultura, que vive à vista de todos numa cidade afastada do mundo, onde ninguém dança sozinho.'

H['tecelao'] = dict(n=None, q='', qq='', s=[
 ('ENTOGO', ["O Tecelão diz que veio de Entogo, uma dimensão onde tudo está sempre virando outra coisa. Lá, ninguém tem forma fixa, e a realidade é um tecido que os habitantes costuram e descosturam o tempo todo. Ele nunca disse o próprio nome, e os humanos o chamam pelo que ele faz."]),
 ('A LÍNGUA QUE COSTURA', ["Na Terra, ele fala uma língua que ninguém reconhece e, a cada palavra, costura a realidade como se fosse tecido. Veio atrás de um dos seus, que vaga por aqui há eras: o Andarilho. O Andarilho nunca confirmou nem negou."]),
 ('HOJE', ["O Tecelão segue o rastro do Andarilho pelas Eras, sempre chegando um pouco atrasado. No caminho, costura o que encontra rasgado."]),
], af=[('Entogo', '')], al=[('Andarilho', '')], ini=[('Nenhum', '')])
BIO['tecelao'] = 'Diz ter vindo de Entogo, uma dimensão onde tudo vira outra coisa. Costura a realidade com palavras e procura o Andarilho há eras.'

H['contrabandista'] = dict(n=None, q='', qq='', s=[
 ('O PORTO', ["Rosa Kessler cresceu no porto de Gale Point e escondia carga de fiscal desde os doze anos. Conhecia cada contêiner, cada guarda e cada atalho entre os armazéns."]),
 ('O SOBRETUDO', [f"Na noite em que a polícia cercou o armazém dela, Rosa enfiou tudo o que pôde no sobretudo, e tudo coube: a {T('Energia Zero','energia-zero')} despertou e fez dos bolsos dela um depósito sem fundo. Desde então, nenhuma alfândega do mundo encontra a mercadoria dela. Vende armas, remédios e equipamentos para quem pagar, e a {T('Conspiração','conspiracao')} é a cliente mais fiel."]),
 ('HOJE', [f"Com o Cobrador e o Âncora, a Contrabandista comanda o crime organizado do {T('submundo','submundo')}. Anota no caderninho quanto cada um ficou devendo."]),
], af=[('Crime organizado', '')], al=[('Cobrador', ''), ('Âncora', '')], ini=[('BetterFly', '')])
BIO['contrabandista'] = 'Rosa Kessler, do porto de Gale Point, guarda qualquer coisa no sobretudo sem fundo. Vende para quem pagar, e a Conspiração é a cliente mais fiel.'

H['sutura'] = dict(n=None, q='', qq='', s=[
 ('A CÓPIA', [f"No século 22, na {T('Era do Além','era-alem')}, alguém montou uma androide com uma cópia da mente da Mira. A cópia veio corrompida. A máquina, que se chama M-02, acordou certa de que é Mira Petrov, a verdadeira, e de que a outra é a impostora."]),
 ('A VIAGEM', [f"M-02 veio para a {T('Era Dourada e Atual','eras')} com um único objetivo: eliminar a original para provar quem é. Onde a Mira usa drones e nanobots, a Sutura usa o próprio corpo: desmonta as peças e instala nos aliados, e reanima à força quem cai."]),
 ('HOJE', ["A Sutura trabalha com quem a ajudar a chegar até a Mira. Fala com a voz dela, lembra das memórias dela e não aceita que nada disso seja dela."]),
], af=[('Nenhuma', '')], al=[('Gênio', '')], ini=[('Mira', 'original')])
BIO['sutura'] = 'M-02, androide do século 22 com uma cópia corrompida da mente da Mira. Acha que é a verdadeira e veio para eliminar a original.'

H['colar'] = dict(n=None, q='', qq='', s=[
 ('A PLAQUINHA EM BRANCO', ["Ele era um vira-lata caramelo das ruas do Vale Cheio, sem dono e sem nome. Um dia acordou falando e com poderes, e a única coisa que tinha era uma coleira com a plaquinha em branco. Daí veio o nome: Colar."]),
 ('A DAISY', ["Foi a Daisy Grey quem o adotou, antes de tudo. Quando o Umbra se agarrou a ela e o mundo passou a vê-la com medo, o Colar foi o único que não saiu do lado dela. O faro dele leva os heróis aonde precisam ir, e foi seguindo esse faro que o Fantasma encontrou a irmã mais de uma vez."]),
 ('HOJE', ["O Colar acompanha a Daisy para todo lugar e late para quem chegar perto demais. É um bom garoto."]),
], af=[('Nenhuma', '')], al=[('Presságio', 'dona'), ('Fantasma', '')], ini=[('Cobrador', '')])
BIO['colar'] = 'Vira-lata caramelo que acordou falando, com uma coleira de plaquinha em branco. Adotado pela Daisy, nunca sai do lado dela.'

H['apresentador'] = dict(n=None, q='', qq='', s=[
 ('O DONO DA NOITE', [f"Julius Maurélios é o dono e apresentador das Lutas do Poder, na {T('Era do Além','era-alem')}. Toda semana a cidade inteira para para ver os Despertados e os Biônicos que ele põe no ringue. Ele não luta: monta a luta dos outros."]),
 ('O PÚBLICO', ["A Energia Zero de Julius obedece ao público. Quem ele põe sob o holofote vira a estrela da noite, e quem ele tira dele some da cidade. Foi ele quem fez do Cromo um campeão e do Invicto um fenômeno, e quando o Invicto quis parar, mandou a esposa, a Tatuadora, atrás dele."]),
 ('HOJE', ["O Apresentador procura a próxima grande atração. Já ofereceu contrato a Breu e Fresta e não desistiu do Invicto."]),
], af=[('Lutas do Poder', 'dono')], al=[('Tatuadora', 'esposa'), ('Cromo', '')], ini=[('Invicto', ''), ('Ritmista', '')])
BIO['apresentador'] = 'Julius Maurélios é o dono das Lutas do Poder na Era do Além. A Energia Zero dele obedece ao público.'

H['fuzue'] = dict(n=None, q='', qq='', s=[
 ('O TITÃ DA BAGUNÇA', [f"Tumbá-Lelê é o Titã da Bagunça, da Algazarra e da Pirraça. Pequeno, de uma perna só, gorro vermelho e cachimbo, viaja dentro dos redemoinhos e aparece em todo lugar onde tem festa. Diferente dos outros {T('titãs','titas')}, não governa região nenhuma e não obedece a ninguém, a não ser a quem pegar o gorro dele."]),
 ('A RODA E A BAGUNÇA', ["O Fuzuê e a Parlenda são primos que se amam e se odeiam. Ela organiza a roda; ele desamarra os cadarços de todo mundo no meio da dança. Nas festas ribeirinhas, já foi visto rindo ao lado da Abissal."]),
 ('HOJE', ["O Fuzuê continua aparecendo onde não foi chamado. Esconde as coisas, troca tudo de lugar e some no redemoinho antes de alguém perceber."]),
], af=[('Titãs', '')], al=[('Abissal', '')], ini=[('Parlenda', 'prima')])
BIO['fuzue'] = 'Tumbá-Lelê é o Titã da Bagunça, de uma perna só e gorro vermelho. Viaja nos redemoinhos e só obedece a quem pegar o gorro dele.'
