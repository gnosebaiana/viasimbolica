# Dados fixos do portal: o céu (planetas, signos, casas, aspectos), as cartas, as aulas,
# a biblioteca e os produtos. O texto dos verbetes fica em conteudo/*.md.

VS = '\ufe0e'  # força o glifo em texto, nunca em emoji

PLANETAS = [  # ordem caldaica, da Lua a Saturno
    dict(slug='lua', nome='Lua', titulo='A Lua', glifo='☽', verbo='recebe', infinitivo='receber',
         faculdade='Senso comum', elemento='Água', seita='Noturna', casa_alegria=3,
         idade='Do nascimento aos 4 anos', dia='Segunda-feira', latim='dies Lunae', natureza='Luminar'),
    dict(slug='mercurio', nome='Mercúrio', titulo='Mercúrio', glifo='☿', verbo='liga', infinitivo='ligar',
         faculdade='Cogitativa', elemento='Terra', seita='Acompanha a hora', casa_alegria=1,
         idade='Dos 4 aos 14 anos', dia='Quarta-feira', latim='dies Mercurii', natureza='Comum'),
    dict(slug='venus', nome='Vênus', titulo='Vênus', glifo='♀', verbo='une', infinitivo='unir',
         faculdade='Apetite concupiscível', elemento='Terra, temperada', seita='Noturna', casa_alegria=5,
         idade='Dos 14 aos 22 anos', dia='Sexta-feira', latim='dies Veneris', natureza='Benéfica menor'),
    dict(slug='sol', nome='Sol', titulo='O Sol', glifo='☉', verbo='ordena', infinitivo='ordenar',
         faculdade='Vontade', elemento='Fogo', seita='Diurno', casa_alegria=9,
         idade='Dos 22 aos 41 anos', dia='Domingo', latim='dies Solis', natureza='Luminar'),
    dict(slug='marte', nome='Marte', titulo='Marte', glifo='♂', verbo='corta', infinitivo='cortar',
         faculdade='Apetite irascível', elemento='Fogo', seita='Noturno', casa_alegria=6,
         idade='Dos 41 aos 56 anos', dia='Terça-feira', latim='dies Martis', natureza='Maléfico menor'),
    dict(slug='jupiter', nome='Júpiter', titulo='Júpiter', glifo='♃', verbo='expande', infinitivo='expandir',
         faculdade='Intelecto agente', elemento='Ar', seita='Diurno', casa_alegria=11,
         idade='Dos 56 aos 68 anos', dia='Quinta-feira', latim='dies Iovis', natureza='Benéfico maior'),
    dict(slug='saturno', nome='Saturno', titulo='Saturno', glifo='♄', verbo='limita', infinitivo='limitar',
         faculdade='Intelecto paciente', elemento='Terra', seita='Diurno', casa_alegria=12,
         idade='Dos 68 anos em diante', dia='Sábado', latim='dies Saturni', natureza='Maléfico maior'),
]

SIGNOS = [
    dict(slug='aries', nome='Áries', glifo='♈', elemento='Fogo', modo='Cardinal', estacao='Começo da primavera', regente='marte', estacao_curta='primavera'),
    dict(slug='touro', nome='Touro', glifo='♉', elemento='Terra', modo='Fixo', estacao='Meio da primavera', regente='venus', estacao_curta='primavera'),
    dict(slug='gemeos', nome='Gêmeos', glifo='♊', elemento='Ar', modo='Mutável', estacao='Fim da primavera', regente='mercurio', estacao_curta='primavera'),
    dict(slug='cancer', nome='Câncer', glifo='♋', elemento='Água', modo='Cardinal', estacao='Começo do verão', regente='lua', estacao_curta='verão'),
    dict(slug='leao', nome='Leão', glifo='♌', elemento='Fogo', modo='Fixo', estacao='Meio do verão', regente='sol', estacao_curta='verão'),
    dict(slug='virgem', nome='Virgem', glifo='♍', elemento='Terra', modo='Mutável', estacao='Fim do verão', regente='mercurio', estacao_curta='verão'),
    dict(slug='libra', nome='Libra', glifo='♎', elemento='Ar', modo='Cardinal', estacao='Começo do outono', regente='venus', estacao_curta='outono'),
    dict(slug='escorpiao', nome='Escorpião', glifo='♏', elemento='Água', modo='Fixo', estacao='Meio do outono', regente='marte', estacao_curta='outono'),
    dict(slug='sagitario', nome='Sagitário', glifo='♐', elemento='Fogo', modo='Mutável', estacao='Fim do outono', regente='jupiter', estacao_curta='outono'),
    dict(slug='capricornio', nome='Capricórnio', glifo='♑', elemento='Terra', modo='Cardinal', estacao='Começo do inverno', regente='saturno', estacao_curta='inverno'),
    dict(slug='aquario', nome='Aquário', glifo='♒', elemento='Ar', modo='Fixo', estacao='Meio do inverno', regente='saturno', estacao_curta='inverno'),
    dict(slug='peixes', nome='Peixes', glifo='♓', elemento='Água', modo='Mutável', estacao='Fim do inverno', regente='jupiter', estacao_curta='inverno'),
]

# Dignidades essenciais: D domicílio, E exaltação, X exílio, Q queda (índice do signo de 0 a 11)
DIGNIDADES = {
    'sol':      {4: 'D', 0: 'E', 10: 'X', 6: 'Q'},
    'lua':      {3: 'D', 1: 'E', 9: 'X', 7: 'Q'},
    'mercurio': {2: 'D', 5: 'D', 8: 'X', 11: 'X'},
    'venus':    {1: 'D', 6: 'D', 11: 'E', 0: 'X', 7: 'X', 5: 'Q'},
    'marte':    {0: 'D', 7: 'D', 9: 'E', 6: 'X', 1: 'X', 3: 'Q'},
    'jupiter':  {8: 'D', 11: 'D', 3: 'E', 2: 'X', 5: 'X', 9: 'Q'},
    'saturno':  {9: 'D', 10: 'D', 6: 'E', 3: 'X', 4: 'X', 0: 'Q'},
}
EXALTACAO = {'sol': 0, 'lua': 1, 'mercurio': 5, 'venus': 11, 'marte': 9, 'jupiter': 3, 'saturno': 6}
QUEDA = {'sol': 6, 'lua': 7, 'mercurio': 11, 'venus': 5, 'marte': 3, 'jupiter': 9, 'saturno': 0}

