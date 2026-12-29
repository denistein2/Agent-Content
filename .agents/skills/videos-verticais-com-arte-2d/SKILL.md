---
name: videos-verticais-com-arte-2d
description: "Produz vídeos verticais curtos (9:16, 15-20 s) com personagens de desenho usando arte oficial 2D, HTML/CSS/JS, captura quadro a quadro local, trilha própria e conferência visual. Use quando o pedido for Reels, Short, TikTok ou vídeo com personagens de desenho que precise ser fiel ao traço original, sem 3D e sem gastar créditos. Nunca publica nem agenda."
argument-hint: "[tema ou roteiro] [personagens] [duração-alvo]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.0.0"
  created: "2026-12-29"
---

# Vídeos verticais com arte 2D, quadro a quadro

Método local para transformar um roteiro curto em MP4 9:16 com personagens
fiéis à arte oficial 2D, sem gerador de vídeo por IA, sem 3D e sem crédito.
A cena é uma página HTML/CSS/JS determinística; cada quadro é capturado no
Chrome headless, a trilha é sintetizada e o MP4 é montado com ffmpeg.

## Regras fixas

- **Formato padrão:** 1080x1920 (9:16), 30 fps, 15-20 s. Em 20 s são 600
  quadros. Use outro formato só se o pedido definir.
- **Arte 2D oficial, nunca 3D:** nada de render, realismo ou anatomia
  inventada. Se a pose pedida não existir, use a arte oficial mais próxima
  com escala/rotação e declare a adaptação.
- **Texto em pt-BR correto:** acentos, cedilha e pontuação conferidos. Textos
  e CTA ficam entre y≈150 e y≈1150; a faixa inferior é reservada à interface
  de Reels/Shorts/TikTok. Personagens decorativos podem ocupar o rodapé.
- **Conteúdo seguro:** sem violência real, tema sensível, hospital, caixão ou
  promessa de ganho. Se o roteiro pedir algo assim, resolva em tom cômico ou
  recuse a parte e registre a troca.
- **Sem publicação e sem crédito:** não publique, agende, envie mensagem nem
  gaste crédito além do autorizado. Este método usa produção local e custo
  zero de geração; se o pedido exigir IA paga, isso é decisão separada do
  usuário.
- **Repo público não guarda arte de terceiros:** sprites oficiais e fontes
  externas ficam no projeto local privado, com origem anotada. Aqui entram só
  o método, scripts e textos próprios.

## 1. Fechar roteiro e estrutura

- Se houver roteiro, siga cena a cena com tempos e textos exatos. Se não
  houver, escreva gancho visual nos 2 primeiros segundos, desenvolvimento e
  CTA com pergunta que puxe comentário.
- Liste cada cena com intervalo, personagem, pose/ação e texto em tela.
- Grave tudo em um único `brief.json`: fonte de verdade para fps, duração,
  limites de cena, textos, preview, QA e entrega. Não duplique tempos e
  textos em vários scripts.

```json
{
  "id": "tema-em-slug",
  "fps": 30,
  "duracao": 20,
  "largura": 1080,
  "altura": 1920,
  "cenas": [
    {
      "id": "gancho",
      "inicio": 0,
      "fim": 2,
      "personagens": ["<nome>"],
      "texto": "<texto exato em pt-BR>",
      "acao": "<pose e movimento>"
    }
  ]
}
```

- A última cena fecha em `duracao`; cada quadro pertence a uma única cena.
  Faça as contas em quadros: `inicio_quadro = round(inicio * fps)` e
  `fim_quadro_exclusivo = round(fim * fps)`.
- Se o roteiro não disser a origem de uma fala ou número, não invente fato
  na tela. Marque suposições visuais no relatório de entrega.

## 2. Obter e conferir a arte 2D

- Baixe arte oficial 2D de fonte confiável (ex.: artwork oficial de Pokémon
  pela PokéAPI) para `assets/`, com script de download e registro de URL,
  data e origem. Salve os originais sem alteração.
- Abra cada personagem e confira cores, orelhas, cauda, marcas e número de
  membros. Se não houver a pose exata, use a mais próxima e registre.
- Figura humana genérica pode ser SVG vetorial simples, assumidamente uma
  aproximação do estilo e sem insígnia, logo ou marca. Nunca redesenhe um
  personagem oficial de memória.
- Normalize com script (topo/base alinhados, escala consistente, sem
  esticar). Não cubra transparência com fundo branco nem use sombra 3D.

