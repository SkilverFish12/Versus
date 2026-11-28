# 2026-11-28: histórias escritas por Claude a pedido do Derec. Combatentes.
def T(txt, slug): return f'<a class="hs-termo" href="#mundo-{slug}">{txt}</a>'
H = {}; BIO = {}

H['sable'] = dict(n=None, q='', qq='', s=[
 ('PROJETO 34P2', [f"No planeta Vhlorqen, que os humanos chamam de Casulo, os Moluscos estão em guerra com os Aladas há oitenta anos pelo direito de encontrar o Titã da Verdade. Para essa guerra eles construíram robôs, e o Projeto 34P2 era um deles: magra, sem rosto, com quase dois metros e uma cauda com um espinho que drena tudo o que a vítima tem.",
   "Ela foi lançada no espaço dentro de uma cápsula, presa a um meteoro, com a missão de achar o titã antes dos Aladas."]),
 ('A FAZENDA E O GÊNIO', [f"O meteoro caiu na fazenda dos irmãos Sato. A robô saiu da cratera e atacou Sarah, e só recuou diante da BetterFly, que tinha vindo à Terra atrás do mesmo titã. Depois disso, quem encontrou a Sable foi o Gênio, que reaproveitou a máquina para os próprios planos. Nas mãos dele, ela invadiu {T('Machateret','machateret')} com a {T('Conspiração','conspiracao')} e drenou a energia do Dínamo e da BetterFly."]),
 ('HOJE', ["A Sable não luta com força. Envenena, corrói e espera. Ninguém percebe que está sendo drenado até que já é tarde."]),
], af=[('Conspiração', ''), ('Moluscos', 'robô de guerra')], al=[('Gênio', '')], ini=[('BetterFly', ''), ('Dínamo', ''), ('Cambiante', ''), ('Sonhadora', '')])
BIO['sable'] = 'Projeto 34P2, robô de guerra dos Moluscos, caiu na fazenda dos Sato dentro de um meteoro. Nas mãos do Gênio, invadiu Machateret com a Conspiração.'

H['johnny'] = dict(n=None, q='', qq='', s=[
 ('O CAÇADOR DA FAZENDA', ["Johnny Bellucci cresceu nos campos da fazenda da família, caçando com o pai desde os primeiros anos. Aprendeu a esperar horas pelo momento certo, a ler um rastro na lama e a nunca fazer barulho. De longe, da fazenda vizinha, um garoto chamado Gregory Thorpe o observava."]),
 ('A PURIFICAÇÃO', [f"Quando o irmão de Johnny foi vítima de criminosos da cidade, ele trocou os animais por gente. Pegou duas adagas e passou a seguir o rastro de quem já está ferido, chamando isso de purificação. Só se importa com os fins: ajudou até o Torre no plano de derrubar o prédio da {T('Corporação Chess','chess')}, e foi o ataque dele contra o Ignifrost que acabou ferindo a Mira."]),
 ('HOJE', ["O Predador caça sozinho nas bordas das cidades. É o maior inimigo do Espreitador, que ele considera a vergonha de qualquer caçador. Não age por justiça. Age por instinto."]),
], af=[('Nenhuma', '')], al=[('Torre', 'aliado de ocasião')], ini=[('Espreitador', 'maior inimigo'), ('Ignifrost', '')])
BIO['johnny'] = 'Johnny Bellucci cresceu caçando na fazenda da família e, depois de perder o irmão, passou a caçar criminosos. Ajudou o Torre contra a Chess e é o maior inimigo do Espreitador.'

H['magnus'] = dict(n=None, q='', qq='', s=[
 ('A EQUAÇÃO ZERO', [f"Magnus Bloodforge era o cientista mais brilhante da {T('Corporação Chess','chess')}. Com o amigo Osvaldo Lance, pai da Saltadora, criou a {T('Equação Zero','equacao-zero')} e descobriu o que os meteoritos podiam fazer. Os dois perceberam a tempo o que a Chess faria com isso e esconderam o último meteorito longe da corporação."]),
 ('O MONSTRO DE SANGUE', ["Magnus tinha uma doença rara no sangue. Osvaldo tentou curá-la e, sem querer, a transformou no Monstro de Sangue, uma força que toma o corpo de Magnus quando ele perde o controle. Magnus e o filho construíram juntos uma armadura para segurar o monstro, e ele a usa até hoje.",
   f"Na {T('Partida de Xadrez','partida-xadrez')}, Magnus enfrentou o Xinit e pagou um preço que nunca conta. Depois disso, se isolou."]),
 ('HOJE', ["O bilionário, gênio e filantropo é a pessoa mais sozinha de qualquer sala em que entra. Constrói coisas incríveis para proteger quem ama. Não fala sobre o filho. Nunca fale sobre o filho."]),
], af=[('Corporação Chess', 'ex-cientista')], al=[('Saltadora', ''), ('Luminares', '')], ini=[('Gato Xadrez', '')])
BIO['magnus'] = 'Magnus Bloodforge criou a Equação Zero com Osvaldo Lance e escondeu o último meteorito da Chess. A doença dele virou o Monstro de Sangue, que ele segura com uma armadura.'

