---
name: reel-chroma
description: Edita os Reels que Guiga grava todo dia em chroma key (fundo verde), do roteiro no Notion e do vídeo bruto no Drive até o reel pronto, no padrão aprovado da Via Simbólica (cortes justos, legenda, colagem flamenga, zooms nas palavras-chave, trilha instrumental discreta). Use sempre que ele disser que subiu, gravou ou quer editar um vídeo ou reel, falar em chroma key, fundo verde, "o vídeo de hoje", no próximo vídeo da série ou no roteiro dele, ou pedir ajuste em um reel já editado.
---

# Reel em chroma key

Padrão aprovado em 23/12/2026 no primeiro vídeo (Áries, Leão e Sagitário: 2min48 de bruto, 55 s no ar, publicado).
A regra que decide tudo: **o vídeo peca por excesso, não por falta**. A dinâmica vem dos cortes; imagem, som e movimento só entram onde significam algo.

Carregue antes a skill `identidade-via-simbolica` (cores, fontes, figuras).

## De onde vem cada coisa
Buscar as três sem perguntar. Só perguntar se faltar uma delas ou se não der para saber qual vídeo é.

1. **Roteiro, no Notion:** Casa 5 (obras, criações) › **Roteiros**, uma página por vídeo, com o tema no título. É a fonte do texto: dele saem a grafia das legendas, a ordem das ideias e a conferência das falas.
   - **O que está em negrito no roteiro é palavra-chave**: vai grande e em dourado, com zoom.
   - Ele improvisa. Se a fala e o roteiro divergem, a legenda segue a fala.
2. **Vídeo bruto, no Drive:** Conteúdo › Instagram › **Reels chroma key**. O nome do arquivo é um código, sem o tema: pegar o mais recente e confirmar pela transcrição que é o do roteiro.
   - Achar o id pelo conector do Drive. O conector só baixa até 10 MB, então baixar por link:
     `curl -L -o src.mp4 "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"`
   - Se vier uma página HTML em vez do vídeo, o acesso por link está fechado: pedir que ele abra como **Leitor**, nunca Editor.
3. **Padrão e motor, no GitHub:** esta skill.

O repositório é público: nunca gravar nele links ou ids do Drive e do Notion, roteiros ainda não publicados nem vídeos.

Hosts que o ambiente precisa liberar: `drive.google.com`, `drive.usercontent.google.com`, `www.wga.hu`.

## Entrega
O MP4 pronto para postar, com uma lista curta do que foi escolhido. Quando ele aprovar uma mudança de padrão, atualizar este arquivo no mesmo dia.

## Cortes
- Nunca mostrar Guiga se abaixando ou levantando para ler o roteiro. Conferir o primeiro e o último quadro de cada trecho.
- Tirar silêncios, falsos começos e frases repetidas; de cada frase, a melhor tomada.
- Fala a 1,07x. Manter as atuações dele (espiar, olhar para o lado, colar na câmera).

## Transições
- O padrão é o **corte seco**.
- **Suave** (o fundo se dissolve em cerca de meio segundo, ele continua nítido): só na virada de capítulo, em uma virada de sentido e no fecho.
- **Zoom** (chega e assenta em 1/3 de segundo): dá ênfase, então só onde há ênfase. No primeiro vídeo foram 6.
- **Aproximação curta** do rosto quando a mesma cena continua em outro corte.
- Proibidos: fogo, varrida, giro, quique, flash. As figuras entram e assentam.

## Palavras e legenda
- Legenda do começo ao fim, **sem animação nenhuma**, parada até durante os zooms.
- Destaque só por cor: dourado na palavra que carrega o sentido.
- O que diferencia uma coisa da outra (a diferença específica: "pessoalmente", "socialmente", "espiritualmente") aparece grande, em dourado, com o termo comum ("forte") em branco embaixo.
- Quando a palavra já está grande na tela, a legenda não a repete em dourado.

## Som
- Música de fundo sempre: **instrumental, sem letra, bem discreta**, cerca de 18 LU abaixo da voz e recuando enquanto ele fala. `musica.py` compõe uma trilha original (violão, harpa, cordas), com os acordes nas viradas de capítulo.
- Efeitos: poucos e baixos, só com significado (espada no guerreiro, coroa no rei, sino no sacerdote). Foram 8 em 55 s; nunca um para cada coisa que entra.
- Tudo original, sem direito autoral. Final em -14 LUFS.

## Imagens
- Pinturas flamengas e do tempo delas, em domínio público, da Web Gallery of Art. Figura recortada na frente do fundo e atrás dele.
- Silhueta que ganha cor quando ele diz a palavra. O "?" fica só na abertura.
- Recorte automático falha em figura escura: recortar à mão, por polígono.

## Como fazer
Trabalhar numa cópia de `motor/` no scratchpad, nunca no repositório.

1. `bash preparar.sh <pasta da skill de identidade> <video.mp4>`: pinturas, fontes, dependências.
2. `v/bin/python palavras.py src.mp4`: tempo de cada palavra (o modelo está no topo do arquivo).
3. Em `edit.py`, reescrever as cenas (`c_*`) e a lista `S`: entrada, saída, cena, escala, transição (`None`, `'punch'`, `'zoom'`, `'suave'`) e legendas com `*destaque*`. Os tempos são os do vídeo bruto. Os do arquivo são do primeiro vídeo e servem de exemplo; `ARQ`, `CX`, `som.py` e `musica.py` também têm tempos ou nomes de cena dele.
4. `v/bin/python edit.py sheet folha.jpg 10:0.5 14:0.9`: folha de conferência (trecho:fração).
5. `v/bin/python musica.py && v/bin/python som.py`; `v/bin/python edit.py render` (cerca de 3 min; aceita ids, como `render 18,19`); `bash montar.sh reel.mp4`.
6. Conferir: folha a cada 0,5 s do vídeo final, quadros de cada transição, volume, e transcrição do vídeo pronto contra o roteiro.

O áudio não pode ser ouvido por Claude: dizer isso e pedir que ele escute no celular e com fone.