ROMANOS = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII']
CASAS = [  # resumo curto de cada casa, para os índices
    dict(n=1, campo='A chegada ao mundo', resumo='A chegada ao mundo: a presença, o corpo, a natureza com que se nasce.'),
    dict(n=2, campo='O que é meu', resumo='O que é meu: os bens, o sustento, o mundo tomado pelas mãos.'),
    dict(n=3, campo='O nome das coisas', resumo='O nome das coisas: a fala, os irmãos, os vizinhos, as primeiras letras.'),
    dict(n=4, campo='O mundo familiar', resumo='O mundo familiar: a casa, o pai, a terra, as raízes.'),
    dict(n=5, campo='A criação', resumo='Os filhos, o prazer, a criação.'),
    dict(n=6, campo='A pequena obrigação', resumo='O trabalho de todo dia, os serviços, as doenças.'),
    dict(n=7, campo='O outro', resumo='O outro: o casamento, os sócios, os adversários declarados.'),
    dict(n=8, campo='O que é dos outros', resumo='A morte, os bens dos outros, o que se perde.'),
    dict(n=9, campo='O longe', resumo='A fé, os estudos, as viagens longas.'),
    dict(n=10, campo='O lugar no mundo', resumo='O ofício, a honra, o lugar no mundo.'),
    dict(n=11, campo='Os amigos', resumo='Os amigos, as esperanças, os apoios.'),
    dict(n=12, campo='As provações', resumo='As provações, o isolamento, os inimigos ocultos.'),
]

ASPECTOS = [
    dict(slug='conjuncao', nome='Conjunção', glifo='☌', graus='0°', natureza='Depende dos planetas que se juntam'),
    dict(slug='sextil', nome='Sextil', glifo='⚹', graus='60°', natureza='Da natureza de Vênus'),
    dict(slug='quadratura', nome='Quadratura', glifo='□', graus='90°', natureza='Da natureza de Marte'),
    dict(slug='trigono', nome='Trígono', glifo='△', graus='120°', natureza='Da natureza de Júpiter'),
    dict(slug='oposicao', nome='Oposição', glifo='☍', graus='180°', natureza='Da natureza de Saturno'),
]

# As Correspondências (Notion › Via Simbólica › Cartas diárias). Só o título e a primeira frase;
# a carta inteira chega por e-mail. A nº 5 já estava publicada na página antiga e fica inteira.
CARTAS = [
    dict(n=1, slug='por-que-falar-em-cartas', titulo='Por que falar em cartas',
         trecho='Malgrado seja esta a minha primeira carta publicada, discurso todos os dias para o leitor que agora me lê.'),
    dict(n=2, slug='radiografia-da-alma-de-um-filho-que-nao-nasceu', titulo='Radiografia da alma de um filho que não nasceu',
         trecho='No início do ano passado, descobri que seria pai pela primeira vez.'),
    dict(n=3, slug='da-confusao-generalizada', titulo='Da confusão generalizada',
         trecho='O leitor já se perguntou por que, nos dias que correm, se fala tanto em “saúde mental”?'),
    dict(n=4, slug='pela-cristianizacao-da-astrologia', titulo='Pela cristianização da astrologia',
         trecho='O calendário que você segue, a direção em que a sua igreja foi construída e a estrela que levou os Magos até Belém supõem, todos, um céu que fala.'),
    dict(n=5, slug='sete-planetas-sete-faculdades', titulo='Sete planetas, sete faculdades', inteira=True,
         trecho='Quero mostrar por que é importante falar de astrologia mesmo a quem nunca pensou em ter o seu mapa lido.'),
    dict(n=6, slug='sol-ascendente-e-propensao-natural', titulo='Sol, Ascendente e Propensão Natural',
         trecho='Há no homem aquilo com que ele nasce e aquilo que ele alcança.'),
    dict(n=7, slug='quem-e-voce', titulo='Quem é você?',
         trecho='Ouço com frequência, nas consultas, alguém dizer que tem um problema de autoestima.'),
]

# Vídeos do canal youtube.com/@aviasimbolica (seleção; o Guiga faz a curadoria)
AULAS = [
    dict(id='KkZspA64U9I', slug='apresentacao-da-via-simbolica', titulo='Astrologia, literatura, psicologia, filosofia e mais: apresentação da Via Simbólica', duracao='19 min', tipo='Vídeo',
         texto='O que é a Via Simbólica, de que ela trata e por que a astrologia, a literatura, a psicologia e a filosofia andam juntas aqui.',
         ver=[('sobre/', 'Sobre a Via Simbólica'), ('enciclopedia/', 'A enciclopédia')]),
    dict(id='hcsidI84nvY', slug='o-ascendente', titulo='Entenda o significado do Ascendente na astrologia tradicional em 11 minutos', duracao='11 min', tipo='Vídeo',
         texto='O Ascendente: o que ele é no mapa natal e como a astrologia tradicional o lê.',
         ver=[('enciclopedia/casas/casa-1/', 'A Casa I'), ('enciclopedia/planetas/sol/', 'O Sol')]),
    dict(id='rRLTjiowoLQ', slug='conheca-o-seu-mapa-natal', titulo='Conheça o seu mapa natal e deixe de ser essa piada de mau gosto', duracao='18 min', tipo='Vídeo',
         texto='Por que vale a pena conhecer o próprio mapa natal, e o que ele pode e o que não pode dizer sobre você.',
         ver=[('enciclopedia/planetas/', 'Os sete planetas'), ('a-casa/', 'O Mapa Natal')]),
    dict(id='wKYzRjfu95M', slug='saturno-em-leao', titulo='Saturno em Leão: o que pensar? Como lidar? (Exemplo da Casa IV)', duracao='18 min', tipo='Vídeo',
         texto='Uma posição lida de ponta a ponta: Saturno no signo de Leão, com o exemplo da Casa IV.',
         ver=[('enciclopedia/planetas/saturno/', 'Saturno'), ('enciclopedia/signos/leao/', 'Leão'), ('enciclopedia/casas/casa-4/', 'A Casa IV')]),
    dict(id='r33FM1jEjzA', slug='a-cruz-de-seis-pontas', titulo='Aprenda a pensar todas as áreas da vida com a cruz de seis pontas', duracao='21 min', tipo='Vídeo',
         texto='Um esquema para pensar as áreas da vida em conjunto, casa por casa.',
         ver=[('enciclopedia/casas/', 'As doze casas')]),
    dict(id='NoZP9LEy6yU', slug='terceira-via-009-a-psicologia-das-12-casas', titulo='Terceira Via nº 9: A Psicologia das 12 Casas', duracao='42 min', tipo='Ao vivo',
         texto='Programa ao vivo sobre as doze casas lidas como camadas da personalidade.',
         ver=[('enciclopedia/casas/', 'As doze casas')]),
    dict(id='hxmifc-_auI', slug='terceira-via-008-escorpiao-e-a-femme-fatale', titulo='Terceira Via nº 8: Escorpião e as faces da femme fatale', duracao='1 h 30 min', tipo='Ao vivo',
         texto='Programa ao vivo sobre o signo de Escorpião e a figura da femme fatale.',
         ver=[('enciclopedia/signos/escorpiao/', 'Escorpião'), ('enciclopedia/planetas/venus/', 'Vênus')]),
    dict(id='8iF-yK_6-q8', slug='terceira-via-007-astrologia-e-a-morte', titulo='Terceira Via nº 7: Astrologia e a morte', duracao='1 h 39 min', tipo='Ao vivo',
         texto='Programa ao vivo sobre o que a astrologia diz da morte.',
         ver=[('enciclopedia/casas/casa-8/', 'A Casa VIII'), ('enciclopedia/planetas/saturno/', 'Saturno')]),
    dict(id='sA44K-YPpAQ', slug='terceira-via-006-astrologia-e-relacionamentos', titulo='Terceira Via nº 6: Astrologia e relacionamentos', duracao='1 h 38 min', tipo='Ao vivo',
         texto='Programa ao vivo sobre os relacionamentos no mapa.',
         ver=[('enciclopedia/casas/casa-7/', 'A Casa VII'), ('enciclopedia/planetas/venus/', 'Vênus')]),
    dict(id='pcOOtoBweDM', slug='terceira-via-005-astropsicologia', titulo='Terceira Via nº 5: É possível uma astropsicologia?', duracao='1 h 55 min', tipo='Ao vivo',
         texto='Programa ao vivo sobre a relação entre a astrologia e a psicologia.',
         ver=[('enciclopedia/planetas/', 'As sete forças')]),
]

