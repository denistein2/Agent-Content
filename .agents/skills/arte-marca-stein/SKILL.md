---
name: arte-marca-stein
description: "Cria a arte única de feed no padrão Stein (fundo escuro, S azul/roxo, título em duas frases e cartões coloridos com desenho) que mostra o que a marca faz e o que ela vende. Use sempre que o Denis pedir arte, imagem, card ou post de produto, vitrine de produtos, 'o que eu faço e o que eu vendo', resposta visual a um post do Threads, ou disser 'no padrão daquela arte'. Serve também para a marca de um cliente. Não use para carrossel, foto real, personagem ou GIF."
metadata:
  author: Stein Technology
  version: "1.1.0"
  date: "2026-12-23"
---

# Arte da marca — "o que eu faço, o que eu vendo"

Nasceu em 23/12/2026, da resposta ao post "show me what you make and what you
sell". O Denis aprovou logo, marca, posição e cores. O que fez funcionar: a
arte **responde uma pergunta em três segundos** e **mostra** cada produto com um
desenho, em vez de listar nomes.

## Quando usar e quando não

- **4 cartões (panorama):** tudo o que a marca oferece, numa imagem só.
- **1 cartão com tela real:** um produto por post, com um print grande do sistema.
  É o padrão para divulgar produto que já tem tela.
- **1 cartão com desenho:** um produto por post, quando ainda não há tela boa.
- Com 2 ou 3 produtos, faça uma arte de produto único para cada um. A grade foi
  desenhada para 4, e com menos sobra buraco.
- Vários slides, foto real, personagem ou animação: siga `carrossel-com-imagens`
  ou `agent-content-carousel-studio`, que têm padrão próprio.

## 1. Escrever antes de desenhar

Confira na fonte (repositório, documentos, ou o Denis) o que existe **hoje**.
O estado dos produtos muda, e os exemplos desta pasta são de 23/12/2026.

| Parte | Como escrever | Exemplo |
|---|---|---|
| Título, linha 1 | "Eu faço" + a coisa, em até 3 palavras | Eu faço sistema. |
| Título, linha 2 | "Eu vendo" + o que o cliente **sente ou ganha** | Eu vendo sossego. |
| Nome | O nome do produto, sem explicação | LeadGen |
| Frase | "Vendo" + o que o cliente **leva**, até 50 letras | Vendo site e lista de empresas pra prospectar |
| Selo | O estado real, em 1 ou 2 palavras | em piloto · com implantação · no ar · disponível |
| Rodapé | Perfil à esquerda, uma credencial verdadeira à direita | 10+ anos de ERP, direto de Porto Alegre |

A força está no contraste entre as duas linhas do título: a primeira é seca, a
segunda é humana. Se a segunda também for técnica ("Eu vendo automação"),
reescreva.

O selo é o que permite divulgar produto ainda em construção sem enganar
ninguém. Por isso ele nunca sai, nem quando "em piloto" parece fraco.

Fica fora da arte: preço, número de clientes, resultado prometido, depoimento,
link que não foi testado e marca de parceiro sem autorização dele.

Se o post de origem estiver em outra língua, faça uma versão nessa língua para a
resposta e uma em português para o perfil. Traduza a ideia, não a palavra:
"sossego" virou "peace of mind".

## 2. O padrão visual

**Posição** (1080 × 1350, margem de 56 em toda a volta), de cima para baixo:

1. Logo S + nome, pequeno, no canto superior esquerdo. Ele assina; quem chama é o título.
2. Título em duas linhas, alinhado à esquerda, de 72 a 102 px.
3. Cartões: o desenho em cima, no painel colorido; nome e frase embaixo.
4. Rodapé em uma linha.

**Cores da marca** (em `assets/marca-stein.json`):

| Uso | Cor |
|---|---|
| Fundo | `#0A0B1A` |
| Cartão | `#171930` |
| Texto | `#FFFFFF` |
| Título, linha 2 | `#B9B4FF` |
| Frase do cartão | `#CFCBFF` |

O lilás marca sempre **o que se vende**: a linha 2 do título e a frase de cada
cartão. O branco marca **o que se faz**. É assim que o olho liga as duas partes
sem legenda, então não use lilás em outro lugar.

O degradê azul/roxo fica só no logo. No fundo ou nos painéis ele enfraquece a marca.

**Cor de cada produto** (o produto mantém a cor em todas as artes):

| Produto | Painel | Situação |
|---|---|---|
| Agent Content | `#7C3AED` | aprovada em 23/12/2026 |
| ERP Food Control | `#15803D` | aprovada em 23/12/2026 |
| LeadGen | `#0E7490` | aprovada em 23/12/2026 |
| Consultoria de IA | `#4F46E5` | aprovada em 23/12/2026 |
| Service Desk | `#1D4ED8` | sugestão, ainda não usada |
| FunilMaker | `#BE185D` | sugestão, ainda não usada |
| Stein Vitrine | `#B45309` | sugestão, ainda não usada |

