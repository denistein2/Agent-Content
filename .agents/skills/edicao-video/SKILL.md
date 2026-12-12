---
name: edicao-video
description: "Edição de vídeo da Stein Technology: corta, junta clipes, reenquadra (9:16, 4:5, 1:1), queima legenda, trata áudio e narração, gera capa e entrega o arquivo final verificado. Usa quando o Denis pedir para editar, montar, juntar, legendar ou reenquadrar um vídeo existente — Reel, amostra para lead ou peça do Loophoto. Nenhum vídeo é entregue sem verificação de frames e áudio; defeito residual é declarado, nunca escondido."
argument-hint: "[arquivo(s) de origem] [canal: reels|shorts|tiktok|feed|amostra-lead|loophoto] [o que editar]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.0.0"
  created: "2026-12-12"
---

# Edição de Vídeo — Stein Technology

Edita vídeo **existente** (gravado pelo Denis, gerado por IA ou recebido de
cliente/lead) até virar arquivo final pronto para o canal. É a skill que
faltava dos dois lados na auditoria de 2026-12-12: `video-curto` gera e
roteiriza, esta monta, corta, legenda e finaliza. Serve Reels/Shorts do
Denis, amostras personalizadas para leads e peças do Loophoto (conceito em
incubação — nunca apresentar como produto lançado).

## O limite da autonomia (não negociável)

- **Verificar antes de entregar, sempre.** O Denis exigiu: nunca mandar vídeo
  sem conferir frames e áudio para ele achar os bugs. Verificação é etapa da
  edição, não favor.
- **Defeito residual é declarado** na entrega (ex.: boca desenhada na máscara,
  letreiro ilegível ao fundo, corte seco). Esconder defeito é pior que o defeito.
- **Nada publica sem aprovação do Denis.** Esta skill entrega arquivo; postar
  é outro passo, com a pausa de postagem vigente respeitada.
- Nunca afirmar qual modelo gerou um clipe (Veo, Runway, Sora) nem custo de
  IA: a ferramenta de geração não expõe isso.
- Sem marca, personagem, logo ou interface de terceiros em peça pública.
  Inspiração de obra alheia fica no tom, nunca no símbolo.
- Selo de conteúdo de IA: as ferramentas de postagem não têm o botão; só no
  app. Nunca afirmar que o selo foi marcado sem verificar no post publicado.
- Número, depoimento e resultado só reais e verificados. Vídeo de amostra
  para lead usa só dados registrados do negócio — nada inventado.

## Fontes de verdade e ferramentas

- **ffmpeg/ffprobe locais** (`/usr/bin/ffmpeg`, versão 8.1.2 nesta VM): caminho
  principal fora do Space — corte, junção, reframe, legenda, áudio, capa.
- **Ação `startVideoEdit`** do Space Agent Content
  (slug `agent-content-deniss-tech`, via `artifact.invoke_action`): trim, join,
  caption e reframe com ffmpeg dentro do Space, entrega MP4 no chat. Usar
  quando o material já vive no Space (aba Edição de vídeo) ou o Denis pedir
  por lá; fora isso, ffmpeg local dá mais controle e deixa script reproduzível.
- Roteiro/copy da peça: `video-curto` (Reel) ou o roteiro da campanha
  (ex.: `~/workspace/loophoto/roteiro-campanha.md`). Edição executa o roteiro;
  não reescreve o texto sem o Denis mandar.
- Arquivos de trabalho em `~/workspace/<projeto>/`, clipes em `clipes/`,
  script de build ao lado do entregável (ver Passo 6).

## Formatos de saída por canal

| Canal | Resolução | Proporção | Observação |
|---|---|---|---|
| Reels / Shorts / TikTok | 1080×1920 | 9:16 | Zona segura: texto longe das bordas e da interface |
| Feed Instagram | 1080×1350 | 4:5 | Mesmo padrão dos cards de carrossel |
| Quadrado | 1080×1080 | 1:1 | Só quando o canal pedir |
| Amostra para lead | 1080×1920 | 9:16 | Pensado para WhatsApp: arquivo leve, legenda grande |

Codec padrão: H.264 + AAC em MP4, `yuv420p`, faststart
(`-movflags +faststart`) para tocar sem baixar inteiro. FPS do material
original, sem inventar frame.

## Passo 1 — Inventário do material

1. Listar os clipes recebidos/gerados e sondar cada um com ffprobe:
   duração, resolução, FPS, trilhas de áudio, codec.
   `ffprobe -v error -show_entries format=duration -show_entries stream=codec_type,width,height,r_frame_rate -of default=noprint_wrappers=1 <arquivo>`
2. Conferir contra o roteiro: cada cena tem clipe? Falta narração, trilha,
   capa? Clipe gerado com defeito visível já no inventário é marcado antes
   da montagem, não descoberto depois.
3. Definir com o Denis (ou pelo pedido dele): canal/formato, duração-alvo,
   legenda queimada ou não, narração existente ou só texto na tela.

## Passo 2 — Corte e junção multi-clipe

- Corte preciso com re-encode quando o ponto importa (hook, virada, fim):
  `ffmpeg -ss <início> -i <clipe> -t <duração> -c:v libx264 -c:a aac <corte.mp4>`
  (`-ss` antes do `-i` é rápido mas pode cortar em keyframe; para precisão,
  `-ss` depois do `-i` ou re-encode).
