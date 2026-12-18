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
| Carta inteira | `conteudo/cartas/<n>.md` | `/cartas/<n>-<slug>/` |

O que não é texto corrido fica em `dados.py`: os sete planetas, os doze signos, as casas, os aspectos, as dignidades, as cartas (título e primeira frase), as aulas (vídeos do YouTube), a biblioteca (obras, livros e sumários) e os produtos.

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

## O esqueleto

Os 168 cruzamentos ainda não têm arquivo. Enquanto não têm, o gerador monta a página sozinho a partir dos dados: a natureza (o resumo do planeta), o modo (o resumo do signo ou da casa), a condição ou a posição, e um bloco marcado como lugar do texto. Quando o arquivo existir, ele substitui o esqueleto inteiro.

No site de verdade (`python3 build.py site`), as páginas em esqueleto saem com `noindex` e ficam fora do `sitemap.xml` e da busca, até serem escritas.

Duas dependências do esqueleto, para não quebrar sem querer:
- o título da primeira seção de cada signo vira a imagem do signo nos cruzamentos ("no modo do fogo que começa");
- o `resumo` de cada planeta, signo e casa vira o primeiro parágrafo dos cruzamentos.

## As figuras

Só do acervo da colagem, em `estatico/figuras/`, pelo nome do arquivo sem extensão. O registro da figura segue o do texto: tema terreno, figura laica; tema elevado, figura sacra.

## Gerar e conferir

- `python3 build.py previa`: a prévia (links relativos, nada indexa, formulário simulado).
- `python3 build.py site`: o site (links limpos, sitemap, robots, formulário de verdade).
- Conferir links: `python3 checar_links.py saida/previa`.

Nada vai ao ar sem o Guiga aprovar. O site atual está em `gnosebaiana/viasimbolica`; o portal entra lá substituindo só o `index.html` e acrescentando as pastas novas.