**Letras:** Poppins 700 no título e nos nomes, Inter no resto. O menor texto tem
24 px, porque no celular a arte aparece com um terço do tamanho.

Estas cores são da arte de divulgação. As telas do sistema seguem
`docs/design-tokens.md`.

## 3. Desenhar a cena

Há cinco cenas prontas em `assets/cenas/`: `conteudo` (vídeo e post), `caixa`
(produtos e cupom), `prospeccao` (mapa e site),
`plano` (passos numerados) e `chamado` (fila de suporte e conversa).
Reaproveite quando servir. Para um produto novo, crie um SVG novo:

- `viewBox="0 0 474 206"`, sem fundo (a cor vem do painel).
- Desenhe **a coisa que o cliente veria**: a tela, o cupom, o post. Ícone
  genérico (engrenagem, foguete, cérebro) não mostra nada.
- Formas chapadas, cantos arredondados, sem sombra e sem degradê. Uma peça
  branca grande puxa o olho; as outras ficam num tom escuro da cor do painel.
- Deixe livre o canto superior esquerdo, cerca de 240 × 70, que é do selo.
- As peças podem sair pela borda de baixo, como se continuassem. Texto não pode.
- No máximo 3 palavras curtas, em letra de 22 ou mais. O que muda por idioma vai
  como `{{chave}}` e é preenchido em `textos` no JSON.
- Linha de fundo que pode passar atrás do selo leva `data-fundo="1"`.
- Nada de número, nome de cliente ou tela que pareça dado real.

## 4. Usar a tela real

Em 23/12/2026, uma olhada nos anúncios ativos da Meta mostrou que os sistemas
concorrentes quase sempre exibem a tela ou o equipamento, um produto por vez.
O desenho explica a ideia; a tela prova que o produto existe.

- Tire o print do sistema **rodando de verdade**, sem redesenhar a tela. Dá para
  rodar uma cópia descartável com respostas simuladas no lugar do banco.
- Dados sempre inventados: nada de cliente, venda, telefone ou preço real.
- Mostre um momento só, com 2 ou 3 itens (ex.: carrinho com total). Tela cheia
  de menu fica ilegível no celular.
- Use a versão de celular do sistema, em 4x (1560 px de largura), e recorte perto
  de 1560 × 1584. O script reprova print pequeno, baixo ou alto demais.
- No cartão, troque `cena` por `tela` (caminho do PNG, relativo ao JSON) e inclua
  `"nota": ["Tela real do sistema", "com dados de exemplo"]`. A nota é
  obrigatória: ela mostra a prova e avisa que os dados são inventados.

Para comparar duas artes, mude **uma coisa só** (tela ou desenho) e repita título,
frase, texto do post e horário. Um par de posts dá uma pista, não uma prova.

## 5. Montar e conferir

Copie `assets/exemplo-panorama.json` ou `assets/exemplo-produto.json`, troque o
conteúdo e rode a partir da pasta desta skill:

```sh
python3 scripts/render.py minha-arte.json saida/Stein_tema_PT.png
```

Precisa de Playwright com Chromium (`pip install playwright` e
`playwright install chromium`) e das fontes Poppins e Inter, instaladas ou com
internet para baixar.

O script ajusta o título, mede a arte e reprova: texto cortado, frase com mais
de duas linhas, selo em cima do desenho, painel claro demais, fonte que não
carregou, blocos colados. Quando reprova, o arquivo sai com `_REPROVADA` no nome.
Corrija encurtando o texto ou mexendo na cena; diminuir a letra só esconde o problema.

Medida não é olho. Depois de aprovada, **abra o PNG** e responda:

1. Em três segundos dá para dizer o que a marca faz e o que vende?
2. Dá para ler tudo com a imagem reduzida a 360 px de largura?
3. Cada desenho lembra o produto sem precisar ler o nome?
4. Cada frase e cada selo é verdade hoje?

Sem Playwright: monte a mesma arte na ferramenta de design disponível, com as
medidas da seção 2, e avise que as medidas automáticas não rodaram.

## 6. Entregar

- PNG por idioma, com nome no formato `Stein_<tema>_<PT|EN>.png`.
- O texto do post para colar junto, curto e terminando com uma pergunta.
- O que ficou de fora e por quê, e o que o Denis precisa confirmar.
- Cópia no Google Drive: Claude › Agent Content › data do dia. Envie como imagem,
  com a conversão para formato Google **desligada**; ligada, o Drive transforma
  o PNG em documento de texto. Confira o tipo do arquivo depois do envio.
- Quem publica é o Denis.

## Outra marca (cliente)

Copie `assets/marca-stein.json`, troque nome, logo (SVG na mesma pasta), cores e
fontes, e passe com `--marca`. A posição, a regra das duas cores (faz / vende) e
as conferências continuam iguais. Use só logo e cores que o cliente autorizou.
