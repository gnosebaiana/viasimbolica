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

BIBLIOTECA = [
    dict(slug='tetrabiblos', livros=[dict(n=1, titulo='Os fundamentos', capitulos=TETRA_I), dict(n=2, titulo='A astrologia do mundo', capitulos=13), dict(n=3, titulo='O nascimento: o que é inerente', capitulos=14), dict(n=4, titulo='O nascimento: o que vem de fora', capitulos=10)],
         titulo='Tetrabiblos', autor='Cláudio Ptolomeu', epoca='Século II', lingua='grego',
         nota='O tratado em quatro livros que dá à astrologia a sua forma clássica: os planetas, os signos, as idades do homem.'),
    dict(slug='astronomica', livros=[dict(n=k) for k in range(1, 6)], titulo='Astronomica', autor='Marco Manílio', epoca='Século I', lingua='latim',
         nota='O poema latino sobre o céu e os signos, um dos tratados de astrologia mais antigos que chegaram até nós.'),
    dict(slug='antologia', livros=[dict(n=k) for k in range(1, 10)], titulo='Antologia', autor='Vétio Valente', epoca='Século II', lingua='grego',
         nota='Os livros de um astrólogo nascido em Antioquia, com dezenas de mapas de pessoas reais lidos por inteiro.'),
    dict(slug='mathesis', livros=[dict(n=k) for k in range(1, 9)], titulo='Mathesis', autor='Fírmico Materno', epoca='Século IV', lingua='latim',
         nota='O grande manual latino da Antiguidade tardia, escrito por um romano que depois se converteu.'),
    dict(slug='sobre-os-juizos-dos-astros', livros=[dict(n=1, titulo='Texto único')], titulo='Sobre os juízos dos astros', autor='Santo Tomás de Aquino', epoca='Século XIII', lingua='latim',
         nota='A carta breve em que Santo Tomás diz o que é lícito e o que não é no uso da astrologia.'),
    dict(slug='christian-astrology', livros=[dict(n=1, titulo='O uso das efemérides, os signos e os planetas'), dict(n=2, titulo='As questões horárias'), dict(n=3, titulo='As natividades')], titulo='Christian Astrology', autor='William Lilly', epoca='1647', lingua='inglês',
         nota='O primeiro grande manual de astrologia escrito em inglês, referência da astrologia horária até hoje.'),
]

PRODUTOS = [
    dict(nome='Mapa Natal', frase='O céu do seu nascimento, num livro com o seu nome.', link='mapa-natal', destaque=True,
         texto='A leitura completa do seu mapa: os planetas, as casas, o temperamento, em linguagem da sua vida. É o trabalho principal da Via Simbólica.'),
    dict(nome='Sinastria', frase='O céu de vocês dois, num livro só.', link='sinastria', destaque=False, texto=''),
    dict(nome='Mapa Natal Infantil', frase='O céu do seu filho, num livro escrito para você.', link='mapa-infantil', destaque=False, texto=''),
    dict(nome='Escola LiterAstro', frase='Grandes romances, lidos para entender a vida.', link='escola', destaque=False, texto=''),
    dict(nome='Correspondências', frase='Uma carta por dia, no seu e-mail, às 18h. Gratuitas.', link='correspondencias', destaque=False, texto=''),
]