# Biblioteca: cada obra se divide em livros; cada livro, quando já se conhece o sumário, em capítulos.
# Os títulos dos livros do Tetrabiblos são descritivos, não do original; os dos capítulos do Livro I seguem a divisão usual.
TETRA_I = ['Introdução', 'Que o conhecimento pela astronomia é possível, e até onde', 'Que ele é também proveitoso',
           'Da potência dos planetas', 'Dos planetas benéficos e maléficos', 'Dos planetas masculinos e femininos',
           'Dos planetas diurnos e noturnos', 'Da potência das fases em relação ao Sol', 'Da potência das estrelas fixas',
           'Do efeito das estações e dos quatro ângulos', 'Dos signos solsticiais, equinociais, sólidos e bicorpóreos',
           'Dos signos masculinos e femininos', 'Dos aspectos entre os signos', 'Dos signos que mandam e dos que obedecem',
           'Dos signos que se veem e dos de igual potência', 'Dos signos disjuntos', 'Das casas de cada planeta',
           'Das triplicidades', 'Das exaltações', 'Da disposição dos termos', 'Dos termos segundo os caldeus',
           'Dos lugares e dos graus', 'Das faces, dos carros e semelhantes', 'Das aplicações, das separações e das outras potências']

TETRA_II = ['Introdução', 'Das características dos habitantes dos climas gerais', 'Das afinidades entre as regiões, as triplicidades e os astros',
            'Do método das predições particulares', 'Do exame das regiões atingidas', 'Do tempo dos acontecimentos preditos', 'Do gênero dos atingidos',
            'Da qualidade do acontecimento predito', 'Das cores dos eclipses, dos cometas e semelhantes', 'Da lua nova do ano',
            'Da natureza dos signos, parte por parte, e do seu efeito sobre o tempo', 'Do exame do tempo em particular', 'Do significado dos sinais do ar']
TETRA_III = ['Introdução', 'Do grau do horóscopo', 'Da divisão da ciência dos nascimentos', 'Dos pais', 'Dos irmãos', 'Do masculino e do feminino', 'Dos gêmeos',
             'Dos monstros', 'Das crianças que não se criam', 'Da duração da vida', 'Da forma e do temperamento do corpo', 'Das lesões e das doenças do corpo',
             'Da qualidade da alma', 'Das doenças da alma']
TETRA_IV = ['Introdução', 'Da fortuna material', 'Da fortuna da dignidade', 'Da qualidade da ação', 'Do casamento', 'Dos filhos', 'Dos amigos e dos inimigos',
            'Das viagens ao estrangeiro', 'Da qualidade da morte', 'Da divisão dos tempos']