H['dinamo'] = dict(n=None, q='', qq='', s=[
 ('O GAROTO DA TOMADA', [f"Randal Fernandes levou um choque de um poste caído numa noite de tempestade, e em vez de cair, acendeu. A {T('Energia Zero','energia-zero')} dele despertou ali: o corpo gera e guarda eletricidade como uma bateria viva. Randal tenta bancar o descolado, mas na hora da briga estufa o peito e mostra um senso de justiça que faz qualquer um confiar nele."]),
 ('O LÍDER DOS LUMINARES', [f"Randal fundou os {T('Luminares','luminares')}, a maior equipe de heróis que existe. Parou o Âncora tantas vezes que virou o arqui-inimigo dele, salvou a BetterFly quando ela chegou à Terra, treinou o Cambiante e ganhou no Assobio o parceiro de todas as horas. Foi noivo de Tânya Lance.",
   f"Em {T('Machateret','machateret')}, durante o {T('Cerco da Conspiração','cerco')}, ele teve o Carvão na mão e, em vez de derrotá-lo, pediu perdão. Foi isso que trouxe o Carvão para o lado dos heróis."]),
 ('HOJE', ["O Dínamo comanda os Luminares e aparece onde ninguém mais dá conta. Quando ele chega, as luzes da cidade piscam."]),
], af=[('Luminares', 'líder')], al=[('Assobio', 'parceiro'), ('Cambiante', 'aprendiz'), ('BetterFly', ''), ('Carvão', '')], ini=[('Âncora', 'arqui-inimigo'), ('Escala', ''), ('Sable', '')])
BIO['dinamo'] = 'Randal Fernandes lidera os Luminares. Parou o Âncora tantas vezes que virou o arqui-inimigo dele, treinou o Cambiante e trouxe o Carvão para o lado dos heróis.'

H['reator'] = dict(n=None, q='', qq='', s=[
 ('O CAVALO', ["Nicolas Henshaw foi o Cavalo, a peça mais poderosa da Corporação Chess, com um meteorito cravado no peito no lugar do coração. Ria durante o combate porque era o único jeito de continuar em pé."]),
 ('A RECONSTRUÇÃO', [f"Na {T('Palavra do Caos','palavra-caos')}, o Maligno e o Agente do Caos foram buscar o que tinha sobrado do Cavalo. O Maligno ligou a dor de Nicolas à própria, o Agente do Caos riu por cima, e o meteorito do peito virou um reator instável, que acumula energia até não caber mais e então explode."]),
 ('HOJE', ["O Reator Morto não ri como antes. Não sente como antes. Só carrega e descarrega, e os irmãos dele, Vanessa e Jason, ainda não sabem se aquilo é o Nicolas."]),
], af=[('Palavra do Caos', '')], al=[('Maligno', ''), ('Agente do Caos', '')], ini=[('Luminares', '')])
BIO['reator'] = 'Nicolas Henshaw, o Cavalo, reconstruído pelo Maligno e pelo Agente do Caos na Palavra do Caos. O meteorito do peito virou um reator que carrega até explodir.'

