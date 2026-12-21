# Portal Via Simbólica · estado do trabalho (18/12/2026)

Pedido do Guiga: transformar o site principal num portal-acervo gratuito (enciclopédia, biblioteca de clássicos
em tradução própria, cartas, aulas, "a casa" com os produtos). Prévia primeiro; nada vai ao ar sem ele aprovar.
Ele faz a curadoria depois. Meta: os 204 verbetes, em várias sessões; os 36 de base estão escritos.

## Onde está
- Prévia (artefato privado): https://claude.ai/artifact/PfCD13FSnFQVuvy6GtjGMc (slug b77e3864-6aeb-4794-a3af-8d1862bc6327)
  A pasta fonte/ do artefato guarda o gerador e os textos (build.py.txt, dados.py.txt, conteudo/), para retomar noutra sessão.
- Esboço anterior (canvas): https://claude.ai/artifact/1yg7YHiRrBAY2Ltz4ytUej
- Gerador: build.py (modos `previa` e `site`), dados em dados.py, textos em conteudo/<tipo>/<slug>.md
  (cabeçalho "chave: valor", linha ---, markdown simples). Nome em negrito vira link para o verbete escrito.
- Repositório: gnosebaiana/viasimbolica (branch local `portal`, nada enviado; subir só com o sim dele).
- Formulário: mesmo Apps Script da página /correspondencias (planilha Contatos do site, produto "Correspondências").

## Feito (36 verbetes de base)
- 7 planetas, 12 signos, 12 casas, 5 aspectos. Índices com a roda do ano e a tabela das dignidades.
- Cartas (nº 5 inteira; as outras, só o começo), 10 aulas do YouTube, biblioteca (6 clássicos, tradução prevista),
  a casa (produtos), sobre.

## Fontes usadas
- Livro A Psicologia das 12 Casas, versão alto: Caps. III, IV, V, VI, VII (voz aprovada).
- 12 Casas, Aula VIII (Casa IV): síntese pessoal, casas de síntese IV/VIII/XII, Saturno na IV.
- Astrologia em 4 Atos: 03-09 planetas, 10-16 signos, 17-22 casas (21 = 6 e 12; 22 = 5 e 11), 23-27 aspectos.
- Respostas de caixinha (Saturno: frustra-se na VII, vai bem na IX).
- Cuidado mantido: as aulas de signos leem trechos de um manual publicado; os verbetes usam só as glosas dele
  e o livro, sem a frase do manual.

## Figuras novas (recortadas nesta sessão, de obras do acervo; pôr no catálogo da skill se ele aprovar)
- mae-com-bebe: Maerten de Vos, retrato de Antonius Anselmus e família (a mãe com o bebê). Câncer.
- pai-com-filho: a mesma obra (o pai com o filho). Casa IV.
- rei-cambises: Gerard David, O Julgamento de Cambises, painel da prisão (o rei). Leão.

## Fica de fora de propósito (questões em aberto do livro)
- Signo → faculdade (Cap. IV, 5 de 12 [CONFERIR]); camadas × idades de Ptolomeu; Locke/Hoppe; Reich/Lowen;
  virtudes e vícios por planeta.

## Estrutura (18/12, à noite: o Guiga pediu esqueleto primeiro, conteúdo depois; "tudo vai mudar")
- 204 verbetes de pé: 36 escritos + 168 cruzamentos em esqueleto (planetas-nos-signos/, planetas-nas-casas/),
  gerados dos dados (natureza, modo, condição/posição + lugar do texto). Arquivo .md substitui o esqueleto.
- Índices 7x12 (tabela das dignidades e tabela das casas), grades de navegação em todo planeta, signo e casa.
- Busca (busca/indice.json + portal.js), mapa do portal (/mapa-do-site/), busca também no início.
- Biblioteca: página de cada obra (ficha + sumário por livro; Tetrabiblos I com os 24 capítulos) e
  página-modelo de leitura (texto | comentário por parágrafo | notas). Capítulo real: conteudo/biblioteca/<obra>/livro-N/capitulo-K.md.
- Guia: notas/COMO-ESCREVER.md e conteudo/_modelos/.
- No site real, esqueletos saem com noindex e fora do sitemap e da busca.
- Encaixe no repositório: só o index.html conflita (o portal vira a página inicial); o resto é acréscimo.
  /cartas/ convive com /correspondencias e /epistolario (as duas antigas, ambas "Correspondências").

## Glossário e autores (18/12, noite)
- Glossário: 56 termos em 7 assuntos (dados.py GLOSSARIO/GRUPOS/SINONIMOS), todos com definição curta e fonte
  (conteudo/glossario/). Índice de A a Z e por assunto em /enciclopedia/glossario/; página de cada termo com
  "Onde o termo aparece" (frases dos verbetes) e "No portal" (exemplos gerados dos dados).
- Negrito que bate com um termo vira link com a definição no title; quadros ligam rótulos e valores ao glossário.
- [CONFERIR] peregrino, sucedente, cadente (sem fonte nas aulas); "signo afim" é nome do portal.
- Autores: 6 (dados.py AUTORES; autor_slug em cada obra). Linha do tempo em /biblioteca/autores/ e página de cada
  autor (ficha, obras, "Onde é citado"). Biografias em esqueleto (conteudo/autores/ vazio).