BIBLIOTECA = [
    dict(slug='tetrabiblos', livros=[
            dict(n=1, titulo='Os fundamentos', capitulos=TETRA_I,
                 resumo='As duas ciências do céu, a possibilidade e o proveito da astrologia, a potência dos planetas pelas quatro **qualidades**, as classes dos **signos**, os **aspectos**, os **domicílios**, as triplicidades, as **exaltações** e os termos.'),
            dict(n=2, titulo='A astrologia do mundo', capitulos=TETRA_II,
                 resumo='O caráter dos povos pelas regiões e pelos signos, os eclipses e o que eles anunciam, a lua nova do ano e os sinais do tempo.'),
            dict(n=3, titulo='O nascimento: o que é inerente', capitulos=TETRA_III,
                 resumo='O que está no nascido desde o começo: o grau do horóscopo, os pais, os irmãos, a duração da vida, a forma e o **temperamento** do corpo, a qualidade da alma.'),
            dict(n=4, titulo='O nascimento: o que vem de fora', capitulos=TETRA_IV,
                 resumo='O que vem ao nascido de fora: a fortuna, a dignidade, o ofício, o casamento, os filhos, os amigos e os inimigos, as viagens, a morte e as **idades do homem**.')],
         titulo='Tetrabiblos', autor='Cláudio Ptolomeu', autor_slug='ptolomeu', epoca='Século II', lingua='grego',
         nota='O tratado em quatro livros que dá à astrologia a sua forma clássica: os planetas, os signos, as idades do homem.'),
    dict(slug='astronomica', livros=[
            dict(n=1, resumo='O mundo e a esfera: a origem do universo, as constelações, os círculos do céu, os cometas.'),
            dict(n=2, resumo='Os **signos**: as suas naturezas e classes, os **aspectos** entre eles e os doze lugares do círculo, que a tradição chamará de **casas**.'),
            dict(n=3, resumo='Os lotes da sorte, o cálculo do signo que nasce no horizonte e a duração da vida.'),
            dict(n=4, resumo='O caráter dos que nascem em cada signo, os decanos e a geografia do zodíaco.'),
            dict(n=5, resumo='As constelações de fora do zodíaco que nascem junto com os signos, e o caráter dos que nascem com elas.')],
         titulo='Astronomica', autor='Marco Manílio', autor_slug='manilio', epoca='Século I', lingua='latim',
         nota='O poema latino sobre o céu e os signos, um dos tratados de astrologia mais antigos que chegaram até nós.'),
    dict(slug='antologia', livros=[dict(n=k) for k in range(1, 10)], titulo='Antologia', autor='Vétio Valente', autor_slug='vetio-valente', epoca='Século II', lingua='grego',
         nota='Os livros de um astrólogo nascido em Antioquia, com mais de cem mapas de pessoas reais tomados como exemplo.'),
    dict(slug='mathesis', livros=[dict(n=k) for k in range(1, 9)], titulo='Mathesis', autor='Fírmico Materno', autor_slug='firmico-materno', epoca='Século IV', lingua='latim',
         nota='O grande manual latino da Antiguidade tardia, escrito por um romano que depois se converteu.'),
    dict(slug='sobre-os-juizos-dos-astros', livros=[dict(n=1, titulo='Texto único', resumo='A carta inteira, em que Santo Tomás responde se é lícito usar os juízos dos astros, e até onde.')],
         titulo='Sobre os juízos dos astros', autor='Santo Tomás de Aquino', autor_slug='tomas-de-aquino', epoca='Século XIII', lingua='latim',
         nota='A carta breve em que Santo Tomás diz o que é lícito e o que não é no uso da astrologia.'),
    dict(slug='christian-astrology', livros=[
            dict(n=1, titulo='O uso das efemérides, os signos e os planetas', resumo='Como usar as efemérides e levantar o mapa; a natureza das doze **casas**, dos **planetas** e dos **signos**.'),
            dict(n=2, titulo='As questões horárias', resumo='O juízo das perguntas pelo mapa do momento em que são feitas, casa por casa, com dezenas de exemplos julgados pelo próprio Lilly.'),
            dict(n=3, titulo='As natividades', resumo='Os nascimentos: a correção da hora, o juízo das matérias da vida, casa por casa, e as direções que marcam os tempos.')],
         titulo='Christian Astrology', autor='William Lilly', autor_slug='william-lilly', epoca='1647', lingua='inglês',
         nota='O primeiro grande manual de astrologia escrito em inglês, referência da astrologia horária até hoje.'),
]

PRODUTOS = [
    dict(nome='Mapa Natal', frase='O céu do seu nascimento, num livro com o seu nome.', link='mapa-natal', destaque=True,
         texto='A leitura completa do seu mapa: os planetas, as casas, o temperamento, em linguagem da sua vida. É o trabalho principal da Via Simbólica.'),
    dict(nome='Sinastria', frase='O céu de vocês dois, num livro só.', link='sinastria', destaque=False,
         texto='Os dois mapas lidos juntos: como cada um ama, o que um desperta no outro e onde a relação pede trabalho. Sai num livro em PDF, como o Mapa Natal.'),
    dict(nome='Mapa Natal Infantil', frase='O céu do seu filho, num livro escrito para você.', link='mapa-infantil', destaque=False,
         texto='O mapa de uma criança de até 12 anos, escrito para os pais: o temperamento, as forças e os cuidados de cada idade, sem diagnóstico e sem rótulo.'),
    dict(nome='Escola LiterAstro', frase='Grandes romances, lidos para entender a vida.', link='escola', destaque=False,
         texto='Grandes romances lidos juntos, ao vivo, pela internet, com a astrologia como chave. Inscrições em janeiro de 2027, com A Morte de Ivan Ilitch, de Tolstói.'),
    dict(nome='Correspondências', frase='Uma carta por dia, no seu e-mail, às 18h. Gratuitas.', link='correspondencias', destaque=False,
         texto='Cartas sobre astrologia, literatura e a vida, escritas todos os dias. Você pode responder a cada uma, e a conversa continua.'),
]

# Autores da biblioteca, em ordem cronológica ('ano' só serve para ordenar a linha do tempo).
# A biografia longa, quando houver, fica em conteudo/autores/<slug>.md; sem ela, a página é esqueleto.
# 'nomes' são as formas com que o autor aparece no texto dos verbetes (para achar onde é citado).
AUTORES = [
    dict(slug='manilio', nome='Marco Manílio', curto='Manílio', datas='Século I', ano=10, lugar='Roma', lingua='latim',
         nomes=['Manílio'], figura='velho-de-perfil',
         resumo='Poeta latino do tempo de Augusto e Tibério. A sua Astronomica é um dos tratados de astrologia mais antigos que chegaram até nós.'),
    dict(slug='ptolomeu', nome='Cláudio Ptolomeu', curto='Ptolomeu', datas='c. 100–c. 170', ano=100, lugar='Alexandria', lingua='grego',
         nomes=['Ptolomeu'], figura='velho-de-perfil',
         resumo='Astrônomo e geógrafo de Alexandria. Escreveu o Almagesto, sobre o movimento dos astros, e o Tetrabiblos, sobre o que eles significam.'),
    dict(slug='vetio-valente', nome='Vétio Valente', curto='Vétio Valente', datas='120–c. 175', ano=120, lugar='Antioquia e Alexandria', lingua='grego',
         nomes=['Vétio Valente', 'Valente'], figura='velho-de-perfil',
         resumo='Astrólogo nascido em Antioquia, que ensinou em Alexandria. A sua Antologia traz dezenas de mapas de pessoas reais, lidos por inteiro.'),
    dict(slug='firmico-materno', nome='Júlio Fírmico Materno', curto='Fírmico Materno', datas='Século IV', ano=335, lugar='Sicília', lingua='latim',
         nomes=['Fírmico Materno', 'Fírmico'], figura='velho-de-perfil',
         resumo='Advogado siciliano que escreveu a Mathesis, o grande manual latino de astrologia, e depois, convertido ao cristianismo, um livro contra os cultos pagãos.'),
    dict(slug='tomas-de-aquino', nome='Santo Tomás de Aquino', curto='Santo Tomás', datas='1225–1274', ano=1225, lugar='Itália e Paris', lingua='latim',
         nomes=['Santo Tomás', 'Tomás de Aquino'], figura='sao-jeronimo',
         resumo='Frade dominicano e Doutor da Igreja. Tratou da influência dos astros na Suma Teológica e numa carta breve sobre o que é lícito no uso da astrologia.'),
    dict(slug='william-lilly', nome='William Lilly', curto='Lilly', datas='1602–1681', ano=1602, lugar='Inglaterra', lingua='inglês',
         nomes=['William Lilly', 'Lilly'], figura='velho-de-perfil',
         resumo='Astrólogo inglês do século XVII. O seu Christian Astrology, de 1647, foi o primeiro grande manual de astrologia escrito em inglês.'),
]