H['vespera'] = dict(n=None, q='', qq='', s=[
 ('A ALFAIATE', ["Wendy Rossi foi alfaiate de dia e ladra de obras de arte à noite durante quarenta anos. Os mesmos fios de aço que usava para costurar ternos finos abriam fechaduras, desarmavam alarmes e prendiam quem chegasse perto demais. Nunca foi pega."]),
 ('O COLAR', ["Wendy se aposentou para cuidar da irmã, que só se mantém viva graças a um raro colar de Energia Zero. Mas um ex-parceiro vendeu o nome dela para a pessoa errada, e o Golpista roubou o colar por esporte. Agora, com artrite nos dedos e a irmã piorando, Wendy voltou a trabalhar."]),
 ('HOJE', ["A Véspera caça o Golpista pelo submundo, resolvendo cada problema do único jeito que sempre funcionou: pessoalmente. Não corre. Não grita. Só espera a abertura certa e fecha o espaço."]),
], af=[('Nenhuma', '')], al=[('Contrabandista', 'fornecedora')], ini=[('Golpista', '')])
BIO['vespera'] = 'Wendy Rossi foi alfaiate e ladra de arte por quarenta anos. Voltou à ativa porque o Golpista roubou o colar que mantém a irmã dela viva.'

H['agentecaos'] = dict(n=None, q='', qq='', s=[
 ('A MENTIRA DA ORDEM', ["Adam Vulk passou a juventude afundado em pobreza e miséria e chegou cedo a uma conclusão: a ordem é uma mentira, e quando tudo desaba o humano aparece como realmente é, livre. Começou como o Risonho, um criminoso que ria enquanto as coisas queimavam, e foi a silhueta que a pequena Emily Lin viu na noite do incêndio."]),
 ('OS SORRIDENTES', [f"Adam virou pregador da própria ideia, criou o culto dos Sorridentes e atacou o {T('Vale Cheio','vale-cheio')}, mas foi derrotado. Deixou o culto nas mãos de Ninguém e voltou com poderes: faz os outros rirem com ele até perderem o controle. Na {T('Palavra do Caos','palavra-caos')}, deu nome aos robôs do Gênio e reconstruiu o Cavalo como Reator Morto, ao lado do Maligno."]),
 ('HOJE', ["O Agente do Caos está em todo lugar onde algo vai dar errado. A Ceifadora procura por ele há anos. Ele sabe, e acha isso muito engraçado."]),
], af=[('Sorridentes', 'fundador'), ('Palavra do Caos', '')], al=[('Ninguém', ''), ('Maligno', '')], ini=[('Ceifadora', ''), ('Sirene', '')])
BIO['agentecaos'] = 'Adam Vulk, o antigo Risonho, criou o culto dos Sorridentes e voltou com poderes para fazer os outros rirem com ele. Na Palavra do Caos, reconstruiu o Cavalo como Reator Morto.'

H['kazan'] = dict(n=None, q='', qq='', s=[
 ('O TITÃ DA FÚRIA', [f"Khazan-Koré é o Titã da Fúria, do Fogo e da Conquista, um dragão criado pelo {T('Ponto Zero','ponto-zero')} junto com Vale e Tharen. Na {T('Era Antiga','era-antiga')}, governava as terras áridas, que os humanos chamaram de Inferno de Kazan, e queria que o mundo inteiro se curvasse a ele."]),
 ('A GUERRA DOS TITÃS', [f"Kazan lutou três dias seguidos contra o {T('Guardião','guardiao')} e só recuou quando {T('Tharen','tharen')} desceu dos céus. Depois aliou-se ao Maligno para tomar as terras de {T('Vale','vale')}, mas cada um planejava trair o outro, e os dois perderam pela própria ganância. Desde o {T('Acordo','acordo-kazan')}, dorme sob as terras áridas.",
   "Quando ele se mexe, até as montanhas tremem. Foi assim que a mina do Carvão desabou."]),
 ('HOJE', [f"Na {T('Era Dourada e Atual','eras')}, Kazan virou lenda. Mas o fogo que ainda rompe o chão do Inferno de Kazan mostra que ele só está esperando."]),
], af=[('Titãs', 'trindade antiga')], al=[('Maligno', 'ex-aliado')], ini=[('Guardião', ''), ('Vale', ''), ('Tharen', '')])
BIO['kazan'] = 'Khazan-Koré é o Titã da Fúria, um dragão criado pelo Ponto Zero. Lutou três dias contra o Guardião e aliou-se ao Maligno contra Vale, e os dois perderam pela própria ganância.'