## 3. Montar a cena determinística

- Separe em `scene.html`, `styles.css`, `scene-core.js` e `scene-anim.js`.
  A página tem 1080x1920, `overflow: hidden` e uma função global
  `window.__setTime(t)` que posiciona todos os elementos só pelo tempo `t`
  em segundos.
- Use uma função por cena e transformações 2D: bob, squash, rotação,
  translação, ecos e partículas. Sem animação CSS por relógio, sem
  `Math.random()` sem semente e sem lip-sync.
- Empilhe fundo, personagens, partículas e texto, nesta ordem. Confete,
  brilho e respingos nunca podem cobrir letras; recorte a área do texto ou
  passe as partículas para trás dele.
- Carregue fontes e imagens antes de capturar: `document.fonts.load`,
  `document.fonts.ready` e `img.decode()`. Prefira fontes e assets locais
  para o render não depender da rede.
- Evite flash agressivo: prefira transições suaves e não repita piscadas
  fortes. Se houver flash branco, limite a poucos quadros e registre no
  relatório para quem tem fotossensibilidade.

## 4. Prévia antes do lote

- Crie `preview.mjs` com Playwright/Chrome headless e `sharp` para capturar
  tempos-chave: 0,5 s e 1 s do gancho, início/meio/fim de cada cena, trocas
  de cena, prêmio e CTA.
- Monte uma folha de contato com miniaturas (ex.: 4 colunas de 360x640) e
  rótulo de tempo. Abra a folha e depois abra em resolução cheia só os
  quadros com texto ou encaixe crítico.
- Só depois de a prévia passar siga para os 600 quadros. Um erro de texto
  pego aqui custa um preview; pego depois do render custa um lote inteiro.

## 5. Renderizar quadro a quadro

- O script `render.mjs` abre `scene.html` no Chrome headless via
  `playwright-core`, com viewport 1080x1920 e `deviceScaleFactor: 1`.
  Argumentos úteis: `--hide-scrollbars`, `--force-color-profile=srgb`,
  `--disable-lcd-text`, `--font-render-hinting=none` e, se os assets locais
  exigirem, `--allow-file-access-from-files`.
- Para cada quadro `f` de `0` a `total - 1`, chame `window.__setTime(f / fps)`
  e capture `frames/f_<f com 4 dígitos>.png` com `page.screenshot`.
- Nome estável é contrato: `f_0000.png` até `f_0599.png` em 20 s a 30 fps.
  Registre erros de `pageerror` e confira no fim se houve algum.
- Grave o log do lote em arquivo (ex.: `build.log`) e imprima só progresso
  a cada 60 quadros. Em falha, leia o fim do log e procure a primeira causa.

## 6. Corrigir sem refazer o vídeo inteiro

- O render inicial pode apagar `frames/`; uma correção nunca apaga os
  quadros existentes. Use um `rerender.mjs` que aceite intervalo inclusivo
  `--de 450 --ate 599` e sobrescreva só esses PNGs.
- Calcule o intervalo pela cena: 15,0-20,0 s a 30 fps são os quadros 450 a
  599. Se a mudança for de áudio ou de legenda externa, não recapture imagem.
- Se o CSS/JS compartilhado mudou e afeta cenas anteriores, teste a prévia
  nelas antes de supor que o cache é válido. Reaproveite só o quadro cujas
  entradas não mudaram.
- Depois da correção parcial, recapture os quadros afetados e remonte o MP4
  com todos os 600 PNGs. Não redesenhe cenas que já passaram.

## 7. Trilha e medição de áudio

- Gere a trilha original em Node/Python com semente fixa, ou com ffmpeg:
  WAV 44,1 kHz, estéreo, sem sample de terceiros. Arquivo sugerido:
  `track.wav`. Se o roteiro pedir fanfarra, ticks e chimes, sincronize os
  eventos pelos tempos das cenas.
- Meça o volume e grave o log, sem despejar a saída inteira na conversa:

```bash
ffmpeg -hide_banner -nostats -i track.wav -af ebur128=peak=true -f null - 2> qa/audio.log
```

- Leia só o resumo final: meta de referência é cerca de -14 LUFS integrado
  e pico real em -1 dBTP ou menos. Se o pico passar, reduza o ganho e meça
  de novo. Registre os valores medidos.
