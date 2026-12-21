# Como o portal se escreve

O portal é gerado por `build.py` a partir de arquivos de texto. Para mudar uma página, muda-se o arquivo dela e roda-se o gerador de novo; nada se edita no HTML.

## Onde mora cada coisa

| Parte | Arquivo | Página |
|---|---|---|
| Planeta | `conteudo/planetas/<slug>.md` | `/enciclopedia/planetas/<slug>/` |
| Signo | `conteudo/signos/<slug>.md` | `/enciclopedia/signos/<slug>/` |
| Casa | `conteudo/casas/casa-<n>.md` | `/enciclopedia/casas/casa-<n>/` |
| Aspecto | `conteudo/aspectos/<slug>.md` | `/enciclopedia/aspectos/<slug>/` |
| Planeta em signo | `conteudo/planetas-nos-signos/<planeta>-em-<signo>.md` | `/enciclopedia/planetas-nos-signos/lua-em-aries/` |
| Planeta em casa | `conteudo/planetas-nas-casas/<planeta>-na-casa-<n>.md` | `/enciclopedia/planetas-nas-casas/lua-na-casa-1/` |
| Capítulo traduzido | `conteudo/biblioteca/<obra>/livro-<n>/capitulo-<k>.md` | `/biblioteca/<obra>/livro-<n>/capitulo-<k>/` |
| Carta inteira | `conteudo/cartas/<n>.md` | `/correspondencias/<n>-<slug>/` |
| Termo do glossário | `conteudo/glossario/<slug>.md` | `/enciclopedia/glossario/<slug>/` |
| Autor | `conteudo/autores/<slug>.md` | `/biblioteca/autores/<slug>/` |
| Fundamentos | `conteudo/fundamentos/<slug>.md` (ordem em `dados.py`, `FUNDAMENTOS`) | `/enciclopedia/fundamentos/<slug>/` |
| Texto das páginas de índice | `conteudo/indices/<nome>.md` (`signos-doze-momentos`, `signos-um-aviso`) | `/enciclopedia/signos/` |

O que não é texto corrido fica em `dados.py`: os sete planetas, os doze signos, as casas, os aspectos, as dignidades, as cartas (título e primeira frase), as aulas (vídeos do YouTube), a biblioteca (obras, livros e sumários), os autores, a lista do glossário e os produtos.

## O formato de um verbete

```
titulo: Lua em Áries
resumo: Uma ou duas frases. Aparecem na capa, na busca e no Google.
figura: andarilho
---
## A natureza

Texto. **Lua**, **Áries**, **Casa I**, **Trígono** em negrito viram link para o verbete, se ele existir.
*itálico* para títulos de obras. [texto](enciclopedia/signos/aries/) para um link qualquer.
```

Os modelos de cada tipo, com as seções-padrão, estão em `conteudo/_modelos/`.

Nos planetas, signos e casas, o corpo se divide em partes fixas (`## `) e, dentro delas, em seções (`### `):
- planeta: O princípio, No céu, A condição, No mapa, As imagens, Nos livros e na vida;
- signo: O princípio, A estação, Os regentes, O tipo, As imagens, Nos livros e na vida;
- casa: O campo, No céu, No mapa, As imagens, Nos livros e na vida.

Seção nova entra com `### Título` dentro da parte certa. O sumário "Neste verbete" mostra as partes e as seções.

## O esqueleto

Os 168 cruzamentos ainda não têm arquivo. Enquanto não têm, o gerador monta a página sozinho a partir dos dados: a natureza (o resumo do planeta), o modo (o resumo do signo ou da casa), a condição ou a posição, e um bloco marcado como lugar do texto. Quando o arquivo existir, ele substitui o esqueleto inteiro.

No site de verdade (`python3 build.py site`), as páginas em esqueleto saem com `noindex` e ficam fora do `sitemap.xml` e da busca, até serem escritas.