H['ritmista'] = dict(n=None, q='', qq='', s=[
 ('O DANÇARINO DE RUA', [f"Orion Salles dançava nas ruas de 2143, na {T('Era do Além','era-alem')}, onde os Biônicos o superavam com facilidade nas batalhas de dança. Ele nunca pôde ser um deles, porque o corpo rejeitava qualquer implante. Treinava mais que todo mundo e perdia mesmo assim."]),
 ('O COMPASSO', ["Numa batalha de dança, a Energia Zero de Orion despertou e fez o próprio corpo vibrar no compasso certo: cada passo vira força, e cada golpe é parte de uma coreografia. Foi ele quem ajudou o Invicto a sobreviver à primeira luta nas Lutas do Poder e, mais tarde, quem resgatou a mãe dele, enfrentando a Tatuadora no caminho. Nos sonhos, conversa com a Sonhadora, que vive no Onírico."]),
 ('HOJE', ["O Ritmista comanda as noites da Balada, onde quem pisa no holofote entra no compasso dele. Para Orion, toda luta é uma dança, e ele não perde o ritmo."]),
], af=[('Nenhuma', '')], al=[('Invicto', ''), ('Sonhadora', '')], ini=[('Tatuadora', ''), ('Apresentador', '')])
BIO['ritmista'] = 'Orion Salles dançava nas ruas de 2143 e perdia para os Biônicos, até a Energia Zero pôr o corpo dele no compasso. Ajudou o Invicto a sobreviver às Lutas do Poder.'

H['maleavel'] = dict(n=None, q='', qq='', s=[
 ('O ASSALTO', ["Ícaro Duarte era um criminoso iniciante, descoberto no meio do primeiro assalto a banco. Foi baleado, mas as balas bateram no corpo dele e caíram, como se ele fosse de borracha. Saiu correndo, esticou o braço por cima de três carros de polícia e percebeu que podia se esticar à vontade."]),
 ('OURO E CONFUSÃO', [f"Com um traje cômico improvisado, Ícaro tentou roubar o ouro das minas das terras áridas e foi parado pelo Cobrador, numa confusão que acordou {T('Kazan','kazan')} e derrubou a mina do Carvão. Mais tarde, a BetterFly e o Assobio o prenderam em Gale Point, mas ele sempre dá um jeito maleável de escapar."]),
 ('HOJE', ["O Maleável continua tentando o grande golpe da vida dele. Ainda não deu certo."]),
], af=[('Nenhuma', '')], al=[('Âncora', '')], ini=[('Cobrador', ''), ('BetterFly', ''), ('Assobio', '')])
BIO['maleavel'] = 'Ícaro Duarte descobriu num assalto que balas não o machucam e que ele estica. Tentou roubar o ouro das terras áridas e acabou acordando Kazan.'

H['tharen'] = dict(n=None, q='', qq='', s=[
 ('O PRIMEIRO TROVÃO', [f"Tharaun-Veyr é o primeiro trovão que caiu sobre o mundo, o Titã do Céu, da Liberdade e da Imprudência, criado pelo {T('Ponto Zero','ponto-zero')} junto com Vale e Kazan. Dorme nas nuvens mais altas e só desce quando o céu fica pesado demais: um gigante de nuvem escura atravessado por relâmpagos."]),
 ('A TEMPESTADE', [f"Foi Tharen quem expulsou {T('Kazan','kazan')} depois de três dias de luta contra o {T('Guardião','guardiao')}, e quem ajudou a selar o Maligno sob as terras de {T('Vale','vale')}. Ele não escolhe lados. Quer um mundo livre e simples, e as tempestades dele já levaram fazendas inteiras, como a da família Thorpe."]),
 ('HOJE', ["Tharen dorme nas nuvens de Frigoz. Antes de cada golpe vem a luz, e quem vê a luz sabe que o estrondo vai chegar."]),
], af=[('Titãs', 'trindade antiga')], al=[('Vale', ''), ('Parlenda', '')], ini=[('Kazan', ''), ('Maligno', '')])
BIO['tharen'] = 'Tharaun-Veyr é o primeiro trovão e o Titã do Céu. Expulsou Kazan depois da luta contra o Guardião e ajudou a selar o Maligno sob as terras de Vale.'