- Sem escuta humana, declare "áudio não ouvido; conferido só por medição".
  Vídeo mudo é aceitável se o pedido permitir: declare e ofereça a trilha da
  plataforma em vez de afirmar que há música.

## 8. Montar o MP4

- Use o ffmpeg local ou o `ffmpeg-static` instalado no projeto. O alvo é
  H.264 High, `yuv420p`, bt709, 30 fps constantes, AAC 44,1 kHz estéreo e
  `faststart`:

```bash
ffmpeg -y -hide_banner -loglevel error \
  -framerate 30 -i frames/f_%04d.png -i track.wav \
  -vf "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p" \
  -c:v libx264 -preset slow -crf 18 -profile:v high -level 4.2 \
  -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -c:a aac -b:a 192k -ar 44100 -ac 2 -shortest -movflags +faststart saida.mp4
```

- Confirme no `ffprobe` e na decodificação completa: duração (ex.: 20,00 s),
  1080x1920, 30 fps, 600 quadros, H.264 High, `yuv420p`, bt709, AAC estéreo,
  tamanho e SHA-256. Registre o SHA-256 do MP4 final no relatório.

## 9. Capas

- Extraia o quadro do gancho em cerca de 1,0 s como capa principal e um
  segundo quadro forte (prêmio ou CTA) como alternativa, ambos em PNG e JPG
  1080x1920.
- Escolha quadros sem partículas sobre o texto e confira legibilidade em
  miniatura. Capa não é arquivo separado do vídeo: é um quadro dele ou do
  mesmo build.

## 10. QA obrigatório antes de entregar

- Gere folhas de contato a partir do **MP4 final**, não só dos PNGs de
  origem, cobrindo início/meio/fim de cada cena e as transições. Para 20 s,
  algo entre 30 e 40 quadros em 2 folhas é suficiente; os quadros podem ser
  extraídos com `ffmpeg` e reduzidos com `sharp`.
- Abra as folhas e também os quadros em alta resolução onde o texto decide:
  gancho, cards, prêmio e CTA. Verifique:
  - texto exato, em pt-BR, sem erro de ortografia, com acentos e cedilha;
  - nenhuma letra atrás da UI, cortada ou coberta por partícula;
  - personagem reconhecível, fiel ao desenho e com anatomia correta;
  - sem quadro preto, duplicado ou salto de continuidade;
  - trilha medida, sincronia visual coerente e nenhum silêncio acidental;
  - MP4 com os valores técnicos conferidos no passo 8.
- Defeito bloqueante (texto errado, corte de personagem, UI cobrindo texto,
  arquivo que não decodifica) corrige-se e refaz o QA no arquivo novo. Defeito
  residual (pose adaptada, figura vetorial, áudio não ouvido, flash curto)
  entra no relatório com honestidade. Não entregue como perfeito.

## 11. Entrega e relatório

- Pasta de entrega com: MP4 final, capa principal e alternativa em PNG/JPG,
  `track.wav`, `legenda-e-titulos.md`, `relatorio-entrega.md` e `qa/` com as
  folhas de contato. Guarde o build (scripts, `brief.json`, `frames/`) em
  pasta de trabalho local.
- Ordem da resposta: link do MP4 e das capas; ficha técnica resumida;
  legenda para Threads/Instagram e título para Shorts/TikTok; defeitos e
  suposições; decisões que dependem do usuário; confirmação de que nada foi
  publicado, agendado ou enviado.
- Na legenda, faça pergunta que puxe comentário, chamada para seguir e aviso
  de que é brincadeira sem promessa de ganho. Use só @, números e dados que
  o usuário forneceu ou que foram verificados.
- Liste defeitos e direitos: arte adaptada, personagem vetorial genérico,
  áudio sintético não ouvido, partículas/flashes, direitos de imagem da arte
  oficial de terceiros. Publicar ou gastar crédito continua sendo decisão do
  usuário.

## Critérios de pronto

- MP4 9:16 com duração, fps, codecs e contagem de quadros conferidos.
- Prévia e QA visual do arquivo final abertos e aprovados; textos exatos.
- Capas principal e alternativa geradas e conferidas.
- Relatório com provas, suposições, defeitos residuais e decisões pendentes.
- Nenhuma publicação, agenda, mensagem ou crédito gasto sem autorização.

Em produções longas, use a skill `economia-de-tokens-em-video` para
registrar estado, reaproveitar quadros por intervalo e retomar sem reler
logs ou imagens já aprovados.