# Glossário: os termos da enciclopédia. A definição e o texto ficam em conteudo/glossario/<slug>.md
# (sem o arquivo, o termo aparece como esqueleto). 'tambem': outras formas do termo no texto (o negrito
# que bate com uma delas vira link). 'veja': termos vizinhos. 'ambiguo': palavra comum demais para ser
# procurada no texto corrido; só conta quando está em negrito. 'obra': (obra, livro) da biblioteca.
GRUPOS = ['As quatro partes', 'O mapa', 'Os planetas', 'A condição', 'Os signos', 'As casas', 'A alma']
GLOSSARIO = [
    # as quatro partes
    dict(slug='planeta', termo='Planeta', grupo='As quatro partes', tambem=['planetas', 'sete planetas'], veja=['faculdade', 'natureza', 'seita'], ambiguo=True),
    dict(slug='signo', termo='Signo', grupo='As quatro partes', tambem=['signos', 'doze signos'], veja=['elemento', 'modo', 'regente'], ambiguo=True),
    dict(slug='casa', termo='Casa', grupo='As quatro partes', tambem=['casas', 'doze casas'], veja=['cuspide', 'regente', 'camada'], ambiguo=True),
    dict(slug='aspecto', termo='Aspecto', grupo='As quatro partes', tambem=['aspectos', 'cinco aspectos'], veja=['planeta'], ambiguo=True),
    # o mapa
    dict(slug='mapa-natal', termo='Mapa natal', grupo='O mapa', tambem=['mapas natais'], veja=['ascendente', 'casa', 'angulo']),
    dict(slug='angulo', termo='Ângulo', grupo='O mapa', tambem=['ângulos', 'quatro ângulos'], veja=['ascendente', 'fundo-do-ceu', 'descendente', 'meio-do-ceu', 'angular']),
    dict(slug='ascendente', termo='Ascendente', grupo='O mapa', tambem=['ascendentes'], veja=['angulo', 'descendente', 'regente', 'mapa-natal']),
    dict(slug='descendente', termo='Descendente', grupo='O mapa', tambem=[], veja=['angulo', 'ascendente']),
    dict(slug='meio-do-ceu', termo='Meio do Céu', grupo='O mapa', tambem=['meio-do-céu'], veja=['angulo', 'fundo-do-ceu']),
    dict(slug='fundo-do-ceu', termo='Fundo do Céu', grupo='O mapa', tambem=['fundo-do-céu'], veja=['angulo', 'meio-do-ceu', 'casas-de-sintese']),
    dict(slug='cuspide', termo='Cúspide', grupo='O mapa', tambem=['cúspides'], veja=['casa', 'regente', 'significador']),
    # os planetas
    dict(slug='luminares', termo='Luminares', grupo='Os planetas', tambem=['luminar', 'luminários', 'duas luzes'], veja=['seita', 'alegria']),
    dict(slug='beneficos', termo='Benéficos', grupo='Os planetas', tambem=['benéfico', 'benéfica', 'grande benéfico', 'benéfico maior', 'benéfica menor'], veja=['maleficos', 'alegria']),
    dict(slug='maleficos', termo='Maléficos', grupo='Os planetas', tambem=['maléfico', 'maléfica', 'grande maléfico', 'maléfico maior', 'maléfico menor'], veja=['beneficos', 'dignidade']),
    dict(slug='seita', termo='Seita', grupo='Os planetas', tambem=['diurno', 'diurna', 'noturno', 'noturna', 'forças do dia', 'forças da noite'], veja=['luminares', 'planeta']),
    dict(slug='idades', termo='Idades do homem', grupo='Os planetas', tambem=['sete idades', 'idades planetárias'], veja=['planeta', 'camada'], obra=('tetrabiblos', 4)),
    dict(slug='natureza', termo='Natureza', grupo='Os planetas', tambem=[], veja=['modo', 'condicao', 'planeta'], ambiguo=True),
    # a condição
    dict(slug='condicao', termo='Condição', grupo='A condição', tambem=[], veja=['natureza', 'modo', 'dignidade'], ambiguo=True),
    dict(slug='dignidade', termo='Dignidade', grupo='A condição', tambem=['dignidades', 'dignidade essencial', 'dignidades essenciais'], veja=['domicilio', 'exaltacao', 'exilio', 'queda', 'peregrino']),
    dict(slug='domicilio', termo='Domicílio', grupo='A condição', tambem=['domicílios', 'regência'], veja=['exilio', 'regente', 'dignidade']),
    dict(slug='exaltacao', termo='Exaltação', grupo='A condição', tambem=['exaltações', 'exaltado', 'exaltada', 'se exalta'], veja=['queda', 'dignidade']),
    dict(slug='exilio', termo='Exílio', grupo='A condição', tambem=['detrimento', 'em exílio'], veja=['domicilio', 'dignidade']),
    dict(slug='queda', termo='Queda', grupo='A condição', tambem=['em queda'], veja=['exaltacao', 'dignidade'], ambiguo=True),
    dict(slug='peregrino', termo='Peregrino', grupo='A condição', tambem=['peregrina', 'peregrinos'], veja=['dignidade', 'condicao']),
    dict(slug='regente', termo='Regente', grupo='A condição', tambem=['regentes', 'senhor do signo', 'senhora do signo', 'senhor da casa', 'regente da casa', 'senhor do ascendente', 'regente do ascendente'], veja=['domicilio', 'significador', 'cuspide']),
    dict(slug='significador', termo='Significador', grupo='A condição', tambem=['significadores'], veja=['regente', 'cuspide', 'condicao']),
    # os signos
    dict(slug='elemento', termo='Elemento', grupo='Os signos', tambem=['elementos', 'quatro elementos'], veja=['fogo', 'terra', 'ar', 'agua', 'qualidades'], ambiguo=True),
    dict(slug='fogo', termo='Fogo', grupo='Os signos', tambem=['signos de fogo'], veja=['quente', 'seco', 'elemento'], ambiguo=True),
    dict(slug='terra', termo='Terra', grupo='Os signos', tambem=['signos de terra'], veja=['frio', 'seco', 'elemento'], ambiguo=True),
    dict(slug='ar', termo='Ar', grupo='Os signos', tambem=['signos de ar'], veja=['quente', 'umido', 'elemento'], ambiguo=True),
    dict(slug='agua', termo='Água', grupo='Os signos', tambem=['signos de água'], veja=['frio', 'umido', 'elemento'], ambiguo=True),
    dict(slug='modo', termo='Modo', grupo='Os signos', tambem=['modos', 'três modos'], veja=['cardinal', 'fixo', 'mutavel', 'natureza'], ambiguo=True),
    dict(slug='cardinal', termo='Cardinal', grupo='Os signos', tambem=['cardinais'], veja=['fixo', 'mutavel', 'angular']),
    dict(slug='fixo', termo='Fixo', grupo='Os signos', tambem=['fixa', 'fixos', 'fixas'], veja=['cardinal', 'mutavel'], ambiguo=True),
    dict(slug='mutavel', termo='Mutável', grupo='Os signos', tambem=['mutáveis'], veja=['cardinal', 'fixo']),
    dict(slug='qualidades', termo='Qualidades', grupo='Os signos', tambem=['quatro qualidades', 'qualidade'], veja=['quente', 'frio', 'seco', 'umido', 'elemento'], ambiguo=True),
    dict(slug='quente', termo='Quente', grupo='Os signos', tambem=['quentes', 'quentura'], veja=['frio', 'qualidades'], ambiguo=True),
    dict(slug='frio', termo='Frio', grupo='Os signos', tambem=['fria', 'frios', 'frias', 'frieza'], veja=['quente', 'qualidades'], ambiguo=True),
    dict(slug='seco', termo='Seco', grupo='Os signos', tambem=['seca', 'secas', 'secos', 'secura'], veja=['umido', 'qualidades'], ambiguo=True),
    dict(slug='umido', termo='Úmido', grupo='Os signos', tambem=['úmida', 'úmidas', 'úmidos', 'umidade'], veja=['seco', 'qualidades'], ambiguo=True),
    dict(slug='temperamento', termo='Temperamento', grupo='Os signos', tambem=['temperamentos', 'colérico', 'sanguíneo', 'melancólico', 'fleumático'], veja=['qualidades', 'elemento']),
    # as casas
    dict(slug='angular', termo='Angular', grupo='As casas', tambem=['angulares', 'casa angular', 'casas angulares'], veja=['angulo', 'sucedente', 'cadente']),
    dict(slug='sucedente', termo='Sucedente', grupo='As casas', tambem=['sucedentes'], veja=['angular', 'cadente']),
    dict(slug='cadente', termo='Cadente', grupo='As casas', tambem=['cadentes'], veja=['angular', 'sucedente']),
    dict(slug='alegria', termo='Alegria', grupo='As casas', tambem=['alegrias', 'júbilo'], veja=['luminares', 'beneficos', 'maleficos'], ambiguo=True),
    dict(slug='signo-afim', termo='Signo afim', grupo='As casas', tambem=['signos afins'], veja=['casa', 'signo']),
    dict(slug='camada', termo='Camada da personalidade', grupo='As casas', tambem=['camada', 'camadas', 'camadas da personalidade'], veja=['casas-de-sintese', 'idades', 'casa']),
    dict(slug='casas-de-sintese', termo='Casas de síntese', grupo='As casas', tambem=['casa de síntese', 'síntese pessoal', 'síntese social', 'síntese transcendental'], veja=['camada', 'fundo-do-ceu']),
    # a alma
    dict(slug='potencia', termo='Potência e ato', grupo='A alma', tambem=['potência', 'potências', 'ato', 'em potência', 'em ato'], veja=['faculdade', 'habito'], ambiguo=True),
    dict(slug='habito', termo='Hábito', grupo='A alma', tambem=['hábitos'], veja=['potencia', 'faculdade'], ambiguo=True),
    dict(slug='faculdade', termo='Faculdade', grupo='A alma', tambem=['faculdades', 'potências da alma'], veja=['planeta', 'senso-comum', 'vontade'], ambiguo=True),
    dict(slug='senso-comum', termo='Senso comum', grupo='A alma', tambem=['sentido comum'], veja=['faculdade', 'cogitativa']),
    dict(slug='cogitativa', termo='Cogitativa', grupo='A alma', tambem=['estimativa', 'razão particular'], veja=['senso-comum', 'intelecto-agente']),
    dict(slug='apetite-concupiscivel', termo='Apetite concupiscível', grupo='A alma', tambem=['concupiscível'], veja=['apetite-irascivel', 'vontade']),
    dict(slug='vontade', termo='Vontade', grupo='A alma', tambem=[], veja=['apetite-irascivel', 'faculdade'], ambiguo=True),
    dict(slug='apetite-irascivel', termo='Apetite irascível', grupo='A alma', tambem=['irascível'], veja=['apetite-concupiscivel', 'vontade']),
    dict(slug='intelecto-agente', termo='Intelecto agente', grupo='A alma', tambem=[], veja=['intelecto-paciente', 'cogitativa']),
    dict(slug='intelecto-paciente', termo='Intelecto paciente', grupo='A alma', tambem=[], veja=['intelecto-agente']),
    # da Comunidade LiterAstro (dez/2026)
    dict(slug='nodos', termo='Nodos', grupo='O mapa', tambem=['nodo', 'nodo norte', 'nodo sul', 'cabeça do dragão', 'cauda do dragão', 'nodos lunares'], veja=['luminares', 'aspecto']),
    dict(slug='retrogradacao', termo='Retrogradação', grupo='A condição', tambem=['retrógrado', 'retrógrada', 'retrógrados', 'retrógradas', 'retrogradação'], veja=['condicao', 'dignidade']),
    dict(slug='estrelas-fixas', termo='Estrelas fixas', grupo='O mapa', tambem=['estrela fixa', 'estrelas reais', 'estrela real'], veja=['planeta', 'aspecto']),
    dict(slug='combustao', termo='Combustão', grupo='A condição', tambem=['combusto', 'combusta', 'combustos', 'combustas'], veja=['condicao', 'luminares']),
    dict(slug='dominante', termo='Dominante', grupo='O mapa', tambem=['planeta dominante', 'a dominante'], veja=['regente', 'dignidade'], ambiguo=True),
    dict(slug='recepcao', termo='Recepção', grupo='A condição', tambem=['recepções', 'recebe', 'recebido'], veja=['domicilio', 'regente'], ambiguo=True),
    dict(slug='casas-derivadas', termo='Casas derivadas', grupo='As casas', tambem=['casa derivada'], veja=['casa', 'significador']),
    dict(slug='planetas-modernos', termo='Planetas modernos', grupo='Os planetas', tambem=['Urano', 'Netuno', 'Plutão'], veja=['planeta']),
    dict(slug='melotesia', termo='Melotesia', grupo='Os signos', tambem=['signos e partes do corpo'], veja=['signo']),
    dict(slug='precessao', termo='Precessão dos equinócios', grupo='O mapa', tambem=['precessão'], veja=['estrelas-fixas', 'signo']),
    dict(slug='firmamento', termo='Firmamento', grupo='O mapa', tambem=[], veja=['estrelas-fixas']),
    dict(slug='sentidos-externos', termo='Sentidos externos', grupo='A alma', tambem=['sentido externo', 'cinco sentidos'], veja=['senso-comum', 'faculdade']),
    # das cartas pessoais (dez/2026)
    dict(slug='participacao', termo='Participação', grupo='A alma', tambem=['participar'], veja=[]),
    # das lives e Correspondências (dez/2026)
    dict(slug='mentalidade', termo='Mentalidade', grupo='A alma', tambem=['mentalidade tradicional', 'mentalidade moderna'], veja=[]),
    dict(slug='propensao-natural', termo='Propensão natural', grupo='A alma', tambem=['propensão'], veja=[]),
    dict(slug='retorno-de-saturno', termo='Retorno de Saturno', grupo='Os planetas', tambem=['revolução de Saturno'], veja=[]),
    # do lote 12 Casas e LiterAstro (dez/2026)
    dict(slug='corpo-alma-e-espirito', termo='Corpo, alma e espírito', grupo='A alma', tambem=['parte vegetal', 'parte animal', 'parte espiritual', 'vida vegetativa', 'vida sensitiva', 'vida racional', 'parte vegetativa', 'parte sensitiva', 'parte racional'], veja=[]),
    dict(slug='memoria', termo='Memória', grupo='A alma', tambem=['depósito de imagens'], veja=[]),
    dict(slug='imaginacao', termo='Imaginação', grupo='A alma', tambem=['imaginário', 'formação do imaginário', 'imaginar'], veja=[]),
    dict(slug='vicio', termo='Vício', grupo='A alma', tambem=['vícios', 'mecanismo do vício', 'hábito contrário à natureza'], veja=[]),
    dict(slug='virtude', termo='Virtude', grupo='A alma', tambem=['virtudes', 'bons hábitos'], veja=[]),
    dict(slug='psicologia-da-responsabilidade', termo='Psicologia da responsabilidade', grupo='A alma', tambem=['causa psicológica', 'forças psíquicas'], veja=[]),
    dict(slug='psique', termo='Psique', grupo='A alma', tambem=['consciência sensitiva'], veja=[]),
    dict(slug='substancia', termo='Substância', grupo='As casas', tambem=['substâncias'], veja=[]),
    dict(slug='consciencia', termo='Consciência', grupo='A alma', tambem=['sindérese'], veja=[]),
    dict(slug='figura', termo='Figura', grupo='A alma', tambem=['figura da coisa', 'contorno'], veja=[]),
    dict(slug='emotividade', termo='Emotividade', grupo='A alma', tambem=['emotivo', 'não emotivo', 'tipo emotivo'], veja=[]),
    dict(slug='atividade', termo='Atividade', grupo='A alma', tambem=['ativo', 'não ativo', 'tipo ativo'], veja=[]),
    dict(slug='tipo-planetario', termo='Tipo planetário', grupo='Os planetas', tambem=['tipos planetários', 'os sete tipos', 'tipo lunar', 'tipo mercurial', 'tipo venusino', 'tipo solar', 'tipo marcial', 'tipo jupiteriano', 'tipo saturnino'], veja=[]),
    dict(slug='caracterologia', termo='Caracterologia', grupo='A alma', tambem=['caracterológico', 'os oito tipos', 'tipos caracterológicos'], veja=[]),
    dict(slug='carater', termo='Caráter', grupo='A alma', tambem=['personalidade pura', 'forma pura da personalidade'], veja=[]),
    # do MPA 2 (dez/2026)
    dict(slug='analogia', termo='Analogia', grupo='Os signos', tambem=['analogias', 'analógico', 'nexo analógico'], veja=[]),
    dict(slug='longitude', termo='Longitude', grupo='O mapa', tambem=['longitude celeste', 'longitude eclíptica'], veja=[]),
    dict(slug='latitude', termo='Latitude', grupo='O mapa', tambem=['latitude celeste', 'latitude eclíptica'], veja=[]),
    dict(slug='mundo-sublunar', termo='Mundo sublunar', grupo='Os planetas', tambem=['sublunar', 'esfera sublunar'], veja=[]),
    dict(slug='horizonte', termo='Horizonte', grupo='O mapa', tambem=['linha do horizonte', 'debaixo da terra', 'abaixo do horizonte', 'acima do horizonte'], veja=[]),
    dict(slug='dispositor', termo='Dispositor', grupo='A condição', tambem=['dispositores', 'disposto por'], veja=[]),
    # do MPA 1 (dez/2026)
    dict(slug='polissignificabilidade', termo='Polissignificabilidade', grupo='Os signos', tambem=['polissignificabilidade do símbolo'], veja=[]),
    dict(slug='polissimbolizabilidade', termo='Polissimbolizabilidade', grupo='Os planetas', tambem=['polissimbolizabilidade dos simbolizados'], veja=[]),
    dict(slug='gradatividade', termo='Gradatividade', grupo='Os signos', tambem=['gradatividade do símbolo'], veja=[]),
    dict(slug='qualidade-sensivel', termo='Qualidade sensível', grupo='A alma', tambem=['qualidades sensíveis'], veja=[]),
    dict(slug='ecliptica', termo='Eclíptica', grupo='O mapa', tambem=['eclíptico'], veja=[]),
    dict(slug='ponto-vernal', termo='Ponto vernal', grupo='O mapa', tambem=['ponto de Áries'], veja=[]),
    dict(slug='ordem-caldaica', termo='Ordem caldaica', grupo='Os planetas', tambem=['sete céus', 'esferas planetárias', 'ordem dos planetas'], veja=[]),
    dict(slug='sistema-de-casas', termo='Sistema de casas', grupo='O mapa', tambem=['Placidus', 'Regiomontanus', 'casas inteiras'], veja=[]),
    dict(slug='movimento-primario', termo='Movimento primário', grupo='O mapa', tambem=['movimento secundário', 'movimento diurno', 'separação'], veja=[]),
    dict(slug='tema-do-mundo', termo='Tema do mundo', grupo='O mapa', tambem=['thema mundi', 'mapa do mundo'], veja=[]),
    dict(slug='delineacao', termo='Delineação', grupo='O mapa', tambem=['delinear', 'juízo do mapa'], veja=[]),
    dict(slug='dignidade-essencial', termo='Dignidade essencial', grupo='A condição', tambem=['debilidade essencial', 'dignidades essenciais', 'planeta bem dignificado', 'planeta mal dignificado'], veja=[]),
    dict(slug='triplicidade', termo='Triplicidade', grupo='A condição', tambem=['regente da triplicidade', 'dignidade por triplicidade'], veja=[]),
    dict(slug='dignidade-acidental', termo='Dignidade acidental', grupo='A condição', tambem=['debilidade acidental', 'dignidades acidentais', 'poder de ação'], veja=[]),
    dict(slug='cazimi', termo='Cazimi', grupo='A condição', tambem=['no coração do Sol'], veja=[]),
    dict(slug='orientalidade', termo='Oriental e ocidental', grupo='A condição', tambem=['orientalidade', 'ocidentalidade', 'planeta oriental', 'planeta ocidental'], veja=[]),
    dict(slug='velocidade', termo='Velocidade', grupo='A condição', tambem=['planeta rápido', 'planeta lento', 'movimento diário'], veja=[]),
    dict(slug='orbe', termo='Orbe', grupo='As quatro partes', tambem=['orbes', 'orbe do planeta'], veja=[]),
    dict(slug='aspecto-aplicativo', termo='Aspecto aplicativo', grupo='As quatro partes', tambem=['aplicação', 'aspecto separativo', 'separação', 'aspecto exato', 'perfeição do aspecto'], veja=[]),
    dict(slug='antiscio', termo='Antíscio', grupo='As quatro partes', tambem=['antíscios', 'antíscia', 'conjunção por antíscio', 'signo reflexo'], veja=[]),
    dict(slug='parte-da-fortuna', termo='Parte da Fortuna', grupo='O mapa', tambem=['Roda da Fortuna', 'Lote da Fortuna', 'partes árabes', 'parte dos filhos'], veja=[]),
    dict(slug='fases-da-lua', termo='Fases da Lua', grupo='Os planetas', tambem=['fase da Lua', 'Lua crescente', 'Lua cheia', 'Lua minguante', 'Lua nova'], veja=[]),
    dict(slug='senhor-da-natividade', termo='Senhor da natividade', grupo='A condição', tambem=['senhor do mapa'], veja=[]),
    dict(slug='motivacao-primaria', termo='Motivação primária', grupo='As casas', tambem=['motivações primárias'], veja=[]),
    # do Espelho de Vênus (dez/2026)
    dict(slug='equinocio', termo='Equinócio e solstício', grupo='Os signos', tambem=['equinócio', 'equinócios', 'solstício', 'solstícios', 'equinócio de primavera', 'equinócio de outono', 'solstício de verão', 'solstício de inverno'], veja=['cardinal', 'signo']),
    dict(slug='primariedade', termo='Primariedade e secundariedade', grupo='A alma', tambem=['primariedade', 'secundariedade', 'primário', 'secundário'], veja=['temperamento', 'fixo'], ambiguo=True),
]