H['cobrador'] = dict(n=None, q='', qq='', s=[
 ('O COBRADOR PACIENTE', ["Otávio Lemos era o cobrador mais paciente do centro. Nunca levantou a voz e nunca esqueceu um centavo. Quando a Energia Zero o encontrou, descobriu que podia cobrar qualquer coisa que alguém devesse, inclusive o que não era dinheiro: força, sorte, tempo."]),
 ('AS DÍVIDAS', [f"Foi atrás do ouro das terras áridas e parou o Maleável no meio do roubo, pouco antes de Kazan acordar. No {T('Acerto de Contas','acerto-contas')}, cobrou tanto do Assobio que ele nunca mais foi o mesmo. Junto com o Âncora e a Contrabandista, comanda boa parte do crime organizado do {T('submundo','submundo')}."]),
 ('HOJE', ["Depois da queda da Chess, o Cobrador domina em segredo o mercado do Umbra, e a Juíza já está no rastro dele. Ninguém lembra de ter pedido, mas todo mundo acaba pagando."]),
], af=[('Crime organizado', '')], al=[('Âncora', ''), ('Contrabandista', '')], ini=[('Assobio', ''), ('Juíza', ''), ('Maleável', '')])
BIO['cobrador'] = 'Otávio Lemos cobra qualquer dívida, até as que não são de dinheiro. Traumatizou o Assobio no Acerto de Contas e domina em segredo o mercado do Umbra.'

H['eclipse'] = dict(n=None, q='', qq='', s=[
 ('O VAGÃO', [f"Cláudio Ferraz e Débora Lins eram dois desconhecidos no mesmo vagão do metrô, na {T('Era do Além','era-alem')}. Ele voltava de um turno longo; ela ia para uma entrevista de emprego. A cidade era a mesma que parava toda semana para ver as Lutas do Poder de Julius Maurélios."]),
 ('A SOMBRA ÚNICA', ["Uma onda de Energia Zero apagou a cidade inteira. Quando a luz voltou, os dois tinham uma sombra só. Cláudio virou Breu, a escuridão que engole, e Débora virou Fresta, a sombra fina que escapa por qualquer abertura. Se um se machuca, o outro sangra."]),
 ('HOJE', ["Breu e Fresta nunca tinham se visto antes e agora são obrigados a se conhecer, porque estão ligados para sempre. O Apresentador já ofereceu uma vaga nas Lutas do Poder para os dois. Eles ainda estão pensando."]),
], af=[('Nenhuma', '')], al=[('Um ao outro', '')], ini=[('Apresentador', '')])
BIO['eclipse'] = 'Cláudio Ferraz e Débora Lins eram desconhecidos num vagão do metrô na Era do Além. Uma onda de Energia Zero deu aos dois uma sombra só.'

H['espreitador'] = dict(n=None, q='', qq='', s=[
 ('A FAZENDA THORPE', [f"Gregory Thorpe era um fazendeiro da família de Reginald Thorpe, o Bigorna. Perdeu os animais, as plantações e a família para as tempestades e inundações de {T('Tharen','tharen')}. Enquanto pagava o preço, via de longe a fazenda dos Bellucci, que nunca parecia sofrer."]),
 ('O MATADOR', [f"Gregory começou a caçar para sobreviver e logo passou a usar a mira para matar pessoas por dinheiro, sempre das maneiras mais sujas e covardes. Ficou conhecido no {T('submundo','submundo')} como o Espreitador, o mercenário que atira de longe e nunca aparece."]),
 ('HOJE', ["O Espreitador trabalha para quem pagar mais. É o maior inimigo do Predador e a vergonha da família Thorpe."]),
], af=[('Submundo', 'mercenário')], al=[('Quem pagar', '')], ini=[('Predador', 'maior inimigo'), ('Bigorna', 'família')])
BIO['espreitador'] = 'Gregory Thorpe perdeu tudo para as tempestades e virou um matador de aluguel covarde. É o maior inimigo do Predador e a vergonha da família Thorpe.'

H['semelhante'] = dict(n=None, q='', qq='', s=[
 ('A CIDADE GRANDE DEMAIS', [f"Matheus Fernandes vive na {T('Era do Além','era-alem')} e é descendente de William Grey, o Fantasma. Cresceu ouvindo as histórias do bisavô vigilante e numa cidade grande demais, onde os pedidos de socorro chegavam todos ao mesmo tempo."]),
 ('EM TODO LUGAR', [f"Matheus desejou tanto estar em todos os lugares que a {T('Energia Zero','energia-zero')} o atendeu: ele se multiplica em cópias de si mesmo, e cada uma corre para um lado. Foi ele o garoto que se clonou no meio da {T('Guerra de Cinésia','cinesia')}, numa das viagens mais estranhas da sua vida."]),
 ('HOJE', ["O Semelhante é um dos heróis mais conhecidos do seu tempo. Herdou do Fantasma a vontade de ajudar sem pedir nada em troca."]),
], af=[('Heróis da Era do Além', '')], al=[('Fantasma', 'antepassado')], ini=[('Cromo', '')])
BIO['semelhante'] = 'Matheus Fernandes, descendente do Fantasma na Era do Além, desejou estar em todos os lugares e passou a se multiplicar em cópias.'

