---
name: carrossel-com-imagens
description: "Gera carrosséis para Instagram/Threads COM imagens de verdade: busca fotos reais na internet, baixa, remonta cada slide (foto + texto) no padrão Stein e verifica legibilidade. Usa quando o Denis pedir um carrossel ou quando um carrossel gerado sair só com texto. Fallback: gera prompt .md para o Nano Banana (Gemini) quando não há foto usável."
argument-hint: "[tema do carrossel] [quantidade de slides]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.1.1"
  updated: "2026-12-15"
---

# Carrossel com Imagens

Carrosséis para Instagram/Threads com **foto real em cada slide** — nunca só
texto sobre fundo escuro. O método abaixo é o que foi usado nos carrosséis
do Radar 05/12/2026 (custo de IA e transformar curiosidade em clientes):
13 de 13 slides com foto, 0 pendentes.

## Quando usar

- O Denis pedir um carrossel (Instagram ou Threads).
- Um carrossel gerado sair só com texto, sem nenhuma imagem.
- Refazer um carrossel existente adicionando fotos.

## O método, passo a passo

### 1. Parte do roteiro — nunca mudar o texto

Cada slide já tem título + texto exato (do roteiro, do post de origem ou do
slide atual). O texto do slide **não muda uma palavra** na reconstrução.
Se o roteiro não existir, pede ao Denis antes de inventar texto.

### 2. Busca de fotos — uma por slide

Usa o image-search (ver `/opt/muse/skills/image-search/SKILL.md`):

```sh
/opt/hatch/bin/image-search "<tema do slide>" --max-results 5
```

- Uma foto por slide, **coerente com o tema daquele slide** (ex.: mão
  robótica para a capa de custo de IA; confeiteira entregando pedido para
  a capa de curiosidade em clientes).
- Prefere `media_url` HTTPS simples, sem credenciais, query ou fragmento.
- Faz o **preflight** antes de baixar (HEAD com referer de outra origem;
  aceita só 2xx com content-type de imagem) e baixa com timeouts limitados.
- Rejeita: foto com marca d'água, 403/404, que não carrega ou instável.
- Guarda as fotos em `~/workspace/fotos-carrosseis/` (ou na pasta do
  projeto) e verifica os magic bytes (são imagem mesmo).

### 3. Montagem — o padrão Stein

- **Formato: 1080x1350 (vertical 4:5)** — melhor para o feed do Instagram
  que o quadrado 1080x1080.
- **Layout:** foto na metade superior com gradiente escuro na base +
  painel escuro Stein embaixo com o texto.
- **Tokens:** fundo `#0B0D12`, azul `#1F5EFF`, texto branco, handle do
  perfil de destino aprovado no manifesto (perfil ativo conforme
  conteudo-social; @deniss.tech está estacionado), numeração `01 / 07`,
  bolinhas de progresso. Numeração e bolinhas valem só neste modo foto.
- **Legibilidade acima de tudo:** o texto fica no painel escuro, nunca
  direto sobre área clara da foto. Se a foto for clara, usa overlay escuro.
- Salva em **pasta nova v2** (`carrossel-<tema>-v2/`), com
  `slide-01.png`, `slide-02.png`... — **nunca apaga os originais**.

### 4. Verificação — ler cada slide

Lê **cada PNG gerado, um por um**, e confere:

- Texto legível (contraste, tamanho, nada cortado).
- Foto nítida e coerente com o tema do slide.
- Nada sobreposto (texto sobre foto sem overlay, numeração cortada).
- Corrige os slides ruins antes de entregar. Só entrega o que passou.

### 5. Entrega

- Anexa os slides no chat (um por linha) e informa as pastas.
- Diz quantos slides ficaram com foto real e se algum ficou pendente.

## Fallback — quando não há foto usável

Se a busca não achar foto boa para um slide, ou o download falhar:

1. **NÃO entregues o slide como "pronto" sem imagem.**
2. Gera um arquivo `.md` com **um prompt por slide pendente para o
   Nano Banana (Gemini)**: descreve a imagem a gerar — estilo, composição,
   cores Stein, **sem texto na imagem**, formato vertical 4:5.
3. Diz ao Denis, com estas palavras: **"Denis, preciso que o Gemini gere
   as imagens do carrossel X"** — e entrega o `.md` para ele mandar ao
   Gemini Pro / Nano Banana.

## Roteamento de formato — foto real × personagem ilustrado × animado

