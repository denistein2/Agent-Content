---
name: criacao-imagem-premium
description: "Métodos de criação de imagem usados nas peças premium da Stein (milestone 400 e logo S metálico, 2026-12-24): prompt de direção de arte sênior, referências visuais passadas ao modelo, alternativas comparadas, verificação visual e conversão para PNG. Usa quando o Denis pedir imagem/arte/logo premium ou mandar um prompt de direção de arte."
argument-hint: "[peça] [texto exato] [formato]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.0.0"
---

# Criação de Imagem Premium — métodos

Método que produziu a arte dos 400 seguidores e o logo S metálico
aprovados pelo Denis em 2026-12-24. Complementa `carrossel-com-imagens`
(foto real em slide) e `conteudo-social` (texto/CTA); não substitui.

## 1. Prompt como direção de arte, não como desejo

Estrutura que funciona: papel ("diretor de arte sênior"), conceito em
uma frase, direção item a item (formato exato, fundo, material, luz,
tipografia, espaço negativo), lista explícita do proibido (mascote,
confete, neon, cara de template) e **texto exato** da peça entre
aspas/bloco. Prompt curto faz o modelo adivinhar; direção completa faz
ele executar.

## 2. Referência visual sempre que houver forma a preservar

Logo, mascote ou produto existente: passar a imagem de referência ao
modelo e nomear no prompt o que preservar ("exact angular zigzag S
shape from the first reference") e o que mudar (material, luz). Sem
referência, a forma deriva. Recortar o elemento da arte antiga quando
não houver arquivo isolado do logo.

## 3. Alternativas e comparação honesta

Quando o Denis pedir alternativas: gerar composições realmente
diferentes (central monumental, editorial assimétrica, close), comparar
por impacto/elegância/coerência, recomendar uma com o porquê e mostrar
todas — nunca entregar só a escolhida escondendo as outras.

## 4. Verificação antes de entregar

- Ler a imagem gerada de volta e conferir: texto caractere a
  caractere, forma preservada, legibilidade, sem deformação, sem
  elemento proibido.
- Converter para o formato pedido (PNG alta resolução) e nomear o
  arquivo final de forma clara; manter as alternativas na mesma pasta.
- Vídeo de transição entre artes: montar com ffmpeg (xfade), extrair
  frames do início/meio/fim e conferir antes de entregar.

## 5. Guardrails Stein

Nada publica sem aprovação do Denis; sem métrica/preço/parceria
inventados; status honesto das frentes; selo de IA no app ao publicar,
sem afirmar marcação não verificada; mudança em Space/skill gera PR de
documentação no Agent-Content (a decisão é do Human Gate; nada mergeado
pelo Muse).