- Enciclopédia, início, estante, obra, mapa do portal e rodapé ligados às duas partes novas. 301 páginas.

## Publicação (18/12, noite)
- O Guiga aprovou o esquema de endereços e pediu para subir e publicar: quer fazer as alterações vendo o site no ar.
- Cartas: /epistolario sai (redireciona para /correspondencias/, pelo vercel.json); as cartas do portal moram em
  /correspondencias/ (a página antiga, no roxo, foi refeita no desenho do portal com o mesmo texto: Por que cartas,
  Como funciona, Quem escreve, formulário com a nota sobre os dados). /cartas também redireciona.
- Imagem de compartilhamento do portal (assets/portal/compartilhar.jpg, colagem com a sibila) e logotipo (logo.png).
- Daqui em diante a fonte de verdade é o repositório (pasta _portal, fora do deploy pelo .vercelignore); a prévia
  privada fica parada.

## De volta ao site antigo (18/12, 21h)
- O Guiga viu o portal no ar e pediu para voltar o site antigo em viasimbolica.com.br: há muita coisa para ajeitar.
- main: commit a22d083 desfaz os três commits do portal (mantém o .claude/skills que entrou depois, PR #18).
  O site antigo está de volta no domínio principal.
- O portal segue no ramo `portal`, no link alternativo da Vercel: https://viasimbolica-git-portal-gnosebaiana.vercel.app
  (aberto a quem tiver o link desde 19/12: o Guiga aprovou pôr esse domínio em Deployment Protection Exceptions,
  na Vercel; as outras prévias seguem pedindo login). Cada push no ramo `portal` atualiza esse link.
  Para fechar de novo: Vercel › viasimbolica › Settings › Deployment Protection › Deployment Protection Exceptions,
  tirar o domínio da lista.
- Para pôr no ar de novo, quando ele mandar: no main, `git revert a22d083` e depois mesclar o ramo `portal`
  (sem reverter a reversão, a mesclagem não traz de volta os arquivos do portal).

## O portal completo (18/12, madrugada)
- Pedido do Guiga: todas as páginas com conteúdo, mesmo provisório; nada de "em preparo", "a fazer", "em produção".
- Os 168 cruzamentos têm texto (conteudo/planetas-nos-signos/ e planetas-nas-casas/): a página junta as seções
  geradas (A natureza, com a definição da faculdade; O modo, com o elemento e o modo na filosofia natural;
  A condição; ou O campo e A posição, nas casas) e o texto do arquivo, em "<Planeta> em <Signo> no mapa".
  Textos provisórios, pelo método (faculdade × modo do signo, ou × objeto da casa; fecho na liberdade).
- Glossário: 58 termos (entraram Potência e ato, Hábito). Nos cruzamentos, domicílio, exílio, queda, exaltado
  e alegria vão em negrito e linkam o termo.
- Biblioteca: introdução das 6 obras (conteudo/biblioteca/<obra>/obra.md); resumo de cada livro do Tetrabiblos,
  da Astronomica, do Christian Astrology e do texto de Santo Tomás (dados.py); sumários dos Livros II a IV do
  Tetrabiblos; Tetrabiblos I, 1 traduzido do grego, com comentário e 6 notas ([CONFERIR] contra a edição crítica).
  Antologia e Mathesis ficam sem resumo por livro (a ordem dos livros precisa ser conferida).
- Notas de tradução: [n] no texto vira chamada que leva à nota n.
- Autores: as 6 biografias escritas (conteudo/autores/).
- A casa: texto de cada trabalho e "Do seu nascimento ao livro" (três passos).
- Varredura: no site, nenhuma página em esqueleto (só a busca fica fora do índice); "Ainda em nenhum" e "vão entrar"
  saíram; links internos conferidos (0 quebrados).

## Privacidade (19/12, feita noutra conversa)
- Página /privacidade (LGPD), gerada por pagina_privacidade no build.py, com link no rodapé, na inscrição das
  cartas, no mapa do portal e na janela de contato. 304 páginas.
- WhatsApp continua obrigatório na lista da Escola (decisão do Guiga, 19/12: faz parte da comunicação).
  O aviso da lista e a página dizem que o contato é por e-mail e pelo WhatsApp.
- Prazos aprovados pelo Guiga (19/12): contato sem compra fica até 2 anos; pedidos sobre dados respondidos em 15 dias.
- CNPJ 60.541.444/0001-66 na seção "Quem cuida dos dados". Em aberto: e-mail de contato (hoje só o WhatsApp).
  Se o pixel da Meta for carregado, mudar a página antes e pedir licença (banner).

## Pente fino e parte mecânica (21/12/2026)
- Revisão do portal inteiro (20/12) e plano para subir até 27/12; o Guiga mandou começar pela parte mecânica.
- Fundamentos: as 155 seções do índice da Enciclopédia (conteudo/indices/enciclopedia.md, apagado) foram para
  conteudo/fundamentos/<slug>.md, 9 páginas em /enciclopedia/fundamentos/ (ordem em dados.py FUNDAMENTOS):
  simbolo, pensar, cosmos, ano, leitura, liberdade, psicologia, fe, artes. Texto intacto; títulos, resumos e
  figuras das 9 páginas são provisórios (meus). O índice da Enciclopédia ficou com as grades e um bloco
  "Antes dos verbetes" (164 mil px de altura → 6 mil; no celular, 315 mil → 10 mil). Fundamentos entram no
  rodapé, no mapa do portal, na busca, no sitemap e no "Onde o termo aparece".
- Verbetes: as seções dos 31 verbetes de planeta, signo e casa foram agrupadas em partes fixas (## parte,
  ### seção), sem mudar o texto. Planeta: O princípio, No céu, A condição, No mapa, As imagens, Nos livros e na
  vida. Signo: O princípio, A estação, Os regentes, O tipo, As imagens, Nos livros e na vida. Casa: O campo,
  No céu, No mapa, As imagens, Nos livros e na vida. Parte vazia não aparece. Aspectos ficaram como estavam.
  A classificação (agentes, conferida por script) está nos próprios .md: para mover uma seção, mova o bloco ###.
- Celular: menu com botão (sem JavaScript, os links seguem à vista); Quadro e "Neste verbete" antes do texto,
  o sumário fechado; no computador, nada mudou de lugar.
- Escola: escola/index.html, temp/engenho e o noindex de /temp vieram do main (as correções de 20/12). O cartão
  da Escola em A casa diz o mesmo que a página (inscrições em janeiro de 2027, Ivan Ilitch).
- [CONFERIR] não sai mais no site (o gerador tira o marcador fora da prévia). O único que aparecia ("relvado
  viçoso", fundamentos/ano) foi tirado do texto: conferir a palavra na fonte.
- Sinais dos agentes para a curadoria (só marcados, nada tirado):
  - jupiter, "O brilho que irradia": anedota pessoal (olhar Vênus e tentar se apaixonar); mistura sanguíneo, signos e brilho
  - jupiter, "O elefante": anedota pessoal ('conheci um bispo em Salvador')
  - lua, "A esfera mais próxima": repete a ideia de 0 (primeiro degrau, esfera mais próxima)
  - lua, "O galho e o tronco": repete 'satélite de um satélite' de 1
  - lua, "Estar azul": repete 6 (estamos dentro do sentimento) e 2
  - lua, "A órbita de um sol": fala muito pessoal ('a minha fé', Cristo)
  - sol, "A alma em que ninguém governa": repete 0 (Sol no meio da escada, governa) em tom de anedota
  - sol, "O Sol que não cessa": repete 2 (luz e calor)
  - mercurio, "No meio da cruz": repete em parte 9 (frio e seco, masculino/feminino)
  - mercurio, "O beijo com baba": repete a idade de 13 (bebê/criança)
  - casa-1, "Alguma coisa antes": fala pessoal (exemplos com 'eu, Guilherme', esposa, filho)
  - casa-1, "A autoestima é uma biografia": fala de consultório em 1ª pessoa ('ouço nas consultas'); ensaio sobre autoestima, tom de opinião
  - casa-1, "Quem é você?": continuação do ensaio da autoestima, tom de autoajuda ('quem é você?')
  - casa-3, "Os nomes de Adão": repete a ideia de casa-3#1 (saber o nome é ter à mão)
  - casa-3, "O garçom e a cadeira": tom de crônica pessoal (Patti Smith, 'os chatos somos nós'); menção a Instagram
  - casa-4, "O celeiro úmido": repete casa-4#1 (casa natural de Câncer, colheita, celeiro)
  - casa-4, "Os dois botões": conselho de autoajuda sobre família, tom pessoal
  - casa-5, "O sexo e a Casa V": polêmica ('degeneração moderna'); curta e repete ideias de 5#5
  - casa-5, "Quem paga a festa": polêmica sobre valores sexuais modernos; fala longa e pessoal
  - casa-7, "A mulher como ilusão": polêmica (a mulher como ilusão do homem, Ortega y Gasset), 806 palavras
  - casa-8, "Atrás da porta": fala muito pessoal (hábito do autor de olhar atrás da porta)
  - casa-9, "A casa IX e a casa III": repete casa-9#0 (III x IX, conhecimento necessário x desnecessário)
  - casa-10, "O chamado": crítica ao 'astrólogo moderno', tom de opinião
  - casa-11, "Depois da minha morte": fala pessoal ('eu, Guilherme, fundei uma universidade')
  - touro, "O gosto": frase de stories: "Digo e repito: vão nas taurinas"
  - touro, "Um mundo de Casa II": crítica de costumes/polêmica ("mulheres de 50, 60 anos que ficam se esticando")
  - escorpiao, "Vênus em Escorpião": parêntese "Freud explica" (tom de stories)
  - escorpiao, "A revolta que não vai até o fim": polêmica leve (uso de drogas explicado pela revolta)
  - escorpiao, "Os que correm para a sujeira": fala muito pessoal em 1ª pessoa (relato de escolher ser terapeuta, histórias macabras)
  - libra, "Libra no mapa": comentário político atual sobre Lula (polêmica)
  - libra, "O quadro e a ideia do quadro": fala pessoal: "teoria minha, original minha; nunca vi nenhum autor falar isso"
  - leao, "Mike Tyson e Putin": comparação anedótica Tyson/Putin (entrevista), repete Áries #1 e Leão #3/#4
  - aries, "O signo hipermacho": Tyson e Putin, repetido em Leão #4/#9 (e polêmica política)
  - cancer, "A banheira": repete Câncer #9 (imagem da banheira)
  - peixes, "A dança da chuva": exemplo de sitcom admitido como "tosco" (How I Met Your Mother)
  - virgem, "O olho virginiano": trecho "um aluno meu resumiu..." (fala pessoal de aula)
  - fundamentos/simbolo, "Um Zodíaco dentro de você": frase de stories, poética e pessoal
  - fundamentos/leitura, "É olho": anedota curta de um mapa em atendimento, sem doutrina
  - fundamentos/pensar, "O suco gástrico": anedota sobre como o brasileiro estuda, tom de conselho
  - fundamentos/artes, "A playlist da academia": polêmica sobre rap e funk
  - fundamentos/artes, "A prisão na horizontalidade": polêmica sobre funk
  - fundamentos/psicologia, "A parceira que não lê": conselho de relacionamento, muito pessoal
  - fundamentos/artes, "O livro do seu signo": indicação de livros por signo, lista de gosto pessoal
  - fundamentos/simbolo, "Esquecido, não destruído": depoimento pessoal de conversão à cosmovisão
  - fundamentos/cosmos, "O piano sem a orquestra": digressão com lista de intérpretes de Rachmaninoff, gosto pessoal
  - fundamentos/simbolo, "O quadro aponta para o artista": fala pessoal ('sou um homem do quotidiano'), tom de texto de rede

## Revisão do texto, os 13 lotes (21/12/2026)

Todo o conteúdo do portal passou por revisão de texto em 13 lotes, pelas regras da voz (cortar rastro de aula, vida pessoal, polêmica, repetição interna; "sempre" vira "tende a"; corrigir fato, nunca doutrina; não acrescentar). 307 arquivos, de 333.932 para 314.056 palavras. Cabeçalhos e partes intactos (conferido por script); links ok; nenhum [CONFERIR] nem nota de trabalho no HTML (saiu uma "Nota para a costura" que tinha vazado em Delineação).

Seções apagadas inteiras: "O Sol que não cessa" (Sol), "A órbita de um sol" (Lua), "A mulher como ilusão" (Casa VII), "O sexo e a Casa V", "A casa IX e a casa III", "Duas aplicações práticas" (Sagitário), "O melancólico e o fleumático" (Temperamento), "É olho" (Fundamentos, leitura). Saturno na Casa I ficou sem corpo (era carta pessoal) e aparece "em preparo".

Correções de fato: Prometeu titã; Júlio César não foi imperador; Aquiles não morre na Ilíada; mártir vem de "testemunha"; Cristo nasce junto do solstício; mês lunar ~29,5 dias; Saturno em Gêmeos 2001–2003; Vênus até 47°; Le Senne filósofo; Ortega, Estudos sobre o Amor; Frankl (visto dos EUA); Ronnie Coleman ~360 kg; "Todas as cartas de amor são ridículas" é de Álvaro de Campos; resumos de nodos, planetas modernos, peregrino (cinco dignidades) e psicologia da responsabilidade.

### Decisões do Guiga (pendentes)

1. Pessoas vivas: Tallis Gomes (Áries), BRTT (Câncer), Nicole Kidman (Escorpião), Ícaro de Carvalho (Aquário, glossário, 6 cruzamentos), Ítalo Marsili (Casa XII, Ascendente, glossário, 2 cruzamentos). Ficam, saem ou viram exemplo sem nome?
2. Hitler como exemplo (Angular, Delineação, Dominante, 5 planetas nas casas, 4 planetas nos signos); Goebbels; Hitler Speaks (autenticidade contestada) em Sol em Touro.
3. Tom sobre mulheres que ficou: Touro, Áries, Libra (esposa que se anula), Escorpião, Sagitário, Analogia ("cachorra"), Sentidos externos, Sol na XI, Vênus em Áries ("Maria-macho"), Vênus em Sagitário (terras aradas), juízos de gênero nos verbetes de planeta.
4. Exemplos que podem ser mapas reais (dele, de alunos ou clientes): dois mapas de Temperamento; "A parceira que não lê"; Marte em Câncer na X (Artes); "sou um educador", "meu filho", caneta do pai (Casas X, VI, IV); tia com câncer (Saturno); Cúspide; Significador; Ascendente em Escorpião (Fundamentos, leitura); Vênus na X.
5. Saturno: uniformizar "cerca de 29 anos e meio" / "cerca de 27 dias" (o verbete de Saturno ainda tem as duas versões).
6. Saturno na Casa I: reescrever sem o mapa pessoal ou deixar em preparo.
7. Doutrina que se contradiz (só a fonte resolve):
   - quem distingue uma coisa da outra: Lua/senso comum ou intelecto; Mercúrio "não julga" contra o livro;
   - memória e imaginação: Lua ou Vênus (o livro diz que não são de Vênus);
   - Júpiter/Saturno agente e paciente invertidos em Saturno, Significador, Peixes;
   - Sol como intelecto (Cosmos, Qualidade sensível, Vontade);
   - estimativa contra cogitativa (Psicologia, Cogitativa);
   - natural no Ascendente ou no Sol (Ascendente, Sol);
   - Mercúrio sanguíneo ou melancólico; "tudo o que é frio é de mulher, exceto Mercúrio";
   - emotividade de Le Senne contra as qualidades (Caracterologia, Emotividade);
   - melancólico triste ou não (Temperamento);
   - Saturno na IX bom ou fanático; oposição "desgraça" ou contrapeso; horária em tom de certeza;
   - Libra: terra ou ar como palavra; "sétimo dia, domingo";
   - Capricórnio e a cabra que sobe; Câncer "período mais quente"; Gêmeos e Virgem "piores para Júpiter";
   - rankings "o pior Marte", "a pior Vênus";
   - Sistema de casas: "sempre Placidus" e signo inteiro como vaidade; termos de Lilly em Senhor da natividade;
   - Algol "provável que morra assassinado" (Estrelas fixas).
8. Fatos a conferir: Poderoso Chefão (Leão, Marte); máfia "medieval"; crânio em Câncer; Ascendente de Tolstói; Leonard Cohen Saturno na II; Napoleão 20h; Lilly "astrólogo das festas"; Ares "não escolhe lado"; Dolly "nunca diz vou embora"; Mercúrio visível "45 minutos"; Platão/Galeno e o cérebro; direito romano acusatório; Freud fazia astrologia; Kyrie "harmônico"; "casas coléricas".
9. Repetições entre arquivos: angular/cadente ("O tempo e a distância" idêntica); Aquário igual nas Casas V e XI; marte-em-leao e venus-em-leao com parágrafo igual; teatro duas vezes em leitura; Mercúrio e Vênus repetindo amostras do livro.
10. Provisórios fracos demais para ir ao ar: 23 planetas nos signos e 22 planetas nas casas (lista nos relatórios).
11. Títulos que não descrevem mais a seção: "A playlist da academia" (Artes), "A brasa, a passagem e a nota no bolso" (Liberdade); seções fracas: "Os dois botões" (Casa IV), "O garçom e a cadeira" e "Um bicho meio cruel" (Casa III), "O mínimo" e o ensaio da autoestima (Casa I), "Esquecido, não destruído" (símbolo).

Os relatórios completos, arquivo por arquivo, ficaram fora do repositório (citam o texto pessoal que saiu).

Respostas do Guiga (21/12): 1 a 4 ficam como estão (pessoas vivas, Hitler, tom sobre mulheres e exemplos que podem ser mapas reais; um dia haverá um lugar próprio para mapas de vivos e mortos). 5: ajustado ao dado canônico em todo o portal (Saturno cerca de 29 anos e meio; Lua pouco mais de 27 dias na eclíptica, 29 dias e meio de fase a fase). Posição das faculdades, por enquanto: Lua, senso comum; Vênus, memória e imaginação; Júpiter, intelecto agente; Saturno, intelecto paciente (alinhados Lua, Saturno, Peixes e Significador). 7: os provisórios fracos ficam no ar, marcados como "Leitura provisória" na fonte, até serem reescritos.

## A fazer (lista completa, 19/12)
Decisões do Guiga:
- Rever os textos provisórios (36 de base, 168 cruzamentos, biografias, introduções, Tetrabiblos I, 1) e fazer a curadoria.
- Publicar as cartas inteiras? (hoje só a nº 5; das outras, o começo).
- Vídeo "Se você é PRETO" e Terceira Via 1 a 4: ficaram fora das aulas, esperando decisão.
- Aprovar as três figuras novas para o catálogo do acervo (mae-com-bebe, pai-com-filho, rei-cambises).
- Questões em aberto da doutrina, fora de propósito: signo → faculdade; camadas × idades de Ptolomeu; virtudes e
  vícios por planeta; Locke/Hoppe; Reich/Lowen.
- Apagar a prévia privada e o esboço antigo? (perguntado duas vezes, sem resposta).
Conferir:
- Tetrabiblos I, 1 contra a edição crítica.
- Glossário: peregrino, sucedente, cadente; o nome "signo afim".
- Ordem dos livros da Antologia e da Mathesis, antes de dar resumo a cada livro.
Fazer:
- Traduções capítulo por capítulo (1 de 61 no Tetrabiblos; nenhuma nas outras cinco obras).
- Páginas de venda para onde A casa leva (mapa-natal, sinastria, mapa-infantil) ainda no roxo antigo: passar para
  a identidade nova.
- Depoimentos de clientes em A casa (pedido antigo dele para o site).
- Seções que ele pensou para o portal e ainda não existem: psicologia, antropologia, cosmologia, filosofia (hoje só
  no glossário). Literatura e simbolismo ficam com a Escola (decisão de 14/12).
- Interações no estilo da página A Grande Obra (referência dele para o site, 13/12) e mais páginas interativas como
  a esfera das casas.
- Rotina semanal: cada carta, vídeo e aula nova entra no portal.
- Ir ao ar quando ele mandar (ver "De volta ao site antigo"); conferir o formulário e os redirecionamentos no ar;
  registrar o sitemap no Google.
- À parte: a Vercel pede verificação em duas etapas na conta até 20/01/2027 (é ele quem ativa).

## Acervo do Telegram (20/12/2026)
- Fonte: exportação da Comunidade LiterAstro (result.json, 129 mil mensagens). Pente fino e mapa de destinos aprovados pelo Guiga.
- Regras dele para a adaptação: o texto entra como se tivesse sido escrito para o portal, preservando ao máximo a voz, o estilo
  e as estruturas sintáticas dele; só se corrigem gramática e digitação e saem os coloquialismos, gírias, "kk" etc.; adapta-se
  apenas o que seria impossível entender sem o contexto do Telegram. Sem seção de horária. Mapas de figuras públicas entram.
- Ficaram de fora: política, figuras do crime, mapas de alunos e clientes com nome, vida pessoal, polêmicas religiosas,
  brigas da comunidade, saúde, suicídio e temas sexuais pessoais; citações longas de livros e letras de música.
- Cruzamentos (fonte: "Comunidade LiterAstro (Telegram), datas"): 24 planetas nos signos e 13 planetas nas casas. Onde o
  provisório era genérico, o texto dele o substitui; onde já havia texto dele, o novo foi acrescentado.
- Seções novas: 11 signos, 5 planetas (Lua, Saturno, Mercúrio, Sol, Vênus), 8 casas (II, III, IV, V, VI, VIII, IX, XII);
  índices da Enciclopédia e dos Signos (os três eixos; o zodíaco como biografia).
- Glossário: 12 termos novos (nodos, retrogradação, estrelas fixas, combustão, dominante, recepção, casas derivadas,
  planetas modernos, melotesia, precessão, firmamento, sentidos externos) e acréscimos em maléficos, angular, sucedente,
  cadente, ascendente e temperamento. "Melotesia" é nome do portal.
- [CONFERIR] Mercúrio em Peixes: a frase em inglês ("trying to write on water") é de um livro que ele lia em 29/06/2025;
  autor não identificado. Temperamento: o exemplo do colérico seco era dele ("eu sou colérico"); foi posto no geral,
  porque hoje ele se reconhece melancólico.
- Os áudios (mais de 1.100) e o canal gnosebaiana ainda não entraram.

## Espelho de Vênus (20/12/2026, noite)
- Pedido do Guiga: despejar no portal tudo o que ele já fez (escrito ou transcrito), sem trocar o que já está;
  o texto de antes fica. Ordem dos lotes: EDV → MPA 1 → MPA 2 → 12 Casas (aulas) → módulos LiterAstro → lives
  → Correspondências (todas valem; ele revisou todas) → cartas pessoais (sem o interlocutor).
- Fonte: Drive › Corpus transcrito, 13 transcrições TurboScribe do EDV (Aulas 01, 03–14; a 02 é só o tutorial do
  Aspectarian). Cópia local em /home/claude/edv/ (some se o ambiente for trocado; o Drive é a fonte).
- Entrou: os 12 cruzamentos Vênus em signo (texto dele antes do provisório em Gêmeos, Câncer, Capricórnio e
  Aquário; depois, nos outros); Vênus (Toda mulher atrai, O princípio e o figurino, A Vênus boa e a Vênus
  difícil); seções novas em 11 signos (Áries: A Páscoa, Prometeu; Touro: A vaca, O solo; Gêmeos: A borboleta,
  O jornalismo; Câncer: Protetor e protegido, O satélite de um satélite; Leão: Mike Tyson e Putin; Virgem: O troco;
  Libra: A sorveteria, O pôr do sol; Escorpião: A troca de pele; Sagitário: O que sobrevive; Capricórnio: Do menos
  dez; Aquário: O ar fixo); glossário: termos novos equinocio e primariedade; acréscimos em apetite-concupiscivel,
  sentidos-externos, exilio, queda.
- Fica de fora de propósito: os trechos que ele lê do manual publicado (o "arquétipo do signo" e o "Vênus no
  signo" lidos em voz alta, com o vocabulário do livro); as frases dos slides (charme/erros/conselho final em
  fórmula, repetidas de aula para aula, que podem ter sido redigidas pelo Claude); o nome do autor do manual;
  Plutão e Urano; o Trump (fica só o Putin no exemplo de Leão).
- [CONFERIR] Vênus em Câncer: na aula ele diz "cancerianas ou que têm Vênus em Gêmeos… Ascendente em Gêmeos"
  sobre a hora do almoço; parece lapso por Câncer, e entrou como "Câncer forte no mapa".
- [CONFERIR] O EDV é produto pago; o Guiga mandou pôr tudo no portal, mas vale ele saber que o conteúdo das
  aulas está agora aberto ali.
- Próximo lote: MPA 1 (Drive › MPA transcrições, Aulas I–X, Google Docs revisados).

## MPA 1 (20/12/2026, noite)
- Cinco agentes leram as Aulas I–X (Drive › MPA transcrições) e o áudio "Recepção mútua e oposição" com as regras de
  /home/claude/mpa1/BRIEF.md; os arquivos deles (aula-I.md … aula-X.md, audio-recepcao.md, com Notas e [CONFERIR] de
  cada aula) ficam em /home/claude/mpa1/ (somem se o ambiente for trocado). Aplicado por /home/claude/mpa1/aplica.py.
- Entraram 268 trechos (≈68 mil palavras): seções novas nos 7 planetas, nos signos, nas 12 casas, nos aspectos, no
  índice da Enciclopédia; parágrafos em ~40 cruzamentos; corpo dado a termos do glossário que estavam vazios
  (qualidades, quente, frio, seco, úmido, elementos); 24 termos novos (dados.py, "# do MPA 1"): polissignificabilidade,
  polissimbolizabilidade, gradatividade, qualidade sensível, eclíptica, ponto vernal, ordem caldaica, sistema de
  casas, movimento primário, tema do mundo, delineação, dignidade essencial, triplicidade, dignidade acidental, cazimi,
  oriental e ocidental, velocidade, orbe, aspecto aplicativo, antíscio, Parte da Fortuna, fases da Lua, senhor da
  natividade, motivação primária. Os mapas de Hitler e de Napoleão entram só como leitura astrológica.
- Cortes meus depois dos agentes: as demonstrações de horária (namorada, carteira, "vou ficar com a fulana?"); o orbe
  de Vênus (7°), que o agente supôs; "santo de segunda camada" (leitura duvidosa) virou "santo com a cabeça de uma
  criança"; a seção "A horária, a eletiva…" virou "Os quatro níveis".
- [CONFERIR] principais (o resto está nas Notas de cada arquivo):
  - Pesos das dignidades (Aula VII): a transcrição está truncada; entrou a tabela tradicional (+5/+4/+3/+2/+1, −5/−4).
  - Intelecto agente/paciente (Aula IV): ele diz Saturno agente e Júpiter paciente; o portal diz o contrário. Os nomes
    saíram do trecho; ele decide.
  - Peregrino (Aula VII): ele o define como "o planeta que não aspecta nada"; ficou de fora, porque contradiz o verbete.
  - Sentido das casas (Aula VI): ele diz "horário"; ficou de fora.
  - Força das casas (Aula VI): "II, VIII, VI, XI" corrigido para II, V, VIII, XI.
  - Animais dos signos (Aula X): "Virgem, o castor", "Libra, o pavão".
  - Temperamento de Hitler: fleumático na X, melancólico na IX; não entrou.
  - O exemplo do colérico: em parte entrou em 1ª pessoa ("eu sou colérico", Aula IV); ele hoje se diz melancólico.
  - Saúde: a gripe e a febre (qualidades) e a depressão (Vênus em Virgem) entraram como imagem.
- Próximo lote: MPA 2 (Corpus transcrito, 12 aulas TurboScribe, mar.–mai./2026).

## MPA 2 (20/12/2026, noite)
- Seis agentes leram as 12 aulas do MPA 2 (Drive › Corpus transcrito, TurboScribe, 10/03 a 05/05/2026) com
  /home/claude/mpa2/BRIEF.md (o do MPA 1 + aviso de não repetir o que já entrou). Arquivos e Notas em /home/claude/mpa2/.
- Entraram 198 trechos (≈50 mil palavras), quase tudo exemplo e explicação que o MPA 1 não tinha; termos novos:
  analogia, longitude, latitude, mundo sublunar, horizonte, dispositor.
- Fora: a gravação de 03/04/2026 (aula-casas-0403.md), que é atendimento de uma aluna sobre o próprio mapa, não aula;
  a frase "o id é um nome bonitinho para o Sol…" (provável erro de transcrição; a seção virou "A psicologia, filha da
  astrologia"); a posição dele sobre a pena de morte (ficou só o exemplo do juízo); polêmica de gênero, crimes,
  homossexualidade, Maria da Penha, Olavo e Barbault como fonte.
- [CONFERIR]:
  - Intelecto agente/paciente: no MPA 2 (Aula 4), de novo Júpiter é o paciente, como no MPA 1 (Aula IV). As duas
    aulas dele dizem o mesmo e o portal diz o contrário: talvez seja o portal que precise mudar.
  - Mapa do próprio Guiga (Aula 11, "A régua": Sol em Virgem, Lua em Áries minguante; casas: Ascendente em Gêmeos,
    Sol na IV, seis planetas abaixo do horizonte).
  - Mapas de Ícaro de Carvalho e Ítalo Marsili (Aula 12): só a leitura astrológica, sem vícios, família ou crime.
  - Triplicidade (Aula 9): ele diz que Saturno domiciliado num mapa diurno não tem triplicidade; contradiz o verbete,
    ficou de fora.
  - Esmeralda: Mercúrio (MPA 2, Aula 1, sugestão de aluna que ele aprovou) e Vênus (verbete de Vênus).
  - Vênus "nunca se afasta mais de 45° do Sol"; Mercúrio combusto "três, quatro vezes por ano" (Aula 10).
  - Terra = palavra, ar = pensamento (Aula 6), que ele chama de teoria dele: conferir se não saiu invertido.
  - O Sol ruim nos signos de outono e inverno, exceto Sagitário (Aula 1).
- Próximo lote: 12 Casas (aulas I–VIII) e módulos da LiterAstro.
- Decisões do Guiga (20/12, 19h30): Júpiter fica intelecto agente e Saturno paciente, como no portal. O mapa dele não
  aparece no portal: tiradas todas as menções às posições dele (Ascendente e Saturno em Gêmeos, Sol e Marte em
  Virgem, Lua em Áries minguante, Vênus em Escorpião, Vênus na VI, Júpiter em Leão na III, Mercúrio retrógrado,
  Sol na IV, Alkaid, data de nascimento). Os exemplos hipotéticos em primeira pessoa ("se eu tenho ascendente em
  Libra…") ficam. Nos próximos lotes, o BRIEF manda tirar o mapa dele.

## 12 Casas e módulos da LiterAstro (20/12/2026, noite)
- Nove agentes, BRIEF em /home/claude/lote3/BRIEF.md (proíbe o mapa do Guiga e manda não repetir o livro, o MPA e o
  Telegram). Fontes: A Psicologia das 12 Casas, Aulas I–VIII (Drive › transcrições .md e a VIII em .txt); LiterAstro:
  Anna Kariênina I, Mapa Biográfico I (Tolstói, 09/07/2025), O Poderoso Chefão, Simbolismo nas Escrituras I,
  Antropologia Metafísica I e II, Caracterologia II, aulas de AK de 16 e 23/07/2025 (a de 09/07 é a do Tolstói).
- Entraram 292 trechos (≈78 mil palavras); 18 termos novos (dados.py, "# do lote 12 Casas e LiterAstro"): corpo,
  alma e espírito; memória; imaginação; vício; virtude; psicologia da responsabilidade; psique; substância;
  consciência; figura; emotividade; atividade; tipo planetário; caracterologia; caráter.
- Cortes meus: o quadro de virtudes e vícios por planeta (questão em aberto); Hoppe e a autopropriedade (idem);
  "Primeiro o céu, depois a terra" (a forma antes da coisa, questão marcada para confrontar com a abstração);
  a comparação com o MC Cabelinho; mais duas falas do mapa dele ("Júpiter em Leão, como eu"; "tenho Peixes na Casa X",
  virou hipótese) e as autodescrições de colérico em temperamento (viraram o caso geral).
- Fora: Mapa Biográfico II (pessoa privada e cliente); o mapa-exemplo da Aula IV das 12 Casas (é o dele).
- [CONFERIR]: memória e imaginação entraram sem planeta ("ficam nos signos", Aula II), mas o verbete de Vênus diz que
  Vênus rege a imaginação; o tipo nervoso aparece ligado à Lua, a Virgem e a Capricórnio em aulas diferentes; Proust
  "tudo em Câncer na Casa IV" e Napoleão "Sol na X" não conferidos; o resto está nas Notas de cada arquivo em
  /home/claude/lote3/.
- Próximo lote: as lives (#001–#025) e as Correspondências.

## Lives e Correspondências (20/12/2026, noite)
- Quatro agentes (BRIEF em /home/claude/lote4/). Lives #002–#025 (Google Docs, transcrição do YouTube; fora a #001,
  sem astrologia, e as #021–#022, só o caso do cachorro Orelha; da #020 só a parte de estudar); Correspondências:
  Cartas nº 1, 3, 4, 5, 6 (as duas: "Do Rei que fecha o ano" e "Sol, Ascendente e Propensão Natural"), 7, 8 e Glosa nº 1
  (fora a nº 2, vida pessoal, os rascunhos e a "versão alternativa").
- Entraram 104 trechos; termos novos: mentalidade, propensão natural, retorno de Saturno. A página das
  Correspondências não mudou (só a nº 5 aberta inteira); os juízos das cartas foram para os verbetes.
- Cortes meus: a leitura do mapa da leitora da Glosa nº 1; o mapa de Olavo de Carvalho (#010) e o nome dele em
  casa-10 (ficou "um acadêmico, um gênio geracional"); o trecho "Toda a bibliografia" (#019, pode ser fala do
  convidado); Bernanos em Mercúrio em Peixes (tinha frase de contexto do agente e citação do livro).
- [CONFERIR]: Leonard Cohen como exemplo de Saturno na II (#018); "casas coléricas" para I, III, V, VII, IX, XI (#010);
  Corleone = Cor Leonis = Régulus (#005, leitura dele); Patti Smith capricorniana, ascendente em Sagitário, Lua em
  Peixes (#024); a anedota de Lilly nas festas (#004).
- Falta: cartas pessoais (Notion › Casa 3 › Cor, 32 correspondentes, sem o interlocutor), as caixinhas antigas
  (prints, OCR), os áudios e o canal do Telegram (a exportar), a exportação do Instagram.

## Cartas pessoais (20/12/2026, noite)
- Dois agentes leram 30 das 32 páginas de Notion › Casa 3 › Cor (fora "maria carla" e "k", íntimas); só as cartas
  escritas por ele, sem o interlocutor; FONTE "Cartas pessoais (data)". BRIEF e Notas em /home/claude/lote5/.
- Pouco material, como o Guiga previu: entraram 30 trechos (≈7,8 mil palavras), quase todos de yves, kau, deb, fer,
  bohn, lindoso, lopes, ruana e vivian; termo novo: participação. Páginas sem nada: amarante, gabriela, iza, jes,
  júlia, juliana, laís, laura, letícia, luiza, thelma, viviane.
- Cortes meus: o amigo que cobrava os capítulos (Olavo e Tolentino como exemplo); "a devoção popular" (fora do
  tema); Vênus em Escorpião de 29/10/2026 (era leitura da sensibilidade dele); o verbete "pudor" (vinha de um conto).
- Aviso ao Guiga: a página "R: 27 de maio de 2023." em Cor não é carta dele e tem conteúdo sexual explícito.
