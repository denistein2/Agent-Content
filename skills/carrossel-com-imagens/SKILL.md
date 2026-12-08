---
name: carrossel-com-imagens
description: "Gera carrosséis para Instagram/Threads COM imagens de verdade: busca fotos reais na internet, baixa, remonta cada slide (foto + texto) no padrão Stein e verifica legibilidade. Usa quando o Denis pedir um carrossel ou quando um carrossel gerado sair só com texto. Fallback: gera prompt .md para o Nano Banana (Gemini) quando não há foto usável."
argument-hint: "[tema do carrossel] [quantidade de slides]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.0.0"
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

## Regras

- Nunca inventar texto, números, depoimentos, clientes ou resultados.
- Nunca usar foto com marca d'água ou de fonte duvidosa.
- O Canva está conectado e é opção, mas o caminho padrão é foto real da
  internet (é o que já funcionou nos carrosséis anteriores).
- Vídeo (Reels) não entra aqui: esta skill é só carrossel de imagens.