Duas dependências do esqueleto, para não quebrar sem querer:
- a imagem do signo nos cruzamentos ("no modo do fogo que começa") vem do campo `imagem:` do cabeçalho do signo; sem ele, do título da primeira seção;
- o `resumo` de cada planeta, signo e casa vira o primeiro parágrafo dos cruzamentos.

## O glossário

A lista dos termos fica em `dados.py` (`GLOSSARIO`, agrupada por `GRUPOS`); cada termo tem o nome, o assunto, as outras formas que toma no texto (`tambem`: plural, feminino), os termos vizinhos (`veja`) e, se for o caso, a obra da biblioteca que trata dele (`obra`). Os outros nomes que aparecem na linha "Também se diz" ficam em `SINONIMOS`.

O texto de cada termo fica em `conteudo/glossario/<slug>.md`:

```
resumo: A definição curta, uma ou duas frases. Aparece no alto da página, no índice de A a Z, na busca e no Google.
fonte: De onde saiu a definição (livro e capítulo, aula e minuto). Só aparece na prévia.
---
Texto mais longo, se houver. Pode ficar vazio.
```

Sem o arquivo, o termo existe como esqueleto (lugar da definição marcado, fora do Google e da busca do site).

O que o gerador faz sozinho:
- **Negrito vira link.** Um nome em negrito procura, nesta ordem: um verbete escrito (planeta, signo, casa, aspecto), um termo do glossário (pelo nome ou por uma das formas em `tambem`), um autor da biblioteca. O link para o glossário leva a definição no `title`: passando o cursor, lê-se sem sair do texto.
- **Os quadros** dos verbetes e dos cruzamentos ligam os rótulos (Seita, Alegria, Domicílio...) e os valores (Exílio, Cardinal, Angular...) ao glossário.
- **"Onde o termo aparece"**: o gerador procura o termo nos textos escritos e mostra a frase de cada um. Palavras comuns demais (fogo, queda, alegria, vontade...) estão marcadas `ambiguo=True` e só contam quando estão em negrito; por isso, ao definir um desses termos num verbete, ponha-o em negrito.
- **"No portal"**: a lista do que serve de exemplo do termo sai dos dados (os planetas em exílio, as casas angulares, os signos de fogo). Fica em `exemplos()` no `build.py`.

Três definições estão marcadas [CONFERIR] porque não têm fonte no livro nem nas aulas: peregrino, sucedente e cadente. O nome "signo afim" também é do portal.

## A biblioteca

- Introdução de cada obra: conteudo/biblioteca/<obra>/obra.md (uma linha titulo:, ---, o texto; seções com ##).
- Resumo de cada livro: campo resumo do livro em dados.py (BIBLIOTECA).
- Capítulo: conteudo/biblioteca/<obra>/livro-N/capitulo-K.md. Parágrafos separados por linha em branco; a linha que
  começa com > é o comentário do parágrafo de cima; [1] no texto chama a nota 1; as notas vêm depois de "## Notas",
  numeradas.

## Os autores

A lista fica em `dados.py` (`AUTORES`, com datas, lugar, língua, o resumo de uma frase, a figura e as formas do nome no texto); cada obra da biblioteca aponta o seu autor em `autor_slug`. A biografia, quando houver, vai em `conteudo/autores/<slug>.md` (uma linha `titulo:`, a linha `---` e o texto, como no modelo `_modelos/autor.md`). Sem ela, a página do autor é esqueleto. "Onde é citado" sai sozinho, procurando o nome do autor nos textos escritos.

## As figuras

Só do acervo da colagem, em `estatico/figuras/`, pelo nome do arquivo sem extensão. O registro da figura segue o do texto: tema terreno, figura laica; tema elevado, figura sacra.

## Gerar e conferir

- `python3 build.py previa`: a prévia (links relativos, nada indexa, formulário simulado).
- `python3 build.py site`: o site (links limpos, sitemap, robots, formulário de verdade).
- Conferir links: `python3 checar_links.py saida/previa`.

Nada vai ao ar sem o Guiga aprovar. O site atual está em `gnosebaiana/viasimbolica`; o portal entra lá substituindo só o `index.html` e acrescentando as pastas novas.