Mesclado em 2026-12-12 de `agent-content-carousel-studio` (main do repo
denistein2/Agent-Content) e `animated-gif-carousel` (PR #9 do mesmo repo).
São três formatos, não três skills concorrentes — escolher um por peça:

- **Foto real** (método acima): prova, bastidor, produto, pessoa real do Denis.
  Padrão quando existe foto usável e a peça pede verdade observável.
- **Personagem ilustrado recorrente** (Carousel Studio): história visual única
  com mascote/personagem fixo, narrativa comparativa erro × acerto. Usar quando
  a continuidade do personagem é o ativo (série, fábula, comparativo).
- **Animado** (seção abaixo): elementos internos se movem — preferência
  registrada do Denis. Usar quando o movimento carrega a ideia; nunca slideshow
  de slides estáticos disfarçado de animação.

Não existe quarto formato obrigatório de "só texto": um carrossel textual
(cards com título e frases, sem foto nem personagem) só entra se o manifesto
aprovado pedir, e mesmo assim segue as checagens de legibilidade e glifos.

### Proporção e rodapé por modo (o manifesto aprovado manda)

| Modo | Proporção padrão | Rodapé / numeração |
|---|---|---|
| Foto real (esta skill) | 4:5, 1080×1350 | numeração e bolinhas do padrão Stein |
| Personagem ilustrado (Carousel Studio) | 1:1, 1080×1080, ou o que o manifesto pedir | proibido guia, contador ou texto de produção |
| Animado (seção abaixo) | 4:5, 1080×1350 | conforme manifesto do card |

Um benchmark externo em 3:4 (1080×1440) não muda nenhum padrão: só vale se o
manifesto da peça pedir. Peça de conversão segue o CTA único da seção "Peça de
conversão" de conteudo-social em todos os modos.

### Personagem ilustrado — ponteiro para o método canônico

O método de personagem (manifesto, âncoras, bloqueios de identidade e quality
gate G0–G6) vive só em `.agents/skills/agent-content-carousel-studio/SKILL.md`,
que é a fonte canônica do carrossel. Esta skill não repete esse método: quando o
formato for personagem ilustrado, siga o studio e use esta skill só para a
montagem e a entrega.

## Carrossel animado — movimento interno (GIF/MP4)

Mesclado da PR #9 (`animated-gif-carousel`, draft). Padrão: 4 cards
(gancho → conceito → aplicação → CTA), 4:5, 1080×1350, loop de 3–5 s por card.

1. **Manifesto por card:** copy exata, objetos animados, áreas estáticas,
   movimento, duração, dimensões. Aprovar o primeiro frame como referência.
2. **Render:** preferir animação por camadas (SVG/CSS/Remotion ou equivalente)
   para tipografia e fundo ficarem imóveis. Alternativa: spritesheet 3×3
   (9 células iguais, sem separadores/margem/numeração, uma folha por card) —
   texto, posição e composição rigorosamente iguais entre células; animar
   olhos, mãos, LEDs, órbita, gráficos, cursor. Nunca animar o slide inteiro
   nem entregar spritesheet como GIF. Sem ferramenta de geração/edição:
   entregar storyboard e marcar BLOCKED, nunca simular render.
3. **Montagem:** `scripts/assemble.py` desta skill (trazido da PR #9) converte
   spritesheet validada em GIF em loop + MP4:
   `python3 scripts/assemble.py sheet.png output/01 --rows 3 --cols 3 --ms 400`
   (requer Pillow; MP4 requer ffmpeg/libx264; `--gif-only` dispensa o MP4).
   O script rejeita grade que não divide exato e sequência estática, e
   conserva a resolução da célula — upscale não é HD nativo. Loop contínuo,
   sem flash nem corte abrupto; 12–24 fps na animação, MP4 a 30 fps.
4. **QA:** abrir e reproduzir cada GIF/MP4; conferir quantidade, proporção,
   resolução, movimento real, texto estável, continuidade, legibilidade no
   celular, ordem e CTA. Drift visual evidente ou texto errado reprova.
   Gates: G0 fatos/copy · G1 design/manifesto · G2 artefato real com playback
   confirmado · G3 qualidade/consistência · G4 aprovação humana explícita.
   Status PASS/FAIL/BLOCKED/NOT_VERIFIED — sem evidência, não declarar PASS.
5. **Pacote e publicação:** pasta por dia/campanha, arquivos numerados, GIF e
   MP4 por card, poster PNG opcional, roteiro, legenda, manifest e QA; ZIP.
   Verificar requisitos atuais da plataforma (GIF nem sempre é suportado no
   upload — usar MP4 por card); publicação só humana, após aprovação do Denis,
   registrando link real, data e métricas observadas sem atribuir causalidade
   sem teste. Mockup que possa ser confundido com produto real vai rotulado
   como ilustrativo.

## Regras

- Nunca inventar texto, números, depoimentos, clientes ou resultados.
- Nunca usar foto com marca d'água ou de fonte duvidosa.
- O Canva está conectado e é opção, mas o caminho padrão é foto real da
  internet (é o que já funcionou nos carrosséis anteriores).
- Vídeo (Reels) não entra aqui: esta skill é só carrossel de imagens.
