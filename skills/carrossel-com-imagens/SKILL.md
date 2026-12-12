---
name: carrossel-com-imagens
description: "Gera carrosséis para Instagram/Threads COM imagens de verdade: busca fotos reais na internet, baixa, remonta cada slide (foto + texto) no padrão Stein e verifica legibilidade. Usa quando o Denis pedir um carrossel ou quando um carrossel gerado sair só com texto. Fallback: gera prompt .md para o Nano Banana (Gemini) quando não há foto usável."
argument-hint: "[tema do carrossel] [quantidade de slides]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.1.0"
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
- **Tokens:** fundo `#0B0D12`, azul `#1F5EFF`, texto branco, `@deniss.tech`,
  numeração `01 / 07`, bolinhas de progresso.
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

### Personagem ilustrado — manifesto, âncoras e quality gate

- **Manifesto (G0) antes de gerar:** público, dor concreta, objetivo,
  personagem, produto, plataforma, quantidade, proporção, títulos exatos,
  cenas, CTA único e tipo de evidência. O manifesto é a fonte de verdade de
  quantidade, ordem e texto; nada de texto de produção dentro da imagem.
  Padrão da série comparativa: 10 cards (capa, sete pilares, conclusão, CTA),
  1:1, 1080×1080 — ou o que o Denis pedir; não forçar sete pilares em outro
  roteiro.
- **Âncoras de identidade (G1):** capa aprovada = âncora A (personagem e
  universo); card mestre comparativo = âncora B (grade, tipografia, hierarquia,
  gramática dos painéis). Fixar rosto, silhueta, roupa, acessórios, logo,
  proporções, técnica, contornos, paleta e objetos recorrentes; só pose,
  expressão, ação, ângulo e elementos narrativos variam. Sem aprovação humana,
  registrar autocheck e PENDING_REVIEW — nunca simular aprovação independente.
  Sem referência visual nem mecanismo equivalente: BLOCKED para identidade,
  não prometer consistência.
- **Prompt base reutilizável:** bloco de identidade/estilo copiado sem alteração
  em cada geração, detalhes preenchidos concretamente a partir do manifesto —
  nunca entregar instrução com lacuna. Geração sequencial A + B + último card
  aprovado (se o último introduziu erro, não usar como referência); registrar
  o método realmente usado, sem alegar sequencial o que foi lote.
- **Quality gate pontuado:** identidade 25, universo/sistema visual 20,
  texto/legibilidade 15, integridade editorial 20, narrativa 10,
  entrega/rastreabilidade 10. PASS/FAIL/NOT_VERIFIED/NOT_APPLICABLE por
  critério; ponto só para PASS verificado; sem nota final completa com
  NOT_VERIFIED. Bloqueadores (personagem trocado, referência ausente, guia de
  slide indevido, texto cortado/errado, card faltante/duplicado, proporção
  errada, dado comercial inventado, CTA não autorizado) não são compensados
  por nota. Testar leitura a 360 px e o conjunto em miniaturas ordenadas.
  Corrigir só a unidade reprovada, máx. duas tentativas adicionais por card.
- **Prova e ficção:** fábula/exemplo é ficção ilustrativa reconhecível, nunca
  prova da Stein ou de cliente real; depoimento só autorizado e com fonte.
  Não copiar identidade de terceiros ao adaptar referência; não remover marca
  de procedência do fornecedor; numeração vai no nome do arquivo/manifesto,
  nunca em rodapé visual.
- **Entrega e custódia:** PNGs numerados, ZIP ordenado, PDF de revisão,
  manifesto, legendas e auditoria quando acessíveis; registrar por card ID,
  caminho, resolução, hash se possível, versão, referências, ferramenta,
  tentativas e gates com evidência. Copiar para o Drive do Agent Content e
  confirmar presença antes de reportar — nunca reportar cópia sem verificar.
  Aprovação visual ≠ aprovação editorial ≠ publicação; nada publica sem o Denis.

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