# Outros nomes do mesmo termo, para a linha "Também se diz" e para a busca (os plurais ficam em 'tambem').
SINONIMOS = {
    'domicilio': ['regência'], 'exilio': ['detrimento'], 'alegria': ['júbilo'], 'regente': ['senhor'],
    'luminares': ['luminários', 'as duas luzes'], 'cogitativa': ['estimativa', 'razão particular'],
    'senso-comum': ['sentido comum'], 'apetite-concupiscivel': ['concupiscível'], 'apetite-irascivel': ['irascível'],
    'faculdade': ['potência da alma'], 'idades': ['sete idades'], 'camada': ['estágio da personalidade'],
}

# A faculdade de cada planeta, definida com o termo da filosofia tradicional (entra em "A natureza" dos cruzamentos).
FACULDADE_FRASE = {
    'lua': 'O **senso comum** é um sentido interno: reúne e processa o que os cinco sentidos externos recebem. Com a visão eu vejo; com o senso comum percebo que vejo.',
    'mercurio': 'A **cogitativa**, que também se chama razão particular, é a **potência** que julga o particular: esta coisa, aqui, agora, me serve ou me ameaça.',
    'venus': 'O **apetite concupiscível** é a **potência** que se inclina para o bem agradável: deseja-o quando falta e se alegra com ele quando o tem.',
    'sol': 'A **vontade** é o apetite que segue a razão: não deseja como os sentidos, decide, e por isso pode governar as outras forças.',
    'marte': 'O **apetite irascível** é a **potência** que se move para o bem árduo, aquele que custa, está longe ou tem obstáculos.',
    'jupiter': 'O **intelecto agente** é a luz da inteligência que tira das imagens o universal: diante de um gato, sabe que aquilo é um gato, e não um cachorro.',
    'saturno': 'O **intelecto paciente** é a parte da inteligência que recebe e guarda os conceitos; não a figura das coisas, mas o que elas são.',
}
# O elemento e o modo, ditos pela filosofia natural (entram em "O modo" dos cruzamentos).
ELEMENTO_FRASE = {
    'Fogo': 'o **fogo** é o elemento quente e seco: sai de si e altera a forma do outro, e por isso é a imagem da ação',
    'Terra': 'a **terra** é o elemento frio e seco: mantém-se coesa e guarda a forma, e por isso é a imagem do sustentar',
    'Ar': 'o **ar** é o elemento quente e úmido: expande-se sem alterar a forma daquilo por onde passa, e por isso é a imagem do que liga e relaciona',
    'Água': 'a **água** é o elemento frio e úmido: permanece em si, mas recebe o outro e muda de forma para recebê-lo, e por isso é a imagem do que sente e dissolve',
}
MODO_FRASE = {
    'Cardinal': 'o modo **cardinal** é o do começo da estação, que tem mais impulso de começar do que natureza de permanecer',
    'Fixo': 'o modo **fixo** é o do meio da estação, que mantém, sustenta e estabiliza',
    'Mutável': 'o modo **mutável** é o do fim da estação, que faz a passagem de uma a outra e se ajusta',
}
ORDINAL = ['primeira', 'segunda', 'terceira', 'quarta', 'quinta', 'sexta', 'sétima', 'oitava', 'nona', 'décima', 'décima primeira', 'décima segunda']

# Fundamentos: os textos de base que saíram do índice da Enciclopédia (21/12/2026), na ordem de leitura.
# Cada um fica em conteudo/fundamentos/<slug>.md (titulo, resumo, figura; seções com ##).
FUNDAMENTOS = ['simbolo', 'pensar', 'cosmos', 'ano', 'leitura', 'liberdade', 'psicologia', 'fe', 'artes']