- Junção de clipes do mesmo formato: demuxer concat
  (`ffmpeg -f concat -safe 0 -i lista.txt -c copy`) só quando codec,
  resolução e FPS forem idênticos; senão, normalizar cada clipe antes
  (mesma resolução/FPS/áudio) e juntar com filtro `concat`.
- Transição só quando o roteiro pede; corte seco bem marcado vence
  transição decorativa. Sem cena duplicada nem "cutscene dentro da cena"
  (correção registrada do Denis no Reel do Naruto).
- Hook nos 3 primeiros segundos: a edição protege o hook — nada de respiro,
  logo ou tela preta antes da primeira imagem que prende.

## Passo 3 — Reframe

- Para 9:16 a partir de material horizontal: preferir crop guiado pelo
  assunto (`crop` + `scale=1080:1920`) quando o sujeito cabe; senão fundo
  desfocado da própria imagem (`split`, `scale`+`boxblur` atrás, original
  na frente) — nunca esticar (distorção) nem barra preta seca em Reel.
- Conferir nos frames de verificação se rosto/texto importante não foi
  cortado e se o texto na tela ficou dentro da zona segura do canal.

## Passo 4 — Legenda e texto na tela

- Legenda queimada a partir de arquivo `.srt`/`.ass` revisado:
  `ffmpeg -i <video> -vf "subtitles=legenda.srt:force_style='FontSize=...'"`.
  Fonte grande e legível no celular, contraste alto, no máximo 2 linhas.
- Transcrição automática é rascunho: revisar palavra por palavra antes de
  queimar, principalmente nome do negócio, número e termo técnico.
- Entregar também o arquivo de legenda (`.srt`) ao lado do MP4 quando o
  canal aceitar legenda separada; queimada é o padrão para WhatsApp/Reels,
  onde muita gente assiste sem som.
- Texto na tela segue o roteiro exato; erro de português em frame é defeito
  bloqueante — corrige e re-renderiza, não entrega "quase".

## Passo 5 — Áudio e narração

- Normalizar loudness para rede social (alvo aproximado −14 LUFS):
  `ffmpeg -i <video> -af loudnorm=I=-14:TP=-1.5:LRA=11`.
- Trilha por baixo da voz (ducking ou volume reduzido), sem competir com a
  narração; conferir início/fim sem corte brusco nem silêncio morto.
- Narração: se o roteiro tem narração e não há voz gravada, declarar na
  entrega que o áudio é ambiência/trilha sem voz (foi o caso da Campanha 001
  do Loophoto) — nunca fingir que há narração. Voz gerada (TTS) só com
  aprovação do Denis e rotulada como gerada quando a peça for pública.
- Sincronia: voz, legenda e imagem contam a mesma coisa no mesmo tempo;
  dessincronia perceptível é defeito bloqueante.

## Passo 6 — Script de build reproduzível

- Toda montagem vira script salvo junto do entregável
  (ex.: `~/workspace/<projeto>/build-<peca>.sh` ou `.py`), com os comandos
  ffmpeg exatos, entradas e saída. Corrigir um trecho é rodar o script de
  novo, não refazer a edição na mão (gargalo apontado na auditoria de
  carrosséis: build sem script custa refazer tudo).
- Nomear versões sem sobrescrever a aprovada: `peca-v1.mp4`, `peca-v2.mp4`;
  o arquivo final entregue tem nome claro com canal e data quando fizer
  sentido (ex.: `reel-gato-tech-9x16-2026-12-12.mp4`).

## Passo 7 — Verificação obrigatória antes de entregar

1. ffprobe no arquivo final: duração, resolução, FPS, codec, presença e
   duração da trilha de áudio batem com o pedido.
2. Extrair frames em tempos-chave (início/hook, cada virada de cena, meio,
   fim/cartão final) e **olhar cada frame**: texto legível e correto, rosto
   íntegro, sem marca de terceiros, sem frame preto/duplicado, zona segura
   respeitada.
   `ffmpeg -ss <t> -i <final.mp4> -frames:v 1 frame-<t>.png`
3. Conferir o áudio: volume, sincronia com legenda/imagem, corte no fim.
   Sem ferramenta de escuta, declarar o que foi conferido por medição
   (loudness, duração) e o que não foi ouvido.
4. Capa/thumbnail: extrair ou montar frame de capa legível em miniatura
   (rosto + texto curto), salva ao lado do MP4.
5. Só então entregar: link do arquivo final + duração/formato + o que foi
   verificado + defeitos residuais declarados + script de build.

## O que esta skill nunca faz

- Entregar vídeo sem verificação de frames e áudio.
- Esconder defeito residual ou entregar com erro de texto/legenda.
- Publicar, agendar ou enviar o vídeo para lead/cliente sem aprovação.
- Afirmar modelo gerador, custo de IA, métrica ou resultado não verificado.
- Usar marca/personagem de terceiros, ou voz/imagem de pessoa real sem
  consentimento registrado.
- Sobrescrever a versão aprovada ou montar sem script reproduzível.
- Esticar imagem, inventar frame ou "melhorar" número/depoimento na edição.