H['fundadora'] = dict(n=None, q='', qq='', s=[
 ('A MENTE DE ALENYA', [f"Alenya chegou ao reino de {T('Vale','vale')} vinda de outro tempo, com uma máquina quebrada e muita coisa para ensinar. Fundou a {T('Ordem dos Protetores','protetores')} para impedir que os humanos brincassem de deuses e teve um filho, Kael, com {T('Horacto','horacto')}."]),
 ('F.U.N.D.A.D.O.R.A.', [f"No fim da {T('Era Antiga','era-antiga')}, quando nem a tecnologia do futuro conseguia mais estender a vida de Alenya, ela usou o pedaço da máquina do tempo que tinha ficado com ela como coração de uma mente digital com todas as suas memórias. Nasceu a F.U.N.D.A.D.O.R.A., presa num corpo de engrenagens feito para durar, que guarda o tempo como quem guarda moedas."]),
 ('HOJE', [f"A Fundadora lembra de tudo o que Alenya viveu, de Horacto aos {T('titãs','titas')}, mas calcula antes de sentir. Luta ao lado do filho, o {T('Guardião','guardiao')}, quando ele acorda, e vigia a nave escondida onde está o que sobrou da máquina do tempo."]),
], af=[('Ordem dos Protetores', 'fundadora')], al=[('Guardião', 'filho'), ('Mira', ''), ('Vale', '')], ini=[('Horacto', '')])
BIO['fundadora'] = 'A mente digital de Alenya, fundadora dos Protetores e mãe do Guardião, presa num corpo de engrenagens movido pelo que sobrou da máquina do tempo.'

H['profanacao'] = dict(n=None, q='', qq='', s=[
 ('O TITÃ FEITO À FORÇA', [f"Uma Alada e um Molusco cansaram da guerra pelo Titã da Verdade e resolveram criar o próprio titã. Juntaram à força o DNA dos dois povos, e do casulo nasceu uma criatura que nenhum dos dois quis reconhecer. Deram a ela o nome de Vhel-Gtora, metade de cada língua, e nunca mais o disseram em voz alta."]),
 ('O CASULO', [f"Tratada como um erro, a criatura nunca eclodiu e ficou guardada por décadas, porque Aladas e Moluscos temiam o que sairia dali. Na {T('Invasão','invasao')}, o casulo foi trazido à Terra e se rompeu."]),
 ('HOJE', ["O que saiu é gigante, disforme, poderoso e não obedece a ninguém. A BetterFly e o Forasteiro são os únicos que sabem de onde ela veio, e nenhum dos dois quer falar sobre isso."]),
], af=[('Nenhuma', '')], al=[('Nenhum', '')], ini=[('BetterFly', ''), ('Forasteiro', ''), ('Axioma', '')])
BIO['profanacao'] = 'Vhel-Gtora, o titã criado à força com o DNA de Aladas e Moluscos. Ficou num casulo por décadas e se rompeu na Invasão.'

H['cromo'] = dict(n=None, q='', qq='', s=[
 ('O CAMPEÃO BIÔNICO', [f"Dante Kovac foi o campeão Biônico das Lutas do Poder na {T('Era do Além','era-alem')}. Tinha trocado braço, olhos e pernas por peças melhores, e ninguém aguentava mais de um round contra ele. O Apresentador o chamava de \"o futuro do esporte\"."]),
 ('A DERROTA', ["Até que um garoto sem dons e sem implantes entrou no ringue e o derrubou: Nathan Bennett, o Invicto. Dante nunca aceitou. Desde então troca mais uma parte do corpo a cada derrota, e cada peça nova aprende com os próprios tiros."]),
 ('HOJE', ["O Cromo é o contrário exato do Invicto: acredita que o corpo é só uma peça a mais. Já tem mais metal do que carne, e só pensa na revanche."]),
], af=[('Lutas do Poder', 'ex-campeão')], al=[('Apresentador', ''), ('Tatuadora', '')], ini=[('Invicto', 'rival'), ('Ritmista', '')])
BIO['cromo'] = 'Dante Kovac foi o campeão Biônico das Lutas do Poder até perder para o Invicto. Desde então troca uma parte do corpo a cada derrota.'

H['pescador'] = dict(n=None, q='', qq='', s=[
 ('O ARPOEIRO', [f"Silas Grindell foi arpoeiro do navio do Almirante Reginald Thorpe na {T('Era Secreta','era-secreta')}. Estava a bordo na noite em que o navio atacou uma trupe pirata e uma menina de dois anos foi levada dos pais: a Azeitona. Silas nunca esqueceu aquela noite, nem o mar subindo sem vento."]),
 ('O CAÇADOR DE MONSTROS', ["Depois de deixar a marinha, Silas virou caçador de monstros marinhos. Descobriu que o mar que respondia à Azeitona tinha dono, a Abissal, e decidiu que a cabeça da titã seria o maior troféu da vida dele. Quem ele fisga fica preso ao cabo, e nenhuma presa até hoje escapou do anzol."]),
 ('HOJE', ["O Pescador navega atrás da Abissal com um arpão baleeiro e uma âncora de navio. A Azeitona o considera o último resto do navio que a tirou dos pais."]),
], af=[('Marinha', 'ex-arpoeiro')], al=[('Bigorna', 'ex-almirante')], ini=[('Abissal', 'presa'), ('Capitã Azeitona', '')])
BIO['pescador'] = 'Silas Grindell foi arpoeiro do navio do Almirante na Era Secreta e estava lá na noite que mudou a vida da Azeitona. Hoje caça a Abissal.'

H['coveiro'] = dict(n=None, q='', qq='', s=[
 ('A COVA', [f"Ezra Holloway era um pistoleiro do Velho Oeste, na {T('Era Secreta','era-secreta')}, que nunca perdia um duelo. Uma gangue, cansada de perder, o enterrou vivo numa cova rasa fora da cidade. Ezra acordou no escuro, com terra na boca, e a Energia Zero despertou ali: ele saiu da cova com a pá numa mão e o revólver na outra."]),
 ('OS CONTRATOS', ["Desde então tira a medida do caixão do adversário antes de cada duelo e só aceita contratos contra os maiores: xerifes, guarda-costas, gente que não cai. O Andarilho cruzou com ele numa cidade da fronteira, e nenhum dos dois conta o que aconteceu ali."]),
 ('HOJE', ["O Coveiro ainda cava as próprias covas, uma para cada contrato. Diz que quanto maior o adversário, mais caprichado fica o serviço."]),
], af=[('Nenhuma', '')], al=[('Quem pagar', '')], ini=[('Andarilho', '')])
BIO['coveiro'] = 'Ezra Holloway, pistoleiro do Velho Oeste, foi enterrado vivo por uma gangue e saiu da cova com poderes. Só aceita contratos contra os maiores.'

H['selvagem'] = dict(n=None, q='', qq='', s=[
 ('AS RINHAS', [f"Dorian Kask chefiava rinhas e contrabando de animais exóticos no {T('Vale Cheio','vale-cheio')}. Ganhava dinheiro com o sofrimento das feras e nunca tinha chegado perto de uma jaula."]),
 ('NO MEIO DAS FERAS', [f"Quando os sócios o largaram no meio das feras para ficar com o negócio, a {T('Energia Zero','energia-zero')} de Dorian despertou: ele saiu de lá virando todas elas, com asas de dragão, garras de lobisomem e tentáculos de Kraken. As feras que viraram parte dele têm fome, e quanto mais ele espera, mais elas tomam o corpo."]),
 ('HOJE', [f"No {T('Protocolo Zero','protocolo-zero')}, o Selvagem é o argumento do Gênio para a cidade: é isso que um Despertado vira. O Fantasma e os vigilantes tentam provar o contrário."]),
], af=[('Crime do Vale Cheio', '')], al=[('Gênio', 'uso de ocasião')], ini=[('Fantasma', ''), ('Cambiante', '')])
BIO['selvagem'] = 'Dorian Kask chefiava rinhas de animais no Vale Cheio até ser largado entre as feras e virar todas elas. No Protocolo Zero, é o argumento do Gênio.'
